"""Identificar la canción de fondo de un video/audio — aguanta voz encima y SFX sueltos.

Corre en el venv `.venv-voz` (usa el Mel-RoFormer de `aislar_voz.py` + `shazamio`):
    .venv-voz/Scripts/python scripts/musica/identificar_musica.py <video|audio> [--ventana 12] [--paso 6]
        [--max 45] [--basta 3] [--completo] [--sin-separar] [--json salida.json] [--guardar-musica DIR]

LO SUFICIENTE, no el audio entero (Leandro 30-09): por default separa y consulta sólo los primeros --max s
(45) y CORTA apenas una canción junta --basta ventanas (3). `--completo` = todo el video sin cortar
(para ver si la canción CAMBIA a mitad del video).

Cómo aguanta la voz y los sonidos superpuestos:
  1. SEPARA: saca la voz con el motor `voz` (Mel-RoFormer Kim) y se queda con el RESTO (la música).
  2. VENTANAS: parte esa música en tramos de --ventana s cada --paso s y consulta cada uno por separado.
  3. VOTA: gana la canción que más ventanas reconocen; un SFX o un golpe arruina una ventana, no el resultado.
  Si la música separada no da nada, repite con la mezcla original (a veces la separación la adelgaza demasiado).

Reconocimiento: `shazamio` (MIT, sin clave, sin costo). Es la API no oficial de Shazam: si un día responde
429/errores, es límite de ellos, no del script (reintenta con espera). Sale el ranking + la línea de tiempo.
"""
import argparse
import asyncio
import json
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

import truststore

truststore.inject_into_ssl()  # esta PC inspecciona HTTPS

RAIZ = Path(__file__).resolve().parents[2]
MODELOS = RAIZ / ".venv-voz" / "modelos"
MODELO_VOZ = "vocals_mel_band_roformer.ckpt"


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)


def duracion(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def lufs(p):
    """Loudness integrada (LUFS) — para saber si la pista sin voz tiene música o es casi silencio."""
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(p), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True, errors="replace")
    vals = [ln.split("I:")[1].split("LUFS")[0] for ln in r.stderr.splitlines() if " I:" in ln and "LUFS" in ln]
    try:
        return float(vals[-1])
    except (IndexError, ValueError):
        return None


AST = "MIT/ast-finetuned-audioset-10-10-0.4593"  # clasificador AudioSet (BSD-3), clase «Music»
UMBRAL_MUSIC = 0.30  # por tramo de 10 s. Medido R68 (pista sin voz): con música 0,42-0,87 · sin 0,01-0,13 (ruido/hum)


def musica_por_tramos(p, tramo=10.0):
    """Probabilidad de «Music» (AST) por tramo de 10 s. El VOLUMEN no sirve para decidir si hay música:
    jj1 sin voz da −26 LUFS y es ruido de ambiente/«Rumble» (30-09)."""
    import librosa
    from transformers import pipeline
    clf = pipeline("audio-classification", model=AST, device=0, top_k=None)
    y, _ = librosa.load(str(p), sr=16000, mono=True)
    n = int(tramo * 16000)
    out = []
    for i in range(0, len(y), n):
        seg = y[i:i + n]
        if len(seg) < 32000:
            break
        r = {d["label"]: d["score"] for d in clf({"raw": seg, "sampling_rate": 16000})}
        out.append((round(i / 16000, 1), round((i + len(seg)) / 16000, 1), round(r.get("Music", 0.0), 2)))
    return out


TRAMO_S = 60.0  # audios largos se separan por tramos: 5 min de una vez = MemoryError con la RAM justa (30-09)


def separar_musica(wav, tmp):
    from audio_separator.separator import Separator
    sep = Separator(model_file_dir=str(MODELOS), output_dir=str(tmp), log_level=40)
    sep.load_model(model_filename=MODELO_VOZ)

    def sin_voz(entrada):
        for f in sep.separate(str(entrada)):
            f = Path(tmp) / Path(f).name
            if "(vocals)" not in f.name.lower():
                return f
            f.unlink(missing_ok=True)
        raise RuntimeError("la separación no devolvió la pista sin voz")

    dur = duracion(wav)
    if dur <= TRAMO_S * 1.5:
        return sin_voz(wav)
    partes, t, n = [], 0.0, 0
    while t < dur - 0.05:
        trozo = Path(tmp) / f"tramo_{n:03d}.wav"
        ff("-ss", f"{t:.3f}", "-t", f"{TRAMO_S:.3f}", "-i", wav, "-c:a", "pcm_f32le", trozo)
        partes.append(sin_voz(trozo).rename(Path(tmp) / f"resto_{n:03d}.wav"))
        trozo.unlink()
        t, n = t + TRAMO_S, n + 1
    lista = Path(tmp) / "tramos.txt"
    lista.write_text("".join(f"file '{p.as_posix()}'\n" for p in partes), encoding="utf-8")
    salida = Path(tmp) / "musica_sin_voz.wav"
    ff("-f", "concat", "-safe", "0", "-i", lista, "-c:a", "pcm_f32le", salida)
    return salida


def ventanas(dur, ventana, paso):
    if dur <= ventana:
        return [(0.0, dur)]
    t, out = 0.0, []
    while t + 3 < dur:
        out.append((t, min(t + ventana, dur)))
        t += paso
    return out


async def reconocer(shazam, ruta, intentos=4):
    fn = getattr(shazam, "recognize", None) or shazam.recognize_song
    for i in range(intentos):
        try:
            r = await fn(str(ruta))
            track = (r or {}).get("track")
            if not track:
                return None
            # `offset` = en qué segundo de la CANCIÓN empieza esta ventana (03-10: hace falta para decirle a
            # Leandro desde dónde SIGUE la canción cuando la de la referencia queda corta para el guión)
            m = ((r or {}).get("matches") or [{}])[0]
            return {"key": track.get("key"), "titulo": track.get("title"), "artista": track.get("subtitle"),
                    "shazam": track.get("url"), "offset": m.get("offset")}
        except Exception as e:  # 429 / red: esperar y reintentar
            if i == intentos - 1:
                print(f"   ! error consultando: {e}", file=sys.stderr)
                return None
            await asyncio.sleep(3 * (i + 1))


async def pasada(fuente, tramos, tmp, etiqueta, basta=None):
    from shazamio import Shazam
    shazam = Shazam()
    linea, cuenta = [], defaultdict(int)
    for n, (a, b) in enumerate(tramos):
        seg = Path(tmp) / f"{etiqueta}_{n:03d}.wav"
        # loudnorm: la música de fondo suele estar 15-20 dB abajo; subirla ayuda al reconocimiento
        ff("-ss", f"{a:.2f}", "-t", f"{b - a:.2f}", "-i", fuente, "-ac", "1", "-ar", "44100",
           "-af", "loudnorm=I=-14", seg)
        hit = await reconocer(shazam, seg)
        linea.append((a, b, hit))
        txt = f"{hit['titulo']} — {hit['artista']}" if hit else "·"
        print(f"   {a:6.1f}-{b:6.1f} s  {txt}")
        if hit:
            cuenta[hit["key"]] += 1
            if basta and cuenta[hit["key"]] >= basta:
                print(f"   → {basta} ventanas coinciden: alcanza.")
                break
        await asyncio.sleep(1.0)  # no martillar la API
    return linea


def votar(linea):
    votos = defaultdict(lambda: {"ventanas": 0, "tramos": []})
    for a, b, hit in linea:
        if hit:
            v = votos[hit["key"]]
            off = hit.get("offset")
            v.update({k: x for k, x in hit.items() if k != "offset"})
            v["ventanas"] += 1
            v["tramos"].append([round(a, 1), round(b, 1)])
            if off is not None:
                # segundo de la canción donde TERMINA el audio analizado = offset de la ventana + lo que falta
                # hasta el fin de esa ventana; el de la ÚLTIMA ventana es «desde dónde sigue»
                v["en_cancion"] = v.get("en_cancion", []) + [[round(a, 1), round(float(off), 1)]]
                v["sigue_en_s"] = round(float(off) + (b - a), 1)
    return sorted(votos.values(), key=lambda v: -v["ventanas"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada")
    ap.add_argument("--ventana", type=float, default=12.0, help="largo de cada consulta en s (default 12)")
    ap.add_argument("--paso", type=float, default=6.0, help="cada cuánto arranca una ventana (default 6)")
    ap.add_argument("--max", type=float, default=45.0, help="segundos analizados desde el inicio (default 45)")
    ap.add_argument("--basta", type=int, default=3, help="cortar cuando una canción junta N ventanas (default 3)")
    ap.add_argument("--completo", action="store_true", help="todo el video, sin --max ni --basta")
    ap.add_argument("--sin-separar", action="store_true", help="no sacar la voz (música sola, sin locución)")
    ap.add_argument("--json", help="guardar el resultado en JSON")
    ap.add_argument("--guardar-musica", help="carpeta donde dejar la pista de música separada")
    a = ap.parse_args()

    ent = Path(a.entrada)
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "entrada.wav"  # ASCII: rutas unicode rompen en Windows
        corte = [] if a.completo else ["-t", f"{a.max:.1f}"]  # sólo lo necesario: separar 45 s, no 5 min
        ff("-i", ent, *corte, "-vn", "-ac", "2", "-ar", "44100", wav)
        dur = duracion(wav)
        tramos = ventanas(dur, a.ventana, a.paso)

        fuentes, nivel_musica, musica = [], None, None
        if not a.sin_separar:
            print(f"1/2 Separando la voz ({dur:.0f} s de audio)…")
            try:
                musica = separar_musica(wav, tmp)
            except Exception as e:  # GPU ocupada por otra separación (CUBLAS/out of memory): seguir sin separar
                print(f"   ! la separación falló ({str(e).splitlines()[0][:120]}); sigo con la mezcla original. "
                      "¿Otra separación usando la GPU? Correr de a UNA.")
                musica = None
        if musica is not None:
            if a.guardar_musica:
                d = Path(a.guardar_musica)
                d.mkdir(parents=True, exist_ok=True)
                ff("-i", musica, d / f"{ent.stem}_musica.wav")
            nivel_musica = lufs(musica)
            tramos_music = musica_por_tramos(musica)
            con = [t for t in tramos_music if t[2] >= UMBRAL_MUSIC]
            print(f"   pista sin voz: {nivel_musica} LUFS · música (AST ≥ {UMBRAL_MUSIC}) en "
                  f"{len(con)}/{len(tramos_music)} tramos de 10 s"
                  + (f": {', '.join(f'{a:.0f}-{b:.0f}s' for a, b, _ in con)}" if con else ""))
            if not con:
                print("\nSIN MÚSICA: lo que queda sin la voz es ruido/ambiente, no hay canción de fondo.")
                return
            fuentes.append(("musica", musica))
        fuentes.append(("mezcla", wav))

        ranking, usada = [], None
        for etiqueta, fuente in fuentes:
            print(f"{'2/2' if not a.sin_separar else '1/1'} Consultando {len(tramos)} ventanas ({etiqueta})…")
            linea = asyncio.run(pasada(fuente, tramos, tmp, etiqueta, None if a.completo else a.basta))
            ranking, usada = votar(linea), etiqueta
            if ranking:
                break
            if etiqueta == "musica":
                print("   La música separada no dio nada; pruebo con la mezcla original.")

    print()
    if not ranking:
        print("SIN RESULTADO: ninguna ventana reconoció la canción (música de librería/stock que Shazam no "
              "tiene, o hecha a medida). Escuchala con --guardar-musica.")
    else:
        total = len(tramos)
        for i, r in enumerate(ranking):
            marca = ("GANA" if r["ventanas"] >= 2 else "DUDOSO (1 sola ventana; escuchar)") if i == 0 else "    "
            print(f"{marca} {r['titulo']} — {r['artista']}  ({r['ventanas']}/{total} ventanas)  {r['shazam']}"
                  + (f"\n     el audio termina en el {r['sigue_en_s']:.0f} s de la canción ({int(r['sigue_en_s'] // 60)}:"
                     f"{int(r['sigue_en_s'] % 60):02d}) → la canción SIGUE desde ahí" if r.get("sigue_en_s") else ""))
        if len(ranking) > 1:
            print("Más de una canción: puede ser un cambio de tema a mitad del video (ver tramos en --json) "
                  "o un falso positivo de una sola ventana.")
    if a.json:
        Path(a.json).write_text(json.dumps({"entrada": str(ent), "fuente": usada, "ventanas": len(tramos),
                                            "ranking": ranking}, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
