"""Música de las REFERENCIAS de una renovada réplica: verificar cuál tiene música y aislarla (sin voz).

Regla (Leandro 30-09, R68): cada pieza que replica una referencia lleva LA MÚSICA DE ESA REFERENCIA,
sin la voz (los SFX de la referencia quedan: aprobado así). Si la referencia no tiene música, la pieza va
con `MUSIC/monton/` por tono (`elegir_musica.py`). Paso FIJO al recibir las referencias (`/renovacion`).

Corre en `.venv-voz`, de a UNA separación por vez (dos en paralelo = CUDA out of memory / CUBLAS):
    .venv-voz/Scripts/python scripts/musica/musica_referencias.py <Downloads/RNN> [--tanda RNN]
        [--mapa ad2=jj2,ad3=jj3,...] [--identificar] [--rehacer]

Hace, por cada video de `<tanda>/_referencias/`:
  1. separa la voz (Mel-RoFormer `voz`, el de `aislar_voz.py`);
  2. clasifica la pista sin voz por tramos de 10 s con AST (AudioSet, clase «Music» ≥ 0,30). ⛔ NO por volumen:
     jj1 sin voz da −26 LUFS y es ruido de ambiente (medido R68: con música 0,42-0,87 · sin 0,01-0,13);
  3. con música → `MUSIC/referencias/<RNN>-<ref>.wav`; si la música ocupa < 50 % de los tramos es «⚠ PARCIAL»
     (R68-jj6: sólo 0-10 s; el resto es hum/rumble que quedaría bajo toda la pieza) → 16-11 (Leandro, H77 ad1/ad5
     «quitalo»): la pieza va SIN música de fondo (`piezas[p] = ""`). La regla vive UNA vez en
     `scripts/comun/musica_ref_pendiente.pista_de_ref` (umbral: `scripts/comun/decisiones/musica_ref.json`);
     test `scripts/verificar/test_musica_ref_parcial.py`;
  4. --identificar → además qué canción es (Shazam, 45 s, `identificar_musica.py`).
Escribe `<tanda>/_referencias/_musica.json` con referencias y PIEZAS: el número de la referencia = el de la
pieza (jj3 → ad3), salvo `--mapa`. `editar.py` lo LEE: sin `"music"` propio de la pieza, usa ése, y avisa
si el `"music"` de la pieza o del job.json no coincide.
"""
import argparse
import asyncio
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from identificar_musica import (UMBRAL_MUSIC, duracion, ff, lufs, musica_por_tramos, pasada,  # noqa: E402
                                separar_musica, ventanas, votar)

RAIZ = Path(__file__).resolve().parents[2]
MUSIC = RAIZ / "MUSIC" / "referencias"
VIDEO = {".mp4", ".mov", ".m4a", ".mp3", ".wav", ".webm", ".mkv"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda", help="carpeta de la tanda en Downloads (con _referencias/)")
    ap.add_argument("--tanda", dest="nombre", help="nombre RNN (default: el de la carpeta)")
    ap.add_argument("--mapa", help="pieza=ref separados por coma, si no coinciden los números")
    ap.add_argument("--identificar", action="store_true", help="decir también qué canción es (Shazam)")
    ap.add_argument("--rehacer", action="store_true", help="re-separar aunque el .wav ya exista")
    a = ap.parse_args()

    tanda = Path(a.tanda)
    refs_dir = tanda / "_referencias"
    nombre = a.nombre or tanda.name
    refs = sorted((p for p in refs_dir.iterdir() if p.suffix.lower() in VIDEO), key=lambda p: p.name)
    if not refs:
        sys.exit(f"!! no hay videos en {refs_dir}")
    MUSIC.mkdir(parents=True, exist_ok=True)
    # caché GLOBAL por contenido (05-10): una referencia ya medida en otra renovada trae su entrada y su pista
    sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
    import ref_cache
    sys.path.insert(0, str(RAIZ / "scripts"))
    from comun import musica_ref_pendiente as MRP  # 16-11: qué música le toca a cada pieza (parcial → "")
    if not a.rehacer:
        try:
            ref_cache.restaurar_tanda(refs_dir, [p for p in refs if p.suffix.lower() in ref_cache.VIDEOS])
        except Exception as e:  # noqa: BLE001
            print(f"[caché refs] no se pudo restaurar: {e}")
    salida = refs_dir / "_musica.json"
    previo = json.loads(salida.read_text(encoding="utf-8")) if salida.exists() else {}

    res = {}
    for ref in refs:
        destino = MUSIC / f"{nombre}-{ref.stem}.wav"
        prev = previo.get("referencias", {}).get(ref.stem)
        if prev and "tramos_music" in prev and not a.rehacer and (not prev["musica"] or destino.exists()):
            res[ref.stem] = prev
            print(f"{ref.stem}: ya medida ({'con' if prev['musica'] else 'SIN'} música) — --rehacer para repetir")
            continue
        with tempfile.TemporaryDirectory() as tmp:
            if destino.exists() and not a.rehacer:  # ya separada: sólo re-clasificar
                print(f"{ref.stem}: clasificando la pista ya separada…", flush=True)
                resto = destino
            else:
                print(f"{ref.stem}: separando la voz…", flush=True)
                wav = Path(tmp) / "entrada.wav"  # ASCII: rutas unicode rompen en Windows
                ff("-i", ref, "-vn", "-ac", "2", "-ar", "44100", wav)
                resto = None
                for intento in range(3):  # RAM/GPU ocupada por OTRA sesión es pasajero (30-09): reintentar
                    try:
                        resto = separar_musica(wav, tmp)
                        break
                    except Exception as e:
                        print(f"   ! separación falló ({str(e).splitlines()[0][:100]}); reintento en 30 s", flush=True)
                        time.sleep(30)
                if resto is None:
                    print("   !! no se pudo separar — re-correr el script (las ya medidas no se repiten)")
                    continue
            tramos = musica_por_tramos(resto)
            con_t = [[a_, b_] for a_, b_, s in tramos if s >= UMBRAL_MUSIC]
            frac = len(con_t) / max(1, len(tramos))
            con = bool(con_t)
            r = {"musica": con, "fraccion_con_musica": round(frac, 2), "tramos_music": con_t,
                 "lufs_sin_voz": lufs(resto), "duracion_s": round(duracion(resto), 1)}
            if con:
                r["parcial"] = frac < 0.5  # música sólo en una parte: el resto de la pista es ruido/hum
                if resto != destino:
                    shutil.copyfile(resto, destino)
                r["archivo"] = f"referencias/{destino.name}"
                if a.identificar:
                    t = ventanas(min(r["duracion_s"], 45.0), 12.0, 6.0)
                    rk = votar(asyncio.run(pasada(resto, t, tmp, ref.stem, 3)))
                    r["cancion"] = f"{rk[0]['titulo']} — {rk[0]['artista']}" if rk else None
            elif destino.exists():
                destino.unlink()  # medida vieja por volumen la había dado «con música» (jj1, 30-09)
        res[ref.stem] = r
        txt = "SIN MÚSICA (ruido/ambiente)" if not con else (
            f"MÚSICA {r['archivo']} en {len(con_t)}/{len(tramos)} tramos"
            + (f" ⚠ PARCIAL: sólo {', '.join(f'{x:.0f}-{y:.0f}s' for x, y in con_t)} — el resto es ruido → "
               "la pieza va SIN música de fondo (Leandro 16-11)" if r["parcial"] else ""))
        print(f"   → {txt}" + (f" · {r.get('cancion')}" if r.get("cancion") else ""))

    if a.mapa:
        mapa = dict(par.split("=") for par in a.mapa.split(","))
    else:  # jj3 → ad3: el número de la referencia es el de la pieza
        mapa = {}
        for stem in res:
            m = re.search(r"(\d+)$", stem)
            if m:
                mapa[f"ad{int(m.group(1))}"] = stem
    # 16-11: la ref PARCIAL ya no pone su pista entera de cama: piezas[p] = "" = sin música de fondo (Leandro H77)
    piezas = MRP.piezas_musica({"referencias": res, "mapa": mapa})
    sin = sorted(p for p, r in mapa.items() if r in res and not res[r]["musica"])

    salida.write_text(json.dumps({
        "_comentario": "musica_referencias.py — pieza → música de SU referencia sin voz (Leandro 30-09). "
                       "Lo lee editar.py. Piezas sin música: monton/ por tono. Ref PARCIAL → \"\" = sin música "
                       "de fondo (Leandro 16-11; comun/musica_ref_pendiente.pista_de_ref).",
        "tanda": nombre, "referencias": res, "mapa": mapa, "piezas": piezas, "sin_musica": sin,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n{salida}")
    for p, f in sorted(piezas.items()):
        print(f"   {p} ← {f or 'SIN música de fondo (ref parcial, Leandro 16-11)'}")
    if sin:
        print(f"   {', '.join(sin)}: referencia SIN música → monton/ por tono")
    try:
        ref_cache.guardar_tanda(refs_dir)
    except Exception as e:  # noqa: BLE001
        print(f"[caché refs] no se pudo guardar: {e}")


if __name__ == "__main__":
    main()
