# -*- coding: utf-8 -*-
"""Prueba de `build.py::head_sin_leak` — con casos sintéticos de control y sobre clips reales.

    python scripts/verificar/test_head_leak.py            # sólo los sintéticos
    python scripts/verificar/test_head_leak.py R64 c5     # además, sobre los clips de esa pieza

⛔ POR QUÉ EXISTE. `head_sin_leak` decide **qué se tira del arranque de cada take**: si se pasa,
muerde la primera palabra; si se queda corto, deja entrar la voz del otro en un dualcast. Un
detector así **no se da por bueno porque el código compile** — se prueba contra casos donde la
respuesta se conoce de antemano.

Los tres casos sintéticos:
  1. LEAK      ráfaga · 250 ms de silencio · palabra   → debe detectar leak y poner el onset en la palabra
  2. SIN LEAK  silencio · palabra                      → onset en la palabra, leak=False
  3. PEGADO    ráfaga · 30 ms · palabra                → NO es leak (misma emisión): no se separa
"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BUILD = Path.home() / ".claude" / "skills" / "edicion-aroll" / "build.py"

# se extrae la función sola: importar build.py lo ejecuta (lee un job del argv)
src = BUILD.read_text(encoding="utf-8")
ini = src.index("def head_sin_leak")
fin = src.index("\ndef ", ini + 10)
ns = {"subprocess": subprocess}
exec(src[ini:fin], ns)
head_sin_leak = ns["head_sin_leak"]

TMP = Path(tempfile.gettempdir())


def clip(nombre, tramos):
    """tramos = [(dur, amplitud)] — amplitud 0 es silencio. Devuelve un wav."""
    partes = []
    for k, (d, a) in enumerate(tramos):
        f = TMP / f"_hl{k}.wav"
        if a == 0:
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                            "-i", f"anullsrc=r=16000:cl=mono", "-t", f"{d}", str(f)], check=True)
        else:
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                            "-i", f"sine=frequency=220:r=16000:d={d}",
                            "-af", f"volume={a}", str(f)], check=True)
        partes.append(f)
    lst = TMP / "_hl.txt"
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in partes), encoding="utf-8")
    out = TMP / nombre
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                    "-i", str(lst), "-ar", "16000", str(out)], check=True)
    return out


print("=== CASOS SINTÉTICOS (la respuesta se conoce de antemano)\n")
ok = True
casos = [
    ("1 LEAK     ráfaga+silencio+palabra",
     [(0.20, 0), (0.25, 0.5), (0.25, 0), (0.60, 0.8)], 0.70, True),
    ("2 SIN LEAK silencio+palabra",
     [(0.70, 0), (0.60, 0.8)], 0.70, False),
    ("3 PEGADO   ráfaga+30ms+palabra",
     [(0.20, 0), (0.25, 0.5), (0.03, 0), (0.60, 0.8)], 0.48, False),
]
for nom, tramos, w0, leak_esperado in casos:
    v = clip("_hl_test.wav", tramos)
    onset, leak = head_sin_leak(v, w0)
    # el onset esperado es el arranque del último tramo con señal
    esp = sum(d for d, _ in tramos[:-1])
    bien = (leak == leak_esperado) and onset is not None and abs(onset - esp) <= 0.06
    ok &= bien
    print(f"  {'✅' if bien else '⛔'} {nom}")
    print(f"       onset {onset}  (esperado ≈{esp:.2f})   leak={leak}  (esperado {leak_esperado})")

print("\n" + ("✅ los tres casos de control pasan" if ok else "⛔ HAY CASOS QUE FALLAN"))

# ---- sobre clips reales ----------------------------------------------------------------------
if len(sys.argv) >= 3:
    import json
    sys.path.insert(0, str(Path(__file__).parent))
    from _ruta import edit, tanda  # noqa: E402
    T, P = sys.argv[1], sys.argv[2]
    E = edit(T, P)
    job = json.loads((E / "job.json").read_text(encoding="utf-8"))
    print(f"\n=== CLIPS REALES de {T}/{P}\n")
    n_leak = 0
    for t in job["takes"]:
        tr = E / "transcripts" / f"{t['m']}.json"
        src_clip = next((tanda(T) / P).glob(f"{t['m']}.mp4"), None)
        if not (tr.exists() and src_clip):
            continue
        ws = [w for w in json.loads(tr.read_text(encoding="utf-8"))["words"]
              if w.get("text", "").strip()]
        if not ws:
            continue
        fw = float(ws[0]["start"])
        onset, leak = head_sin_leak(src_clip, fw)
        if leak:
            n_leak += 1
        marca = "!! LEAK" if leak else "       "
        print(f"  {marca}  {t['m'][:38]:38}  whisper {fw:5.2f} → onset {onset}")
    print(f"\n{n_leak} take(s) con sonido colado al inicio")
sys.exit(0 if ok else 1)
