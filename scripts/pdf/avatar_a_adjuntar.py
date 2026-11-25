# -*- coding: utf-8 -*-
"""avatar_a_adjuntar.py — pone en el doc de producción / de LO QUE FALTA el FRAME DEL AVATAR que hay que adjuntar en Flow,
con una copia en Descargas (Leandro 03-11: «si un b-roll dice necesita la MISMA PERSONA que el a-roll que ya se generó,
debes poner en el pdf un frame del avatar y ponerlo en la carpeta Descargas así la puedo utilizar»; 01-11: un bloque de
a-roll faltante lleva la imagen del avatar ya usado — antes se agregaba A MANO al config).

    python scripts/pdf/avatar_a_adjuntar.py <config.json> [--seco]
    después: python pdf_auditoria.py <config.json>   (Python312: reportlab) — o la fábrica, sola

Qué hace, por pieza (`v["n"]` = «H29 · c2» → tanda H29, pieza c2):
  · b-roll con «■ MISMA PERSONA que el a-roll» (o «que «<imagen>»») y el a-roll YA generado → sección
    «AVATAR A ADJUNTAR EN FLOW · <imagen>» justo antes de «B-ROLL A GENERAR» + en la casilla de cada fila marcada
    «■ ADJUNTAR <archivo>» (formato de marca: `legible.py` sólo conserva las marcas ■ al rearmar la casilla).
  · bloque de a-roll que falta (ÍNDICE DE BLOQUES: «lo dice» = la imagen) cuya imagen ya se generó y ya no trae su
    «PROMPT DE IMAGEN» → la misma sección antes de «BLOQUES DE PRODUCCIÓN».
  · copia la imagen a `Downloads/<T>-AVATAR-<pieza>-<imagen>.png`.
De dónde sale el avatar: `Downloads/<T>/_flow/subir/<pieza>-IMG-<imagen>.png|.jpg` (original de Nanobanana) y si no
está, `…-cuadro0.png` = el CUADRO 0 (el inicial) del clip a-roll ya generado. ⛔ Leandro 03-11: «el frame inicial de un
clip a-roll suele ser el ideal» — medido el mismo día: elegir «el más quieto con boca cerrada» por mediapipe + movimiento
dio en c1 un cuadro a mitad de palabra con la mano gesticulando, peor que el cuadro 0. No se re-elige. «que el a-roll» = la imagen madre: el cuadro0 cuyo .json
tiene `item` con HOOK. Sin avatar todavía (a-roll sin generar) → no inserta nada: el doc ya trae el prompt de la madre.
«MISMA PERSONA que «<b-roll>»» / «vuelve en …» (la persona sale de OTRO b-roll, no del a-roll) → no se toca.
Idempotente: borra las secciones «AVATAR A ADJUNTAR EN FLOW» y las marcas «■ ADJUNTAR» antes de volver a ponerlas.
Lo llama solo `pdf_produccion_desde_bloques.py` después de `marcar_mismo_avatar`; los docs de LO QUE FALTA, a mano.

`adjuntos_flow` (12-11): la línea de Flow de cada imagen, del SPEC — «adjuntá: `avatar` + `productoMentra.png` →
renombrar «<T>c<N> <Nombre> MADRE»» en la madre, «copia de «…» → renombrar …» en la derivada y «adjuntá: … → renombrar
«<T>c<N> B<K>»» en cada b-roll y clip mudo. Hasta H74 esas tablas las escribía el coordinador en `brief-<t>.md` y el
doc sólo decía «adjuntá la foto del frasco» (el avatar faltaba). La lee `scripts/flow/brief_tanda_flow.py`.
Spec: `avatar` (pieza) · `avatares` {imagen o clip «01»: archivo} · b-roll `adjuntar` (avatar | madre | producto |
nada | <archivo>; lista o «a + b»). Test: `scripts/verificar/test_doc_flow_adjuntos.py`.
⛔ 13-11 (Leandro, H76 c1 B12–B21 «copia de» sin el producto → frasco inventado): el prompt de imagen NOMBRA Mentra →
`productoMentra.png` en la línea, SIEMPRE (madre, derivada, b-roll, copia, clip mudo, `adjuntar` explícito), con
`etiqueta_mentra.nombra_mentra` — el mismo criterio de las alarmas de Cola Flow y de asistido_flow. Se fue la
excepción «la derivada sólo si lo suma ella». Test: `scripts/verificar/test_producto_mentra_adjunto.py`.
"""
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

DESCARGAS = Path(__file__).resolve().parents[3]          # scripts/pdf/x.py → EdicionClaude → Downloads
NARANJA = "#E65100"
TITULO = "AVATAR A ADJUNTAR EN FLOW"
ADJ_RE = re.compile(r"<br/><font size=7 color='" + NARANJA + r"'><b>■ ADJUNTAR [^<]*</b></font>")
MISMA_RE = re.compile(r"<b>■ MISMA PERSONA que (el a-roll|«([^»]+)»)</b>")
N_RE = re.compile(r"^\s*(\S+)\s*·\s*(c\d+)\b")


def _txt(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def _y(xs):
    xs = [str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " y " + xs[-1]


def _imagenes(tanda, pieza):
    """-> {imagen_minúscula: {nombre, fuente, original, item}} de las imágenes ya generadas de la pieza."""
    subir = DESCARGAS / tanda / "_flow" / "subir"
    out = {}
    for f in sorted(subir.glob(f"{pieza}-IMG-*")) if subir.is_dir() else []:
        m = re.match(rf"{pieza}-IMG-(.+?)(-cuadro0)?\.(png|jpe?g)$", f.name, re.I)
        if not m:
            continue
        e = out.setdefault(m.group(1).lower(), {"nombre": m.group(1), "fuente": None, "original": False, "item": ""})
        if m.group(2):                                   # cuadro 0 del clip ya generado (+ su .json con el item)
            try:
                e["item"] = json.loads(f.with_suffix(".json").read_text(encoding="utf-8")).get("item", "")
            except Exception:  # noqa: BLE001
                pass
            if not e["original"]:
                e["fuente"] = f
        else:                                            # el original de Nanobanana gana al cuadro 0
            e["fuente"], e["original"] = f, True
    # (03-11, H29 c6) pieza bajada por la extensión a `ad*/_variantes/` sin pasar por _flow/subir: el original de
    # Nanobanana es `<pieza>-IMG-<imagen>__vN.jpg|png` — la favorita de Leandro del descarga.json, si no la única variante
    for var in sorted((DESCARGAS / tanda).glob("ad*/_variantes")):
        fav = ""
        try:
            d = json.loads((var / "descarga.json").read_text(encoding="utf-8"))
            fav = d.get("favorito_leandro", "") if d.get("pieza") == pieza else ""
        except Exception:  # noqa: BLE001
            pass
        por_img = {}
        for f in sorted(var.glob(f"{pieza}-IMG-*__v*")):
            m = re.match(rf"{pieza}-IMG-(.+?)__v\d+\.(png|jpe?g)$", f.name, re.I)
            if m:
                por_img.setdefault(m.group(1), []).append(f)
        for nombre, fs in por_img.items():
            elegida = next((f for f in fs if f.name == fav), fs[0] if len(fs) == 1 else None)
            e = out.setdefault(nombre.lower(), {"nombre": nombre, "fuente": None, "original": False, "item": ""})
            if elegida and not e["original"]:
                e["fuente"], e["original"] = elegida, True
    return out


def _madre(imgs):
    hook = next((k for k, e in imgs.items() if "HOOK" in e["item"].upper()), None)
    if hook is None and len(imgs) == 1:              # una sola imagen en la pieza (03-11, c6): es la madre
        return next(iter(imgs))
    return hook


def adjuntar_video(v, copiar=True):
    """-> {imagen: {"broll": [n…], "bloques": [etiqueta…], "archivo": ruta}} de UNA pieza; además, para el informe,
    "_sin_avatar": n.º de b-roll MISMA PERSONA del a-roll que todavía no tienen avatar."""
    secs = v.get("secciones") or []
    v["secciones"] = secs = [s for s in secs if not str(s.get("t", "")).startswith(TITULO)]
    m = N_RE.match(v.get("n", ""))
    if not m:
        return {}
    tanda, pieza = m.group(1), m.group(2)
    imgs = _imagenes(tanda, pieza)
    madre = _madre(imgs)
    usos, sin_avatar, filas_de = {}, 0, {}
    prompts = {_txt(s["t"].split("—")[-1]).split("·")[0].strip().lower()
               for s in secs if str(s.get("t", "")).startswith("PROMPT DE IMAGEN")}
    nb = 0
    for s in secs:
        t, tb = str(s.get("t", "")), s.get("tabla")
        if not tb:
            continue
        if t.startswith("B-ROLL"):
            for fila in tb["rows"]:
                nb += 1
                fila[0] = ADJ_RE.sub("", fila[0])
                mm = MISMA_RE.search(fila[0])
                if not mm:
                    continue
                del_aroll = mm.group(1) == "el a-roll"
                k = madre if del_aroll else mm.group(2).lower()
                if k not in imgs:              # a-roll sin generar todavía · o la persona sale de OTRO b-roll
                    sin_avatar += del_aroll
                    continue
                usos.setdefault(k, {"broll": [], "bloques": []})["broll"].append(nb)
                filas_de.setdefault(k, []).append(fila)
        elif t.startswith("ÍNDICE DE BLOQUES"):
            for fila in tb["rows"]:
                k = _txt(fila[1]).lower() if len(fila) > 2 else ""
                if k in imgs and k not in prompts:
                    usos.setdefault(k, {"broll": [], "bloques": []})["bloques"].append(
                        f"BLOQUE {_txt(fila[0])} ({_txt(fila[2])})")
    for k, u in usos.items():
        nombre, fuente, original = imgs[k]["nombre"], imgs[k]["fuente"], imgs[k]["original"]
        destino = DESCARGAS / f"{tanda}-AVATAR-{pieza}-{nombre}{fuente.suffix.lower()}"
        u["archivo"], u["imagen"] = str(destino), nombre
        if copiar and (not destino.exists() or destino.stat().st_size != fuente.stat().st_size):
            shutil.copy(fuente, destino)   # copy, no copy2: fecha de HOY, que aparezca arriba en Descargas (03-11)
        for fila in filas_de.get(k, []):
            fila[0] += f"<br/><font size=7 color='{NARANJA}'><b>■ ADJUNTAR {destino.name}</b></font>"
        para = []
        if u["bloques"]:
            para.append(("como imagen del " if len(u["bloques"]) == 1 else "como imagen de los ") + _y(u["bloques"]))
        if u["broll"]:
            para.append(("en el B-ROLL " if len(u["broll"]) == 1 else "en los B-ROLL ") + _y(u["broll"])
                        + " (MISMA PERSONA)")
        que = "original de Nanobanana" if original else f"cuadro 0 limpio del a-roll ya generado de {pieza}"
        sec = {"t": f"{TITULO} · {nombre} (la misma persona del a-roll de {pieza}, ya generado)",
               "img": destino.as_posix(), "img_w": 50,
               "img_cap": f"avatar a adjuntar en Flow · archivo: {destino} ({que}; adjuntarlo {' y '.join(para)})"}
        antes = "BLOQUES DE PRODUCCIÓN" if u["bloques"] else "B-ROLL"
        i = next((i for i, s in enumerate(secs) if str(s.get("t", "")).startswith(antes)), len(secs))
        secs.insert(i, sec)
    if sin_avatar:
        usos["_sin_avatar"] = sin_avatar
    return usos


def adjuntar(cfg, copiar=True):
    return {v["n"]: adjuntar_video(v, copiar) for v in cfg["videos"]}


# ───────── 12-11: qué ADJUNTAR y cómo RENOMBRAR cada imagen en Flow ─────────
# «MISMO hombre de la foto adjunta» · «(la misma de la imagen adjunta)» = el prompt cuenta con un avatar adjunto.
# «La etiqueta del frasco se lee tal cual la foto adjunta» NO (es la foto del frasco).
PERSONA_ADJ_RE = re.compile(r"\bmism[oa]\s+(?:\w+\s+)?de\s+la\s+(?:foto|imagen)\s+adjunta", re.I)
_VACIAS = {"en", "el", "la", "los", "las", "de", "del", "con", "y", "a", "al"}
_FLOW_RE = re.compile(r"^<i>(?:adjuntá|copia de).*?</i>[^<]*→ renombrar «[^»]+»(?:<br/>)?")   # 13-11: con <code> adentro
SOBRE_RE = re.compile(r"^\s*Sobre «([^»]+)»")


def _em():
    if str(Path(__file__).resolve().parents[1] / "comun") not in sys.path:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
    import etiqueta_mentra
    return etiqueta_mentra


def frasco(texto):
    """La MISMA regla que el .html y el PDF (`html_produccion.necesita_frasco`)."""
    try:
        from html_produccion import necesita_frasco
    except Exception:  # noqa: BLE001
        return _em().con_frasco(_txt(texto))
    return necesita_frasco(texto)


def nombre_flow(nombre):
    """«Guardia en la garita» → «GuardiaGarita» · «Oído con ondas» → «OidoOndas» · «BocaVentilador» igual."""
    s = unicodedata.normalize("NFKD", nombre).encode("ascii", "ignore").decode()
    return "".join(w[:1].upper() + w[1:] for w in re.findall(r"[A-Za-z0-9]+", s) if w.lower() not in _VACIAS)


ADJ_SPEC = ("avatar", "madre", "producto", "nada")
CORTA_DESDE = 75          # H74 se arma con el spec viejo (docs-h74 en curso): ahí el gate sólo avisa


def _lista(x):
    return [a.strip() for a in (x if isinstance(x, list) else re.split(r"\s*\+\s*", str(x or ""))) if a.strip()]


def revisar_spec(k, c, brolls):
    """El gate de `armar_bloques.py`: lo que el doc va a mandar ADJUNTAR tiene que estar en el spec, y existir.
    -> [(grave, mensaje)]. grave = corta desde H75 (en H74, aviso). La madre con avatar y sin gotero es sólo aviso
    (Leandro 11-11: madre = avatar + gotero; excepciones aprobadas → `sin_frasco`)."""
    out, carpeta = [], _em().FOTO.parent
    avs = c.get("avatares") or {}
    for donde, a in ([("`avatar`", c["avatar"])] if c.get("avatar") else []) + [(f"`avatares` «{i}»", a)
                                                                               for i, a in avs.items()]:
        if not (carpeta / a).is_file():
            out.append((True, f"c{k}: {donde} = `{a}` no está en {carpeta}"))
    con = []                                            # (qué, clave de `avatares`, prompt Nanobanana)
    if c.get("imagenes"):
        con += [(f"la madre «{nom}»", nom, pr) for nom, _o, pr in c["imagenes"] if not SOBRE_RE.match(pr or "")]
    elif c.get("imagen"):
        con += [(f"la madre «{c['imagen']}»", c["imagen"], c.get("prompt") or "")]
    for tipo, nom, pr in re.findall(r"^### ▸ (Imagen|Clip) \*\*([^*]+)\*\*.*\n\s*\n`Nanobanana Pro:` `(.+)`",
                                    str(c.get("raw") or ""), re.M):
        if tipo == "Clip":
            mk = re.match(r"\s*(\d+)\s*·", nom)
            con.append((f"el clip «{nom.strip()}»", mk.group(1) if mk else nom, pr))
        elif not SOBRE_RE.match(pr):
            con.append((f"la madre «{nom}»", nom, pr))
    for que, clave, pr in con:
        tiene = c.get("avatar") or avs.get(clave)
        if PERSONA_ADJ_RE.search(pr) and not tiene:
            out.append((True, f"c{k}: {que} usa «la foto adjunta» y el spec no declara `avatar` (archivo de "
                              f"Downloads/AVATARS) — sin él el doc no puede decir qué adjuntar en Flow"))
        elif tiene and que.startswith("la madre") and not frasco(pr) and not c.get("sin_frasco"):
            out.append((False, f"c{k}: {que} lleva avatar y su prompt no tiene el gotero (madre = avatar + gotero, "
                               f"11-11); si es una excepción aprobada, `sin_frasco`: «motivo»"))
    for b in brolls:
        adj = _lista(b.get("adjuntar"))
        for a in adj:
            if a == "avatar" and not c.get("avatar"):
                out.append((True, f"c{k}: b-roll {b['id']} `adjuntar: avatar` y la pieza no declara `avatar`"))
            elif a not in ADJ_SPEC and not (carpeta / a).is_file():
                out.append((True, f"c{k}: b-roll {b['id']} `adjuntar` = «{a}»: ni {' · '.join(ADJ_SPEC)} ni un "
                                  f"archivo de {carpeta}"))
        if not adj and not b.get("banco") and PERSONA_ADJ_RE.search(b.get("nanobanana") or "") and not c.get("avatar"):
            out.append((True, f"c{k}: b-roll {b['id']} usa «la foto adjunta» y ni él (`adjuntar`) ni la pieza "
                              f"(`avatar`) dicen qué avatar"))
    return out


def _linea(adj, ren, copia=None):
    """-> «<i>adjuntá: `a` + `b`</i> → renombrar «ren»» (o «<i>copia de «x»</i> …»). adj: archivos (van en <code>),
    («img», nombre) = una imagen de Flow ya renombrada, («!», aviso)."""
    def uno(a):
        if isinstance(a, tuple):
            return f"la imagen «{a[1]}»" if a[0] == "img" else f"⚠ {a[1]}"
        return f"<code>{a}</code>"
    if copia:
        txt = f"copia de «{copia}»" + (" + adjuntá " + " + ".join(uno(a) for a in adj) if adj else "")
    else:
        txt = "adjuntá: " + (" + ".join(uno(a) for a in adj) or "nada (sólo texto)")
    return f"<i>{txt}</i> → renombrar «{ren}»"


def adjuntos_flow(v, T, n, c, p):
    """Pone en el video `v` (ya con sus secciones) la línea de Flow de cada imagen. c = el creativo del spec · p = la
    pieza de `piezas_del_doc` (imagenes, broll con `adjuntar`, clips). -> [avisos]."""
    secs = v.get("secciones") or []
    EM = _em()
    pre, foto = f"{T}c{n} ", EM.FOTO.name
    avatares = c.get("avatares") or {}
    avisos = []
    # 25-11 (H79-MX, EMMA): otra marca → el creativo declara `producto_foto` (archivo de AVATARS) + `producto_marca`
    # (la palabra que lo nombra en el prompt). Sin eso, Mentra como siempre.
    if c.get("producto_foto") and c.get("producto_marca"):
        foto = c["producto_foto"]
        _marca = re.compile(rf"\b{re.escape(c['producto_marca'])}\b", re.I)
        nombra = lambda t: bool(_marca.search(t or ""))  # noqa: E731
    else:
        nombra = EM.nombra_mentra

    def con_producto(adj, prompt):
        """⛔ 13-11: nombra Mentra (u otra marca del spec) → la foto oficial, en TODA línea (una sola vez)."""
        if nombra(prompt) and foto not in adj:
            adj.append(foto)
        return adj

    def avatar(clave=None):
        a = avatares.get(clave) if clave else None
        if a or c.get("avatar"):
            return a or c["avatar"]
        avisos.append(f"{v.get('n')}: {clave or 'pieza'} usa «la foto adjunta» y el spec no declara `avatar`")
        return ("!", "avatar sin declarar en el spec")

    imgs = [(nom, pr or "") for nom, _org, pr in p.get("imagenes") or []]
    ren = {nom: pre + nombre_flow(nom) + ("" if SOBRE_RE.match(pr) else " MADRE") for nom, pr in imgs}
    madre = next((ren[nom] for nom, pr in imgs if not SOBRE_RE.match(pr)), None)
    for s, (nom, pr) in zip([s for s in secs if str(s.get("t", "")).startswith("PROMPT DE IMAGEN")], imgs):
        m = SOBRE_RE.match(pr)
        if m and m.group(1) in ren:                      # derivada: copia del padre (+ el producto si nombra Mentra)
            padre = m.group(1)
            adj = con_producto([], pr)
            linea, flow = _linea(adj, ren[nom], ren[padre]), {"copia_de": ren[padre]}
        else:
            adj = []
            if nom in avatares or PERSONA_ADJ_RE.search(pr):
                adj.append(avatar(nom))
            con_producto(adj, pr)
            linea, flow = _linea(adj, ren[nom]), {"copia_de": None}
        s["flow"] = {**flow, "renombrar": ren[nom], "adjuntos": [a if isinstance(a, str) else a[1] for a in adj]}
        s["texto"] = (s["texto"] + "<br/>" if s.get("texto") else "") + linea

    por_id = {b["id"]: b for b in p.get("broll") or []}
    clips = [x for x in p.get("clips") or []]
    k_de, nb = {}, 0                                     # id del b-roll → K (cuenta igual que legible: todo «B-ROLL…»)
    for s in secs:
        if s.get("tabla") and str(s.get("t", "")).startswith("B-ROLL"):
            for fila in s["tabla"]["rows"]:
                nb += 1
                mi = re.match(r"<b>([^<]+)</b>", fila[0])
                if mi:
                    k_de[mi.group(1)] = nb

    def broll(fila, K, prompt, explicito=None, clave=None):
        fila[1] = _FLOW_RE.sub("", fila[1])
        if str(fila[1]).startswith("<b>DEL BANCO"):
            return
        m = SOBRE_RE.match(prompt)
        copia = (pre + f"B{k_de[m.group(1)]}") if m and m.group(1) in k_de else None
        adj = []
        if explicito:
            for x in _lista(explicito):
                if x == "avatar":
                    adj.append(avatar(clave))
                elif x == "madre":
                    adj.append(("img", madre) if madre else ("!", "la pieza no tiene madre"))
                elif x == "producto":
                    adj.append(foto)
                elif x and x != "nada":
                    adj.append(x)
        elif not copia:
            mm = MISMA_RE.search(fila[0])
            if mm and mm.group(2) in k_de:               # la persona sale de OTRO b-roll: su imagen
                adj.append(("img", pre + f"B{k_de[mm.group(2)]}"))
            elif PERSONA_ADJ_RE.search(prompt) or (clave in avatares) or mm:
                # 11-11 (Leandro): ■ en el MISMO lugar que el a-roll → la madre; en OTRO lugar → el avatar
                adj.append(("img", madre) if madre and "■ MISMO ESPACIO que el A-ROLL" in fila[0] else avatar(clave))
        con_producto(adj, prompt)        # ⛔ 13-11: también la copia y el `adjuntar` explícito (antes: sólo acá adentro)
        fila[1] = _linea(adj, pre + f"B{K}", copia) + "<br/>" + fila[1]

    for s in secs:
        t, tb = str(s.get("t", "")), s.get("tabla")
        if not tb:
            continue
        if t.startswith("B-ROLL"):
            for fila in tb["rows"]:
                mi = re.match(r"<b>([^<]+)</b>", fila[0])
                b = por_id.get(mi.group(1) if mi else "", {})
                broll(fila, k_de.get(b.get("id"), 0), b.get("nanobanana", ""), b.get("adjuntar"))
        elif t.startswith("CLIPS MUDOS"):
            for fila, cl in zip(tb["rows"], clips):
                mk = re.match(r"\s*(\d+)\s*·", cl.get("titulo", ""))
                if mk and "nanobanana" in cl:
                    broll(fila, int(mk.group(1)), cl["nanobanana"], clave=mk.group(1))
    for a in dict.fromkeys(avisos):
        print("~~ " + a)
    return avisos


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    p = Path(argv[0])
    seco = "--seco" in argv
    cfg = json.loads(p.read_text(encoding="utf-8"))
    res = adjuntar(cfg, copiar=not seco)
    for n, usos in res.items():
        falta = usos.pop("_sin_avatar", 0)
        for img, u in usos.items():
            qu = []
            if u["bloques"]:
                qu.append(f"a-roll {_y(u['bloques'])}")
            if u["broll"]:
                qu.append(f"{len(u['broll'])} b-roll MISMA PERSONA (B-ROLL {_y(u['broll'])})")
            print(f"{n}: avatar {u['imagen']} → {Path(u['archivo']).name} · {' + '.join(qu)}")
        if falta:
            print(f"{n}: {falta} b-roll MISMA PERSONA — sin avatar todavía (a-roll sin generar): no se inserta nada")
    if not seco:
        p.write_text(json.dumps(cfg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
