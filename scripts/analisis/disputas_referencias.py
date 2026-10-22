# -*- coding: utf-8 -*-
"""disputas_referencias.py — carpeta de DISPUTAS para Leandro: cada PLANO o CARTEL que el sistema sin Gemini pierde o agrega contra la
verdad, cuando no hay otras familias de analistas que desempaten (`discrepancias_verdad.py` da 0 casos de ≥ 2 familias en R69-R71).

Saca cuadros con ffmpeg (no los mira nadie acá) y escribe un LEEME.md con UNA pregunta A/B por caso, en castellano simple. Fuera lo que
una regla ya resuelve: cortes y textos DENTRO de una placa/endcard de la verdad (la animación de la endcard no es plano; su texto es
`texto_placa`, reglas/PROMPTS-E-IMAGENES.md § CÓMO SE NOMBRA y reglas/SUBS-CARTELES-OVERLAYS.md).

Uso: python scripts/analisis/disputas_referencias.py <salida> <tabla-R70.json> [<tabla-R71.json> ...]
     (cada tabla = `tabla_final_referencias.py ... --json`; la tanda sale del nombre `tabla-<T>.json`)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
VIDEOS = RAIZ / "referencias" / "verdad"
VERDAD = RAIZ / "analisis" / "verdad-referencias"
RX = re.compile(r"^-?(\w+) (corte|overlay) (sis|verdad) ([\d.]+)(?:-([\d.]+))?")


def cuadro(video, t, dst):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(t, 0):.2f}", "-i", str(video), "-frames:v", "1", "-vf", "scale=360:-2",
                    str(dst)], capture_output=True)
    return dst.exists()


def en_placa(ver, t0, t1=None):
    t1 = t0 if t1 is None else t1
    return any(p.get("tipo_imagen") == "placa" and p["t0"] - 0.3 <= t0 and t1 <= p["t1"] + 0.3 for p in ver.get("planos") or [])


def main(argv):
    out = Path(argv[0])
    out.mkdir(parents=True, exist_ok=True)
    L = ["# Disputas R68-R71 — el sistema contra la verdad (planos y carteles)", "",
         "Cada caso tiene sus fotos en la carpeta del mismo nombre. Respondé A o B. «Sistema» = el análisis automático; «verdad» = la",
         "auditoría a ojo. Sólo planos y carteles (lo fundamental); lo que una regla ya resuelve no está (cortes y textos dentro de la",
         "endcard). R69 f6 19,7 y 70,7 ya están pendientes de tu criterio: no se repiten acá.", ""]
    n = 0
    for tj in argv[1:]:
        tanda = re.search(r"(R\d\d)", Path(tj).name).group(1)
        fal = json.loads(Path(tj).read_text(encoding="utf8"))["fallos"]
        for metr in ("cortes_R", "cortes_P", "overlays", "overlays_P"):
            for f in fal.get(metr) or []:
                m = RX.match(f)
                if not m:
                    continue
                ref_suf, que, quien, a, b = m.groups()
                ref = next((p.stem for p in VERDAD.glob(f"{tanda}-*{ref_suf}.json") if p.stem.endswith(ref_suf)), None)
                if ref is None:
                    continue
                ver = json.loads((VERDAD / f"{ref}.json").read_text(encoding="utf8"))
                t0 = float(a)
                t1 = float(b) if b else None
                if en_placa(ver, t0, t1):
                    continue
                if ref == "R69-f6" and que == "corte" and any(abs(t0 - x) < 0.4 for x in (19.7, 70.7)):
                    continue
                n += 1
                nom = f"{n:02d}-{ref}-{que}-{t0:.2f}"
                d = out / nom
                d.mkdir(exist_ok=True)
                v = VIDEOS / f"{ref}.mp4"
                if que == "corte":
                    for k, dt in (("1-antes", -0.3), ("2-en", 0.04), ("3-despues", 0.3)):
                        cuadro(v, t0 + dt, d / f"{k}.png")
                    if quien == "sis":
                        q = (f"En {t0:.2f} s el SISTEMA ve un cambio de plano y la verdad no. Mirá «1-antes» y «3-despues»: "
                             f"A) es OTRO plano (corte nuevo: tiene razón el sistema) · B) es el MISMO plano (algo entra o se mueve: tiene razón la verdad)")
                    else:
                        q = (f"En {t0:.2f} s la VERDAD marca un cambio de plano y el sistema no lo vio. "
                             f"A) hay corte (tiene razón la verdad) · B) no hay corte, sigue el mismo plano (tiene razón el sistema)")
                else:
                    tm = (t0 + t1) / 2 if t1 else t0
                    cuadro(v, tm, d / "1-durante.png")
                    cuadro(v, max(t0 - 0.4, 0), d / "0-antes.png")
                    if quien == "sis":
                        q = (f"Entre {t0:.2f} y {t1 or t0:.2f} s el SISTEMA ve un CARTEL que la verdad no anotó. "
                             f"A) es un cartel puesto en edición · B) no: es subtítulo, texto del insert o texto de la imagen")
                    else:
                        q = (f"Entre {t0:.2f} y {t1 or t0:.2f} s la VERDAD anotó un CARTEL que el sistema no vio. "
                             f"A) hay un cartel puesto en edición · B) no hay cartel (es subtítulo o texto de la imagen)")
                L += [f"## {nom}", "", q, "", "Respuesta: ___", ""]
    L.insert(5, f"**{n} casos.**")
    (out / "LEEME.md").write_text("\n".join(L) + "\n", encoding="utf8")
    print(f"{n} casos -> {out / 'LEEME.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
