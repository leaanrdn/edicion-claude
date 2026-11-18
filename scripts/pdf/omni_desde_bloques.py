"""Doc de producción para GOOGLE OMNI (Leandro 10-10, R74/R75: «por las dudas los videos prompteados para google
Omni, imagen y video, 10 s también»): UN prompt único por plano (imagen + video), memoria `omni-prompt-unico-imagen-video`.

    python scripts/pdf/omni_desde_bloques.py guiones/R74-10S [--sin-pdf]

Lee:  `<carpeta>/*-avatar-bloques.md` (bloques de voz, como el PDF de producción) + `_omni/cN.json`
      (`imagenes_en`: la imagen del a-roll en inglés, autocontenida · `broll`: {id: prompt Omni}) — lo escriben
      agentes con `guiones/R74-10S/_raw/_BRIEF-OMNI.md`.
Arma: a-roll = estilo + 9:16 + 10 s + imagen en inglés + el bloque de voz TAL CUAL (el texto del cliente no pasa por
      ningún modelo) · b-roll = el prompt del agente.
Gate: rojo si falta una imagen o un b-roll a generar, si el estilo/cierre no es el de la casa (con el frasco Mentra en
      cuadro el cierre NO lleva «no text»), palabras prohibidas, «Latin…», > 90 palabras.
Sale: `Downloads/MENTRA-<T>-OMNI.md` + `.pdf` (config `analisis/_pdf-<t>-omni.json` → `pdf_auditoria.py`)."""
import html, json, re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ)); sys.path.insert(0, str(RAIZ / "scripts" / "pdf"))
import pdf_produccion_desde_bloques as P  # noqa: E402

ESTILOS = ("ugc, iphone shot, vertical 9:16.", "3d digital representation, vertical 9:16.", "3d golden render, vertical 9:16.",
           "ugc, iphone selfie shot, vertical 9:16.")   # 3D primero en [1:3]: `chequear` mira ESTILOS[1:3] para mecanismo
CIERRE_MUDO, CIERRE_FRASCO = "Silent b-roll, no dialogue, no text, no ui.", "Silent b-roll, no dialogue, no ui."
PROHIBIDAS = re.compile(r"\b(tinnitus|cure[sd]?|curar|riego|revertir|latin[ao]?|latinx|hispanic)\b", re.I)
MECANISMO = re.compile(r"\b(inner ear|auditory nerve|cochlea|capillar)", re.I)


def aroll(bloque_prompt, img_en, faceless):
    """Prompt Omni de un bloque de voz: la imagen en inglés + el bloque TAL CUAL sin su cabecera [UGC, …]."""
    cab = re.match(r"\s*\[([^\]]+)\]\s*", bloque_prompt)
    voz = bloque_prompt[cab.end():] if cab else bloque_prompt
    if faceless:
        est = "Whiteboard, vertical 9:16, 10-second clip."    # 31-10 Leandro: nunca «Static camera»
        habla = "Voice-over only: nobody on camera speaks, only the hand points. Spanish voice-over, keep these words exactly:"
    else:
        est = ("ugc, selfie shot, iphone, vertical 9:16, 10-second clip." if cab and "SELFIE" in cab.group(1)
               else "ugc, iphone shot, vertical 9:16, 10-second clip.")
        habla = "Speaks to the camera in Argentinian Spanish with perfect lip-sync; keep these words exactly:"
    return f"{est} {img_en.strip()} {habla} {voz.strip()}"


def chequear(pid, p):
    malos = []
    if not p.startswith(ESTILOS): malos.append("estilo/9:16 al principio")
    frasco = "mentra" in p.lower()
    cierre = CIERRE_FRASCO if frasco else CIERRE_MUDO
    if not p.rstrip().endswith(cierre): malos.append(f"cierre ≠ «{cierre}»")
    if m := PROHIBIDAS.search(p): malos.append(f"palabra prohibida «{m.group(0)}»")
    if MECANISMO.search(p) and not p.startswith(ESTILOS[1:3]): malos.append("mecanismo fuera de 3D")
    if len(p.split()) > 90: malos.append(f"{len(p.split())} palabras")
    return [f"{pid}: {x}" for x in malos]


ESTILOS_BLOQUE = ("3d digital representation, vertical 9:16, 10-second clip", "3d golden render, vertical 9:16, 10-second clip",
                  "ugc, iphone shot, vertical 9:16, 10-second clip", "ugc, iphone selfie shot, vertical 9:16, 10-second clip",
                  "Whiteboard, vertical 9:16, 10-second clip")
NUM = {"1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6}


def chequear_bloque(pid, p, bloque_voz, n_planos):
    """Gate de un prompt Omni por bloque de 10 s: estilo al principio · la voz del bloque VERBATIM entre comillas ·
    tantas escenas como planos («N shots», N SHOT, N-1 HARD CUT) · cierre (con el frasco: sin «no text») · prohibidas
    fuera de la voz (la voz es texto del cliente: «riego» vale ahí)."""
    malos = []
    if not p.startswith(ESTILOS_BLOQUE): malos.append("estilo/9:16/10 s al principio")
    voz = re.search(r'Audioline:\s*"(.*?)"\s*(?:Expresiones|$)', bloque_voz, re.S)
    if not voz or f'"{voz.group(1).strip()}"' not in p: malos.append("la voz del bloque no está verbatim")
    resto = p.replace(voz.group(1), "") if voz else p
    shots = len(re.findall(r"\bSHOT \d+\b", p))
    m = re.search(r"with (\w+) shots", p)
    dice = NUM.get(m.group(1)) if m else (1 if shots == 0 else None)
    if max(shots, 1) != max(n_planos, 1) or dice != max(n_planos, 1) or p.count("HARD CUT") != max(n_planos - 1, 0):
        malos.append(f"escenas: {n_planos} planos · «{m.group(1) if m else '-'} shots» · {shots} SHOT · {p.count('HARD CUT')} HARD CUT")
    # frasco en cuadro = «Mentra» FUERA de la voz (la voz lo nombra sin que se vea) · pizarra = lleva rótulos escritos
    cierre = ("No ui, no subtitles." if "mentra" in resto.lower() or p.startswith("Whiteboard")
              else "No text, no ui, no subtitles.")
    if not p.rstrip().endswith(cierre): malos.append(f"cierre ≠ «{cierre}»")
    if mm := PROHIBIDAS.search(resto): malos.append(f"palabra prohibida «{mm.group(0)}»")
    return [f"{pid}: {x}" for x in malos]


def de_produccion(T):
    """Del config del PDF de producción, por pieza: (1) las secciones con frames (REFERENCIA · superimportantes ·
    endcard; Leandro 11-10: el Omni de R74 salió sin los frames que sí tenía MENTRA-R74-PRODUCCION) y (2) la tabla
    «BLOQUES DE PRODUCCIÓN» (= bloque Veo 3.1). Sólo el config de `T` (el de 10 s): los bloques del base son de otro largo;
    los frames, si faltan, salen del base."""
    frames, veo, img_pr = {}, {}, {}
    for t in (T.split("-")[0], T):                 # el de 10 s pisa al base
        f = RAIZ / "analisis" / f"_pdf-{t.lower()}-produccion.json"
        if not f.exists(): continue
        for v in json.loads(f.read_text(encoding="utf-8")).get("videos", []):
            secs = [s for s in v.get("secciones", []) if "img" in s or "imgs" in s]
            if secs: frames[v["n"]] = secs
            if t == T:
                veo.update({v["n"]: s for s in v.get("secciones", []) if s["t"].startswith("BLOQUES DE PRODUCCI")})
                img_pr[v["n"]] = [s for s in v.get("secciones", []) if s["t"].startswith("PROMPT DE IMAGEN")]
    return frames, veo, img_pr


def prompts_de_imagen(secs, planos):
    """Leandro 11-10: en Omni, la pieza con persona (AROLL) o pizarra lleva el prompt de imagen para partir de la MISMA
    persona/pizarra: las madres siempre; una derivada sólo si una escena `AROLL:<img>` la usa (c7 CuartoFrasco). La
    pizarra se arma desde la madre (cada bloque describe lo que cambia), así que sus derivadas no van."""
    marcas = [p for v in planos.values() for p in v if p.startswith(("AROLL", "PIZARRA"))]
    if not marcas: return []
    usadas = {re.sub(r"\W", "", p.split(":", 1)[1]).upper() for p in marcas if p.startswith("AROLL:")}
    fuera = []
    for s in secs:
        nom = s["t"].split("—", 1)[-1]
        if "derivada" not in nom or re.sub(r"\W", "", nom.split("·")[0]).upper() in usadas:
            fuera.append(s)
    return fuera


def _norm(s):
    return re.sub(r"\W", "", s).upper()


# 07-11 (Leandro, H70 c2 bloque 6): el producto REAL en la mano se pide declarando la imagen del gotero MENTRA LABS
# como referencia → el doc recuerda adjuntarla en ese video (además de la imagen de partida)
GOTERO_REF = re.compile(r"MENTRA LABS dropper (?:bottle )?image", re.I)
FOTO_GOTERO = "Downloads/AVATARS/productoMentra.png"


def flujo_de_trabajo(filas_i, pr_img, relleno, bloques, txt, rojos, pid):
    """07-11 (Leandro: «el documento pdf y html debe ser organizado según el workflow. yo no genero todas las imágenes y
    de ahí los videos. primero hago el prompt-imagen, y el video. luego si necesita una derivada, hago su derivada y
    genero el/los video/s que corresponda a esa derivada, y así»). Si cada bloque arranca de UNA imagen (`planos` =
    ["PIZARRA:<de dónde>"] o ["AROLL:<imagen>"]): GUIÓN en el orden del video y después PASO 1, 2… = cada imagen de
    partida (su prompt, o el cuadro que se saca en Flow) seguida de SUS videos. Si no (bloques con escenas de b-roll,
    R74 c4): las imágenes arriba y los bloques en el orden del video, como antes."""
    filas = [f[4] for f in filas_i]
    simple = bool(filas_i) and all(len(pl) == 1 and pl[0].startswith(("PIZARRA:", "AROLL:")) for _, _, pl, _, _ in filas_i)
    if not simple:
        for s in pr_img:
            txt.append(f"### {s['t']}\n```\n{sin_html(s['cita'])}\n```\n")
        txt.append(f"\n### {len(filas_i)} bloques de 10 s · imagen + video, con sus escenas\n")
        for i, etq, pl, pr, _ in filas_i:
            txt.append(f"**{i} · {etq} · {len(pl)} escena(s): {', '.join(pl)}**\n```\n{pr}\n```\n")
        return pr_img + [{"t": f"BLOQUES · {len(filas_i)} de 10 s · un clip por bloque (imagen + video, con sus escenas)",
                          "tabla": {"cols": ["#", "prompt Omni (imagen + video)"], "widths": [90, 404], "rows": filas}}]
    guion = []
    for i, etq, pl, pr, _ in filas_i:
        m = re.search(r'Audioline:\s*"(.*?)"\s*(?:Expresiones|$)', bloques[i - 1][2], re.S)
        voz = m.group(1).strip() if m else ""
        r = (relleno.get(etq) or "").strip() if isinstance(relleno, dict) else ""
        if r and voz.endswith(r):
            voz = voz[: -len(r)].rstrip()
        guion.append([f"<b>{i}</b>", f"<b>{html.escape(etq)}</b>", html.escape(pl[0].split(":", 1)[1]), html.escape(voz)])
    out = [{"t": f"GUIÓN · el orden del video · {len(filas_i)} bloques",
            "texto": "Así queda el video, de arriba abajo (sin el relleno). Más abajo, los <b>PASOS en el orden en que se "
                     "generan</b>: cada imagen y, enseguida, los videos que salen de ella.",
            "tabla": {"cols": ["#", "parte del guión", "arranca de", "lo que dice"], "widths": [22, 92, 110, 270],
                      "rows": guion}}]
    txt.append("\n### GUIÓN · el orden del video\n")
    txt += [f"{g[0]} · {sin_html(g[1])} · arranca de {sin_html(g[2])} — {sin_html(g[3])}  " for g in guion]
    grupos = {}
    for f in filas_i:
        grupos.setdefault(f[2][0].split(":", 1)[1], []).append(f)
    usadas = set()
    for k, (desde, fs) in enumerate(grupos.items(), 1):
        base = re.sub(r"\s*\(.*\)\s*$", "", desde)
        s_img = next((s for s in pr_img if _norm(base) in _norm(s["t"])), None)
        ids = ", ".join(str(f[0]) for f in fs)
        con_g = [str(f[0]) for f in fs if GOTERO_REF.search(f[3])]
        aviso_g = (f" El bloque {', '.join(con_g)} lleva <b>además la imagen del gotero MENTRA LABS</b> como "
                   f"referencia del frasco real (la oficial: {FOTO_GOTERO})." if con_g else "")
        if s_img:
            usadas.add(id(s_img))
            out.append({"t": f"PASO {k} · IMAGEN «{base}» → {len(fs)} video(s): bloque(s) {ids}",
                        "texto": "Generá esta imagen y, con ella adjunta, los videos de este paso." + aviso_g})
            out.append(s_img)
            txt.append(f"\n### PASO {k} · imagen «{base}» → bloque(s) {ids}\n\n{s_img['t']}\n```\n{sin_html(s_img['cita'])}\n```\n")
        else:
            if not base.lower().startswith(("último cuadro", "ultimo cuadro")):
                rojos.append(f"{pid}: «{desde}» no tiene PROMPT DE IMAGEN ni es un «último cuadro» de Flow")
            out.append({"t": f"PASO {k} · {base.upper()} → {len(fs)} video(s): bloque(s) {ids}",
                        "texto": f"No se genera imagen: en Flow sacá el <b>{html.escape(base)}</b> y arrancá desde ahí el "
                                 f"video de este paso." + aviso_g})
            txt.append(f"\n### PASO {k} · {base} → bloque(s) {ids}\n(no se genera imagen: se saca en Flow)\n")
        out.append({"t": f"VIDEO(S) DEL PASO {k} · bloque(s) {ids}",
                    "tabla": {"cols": ["#", "prompt Omni (imagen + video)"], "widths": [90, 404], "rows": [f[4] for f in fs]}})
        for i, etq, pl, pr, _ in fs:
            extra = f" · + adjuntá la imagen del gotero MENTRA LABS ({FOTO_GOTERO})" if GOTERO_REF.search(pr) else ""
            txt.append(f"**{i} · {etq} · arranca de: {desde}{extra}**\n```\n{pr}\n```\n")
    sobran = [s["t"] for s in pr_img if id(s) not in usadas]
    if sobran:
        rojos.append(f"{pid}: prompts de imagen que ningún bloque usa: {sobran}")
    return out


def sin_html(s):
    return html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<br\s*/?>", "\n", s))).strip()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    car = Path(sys.argv[1]).resolve()
    T = car.name                                   # R74-10S
    frames, veo, img_pr = de_produccion(T)
    md = next(car.glob("*-avatar-bloques.md"))
    spec = json.loads(next(car.glob("_bloques-*.json")).read_text(encoding="utf-8"))
    doc = P.piezas_del_doc(md)
    rojos, piezas, txt = [], [], [f"# MENTRA — {T} · prompts para GOOGLE OMNI (imagen + video, 10 s)\n"]
    txt.append("> Un prompt único por plano (imagen + video). **Adjuntar la foto del frasco Mentra** en todo prompt que "
               "lo nombre. A-roll con persona: el bloque Veo 3.1 de 10 s tal cual, sólo el prompt del avatar (sin imagen). "
               "Pizarra: un prompt Omni de 10 s por bloque. El texto entre comillas es el del cliente, verbatim, con el "
               "relleno al final (se corta en edición). "
               "B-roll: en edición se usan ≤ 2,2 s del clip. Lo que sale del banco y las endcards no se generan.\n")
    # ⛔ Leandro 11-10: qué piezas van en Omni lo dice `_omni/_piezas.json` ({"omni": [4, 6, 7]}); las demás van con
    # los bloques normales de 8 s del doc de producción (R74: c1, c2, c3, c5) y NO entran acá.
    pz_f = car / "_omni" / "_piezas.json"
    en_omni = set(json.loads(pz_f.read_text(encoding="utf-8"))["omni"]) if pz_f.exists() else set(doc)
    for n in sorted(doc):
        if n not in en_omni:
            print(f"· c{n}: bloques normales de 8 s (doc de producción), no va en Omni"); continue
        c = spec["creativos"][str(n)]
        om_f = car / "_omni" / f"c{n}.json"
        if not om_f.exists():
            rojos.append(f"c{n}: falta {om_f.relative_to(RAIZ)}"); continue
        om = json.loads(om_f.read_text(encoding="utf-8"))
        imgs, brs = om.get("imagenes_en", {}), om.get("broll", {})
        faceless = bool(c.get("senala"))
        filas_a, filas_b = [], []
        nombre = f"{T.split('-')[0]} · c{n}"
        bl_f = car / "_omni" / f"c{n}-bloques.json"
        # ⛔ Leandro 10-10 («fue efectivo») y 11-10: en Omni, imagen + video en el MISMO bloque de 10 s; si la referencia
        # tiene más de un plano en esos 10 s, van como escenas del mismo prompt («SHOT n … HARD CUT»). Los escribe un
        # modelo en `_omni/cN-bloques.json` ({"planos": {i: [ids]}, "bloques": {i: prompt}}); acá sólo se controlan.
        if bl_f.exists():
            bl = json.loads(bl_f.read_text(encoding="utf-8"))
            a_gen = {e["id"] for bf in spec.get("broll_files", []) for e in json.loads((car / bf).read_text(encoding="utf-8"))
                     if e.get("para", "").startswith(f"c{n} ") and not e.get("banco") and "ENDCARD" not in e.get("id", "").upper()}
            # escenas que no son b-roll: «AROLL:<imagen>» (la persona habla) · «PIZARRA:<imagen>»
            usados = [p for v in bl.get("planos", {}).values() for p in v if not p.startswith(("AROLL", "PIZARRA"))]
            if set(usados) != a_gen or len(usados) != len(set(usados)):
                rojos.append(f"c{n}: planos de los bloques ≠ b-roll a generar (faltan {sorted(a_gen - set(usados))}, "
                             f"sobran {sorted(set(usados) - a_gen)}, repetidos {sorted({p for p in usados if usados.count(p) > 1})})")
            pr_img = prompts_de_imagen(img_pr.get(nombre, []), bl.get("planos", {}))
            # 07-11 (Leandro, H70 c2 en Omni con marcador): la madre PROPIA de Omni (pizarra en blanco con el marcador
            # en la mano) pisa la del config de producción → `_omni/cN.json` "prompts_imagen": [{"t", "cita"}]
            if om.get("prompts_imagen"): pr_img = om["prompts_imagen"]
            if any(p.startswith(("AROLL", "PIZARRA")) for v in bl.get("planos", {}).values() for p in v) and not pr_img:
                rojos.append(f"c{n}: tiene persona/pizarra y no hay PROMPT DE IMAGEN en el config de producción")
            txt.append(f"\n## c{n} · {c['titulo']}\n")
            nb = len(doc[n]["bloques"])
            filas_i = []          # (i, etiqueta, planos, prompt, fila de la tabla)
            for i, (img, etq, bp) in enumerate(doc[n]["bloques"], 1):
                pr, pl = bl.get("bloques", {}).get(str(i)), bl.get("planos", {}).get(str(i), [])
                if not pr:
                    rojos.append(f"c{n} bloque {i}: sin prompt en {bl_f.name}"); continue
                rojos += chequear_bloque(f"c{n} bloque {i}", pr, bp, len(pl))
                cortos = "<br/>".join(html.escape(re.sub(r"^c\d+-", "", p)) for p in pl)
                # 07-11: «<b>Omni:</b>» = el prompt trae sus 4 renglones morados y su botón Copiar (partes_celda)
                filas_i.append((i, etq, pl, pr, [f"{i}<br/><font size=6 color='#888888'>{html.escape(etq)}<br/>bloque {i} de "
                                                 f"{nb} en el video<br/>{len(pl)} escena(s)<br/>{cortos}</font>"
                                                 + ("<br/><font size=6 color='#2E7D32'><b>+ ADJUNTÁ LA IMAGEN DEL GOTERO "
                                                    "MENTRA LABS</b></font>" if GOTERO_REF.search(pr) else ""),
                                                 "<b>Omni:</b><br/>" + html.escape(pr)]))
            secs_b = flujo_de_trabajo(filas_i, pr_img, c.get("relleno") or {}, doc[n]["bloques"], txt, rojos, f"c{n}")
            if nombre not in frames: rojos.append(f"c{n}: sin frames de referencia (falta en el config de producción)")
            piezas.append({"n": nombre, "archivo": c["titulo"][:90],
                           "meta": f"{len(filas_i)} bloques de 10 s · {sum(len(f[2]) for f in filas_i)} escenas",
                           "veredicto_badge": "OMNI",
                           "secciones": frames.get(nombre, []) + secs_b + [
                               {"t": "B-ROLL", "texto": "Va adentro de cada bloque (escenas). Las endcards se reciclan."}]})
            continue
        # ⛔ Leandro 11-10 («c7 también debe tener prompt avatar porque es un a-roll · como el c1»): pieza A-ROLL (persona
        # que habla a cámara) = bloque Veo 3.1 de 10 s tal cual + su b-roll en Omni plano por plano. Las escenas por
        # bloque (`cN-bloques.json`) son sólo para VO sobre b-roll y pizarra.
        if faceless:
            rojos.append(f"c{n}: falta {bl_f.relative_to(RAIZ)} (pizarra = un prompt por bloque de 10 s con escenas)")
        if not faceless:
            if nombre not in veo:
                rojos.append(f"c{n}: sin «BLOQUES DE PRODUCCIÓN» en analisis/_pdf-{T.lower()}-produccion.json"); continue
            filas_a = veo[nombre]["tabla"]["rows"]
            txt.append(f"\n## c{n} · {c['titulo']}\n\n### A-ROLL · {len(filas_a)} bloques Veo 3.1 de 10 s (sólo el prompt del avatar)\n")
            for f0, f1 in filas_a:
                txt.append(f"**{sin_html(f0).replace(chr(10), ' · ')}**\n```\n{sin_html(f1)}\n```\n")
        else:
            txt.append(f"\n## c{n} · {c['titulo']}\n\n### A-ROLL · {len(doc[n]['bloques'])} bloques de 10 s\n")
        for i, (img, etq, bp) in enumerate(doc[n]["bloques"] if faceless else [], 1):
            img_n = img.split(" · ")[0] if img not in imgs else img
            en = imgs.get(img) or imgs.get(img_n)
            if not en:
                rojos.append(f"c{n} bloque {i}: sin `imagenes_en[\"{img}\"]`"); continue
            pr = aroll(bp, en, faceless)
            txt.append(f"**{i} · {etq} · imagen {img}**\n```\n{pr}\n```\n")
            filas_a.append([f"{i}<br/><font size=6 color='#888888'>{html.escape(etq)}<br/>{html.escape(img)}</font>",
                            html.escape(pr)])
        a_generar = []
        for bf in spec.get("broll_files", []):
            for e in json.loads((car / bf).read_text(encoding="utf-8")):
                if not e.get("para", "").startswith(f"c{n} ") or e.get("banco") or "ENDCARD" in e.get("id", "").upper():
                    continue
                a_generar.append(e)
        txt.append(f"\n### B-ROLL · {len(a_generar)} a generar\n")
        for e in a_generar:
            pr = brs.get(e["id"])
            if not pr:
                rojos.append(f"c{n}: sin prompt Omni para {e['id']}"); continue
            rojos += chequear(e["id"], pr)
            entra = re.sub(r"^c\d+\s*", "", e.get("para", ""))
            txt.append(f"**{e['id']}** · {e.get('titulo', '')} · entra en {entra}\n```\n{pr}\n```\n")
            filas_b.append([f"<b>{html.escape(e['id'])}</b><br/><font size=6 color='#888888'>{html.escape(e.get('titulo', ''))}"
                            f"<br/>entra en {html.escape(entra)}</font>", html.escape(pr)])
        sobra = set(brs) - {e["id"] for e in a_generar}
        if sobra: print(f"~ c{n}: prompts de más (no se usan): {sorted(sobra)}")
        if nombre not in frames: rojos.append(f"c{n}: sin frames de referencia (falta en el config de producción)")
        sec_a = ({"t": f"A-ROLL · {len(filas_a)} bloques de 10 s · un clip por bloque",
                  "tabla": {"cols": ["#", "prompt Omni (imagen + video)"], "widths": [70, 424], "rows": filas_a}} if faceless else
                 {"t": f"A-ROLL · {len(filas_a)} bloques Veo 3.1 de 10 s · sólo el prompt del avatar (sin imagen)",
                  "tabla": {"cols": ["#", "bloque Veo 3.1"], "widths": [34, 460], "rows": filas_a}})
        piezas.append({"n": nombre, "archivo": c["titulo"][:90],
                       "meta": f"{len(filas_a)} bloques de 10 s · {len(filas_b)} b-roll", "veredicto_badge": "OMNI",
                       "secciones": frames.get(nombre, []) + (img_pr.get(nombre, []) if not faceless else []) + [sec_a,
                                     {"t": f"B-ROLL · {len(filas_b)} a generar", "tabla": {"cols": ["plano", "prompt Omni (imagen + video)"],
                                      "widths": [110, 384], "rows": filas_b}} if filas_b else
                                     {"t": "B-ROLL", "texto": "Esta pieza no lleva b-roll a generar."}]})
    _filas = lambda pre: sum(len(s["tabla"]["rows"]) for v in piezas for s in v["secciones"]  # noqa: E731
                             if s.get("tabla") and s["t"].startswith(pre))
    print(f"{T}: {_filas(('A-ROLL', 'BLOQUES', 'VIDEO(S)'))} a-roll · {_filas('B-ROLL')} b-roll · "
          f"{sum(len(frames.get(v['n'], [])) for v in piezas)} secciones de frames")
    for r in rojos: print("ROJO", r)
    if rojos:
        return 1
    out_md = RAIZ.parent / f"MENTRA-{T}-OMNI.md"
    cfg = {"out": str(RAIZ.parent / f"MENTRA-{T}-OMNI.pdf").replace("\\", "/"),
           "pie": f"EdicionClaude · Mentra Labs · {T} · Google Omni",
           "titulo": f"MENTRA — {T} · prompts para Google Omni",
           "subtitulo": "Las mismas piezas del doc de 10 s, con <b>un prompt único por plano</b> (imagen + video) para generar en Omni.",
           "resumen": [["Cómo se usa", "Un prompt = un clip. <b>Adjuntar la foto del frasco Mentra</b> en todo prompt que lo nombre. "
                        "A-roll con persona: el <b>bloque Veo 3.1 de 10 s</b> tal cual, sólo el prompt del avatar (sin imagen). "
                        "Pizarra y b-roll: prompt Omni (imagen + video). Pizarra/a-roll: seguí los <b>PASOS</b> en orden: cada imagen y, enseguida, sus videos."],
                       ["Texto", "Lo que va entre comillas en el a-roll es el texto del cliente, verbatim; el relleno del final se corta en edición."],
                       ["No se genera", "El b-roll que sale del banco y las endcards (se reciclan)."]],
           "videos": piezas,
           "cierre": [{"t": "CONTROL", "secciones": [{"t": "omni_desde_bloques.py: OK",
                       "bullets": ["Cada bloque tiene su imagen en inglés; cada b-roll a generar tiene su prompt con el estilo y el cierre de la casa "
                                   "(con el frasco en cuadro, sin «no text»)."]}]}]}
    cf = RAIZ / "analisis" / f"_pdf-{T.lower()}-omni.json"
    cf.write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
    if "--sin-pdf" not in sys.argv:
        r = subprocess.run([sys.executable, str(RAIZ / "pdf_auditoria.py"), str(cf)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        print((r.stdout or r.stderr).strip().splitlines()[-1] if (r.stdout or r.stderr) else "pdf_auditoria sin salida")
    # el .md copiable (más cómodo que el .md gemelo del PDF para pegar en Omni)
    out_md.with_name(out_md.stem + "-COPIAR.md").write_text("\n".join(txt), encoding="utf-8")
    print(f"→ {out_md.with_name(out_md.stem + '-COPIAR.md')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
