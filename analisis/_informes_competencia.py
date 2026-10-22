# -*- coding: utf-8 -*-
"""Genera un INFORME.md por anuncio en analisis/<ID>/, combinando los datos medidos
(meta.json, shot_analysis, transcript) con el análisis escrito en el config del PDF."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\user\Downloads\ANALISIS DRIVE 0208\VIDEOS PARA VER FORMATOSS\analisis")
CFG = json.loads(Path(r"C:\Users\user\Downloads\EdicionClaude\analisis\_pdf-competencia-2026-08-02.json")
                 .read_text(encoding="utf-8"))

def limpia(s):
    for a, b in [("<b>", "**"), ("</b>", "**"), ("<i>", "*"), ("</i>", "*"), ("&gt;", "→")]:
        s = s.replace(a, b)
    return s

for a in CFG["ads"]:
    d = BASE / a["id"]
    m = json.loads((d / "meta.json").read_text(encoding="utf-8"))
    tr = (d / "transcript.txt").read_text(encoding="utf-8")
    sa = d / "shot_analysis.json"
    esc = len(json.loads(sa.read_text(encoding="utf-8")).get("scenes", [])) if sa.exists() else "-"
    cuts = m["scene_cuts"]["times"]

    md = [f"# ANÁLISIS — {a['id']} · {a['marca']} ({a['dur']}, {m['width']}x{m['height']})",
          "",
          f"> **{a['titulo']}** — {a['formato']}",
          f"> Fuente: carpeta *VIDEOS PARA VER FORMATOSS* del Drive (2026-08-02). "
          f"Archivo original con hash de Meta, renombrado a `{a['id']}.mp4`.",
          "",
          "## 0. Ficha",
          "",
          f"| | |", "|---|---|",
          f"| formato | {a['formato']} |",
          f"| duración | {a['dur']} |",
          f"| cortes | **{a['cortes']}** · **{a['cmin']}/min** · shot promedio {m['duration_s']/max(len(cuts),1):.1f} s |",
          f"| escenas (shot_analysis) | {esc} |",
          f"| quién habla | {a['voz']} |",
          f"| loudness | {m['loudness']['integrated_lufs']} LUFS |",
          f"| cama musical | gap {m['music_bed']['gap_rms_db']} dB "
          f"({'hay música/SFX bajo la voz' if m['music_bed']['gap_rms_db'] > -45 else 'voz seca'}) · "
          f"BPM estimado {m['bpm_estimate']['bpm']} |",
          "",
          "## 1. HOOK", "", f"> «{a['hook']}»", "",
          f"**Familia:** {a['familia']}", "",
          "## 2. DESGLOSE", ""]
    for lab, txt in a["bloques"]:
        md += [f"**{lab}** — {limpia(txt)}", ""]
    md += ["## 3. GUIÓN COMPLETO (transcript con timestamps)", "", "```", tr.strip(), "```", "",
           "## 4. CORTES", "",
           "Tiempos de corte detectados: " + " · ".join(f"{t:.1f}" for t in cuts),
           "",
           "> Evidencia visual: `scenes_sheet_*.jpg` (un frame por corte) · `shot_sheet.jpg` "
           "(encuadre/altura/movimiento medidos) · `hook_sheet.jpg` (primeros 3 s) · "
           "`subs_zoom_*.jpg` · `spectrogram.png`.",
           "",
           "---",
           "",
           "*Comparativa de los 11 y qué robar: "
           "`EdicionClaude/analisis/COMPETENCIA-DRIVE-2026-08-02.md` · "
           "PDF: `Downloads/ANALISIS-COMPETENCIA-2026-08-02.pdf`.*"]
    (d / "INFORME.md").write_text("\n".join(md), encoding="utf-8")
    print(f"{a['id']}: INFORME.md ({len(a['bloques'])} bloques de análisis)")
