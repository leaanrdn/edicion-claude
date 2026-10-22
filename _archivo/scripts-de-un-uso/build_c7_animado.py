# -*- coding: utf-8 -*-
"""Monta el c7 de R40: 20 clips MUDOS 3D + un VO corrido + PIP del frasco + carteles DÍA.

    python build_c7_animado.py [--plan]      # --plan = solo imprime el reparto, no renderiza

Es el pipeline VO-sobre-b-roll ([[vo-broll-trim-y-tramo]]) con las tres cosas del formato
`/croma-pip` §2: fondos en penumbra+dorado, **carteles DÍA quemados en la EDICIÓN** (no en la
imagen) y el **PIP del frasco abajo a la izquierda**, medido sobre el winner `NUEVOO.mp4`: entra
en el frame 0, sale a los ~4 s con el hook, y **sangra por el borde izquierdo**.

El reparto NO es 20 tajadas iguales: cada bloque del guión ocupa su tramo real de la VO y se
parte en dos (plano A + plano B), que es la regla del formato.
"""
import json, re, subprocess, sys, unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AD = Path(r"C:\Users\user\Downloads\DOM9\ad7")
E = AD / "edit"
DOC = Path(r"C:\Users\user\Downloads\EdicionClaude\guiones\R40-DOMINGO\mentra-r40-domingo-avatar-bloques.md")
GUION = Path(r"C:\Users\user\Downloads\EdicionClaude\guiones\R40-DOMINGO\mentra-r40-domingo-10.md")
PIP = Path(r"C:\Users\user\Downloads\HD_quality_no_background_202608111044.png")
# ↑ PNG con ALFA REAL. Las versiones anteriores venían en JPG con el damero de
# transparencia quemado como píxeles y había que recortarlas a mano — con la etiqueta crema
# contra un fondo crema, ninguna heurística lo resolvía del todo. Con el PNG el recorte es
# leer el canal alfa: `convert("RGBA")` y bbox. **Pedir el PNG antes de pelearse con el JPG.**
MUS = Path(r"C:\Users\user\Downloads\EdicionClaude\MUSIC\Background Inspiration Music.WAV")
W, H, FPS = 1080, 1920, 30
CARTELES = {"DÍAS 1 A 3": "DÍAS 1 A 3", "DÍAS 4 A 7": "DÍAS 4 A 7", "DÍAS 8 A 12": "DÍAS 8 A 12",
            "DÍAS 13 A 21": "DÍAS 13 A 21", "DÍA 30": "DÍA 30"}


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9 ]", " ", s).split()


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        sys.exit(f"!! ffmpeg falló:\n{(r.stderr or '')[-1500:]}")


def bloques():
    t = GUION.read_text(encoding="utf-8")
    sec = t[t.index("## 7 · calco de"): t.index("## 8 · calco de")]
    return re.findall(r"^`\[([^\]]+)\]`\s*(.+)$", sec, re.M)


def alinear(W_vo, blos):
    """Cada bloque a su tramo real de la VO, avanzando en secuencia sobre las palabras."""
    pal = [norm(w["text"])[0] if norm(w["text"]) else "" for w in W_vo]
    spans, i = [], 0
    for k, (et, tx) in enumerate(blos):
        objetivo = norm(tx)
        j = i
        # el bloque termina cuando consumimos tantas palabras como tiene (tolerante a que
        # Whisper parta o pegue alguna): avanzamos por coincidencia laxa
        cons = 0
        while j < len(pal) and cons < len(objetivo):
            if pal[j] and pal[j] == objetivo[cons]:
                cons += 1
            elif cons and pal[j] == objetivo[cons - 1]:
                pass
            else:
                cons += 1                      # palabra que Whisper escribió distinto: se salta
            j += 1
        j = min(j, len(W_vo))
        t0 = W_vo[i]["start"] if i < len(W_vo) else W_vo[-1]["end"]
        t1 = W_vo[j - 1]["end"] if j > i else t0
        spans.append((et, t0, t1))
        i = j
    # el último llega hasta el final del audio
    et, t0, _ = spans[-1]
    spans[-1] = (et, t0, W_vo[-1]["end"])
    return spans


def mapa_clips():
    """Clip nº -> archivo, por el nombre (ver mapear_mudos.py)."""
    sys.path.insert(0, str(Path(__file__).parent))
    import mapear_mudos as MM
    txt = DOC.read_text(encoding="utf-8")
    bl = next(s for s in re.split(r"^## ", txt, flags=re.M) if s.lstrip().startswith("7 "))
    prompts = [(m.group(1).strip(), m.group(2).strip())
               for m in re.finditer(r"### ▸ Clip \*\*(\d+ · [^*]+)\*\*.*?`Veo 3\.1:` `([^`]+)`", bl, re.S)]
    clips = sorted(AD.glob("*.mp4"))
    pares = sorted(((MM.puntaje(MM.fichas(c.stem), MM.fichas(a)), c, nom)
                    for c in clips for nom, a in prompts), key=lambda x: -x[0])
    uc, up, asig = set(), set(), {}
    for s, c, nom in pares:
        if c in uc or nom in up or s <= 0:
            continue
        uc.add(c); up.add(nom); asig[int(nom.split(" ·")[0])] = c
    return asig


def main(solo_plan):
    W_vo = json.loads((E / "vo.json").read_text(encoding="utf-8"))["words"]
    blos = bloques()
    spans = alinear(W_vo, blos)
    clips = mapa_clips()
    dur_vo = W_vo[-1]["end"]

    plan, n = [], 0
    for k, (et, t0, t1) in enumerate(spans):
        fin = spans[k + 1][1] if k + 1 < len(spans) else dur_vo + 0.35
        tm = (t0 + fin) / 2
        for (a, b) in ((t0, tm), (tm, fin)):
            n += 1
            plan.append({"n": n, "et": et, "t0": round(a, 2), "t1": round(b, 2),
                         "dur": round(b - a, 2), "clip": clips.get(n)})
    print(f"VO {dur_vo:.2f}s · {len(plan)} tramos")
    for p in plan:
        falta = "  !! SIN CLIP" if not p["clip"] else ""
        largo = "  <-- MÁS LARGO QUE EL CLIP FUENTE" if p["dur"] > 4.0 else ""
        print(f"  {p['n']:02d} [{p['et']:<13}] {p['t0']:6.2f}-{p['t1']:6.2f} ({p['dur']:.2f}s)"
              f"  {p['clip'].name[:44] if p['clip'] else '—'}{falta}{largo}")
    if solo_plan:
        return 0
    (E / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1, default=str),
                                 encoding="utf-8")
    faltan = [p["n"] for p in plan if not p["clip"]]
    if faltan:
        sys.exit(f"!! sin clip: {faltan}")

    # 1) un segmento por tramo. Los clips fuente son de 4,0 s y seis tramos piden un pelo más:
    #    `tpad=stop_mode=clone` congela el último cuadro. Sobre un plano 3D lento no se ve.
    SEG = E / "segs"; SEG.mkdir(parents=True, exist_ok=True)
    lista = SEG / "concat.txt"
    with lista.open("w", encoding="utf-8") as fh:
        for p in plan:
            sp = SEG / f"s{p['n']:02d}.mp4"
            run(["ffmpeg", "-y", "-v", "error", "-i", str(p["clip"]),
                 "-vf", f"scale={W}:{H}:flags=lanczos,fps={FPS},setsar=1,"
                        f"tpad=stop_mode=clone:stop=2,format=yuv420p",
                 "-frames:v", str(int(round(p["dur"] * FPS))), "-an",
                 "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                 "-video_track_timescale", "30000", str(sp)])
            fh.write(f"file '{sp.as_posix()}'\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lista),
         "-c", "copy", str(E / "video_mudo.mp4")])

    # 2) carteles DÍA — van en la EDICIÓN, no en la imagen (por eso los prompts cierran «Sin texto»)
    ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, "
           "Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
           "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: DIA,Poppins,150,&H004BB8E8,&H004BB8E8,&H00000000,-1,0,0,0,100,100,2,0,1,6,0,8,60,60,240,1",
           "", "[Events]",
           "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    def cs(t):
        return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
    for et, t0, _ in spans:
        if et in CARTELES:
            ass.append(f"Dialogue: 0,{cs(t0)},{cs(t0+2.2)},DIA,,0,0,0,,{CARTELES[et]}")
    (E / "dias.ass").write_text("\n".join(ass) + "\n", encoding="utf-8")

    # 3) PIP del frasco: abajo a la izquierda, ENTERO ADENTRO, sólo durante el hook.
    # La ventana sale de `NUEVOO.mp4` (entra en el frame 0, se va a los ~4 s). La POSICIÓN no:
    # el winner lo sangra por el borde y Leandro lo pidió al revés — *«ubicalo correctamente en la
    # esquina izquierda sin que muerda el borde»* (2026-08-11). El sangrado además era una muleta:
    # tapaba el fondo que dejaba el recorte viejo, y con la foto sin fondo ya no hace falta.
    # 640 px de alto (33 % del cuadro) y 48 px de aire contra los dos bordes.
    PIP_H, PIP_T, MARGEN = 640, 4.2, 48
    # En Windows los dos puntos de «C:» se comen el parser de opciones del filtro: van escapados.
    ruta_ass = (E / "dias.ass").as_posix().replace(":", r"\:")
    fc = (f"[1:v]scale=-1:{PIP_H}:flags=lanczos[pip];"
          f"[0:v]ass='{ruta_ass}'[base];"
          f"[base][pip]overlay=x={MARGEN}:y={H - PIP_H - MARGEN}:"
          f"enable='lt(t,{PIP_T})':format=auto[v]")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(E / "video_mudo.mp4"),
         "-i", str(E / "frasco_pip.png"), "-i", str(E / "vo.mp3"), "-i", str(MUS),
         "-filter_complex", fc +
         ";[2:a]loudnorm=I=-14:TP=-1.5:LRA=11[vo];"
         f"[3:a]atrim=0:{dur_vo+0.5},loudnorm=I=-36:TP=-2:LRA=7,afade=t=out:st={dur_vo-2}:d=2[mus];"
         "[vo][mus]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
         "-pix_fmt", "yuv420p", "-video_track_timescale", "30000", "-c:a", "aac", "-b:a", "192k",
         "-shortest", str(E / "av_nosubs.mp4")])

    # 4) el contrato que espera subs.py (rama «animated»: takes vacío)
    (E / "timeline.json").write_text(json.dumps(
        {"out_end": round(dur_vo, 3), "takes": [],
         "words": [{"s": w["start"], "e": w["end"], "text": w["text"], "take": 0} for w in W_vo]},
        ensure_ascii=False, indent=1), encoding="utf-8")
    (E / "job.json").write_text(json.dumps(
        {"type": "animated", "root": str(AD), "sub": 134, "subw": 1400, "maxw": 3, "subcap": 13,
         "mv": 470, "karaoke": True, "karaoke_color": "&H004BB8E8",
         "proper": ["ginkgo", "biloba", "hesperidina", "mentra", "labs"],
         "concepts": ["microcirculación", "pitido", "zumbido"],
         "fix": {"jingo": "ginkgo", "gingo": "ginkgo", "shingo": "ginkgo",
                 "eleteanina": "L-Teanina", "-teanina": "L-Teanina", "l": "",
                 "fosfatidilcerina": "Fosfatidilserina", "b12": "B12", "zinc": "Zinc"}},
        ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nav_nosubs.mp4 listo · {dur_vo:.2f}s · PIP 0-{PIP_T}s · {len(CARTELES)} carteles DÍA")
    print("ahora: subs.py y fx_pass.py")
    return 0


if __name__ == "__main__":
    sys.exit(main("--plan" in sys.argv))
