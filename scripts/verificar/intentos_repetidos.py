# -*- coding: utf-8 -*-
"""Frase REPETIDA dentro de una toma (grabación real) → qué intento queda y qué `removed` lo deja.

    python scripts/verificar/intentos_repetidos.py <PROYECTO> [adN …] [--sin-whisper]

Regla (Leandro 01-10, «ERROR GRAVE»): frase repetida → queda SIEMPRE el ÚLTIMO intento, el que sigue de
corrido; sale el anterior con su pausa. Whisper suele NO escribir uno de los dos (deja un hueco de 2-6 s
en el transcript, o corta el primero a mitad), así que mirando el transcript no se ve. Por toma
(`adN/NN.mp4` + `adN/edit/transcripts/NN.json`) busca:
  A · REPETIDO ESCRITO — la misma corrida de ≥3 palabras dos veces, la 2ª arrancando tras una pausa ≥0,6 s
      y la 1ª cortada enseguida (no es una repetición del guión: ésas siguen de corrido).
  B · VOZ SIN TRANSCRIBIR — un tramo con energía de voz ≥0,30 s que ninguna palabra de Whisper cubre
      (en un hueco, o ANTES de la 1ª palabra = arranque fallido). Se transcribe ESE tramo aislado
      (Whisper small en CPU) y se compara con lo que sigue: si se parece, es el intento previo.
Imprime cada hallazgo con los dos intentos en segundos del CLIP y la propuesta para el take del job:
`"removed": [[fin del último audio bueno + aire, justo antes del ataque del 2º intento]]`, o `"start"` si
es un arranque fallido. NO toca nada: propone. Sale 1 si hay algún hallazgo (para usarlo como gate al
cortar tomas, después de `tomas_founder.py` / `fin_de_toma.py`).
Guarda (01-10): R2-GON ad5 `03.mp4` → intentos 8,16-9,10 y 11,97; ad6 `02.mp4` → 8,40-11,30 y 13,03.
"""
import difflib
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pausas_audio import VENT, envolvente  # noqa: E402

DL = Path(__file__).resolve().parents[3]
_MODELO = None


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    return re.sub(r"[^a-z0-9ñ]+", "", "".join(c for c in t if unicodedata.category(c) != "Mn"))


def tramos_de_voz(db, min_s=0.30, puente=0.25, bajo=28):
    """[(ini, fin)] con voz: por encima de (p90 − `bajo` dB), uniendo cortes < `puente` s."""
    voz = db > np.percentile(db, 90) - bajo
    out, i = [], 0
    while i < len(voz):
        if voz[i]:
            j = i
            while j < len(voz) and voz[j]:
                j += 1
            if out and i * VENT - out[-1][1] < puente:
                out[-1][1] = j * VENT
            else:
                out.append([i * VENT, j * VENT])
            i = j
        else:
            i += 1
    return [(a, b) for a, b in out if b - a >= min_s]


def transcribir(clip, a, b):
    global _MODELO
    if _MODELO is None:
        # 08-10: UN solo Whisper por proceso — el mismo medium (turno del sistema) que usan los pedacitos de voz
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
        import voz_pedacitos as VP
        _MODELO = VP.modelo(quien="intentos_repetidos")[0]
    with tempfile.TemporaryDirectory() as d:
        wav = Path(d) / "t.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, a - 0.15):.2f}", "-t", f"{b - a + 0.3:.2f}", "-i", str(clip),
                        "-vn", "-ac", "1", "-ar", "16000", str(wav)], check=True)
        return _MODELO.transcribe(str(wav), language="es", fp16=False)["text"].strip()


def revisar(clip, tr, con_whisper=True, vocab=None):
    W = [x for x in json.loads(tr.read_text(encoding="utf-8"))["words"] if x.get("type", "word") == "word"]
    if not W:
        return []
    N = [norm(x["text"]) for x in W]
    db = envolvente(clip)
    voz = tramos_de_voz(db)
    hall = []

    def ataque(t):   # inicio real de la voz alrededor del start de Whisper
        return next((a for a, b in voz if a - 0.25 <= t <= b), t)

    def propuesta(i_prev, t_ataque2):
        if i_prev < 0:
            return f'"start": {t_ataque2 - 0.06:.2f}'
        aparte = re.search(r"[.?!…]$", W[i_prev]["text"].strip())
        return f'"removed": [[{W[i_prev]["end"] + (0.25 if aparte else 0.12):.2f}, {t_ataque2 - 0.04:.2f}]]'

    # A · repetido ESCRITO
    usados = set()
    for j in range(1, len(W)):
        # 06-10 (R4-MADRE ad5 «un gotero que se… Un gotero que se toma»): el founder se corrige RÁPIDO; con 0,6 s de
        # pausa mínima el repetido escrito se escapaba. 0,3 s + ≥3 palabras iguales sigue sin falsos en R2/R4.
        if W[j]["start"] - W[j - 1]["end"] < 0.3:
            continue
        mejor = None
        for i in range(max(0, j - 14), j):
            k = 0
            while j + k < len(W) and i + k < j and N[i + k] and N[i + k] == N[j + k]:
                k += 1
            pausa = W[j]["start"] - W[j - 1]["end"]
            # pausa corta (0,3-0,6 s) = sólo un arranque CORTADO: el 1er intento no sigue, o sigue con la palabra a medias
            # («garant…» → «garantía»); si sigue con OTRA palabra entera es una estructura paralela
            # («15 gotas a la mañana, 15 gotas a la noche», falso medido 06-10 en R4-MADRE ad3).
            corto_ok = j - i == k or (j - i == k + 1 and j + k < len(W) and N[i + k] and N[j + k].startswith(N[i + k]))
            if k >= 3 and (j - i <= k + 3 if pausa >= 0.6 else corto_ok) and (mejor is None or k > mejor[1]):
                mejor = (i, k)
        if mejor:
            i, k = mejor
            fin1 = max([b for a, b in voz if a < W[j]["start"] - 0.05 and b > W[i]["start"]] or [W[j - 1]["end"]])
            fin1 = min(fin1, W[j]["start"] - 0.05)
            a2 = ataque(W[j]["start"])
            hall.append({"tipo": "A · repetido escrito", "i1": [round(W[i]["start"], 2), round(fin1, 2)],
                         "t1": " ".join(x["text"] for x in W[i:j]), "i2": [round(a2, 2), round(W[j + k - 1]["end"], 2)],
                         "t2": " ".join(x["text"] for x in W[j:j + k]), "fix": propuesta(i - 1, a2)})
            usados.add(j)

    # B · voz que Whisper no escribió
    for a, b in voz:
        cub = sum(max(0.0, min(b, x["end"]) - max(a, x["start"])) for x in W)
        if cub > 0.3 * (b - a) or b - a < 0.30:
            continue
        sig = next((n for n, x in enumerate(W) if x["start"] >= b - 0.05), None)
        if sig is None or sig in usados:      # cola tras la última palabra: no es un intento repetido
            continue
        if any(h["i1"][0] - 0.1 <= a and b <= h["i1"][1] + 0.1 for h in hall):
            continue                          # es la cola del 1er intento que ya encontró A
        txt = transcribir(clip, a, b) if con_whisper else "(sin transcribir: --sin-whisper)"
        if con_whisper and len(norm(txt)) < 3:
            continue                          # respiración / golpe: Whisper aislado tampoco oye palabras
        despues = " ".join(x["text"] for x in W[sig:sig + max(3, len(txt.split()) + 1)])
        r = difflib.SequenceMatcher(None, norm(txt), norm(despues)[:max(len(norm(txt)), 1)]).ratio() if con_whisper else 0.0
        a2 = ataque(W[sig]["start"])
        hall.append({"tipo": ("B · intento previo NO transcripto" if r >= 0.5 else "B · voz sin transcribir (leerla)")
                     + (" — ARRANQUE de la toma" if sig == 0 else ""),
                     "i1": [round(a, 2), round(b, 2)], "t1": txt, "i2": [round(a2, 2), round(W[min(sig + 3, len(W) - 1)]["end"], 2)],
                     "t2": despues, "parecido": round(r, 2), "fix": propuesta(sig - 1, a2)})

    # C · voz ESCONDIDA en una palabra ESTIRADA (06-10, R4-MADRE ad6/05: «Tenés sesenta días de garant…» no escrito;
    # Whisper dio «días» 0,68-2,56 s y la voz del 1er intento quedó «cubierta» → B no la miraba). Una palabra de > 0,9 s
    # se transcribe aislada: si salen ≥ 3 palabras más que la suya, hay un intento adentro.
    if con_whisper:
        for n, x in enumerate(W):
            if x["end"] - x["start"] <= 0.9 or any(h["i1"][0] - 0.1 <= x["start"] <= h["i1"][1] + 0.1 for h in hall):
                continue
            txt = transcribir(clip, x["start"], x["end"])
            # lo que YA está escrito en esa ventana (transcribir agrega −0,15/+0,3 s): sólo cuenta lo que sobra.
            # Falsos medidos 06-10 con «≥ 3 palabras»: «a esa costumbre»≈«acostumbre», «y a show»≈«yo», «y se leñó»≈«selenio».
            ya = "".join(N[m] for m, y in enumerate(W) if y["end"] > x["start"] - 0.15 and y["start"] < x["end"] + 0.3)
            if len(norm(txt)) - len(ya) < 8:
                continue
            hall.append({"tipo": "C · voz escondida en palabra estirada (leerla)" + (" — ARRANQUE de la toma" if n == 0 else ""),
                         "i1": [round(x["start"], 2), round(x["end"], 2)], "t1": txt,
                         "i2": [round(x["start"], 2), round(W[min(n + 3, len(W) - 1)]["end"], 2)],
                         "t2": " ".join(y["text"] for y in W[n:n + 4]), "parecido": 0.0,
                         "fix": "medir el ataque del ÚLTIMO intento (energía 10 ms + Whisper aislado) y cortar justo antes"})
    # D · PEDACITOS DE VOZ (08-10, R4-MADRE ad2: 3 intentos de «y a los 3 meses te preguntan…», Whisper estiró «preguntan» y
    # «qué» y escribió uno solo). Si hay una palabra estirada (> 0,9 s) o voz sin transcribir, se parte la voz por ENERGÍA
    # en pedacitos, cada uno transcripto aislado (`scripts/comun/voz_pedacitos.py`), y si un pedacito repite el arranque del
    # siguiente es un intento repetido: HALLAZGO (rc 1) con el `removed`, ya no aviso C. Sólo cuenta un pedacito que
    # COINCIDE CON EL GUIÓN (`vocab`); ruido/alucinación se ignora.
    if con_whisper:
        gat = [(x["start"], x["end"]) for x in W if x["end"] - x["start"] > 0.9] + [tuple(h["i1"]) for h in hall]
        if gat:
            try:
                sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
                import voz_pedacitos as VP
                ps = VP.marcar_ruido(VP.transcribir_pedacitos(clip, min(g[0] for g in gat) - 4.0, max(g[1] for g in gat) + 4.0), vocab)
                for ch in VP.cadenas_de_intentos(ps):
                    a0, a1 = ch["sacar"]
                    if not any(g[0] - 1.0 <= a1 and a0 <= g[1] + 1.0 for g in gat):
                        continue
                    hall = [h for h in hall if not (h["i1"][0] >= a0 - 0.3 and h["i1"][1] <= a1 + 0.3)]   # lo explica D
                    it = ch["intentos"]
                    hall.append({"tipo": "D · intento repetido (pedacitos de voz)", "i1": [round(it[0][0], 2), round(it[-1][1], 2)],
                                 "t1": " | ".join(t for _, _, t in it), "i2": [round(ch["queda"][0], 2), round(ch["queda"][1], 2)],
                                 "t2": ch["queda"][2], "parecido": 1.0, "fix": f'"removed": [[{a0:.2f}, {a1:.2f}]]'})
            except Exception as e:  # noqa: BLE001  (red de seguridad: si el módulo nuevo falla, el control de siempre sigue)
                print(f"   ~~ pedacitos no se pudo medir ({type(e).__name__}: {e})")
    return sorted(hall, key=lambda h: h["i1"][0])


def main():
    a = sys.argv[1:]
    con_whisper = "--sin-whisper" not in a
    a = [x for x in a if not x.startswith("--")]
    if not a:
        print(__doc__)
        return 2
    proy = Path(a[0]) if Path(a[0]).exists() else next((p for p in (DL / a[0], DL / "FOUNDER" / a[0], _dlx(a[0])) if p.exists()), None)
    if proy is None:
        print(f"no encontré el proyecto `{a[0]}` (ni en Downloads/ ni en Downloads/FOUNDER/)")
        return 2
    piezas = a[1:] or sorted(d.name for d in proy.iterdir() if d.is_dir() and re.fullmatch(r"ad\w+", d.name))
    total = resueltos = avisos = 0
    vocab_p = {}
    for p in piezas:
        for clip in sorted((proy / p).glob("[0-9][0-9].mp4")):
            tr = proy / p / "edit" / "transcripts" / f"{clip.stem}.json"
            if not tr.exists():
                print(f"{p}/{clip.name}: — sin transcript (`transcribir.py` primero)")
                continue
            # Lo que el job YA saca (el `removed` o el `start` del take) no es un hallazgo abierto: así sirve de gate.
            take = {}
            jp = proy / p / "edit" / "job.json"
            if jp.exists():
                take = next((t for t in json.loads(jp.read_text(encoding="utf-8")).get("takes", []) if t.get("m") == clip.stem), {})
            if vocab_p.get(p, 0) == 0:       # el guión de la pieza filtra el ruido/alucinación de los pedacitos (08-10)
                try:
                    sys.path.insert(0, str(Path(__file__).resolve().parent))
                    import voz_escondida as _VE
                    vocab_p[p] = _VE.vocab_guion(proy, p)
                except Exception:  # noqa: BLE001
                    vocab_p[p] = None
            for h in revisar(clip, tr, con_whisper, vocab_p[p]):
                a1, b1 = h["i1"]
                if any(x - 0.3 <= a1 and b1 <= y + 0.3 for x, y in take.get("removed", [])) or b1 <= float(take.get("start", 0)) + 0.3:
                    resueltos += 1
                    continue
                if h["tipo"].startswith("C"):   # 06-10: AVISO a leer, no rojo (1 falso medido en R4 ad2/03 con el filtro)
                    avisos += 1
                else:
                    total += 1
                print(f"{p}/{clip.name} · {h['tipo']}" + (f" · parecido {h['parecido']}" if "parecido" in h else ""))
                print(f"   intento 1  {h['i1'][0]:6.2f}-{h['i1'][1]:6.2f}  «{h['t1']}»")
                print(f"   intento 2  {h['i2'][0]:6.2f}-…        «{h['t2']}»  ← QUEDA (el último, de corrido)")
                print(f"   propuesta para el take «{clip.stem}» del job:  {h['fix']}")
    if resueltos:
        print(f"({resueltos} intento(s) repetido(s) ya resueltos por el `removed`/`start` del job)")
    if avisos:
        print(f"({avisos} AVISO(s) C · voz escondida: leer el tramo aislado; no frena el cierre)")
    print("\n" + ("OK — ninguna frase repetida ni voz sin transcribir abierta" if not total else
                  f"{total} hallazgo(s): queda SIEMPRE el último intento; leer cada uno antes de aplicar el recorte"))
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
