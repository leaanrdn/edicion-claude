# -*- coding: utf-8 -*-
"""Parchea un `job.json` YA ARMADO, sin re-correr `armar_job`.

    # el default de la casa para los cortes, en todos los takes:
    python scripts/verificar/parchar_job.py R64 c2 c3 c5 --cortes

    # tail más corto en UN take (el que `qa_cortes` marca con CHASQUIDO):
    python scripts/verificar/parchar_job.py R64 c2 --tail Woman_speaking_about_weight_loss 0.02

    # sacar un take mal mapeado (score <0,35: el clip no es de ese bloque):
    python scripts/verificar/parchar_job.py R64 c2 --sacar "MUJER PIPCROMA HOOK"

    # la etiqueta del bloque del guión en cada take (para la costura aparte/seguido):
    python scripts/verificar/parchar_job.py R66 c1 c2 --secciones guiones/R66/mentra-r66-lunes-6.md

    # pisar la clase de UNA costura (la que cierra ese take):
    python scripts/verificar/parchar_job.py R66 c1 --costura Woman_presenting_product_guarantee aparte

    # música de la pieza (una de MUSIC/monton/ por video, sin repetir en la tanda):
    python scripts/verificar/parchar_job.py R64 c3 --musica "monton/Chill Coffee Groove.WAV"

    # PLAN B de una costura SIN MATERIAL que ni el crudo entero alcanza (aire_bloques lo dice
    # «PEGADO sin material»): cámara lenta LEVE en vez de silencio en la cabeza del siguiente —
    # se marca en el take que TERMINA la costura:
    python scripts/verificar/parchar_job.py R66 c4 --aire-lento Man_recording_selfie_video_speaking

⛔⛔ POR QUÉ SE PARCHEA Y NO SE RE-ARMA: re-correr `armar_job` **pisa el job entero** y se lleva
los tails, el fix dict, el `keep_internal`, el b-roll y los takes que se sacaron a mano
([[armar-job-pisa-el-job-entero]]).

⛔ `--cortes` pone `fin_por_guion: true` + `tail 0.05` en TODOS los takes: es el default de la casa
y **`armar_job` NO lo emite**. Sin eso manda el VAD y se lleva el RELLENO puesto — en R64·c2 y c5
salieron subtítulos con «Corte. Todo el día.» quemado.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _ruta import edit  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
TAIL_CASA = 0.05

a = sys.argv[1:]
if len(a) < 3:
    sys.exit(__doc__)
TANDA = a[0]
# las piezas van sueltas hasta el primer flag; de ahí en adelante, el modo y sus argumentos
piezas, flags = [], []
i = 1
while i < len(a):
    if a[i].startswith("--"):
        flags = a[i:]; break
    piezas.append(a[i]); i += 1
if not piezas or not flags:
    sys.exit(__doc__)

modo = flags[0]
for pieza in piezas:
    p = edit(TANDA, pieza) / "job.json"
    if not p.exists():
        print(f"!! {pieza}: no existe {p}"); continue
    j = json.loads(p.read_text(encoding="utf-8"))
    tk = j["takes"]

    if modo == "--cortes":
        n = sum(1 for t in tk if not t.get("fin_por_guion") or t.get("tail") != TAIL_CASA)
        for t in tk:
            t["fin_por_guion"] = True; t["tail"] = TAIL_CASA
        print(f"{pieza}: {n}/{len(tk)} takes → fin_por_guion + tail {TAIL_CASA}")

    elif modo == "--tail":
        pat, val = flags[1].lower(), float(flags[2])
        n = 0
        for t in tk:
            if pat in t["m"].lower():
                print(f"{pieza}: take {tk.index(t)} «{t['m'][:42]}»  tail {t.get('tail')} → {val}")
                t["tail"] = val; n += 1
        if not n:
            print(f"!! {pieza}: no encontré «{flags[1]}»"); continue

    elif modo == "--sacar":
        pat = flags[1].lower()
        fuera = [t for t in tk if pat in t["m"].lower()]
        if not fuera:
            print(f"!! {pieza}: no encontré «{flags[1]}»"); continue
        for t in fuera:
            print(f"{pieza}: saco take {tk.index(t)} «{t['m'][:42]}»")
            print(f"         decía: {(t.get('g') or '')[:80]}")
        j["takes"] = [t for t in tk if pat not in t["m"].lower()]
        print(f"         {len(tk)} → {len(j['takes'])} takes")
        print("         ⚠ el bloque que ese take ocupaba queda SIN CLIP: hay que pedirlo, "
              "no taparlo con otro")

    elif modo == "--secciones":
        # la etiqueta del bloque (`[HOOK + DOLOR]`) en cada take, sacada del GUIÓN por el texto
        # `g` — la necesita la costura (aparte/seguido). `armar_job` la emite desde el 27-09; los
        # jobs armados antes se parchean con esto.
        import difflib
        import re as _re
        md = Path(flags[1]).read_text(encoding="utf-8")
        bl = _re.findall(r"^`\[([^\]]+)\]`\s*(.+)$", md, _re.M)
        norm = lambda s: " ".join(_re.sub(r"[^\wáéíóúñü ]", " ", s.lower()).split())
        for t in tk:
            g = norm(t.get("g") or "")
            best = max(bl, key=lambda b: difflib.SequenceMatcher(None, g, norm(b[1])[:len(g) + 40]).ratio())
            r = difflib.SequenceMatcher(None, g, norm(best[1])[:len(g) + 40]).ratio()
            if r < 0.6:
                print(f"!! {pieza}: take «{t['m'][:30]}» sin bloque claro en el guión ({r:.2f}) — no se toca")
                continue
            t["seccion"] = best[0]
            print(f"{pieza}: take {tk.index(t)} «{t['m'][:30]}» → [{best[0]}]  ({r:.2f})")

    elif modo == "--costura":
        # pisa la clase de UNA costura: la que CIERRA el take (el hueco hasta el take siguiente).
        pat, val = flags[1].lower(), flags[2].lower()
        if val not in ("aparte", "seguido"):
            sys.exit("--costura <clip> aparte|seguido")
        n = 0
        for t in tk:
            if pat in t["m"].lower():
                print(f"{pieza}: take {tk.index(t)} «{t['m'][:42]}»  costura {t.get('costura')} → {val}")
                t["costura"] = val; n += 1
        if not n:
            print(f"!! {pieza}: no encontré «{flags[1]}»"); continue

    elif modo == "--aire-lento":
        # PLAN B de LA COSTURA SIN MATERIAL (Leandro, 2026-09-27): activa la cámara lenta LEVE del
        # `build.py` para el take que TERMINA esa costura — sólo cuando ni el crudo entero (hasta
        # `vlim`) alcanza el hueco objetivo (lo dice `aire_bloques` con «PEGADO sin material»).
        pat = flags[1].lower()
        n = 0
        for t in tk:
            if pat in t["m"].lower():
                print(f"{pieza}: take {tk.index(t)} «{t['m'][:42]}»  aire_lento {t.get('aire_lento')} → True")
                t["aire_lento"] = True; n += 1
        if not n:
            print(f"!! {pieza}: no encontré «{flags[1]}»"); continue

    elif modo == "--musica":
        j["music"] = flags[1]
        j["music_lufs"] = int(flags[2]) if len(flags) > 2 else -32
        print(f"{pieza}: música → {j['music']} @ {j['music_lufs']} LUFS")

    else:
        sys.exit(__doc__)

    p.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
