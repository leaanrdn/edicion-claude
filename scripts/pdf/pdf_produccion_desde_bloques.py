"""Reescribe en un config de PDF de producción las piezas pedidas, leyéndolas del doc de bloques.

    python scripts/pdf/pdf_produccion_desde_bloques.py <config.json> <avatar-bloques.md> <prefijo> [piezas]

    <prefijo>  cómo se llama la pieza en el config («R65» → «R65 · c5»)
    [piezas]   números separados por coma (default: todas las del doc)

Existe porque el config de `MENTRA-R64-R65-PRODUCCION.pdf` se había armado con un parser de
scratchpad que se perdió (2026-09-24): cada cambio en el spec obligaba a re-tipear el PDF a mano,
que es justo como el doc y el PDF empiezan a divergir. Toca SÓLO las secciones que salen del doc
de bloques —prompts de imagen, índice, bloques, escenas, b-roll— y deja intactas las que se
escriben a mano (REFERENCIA con el frame, LA ENVOLTURA, OJO). Después:
`python pdf_auditoria.py <config>` (el renderizador de configs con `videos`/`secciones`).
⚠ No toca el `resumen` ni el `cierre` del config: los totales de bloques y controles van a mano.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from fonemas import fonemas, BLOQUE_10S  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import marcar_mismo_avatar  # noqa: E402
import marcar_mismo_espacio  # noqa: E402
import avatar_a_adjuntar  # noqa: E402
import prefijo_ugc  # noqa: E402
FON_POR_SEG = 13.3          # el mismo modelo que armar_bloques._duracion
AUTOGEN = ("PROMPT DE IMAGEN", "ÍNDICE DE BLOQUES", "BLOQUES DE PRODUCCIÓN", "EN EDICIÓN",
           "B-ROLL A GENERAR", "B-ROLL DEL BANCO", "CLIPS MUDOS A GENERAR", "EL VO —", "RELLENO",
           "BLOQUES A-ROLL", "B-ROLL MUDO")   # 12-10: sin esto las tablas POV se ACUMULABAN en cada corrida


def piezas_del_doc(md):
    """{n: {imagenes: [(nombre, org, prompt)], bloques: [(img, etq, prompt)], escenas, broll}}"""
    out, cur, img = {}, None, None
    en_vo = False     # FACELESS: dentro del ``` del VO corrido
    for ln in Path(md).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (\d+) ·", ln)
        if m:
            cur = out.setdefault(int(m.group(1)), {"imagenes": [], "bloques": [], "escenas": [],
                                                   "broll": [], "clips": [], "vo": []})
            en_vo = False
            continue
        if cur is None:
            continue
        # ---- FACELESS (raw del spec): clips mudos `### ▸ Clip **NN · título** — `[ETQ]` plano X`
        # + UNA lectura de VO entre ```. Sin esto las piezas faceless salían VACÍAS en el PDF
        # (R66·c3 y R67·c6, 2026-09-26): el parser sólo conocía imágenes de avatar y bloques Veo.
        if ln.strip() == "```" and (en_vo or any("EL VO" in x for x in cur.get("_marcas", []))):
            en_vo = not en_vo
            continue
        if en_vo:
            if ln.strip(): cur["vo"].append(ln.strip())
            continue
        if "EL VO" in ln and ln.startswith("### "):
            cur.setdefault("_marcas", []).append(ln)
            continue
        m = re.match(r"^### ▸ Clip \*\*([^*]+)\*\* — `\[([^\]]+)\]`\s*(.*)$", ln)
        if m:
            cur["clips"].append({"titulo": m.group(1), "etq": m.group(2), "plano": m.group(3)})
            continue
        if cur["clips"] and not cur["broll"]:
            c = cur["clips"][-1]
            m = re.match(r"^`Nanobanana Pro:` `(.+)`\s*$", ln)
            if m and "nanobanana" not in c:
                c["nanobanana"] = m.group(1); continue
            m = re.match(r"^`Veo 3\.1:` `(.+)`\s*$", ln)
            if m and "veo" not in c:
                c["veo"] = m.group(1); continue
            # Clip del BANCO: no tiene prompts, trae una línea que dice QUÉ buscar. Sin esto la
            # fila salía «Nanobanana: · Veo:» vacía y parecía que faltaban prompts (R68·c2, 30-09).
            t = ln.strip()
            if (t and "banco" not in c and "nanobanana" not in c and "BANCO" in c["plano"]
                    and not t.startswith(("`", "#", ">", "---"))):
                c["banco"] = t; continue
        m = re.match(r"^### ▸ Imagen \*\*([^*]+)\*\* \(([^)]+)\)", ln)
        if m:
            cur["imagenes"].append([m.group(1), m.group(2), None])
            continue
        m = re.match(r"^`Nanobanana Pro:` `(.+)`\s*$", ln)
        if m and cur["imagenes"] and cur["imagenes"][-1][2] is None and not cur["broll"]:
            cur["imagenes"][-1][2] = m.group(1)
            continue
        m = re.match(r"^▸ \*\*a-roll: ([^*]+)\*\*", ln)
        if m:
            img = m.group(1).strip()
            continue
        m = re.match(r"^\*\*\[([^\]]+)\]\*\* `(.+)`\s*$", ln)
        if m:
            cur["bloques"].append((img, m.group(1), m.group(2)))
            continue
        m = re.match(r"^> 🎬 \*\*\[([^\]]+)\]\*\* (.+)$", ln)     # 12-11: bloque `solo_edicion` (no se genera)
        if m:
            cur["escenas"].append((m.group(1), m.group(2)))
            continue
        m = re.match(r"^> 🎬 (.+)$", ln)
        if m and cur["bloques"]:
            cur["escenas"].append((cur["bloques"][-1][1], m.group(1)))
            continue
        m = re.match(r"^\*\*▸ (\S+) · (.+?)\*\* \((.+?)\) — entra en (.+)$", ln)
        if m:
            # El id manda a qué pieza va (01-10: los b-roll de c7 —placas sin guión de voz— salían
            # bajo «## 6» del doc y el PDF le contaba 18 b-roll a c6).
            dueno = re.match(r"c(\d+)-", m.group(1))
            if dueno and out.get(int(dueno.group(1))) is not cur:
                cur = out.setdefault(int(dueno.group(1)), {"imagenes": [], "bloques": [], "escenas": [],
                                                           "broll": [], "clips": [], "vo": []})
            cur["broll"].append({"id": m.group(1), "titulo": m.group(2), "org": m.group(3),
                                 "entra": m.group(4)})
            continue
        if cur["broll"]:
            b = cur["broll"][-1]
            for clave, pat in (("estilo", r"^> \*\*estilo:\*\* (.+)$"),
                               ("banco", r"^> 🏦 \*\*DEL BANCO \(no se genera\):\*\* (.+)$"),
                               ("nanobanana", r"^`Nanobanana Pro:` `(.+)`\s*$"),
                               ("veo", r"^`Veo 3\.1:` `(.+)`\s*$"),
                               ("nota", r"^> ⚠ (.+)$"),
                               ("adjuntar", r"^> 📎 \*\*adjuntar:\*\* (.+)$")):     # 12-11: qué se adjunta en Flow
                m = re.match(pat, ln)
                if m:
                    b[clave] = m.group(1)
    return out


def _md(s):
    """negrita y código del .md → el HTML chico que entiende pdf_reno."""
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", s)


def _seg(prompt):
    """(fonemas, s de habla, s de silencio pedido) de un bloque. TODOS los bloques muestran su
    duración (Leandro, 2026-09-25: «poné en el pdf a cuántos segundos corresponde cada bloque»);
    antes sólo los cortos, y así no se veía qué bloques quedaban desparejos contra el clip de 10 s."""
    cab = prompt.split("Expresiones:")[0]
    # 09-10 (R74-c6 b5): un audioline que CITA al cliente («Audioline: ""Es psicológico…". Otra
    # mentira…"») cortaba en la comilla interna y medía 24 fonemas en vez de ~112. Si arranca con
    # comilla, lo dicho va hasta la ÚLTIMA; el dualcast («… DICE: "…" … DICE: "…"») sigue por pares.
    m = re.search(r'Audioline:\s*"(.*)"', cab, re.S)
    dicho = m.group(1) if m else " ".join(re.findall(r'"([^"]+)"', cab))
    f = fonemas(dicho)
    m = re.search(r"se calla (\d+)", prompt)
    return f, f / FON_POR_SEG, int(m.group(1)) if m else 0


def _fon(prompt):
    f, habla, calla = _seg(prompt)
    txt = f"<b>≈{habla:.1f} s</b> habla".replace(".", ",") + (f" + {calla} s silencio" if calla else "")
    return txt + f"<br/><font size=6 color='#888888'>{f} fonemas</font>"


ROJO = "#D32F2F"
AZUL = "#1565C0"      # la imagen del bloque, en la casilla «#» de BLOQUES DE PRODUCCIÓN


def _rojo(prompt, rellenos):
    """El RELLENO en rojo (Leandro 2026-09-26: «en el pdf, que en rojo las palabras en relleno»): lo
    que el motor dice pero se CORTA en edición — `relleno` del final y `relleno_inicio` de la llamada.
    Los más largos primero: uno de dos frases contiene a otro de una."""
    for r in sorted(rellenos, key=len, reverse=True):
        if r and r in prompt:
            prompt = prompt.replace(r, f"<font color='{ROJO}'><b>{r}</b></font>", 1)
    return prompt


def _partir(prompt):
    for corte in ("Audioline:", "Expresiones:", "ACCENT:", "At \""):
        prompt = prompt.replace(" " + corte, "<br/>" + corte, 1)
    return prompt


def _fila_broll(b):
    return [f"<b>{b['id']}</b><br/>{_md(b['titulo'])}<br/><font size=6 color='#888888'>"
            f"{b.get('estilo', '')} · entra en {_md(b['entra'])}</font>",
            (f"<b>DEL BANCO (no se genera):</b> {_md(b['banco'])}" if b.get("banco") else
             f"<b>Nanobanana:</b> {_md(b.get('nanobanana', ''))}<br/><b>Veo:</b> "
             + (_md(b['veo']) if b.get('veo') else "— <b>IMAGEN fija</b>, no se anima"))
            + (f"<br/><i>{_md(b['nota'])}</i>" if b.get("nota") else "")]


def _seccion_broll(p):
    """04-10: los b-roll con clip CONCRETO del banco van en su propia tabla (no cuentan como «a generar»)."""
    gen = [b for b in p["broll"] if not b.get("banco")]
    ban = [b for b in p["broll"] if b.get("banco")]
    s = []
    # 12-10 noche (R75 c3-c4): pieza POV = BLOQUES A-ROLL (nota «🎙 BLOQUE», con audioline) aparte del B-ROLL MUDO.
    aro = [b for b in gen if str(b.get("nota", "")).startswith("🎙")]
    if aro:
        s.append({"t": f"BLOQUES A-ROLL (POV, con audioline) · {len(aro)}", "tabla": {
            "cols": ["plano", "prompts"], "widths": [110, 384], "rows": [_fila_broll(b) for b in aro]}})
        gen = [b for b in gen if b not in aro]
        if gen:
            s.append({"t": f"B-ROLL MUDO (sin audioline) · {len(gen)}", "tabla": {
                "cols": ["plano", "prompts"], "widths": [110, 384], "rows": [_fila_broll(b) for b in gen]}})
        gen = []
    if gen:
        s.append({"t": f"B-ROLL A GENERAR · {len(gen)}", "tabla": {
            "cols": ["plano", "prompts"], "widths": [110, 384], "rows": [_fila_broll(b) for b in gen]}})
    if ban:
        s.append({"t": f"B-ROLL DEL BANCO (no se genera) · {len(ban)}", "tabla": {
            "cols": ["plano", "clip del banco"], "widths": [110, 384], "rows": [_fila_broll(b) for b in ban]}})
    return s


def secciones(p, rellenos=None):
    rellenos = rellenos or {}          # {etiqueta: [textos de relleno]} del spec
    s = []
    for nom, org, pr in p["imagenes"]:
        s.append({"t": f"PROMPT DE IMAGEN (Nanobanana) — {nom.upper()}"
                       + ("" if org.startswith("madre") else f" · {org}"), "cita": pr})
    if p.get("clips"):
        nban = sum(1 for c in p["clips"] if "nanobanana" not in c and "BANCO" in c["plano"])
        s.append({"t": f"CLIPS MUDOS A GENERAR · {len(p['clips']) - nban} (Nanobanana → Veo, 3-4 s)"
                       + (f" + {nban} DEL BANCO (no se generan)" if nban else ""), "tabla": {
            "cols": ["clip", "prompts"], "widths": [110, 384], "rows": [
                [f"<b>{_md(c['titulo'])}</b><br/><font size=6 color='#888888'>[{c['etq']}] "
                 f"{_md(c['plano'])}</font>",
                 (f"<b>Nanobanana:</b> {_md(c.get('nanobanana', ''))}<br/><b>Veo:</b> "
                  + (_md(c['veo']) if c.get('veo') else "— <b>IMAGEN fija</b>, no se anima")
                  if "nanobanana" in c or "BANCO" not in c["plano"] else
                  # la descripción va en su línea (R68) o en el mismo título (R69)
                  f"<b>DEL BANCO (no se genera):</b> {_md(c.get('banco') or c['plano'])}")]
                for c in p["clips"]]}})
    if p.get("vo"):
        # 03-10 (Leandro: «EL VO DEBE VENIR DEL GUIÓN DEL DOC MADRE»): el texto es el guión del doc madre,
        # verbatim (lo cruza `scripts/verificar/vo_vs_madre.py`), y el título dice cuánto dura y en qué
        # termina: la VO de R68-c3 llegó de ElevenLabs cortada en «…al oído.» (44 s de ~85).
        todo = " ".join(p["vo"])
        npal = len(re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+", todo))
        ult = re.split(r"(?<=[.!?…])\s+", todo.strip().strip("“”\""))[-1]
        s.append({"t": f"EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · "
                       f"{npal} palabras · ≈ {npal / 3.2:.0f}-{npal / 2.6:.0f} s · termina en «{ult}»",
                  "cita": "<br/><br/>".join(_md(x) for x in p["vo"]),
                  # FUERA de la cita (la cita es el bloque que se copia a ElevenLabs)
                  "texto": f"<font color='#C0392B'><b>Al bajar el audio:</b> tiene que durar ≈ {npal / 3.2:.0f}-{npal / 2.6:.0f} s "
                           f"y terminar en «{_md(ult)}». Si dura bastante menos, ElevenLabs lo cortó: regenerar.</font>"})
    n = len(p["bloques"])
    if not n:
        # sin bloques de habla (faceless, o placas como R68-c7) igual puede haber b-roll a generar
        # (01-10: los 10 de c7 no salían en el PDF)
        return s + _seccion_broll(p)
    # ⛔ La IMAGEN de cada bloque se indica en la casilla «#» de BLOQUES DE PRODUCCIÓN, en AZUL
    # (negrita donde cambia) — no en el ÍNDICE (Leandro 27-09). El índice dice QUIÉN habla: la
    # madre de la que sale la imagen (una derivada «VentanaFrasco» la dice «Ventana»).
    madre, quien = None, {}
    for nom, org, _ in p["imagenes"]:
        if org.startswith("madre") or madre is None:
            madre = nom
        quien[nom] = madre
    # 12-11: + «imagen» = la imagen del bloque según el `mapa` (al FINAL: avatar_a_adjuntar lee fila[1]/fila[2]). Sin
    # ella «El video, en orden» (flujo_produccion) tomaba «lo dice» y H74 c1 salía con la madre en los 6 bloques.
    s.append({"t": f"ÍNDICE DE BLOQUES DE GUIÓN · {n} clips", "tabla": {
        "cols": ["#", "lo dice", "etiqueta", "duración", "imagen"],
        "widths": [22, 90, 190, 80, 112],
        "rows": [[str(i), quien.get(img, img), et, _fon(pr), img]
                 for i, (img, et, pr) in enumerate(p["bloques"], 1)]}})
    # SÓLO en los bloques cuya imagen TIENE el objeto que se incorpora (la derivada «… ahora
    # sostiene … en la mano»), en azul y negrita (Leandro 27-09). Un cambio de escenario o de
    # hablante no se marca.
    con_objeto = {nom for nom, org, pr in p["imagenes"]
                  if not org.startswith("madre") and pr and re.search(r"\ben la mano\b", pr, re.I)}

    def _img(i, img):
        if img not in con_objeto:
            return ""
        return f"<br/><font size=6 color='{AZUL}'><b>{img}</b></font>"

    s.append({"t": "BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar",
              "tabla": {"cols": ["#", "bloque completo"], "widths": [34, 460], "rows": [
                  [f"{i}<br/><b>≈{_seg(pr)[1]:.1f} s</b>".replace(".", ",")
                   + f"<br/><font size=6 color='#888888'>{et}</font>" + _img(i, img),
                   _partir(_rojo(pr, rellenos.get(et, [])))]
                  for i, (img, et, pr) in enumerate(p["bloques"], 1)]}})
    if any(rellenos.values()):
        s.append({"t": "RELLENO", "texto": f"Lo que va en <font color='{ROJO}'><b>rojo</b></font> es "
                  "<b>relleno</b>: el motor lo dice para no estirar la voz y <b>se corta en edición</b>. "
                  "No es guión: no se sube a subtítulos ni queda en el video."})
    if p["escenas"]:
        s.append({"t": "EN EDICIÓN", "bullets": [f"<b>[{et}]</b> {_md(tx)}"
                                                  for et, tx in p["escenas"]]})
    s += _seccion_broll(p)
    return s


def main(cfg_path, md, prefijo, piezas=None):
    cfg = json.loads(Path(cfg_path).read_text(encoding="utf-8"))
    doc = piezas_del_doc(md)
    # rellenos por pieza y etiqueta, del spec de la tanda (para pintarlos en rojo)
    spec = {}
    for sp in Path(md).parent.glob("_bloques*.json"):
        spec = json.loads(sp.read_text(encoding="utf-8")).get("creativos", {}); break
    def _rell(n):
        c, out = spec.get(str(n)) or {}, {}
        for campo in ("relleno", "relleno_inicio"):
            for et, t in (c.get(campo) or {}).items():
                if not et.startswith("_") and t:
                    out.setdefault(et, []).append(t)
        return out
    quiero = [int(x) for x in piezas.split(",")] if piezas else sorted(doc)
    for n in quiero:
        v = next((x for x in cfg["videos"] if x["n"] == f"{prefijo} · c{n}"), None)
        if v is None:
            sys.exit(f"el config no tiene «{prefijo} · c{n}»")
        # Gate: ninguna fila de clip sin prompts ni descripción del banco (R68-c2, 30-09: Leandro
        # lo vio a ojo en el PDF — «no están todos los prompts»).
        vacias = [c["titulo"] for c in doc[n]["clips"]
                  if "nanobanana" not in c and "BANCO" not in c["plano"]]
        if vacias:
            sys.exit(f"{prefijo} · c{n}: clips SIN prompts ni marca de banco: {vacias}")
        viejas = v["secciones"]
        # 03-10: el VO de varias piezas (R68 c3/c4, R69 c1/c2) vive SÓLO en el config — el doc de bloques no
        # trae su «EL VO». Antes se borraba al regenerar (AUTOGEN); ahora se conserva el texto que había.
        if not doc[n]["vo"]:
            vieja = next((x for x in viejas if x["t"].startswith("EL VO —") and x.get("cita")), None)
            if vieja:
                doc[n]["vo"] = [t.strip() for t in vieja["cita"].split("<br/><br/>") if t.strip()]
        # 05-10 (R72-c4): «REFERENCIA · <2.ª persona>» = el frame del segundo avatar; va pegado a REFERENCIA
        ref = [x for x in viejas if x["t"].startswith("REFERENCIA")]
        # 05-10: las secciones de `frames_clave.py` (clips superimportantes + endcard) van pegadas a REFERENCIA
        clave = [x for x in viejas if x["t"].startswith(("CLIPS SUPERIMPORTANTES", "ENDCARD · frame"))]
        resto = [x for x in viejas if not x["t"].startswith("REFERENCIA") and x not in clave
                 and not x["t"].startswith(AUTOGEN)]
        v["secciones"] = ref + clave + secciones(doc[n], _rell(n)) + resto
        marcar_mismo_avatar.marcar_video(v, Path(md).parent.name)   # 05-10: b-roll con la MISMA persona del a-roll, en violeta
        try:   # 07-11: b-roll en el MISMO LUGAR que otro / que el a-roll (espacios medidos), en cian; sin datos no marca
            marcar_mismo_espacio.marcar_video(v, Path(md).parent.name, (spec.get(str(n)) or {}).get("winner"))
        except Exception as e:  # noqa: BLE001
            print(f"{prefijo} · c{n}: marca MISMO ESPACIO falló ({str(e)[:120]}) — el PDF sale sin ella")
        avatar_a_adjuntar.adjuntar_video(v)   # 03-11: a-roll ya generado → su frame en el doc + copia en Descargas
        prefijo_ugc.arreglar_video(v)   # 03-11: b-roll realista → «ugc, iphone shot.» al principio, siempre
        # 12-11: qué adjuntar y cómo renombrar cada imagen en Flow, del spec (antes, tablas a mano en brief-<t>.md)
        avatar_a_adjuntar.adjuntos_flow(v, prefijo, n, spec.get(str(n)) or {}, doc[n])
        nb = len(doc[n]["bloques"])
        v["veredicto_badge"] = (f"{nb} CLIPS" if nb else
                                f"{len(doc[n]['clips']) or len(doc[n]['broll'])} CLIPS + VO" if (doc[n]["vo"] or doc[n]["clips"])
                                else (f"{sum(1 for b in doc[n]['broll'] if str(b.get('nota', '')).startswith('🎙'))} BLOQUES A-ROLL + "
                                      f"{sum(1 for b in doc[n]['broll'] if not str(b.get('nota', '')).startswith('🎙'))} B-ROLL MUDO"
                                      if any(str(b.get('nota', '')).startswith('🎙') for b in doc[n]['broll'])
                                      else f"{len(doc[n]['broll'])} CLIPS · VOZ EN LOS POV"))
        v["meta"] = re.sub(r"\d+ bloques de producción", f"{nb} bloques de producción", v["meta"])
        print(f"{prefijo} · c{n}: {len(doc[n]['imagenes'])} imagen(es) · {nb} clips · "
              f"{len(doc[n]['escenas'])} nota(s) de edición · {len(doc[n]['broll'])} b-roll")
    Path(cfg_path).write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    main(*sys.argv[1:5])
