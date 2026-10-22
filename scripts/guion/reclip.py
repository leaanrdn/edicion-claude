"""Re-parte piezas YA armadas de una tanda a otro largo de clip (Leandro 10-10: R74/R75 «los ads que no
tienen generaciones, hacelos con bloques de 10 s»), en una carpeta NUEVA, sin tocar la original.

    python scripts/guion/reclip.py R74 1,4,6,7 --clip 10 [--out guiones/R74-10S]

- El texto sale del docx del cliente (`Downloads/<T>/_referencias/*.docx.md`, `partir_10s.leer`) y se parte
  en oraciones enteras con el rango de SU clip (`fonemas.rango_clip`: 10 s = 140-149, oración suelta ≤156).
  Se compara contra el guión de trabajo: si el texto difiere, CORTA (hubo una mano en el guión).
- Imagen de cada bloque nuevo (`mapa`, `senala`) = la del bloque viejo donde ARRANCA el bloque nuevo.
- B-roll (`para: "cN [ETQ]"`) = la etiqueta nueva del bloque que contiene el arranque del bloque viejo.
- `relleno` se borra (lo re-elige `rellenos.py --aplicar` con el piso del clip nuevo).
Imprime las imágenes que quedaron sin bloque (para decidir a mano)."""
import json, re, sys, copy
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ)); sys.path.insert(0, str(RAIZ / "scripts" / "guion"))
from fonemas import rango_clip  # noqa: E402
import partir_10s as P  # noqa: E402

BLOQUE = re.compile(r"^`\[([^\]]+)\]`\s*(.*)$")
TURNO = re.compile(r"(?:^|\s/\s)(?:VO|A):\s*")


def plano(s):
    """Texto dicho sin turnos ni espacios dobles (para comparar y ubicar por posición)."""
    return re.sub(r"\s+", " ", TURNO.sub(" ", s)).strip()


def secciones(md):
    """{n: (ini, fin)} de cada `## N · …` del guión."""
    ms = list(re.finditer(r"^## (\d+) · .*$", md, re.M))
    return {int(m.group(1)): (m.start(), ms[i + 1].start() if i + 1 < len(ms) else len(md)) for i, m in enumerate(ms)}


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    T, piezas = a[0], [int(x) for x in a[1].split(",")]
    clip = int(sys.argv[sys.argv.index("--clip") + 1]) if "--clip" in sys.argv else 10
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else RAIZ / "guiones" / f"{T}-{clip}S"
    src = RAIZ / "guiones" / T
    guion = next(f for f in src.glob("mentra-[rh]*-*.md") if "avatar-bloques" not in f.name)
    spec_f = next(src.glob("_bloques-*.json"))
    docx = next((RAIZ.parent / T / "_referencias").glob("*.docx.md"))

    lo, hi, suelta = rango_clip(clip)
    P.CLIP8 = True; P.LO, P.HI, P.TECHO, P.PARTIR_DESDE = lo, hi, hi, suelta
    P.CORTE_EN_COMA, P.FACTOR_CORTO = 400, 1
    gs = P.leer(docx)

    md = guion.read_text(encoding="utf-8")
    sec = secciones(md)
    spec = json.loads(spec_f.read_text(encoding="utf-8"))
    nuevo_spec = copy.deepcopy(spec)
    nuevo_spec["creativos"] = {}
    remap_para = {}            # (n, etq vieja) -> etq nueva
    partes_md = [md[:min(sec.values())[0]]]
    for n in piezas:
        g = gs[n - 1]
        ini, fin = sec[n]
        cuerpo = md[ini:fin]
        viejos = [(m.group(1), m.group(2)) for l in cuerpo.splitlines() if (m := BLOQUE.match(l.strip()))]
        hook = [(b, u, f, q) for b, t, q in g["beats"] if b == "HOOK" for u, f in P.unidades(t)]
        resto = [(b, u, f, q) for b, t, q in g["beats"] if b != "HOOK" for u, f in P.unidades(t)]
        us = hook + resto
        voces = {}
        for u in us:
            if u[3]: voces[u[3]] = voces.get(u[3], 0) + P.fonemas(u[1])
        principal = max(voces, key=voces.get) if len(voces) > 1 else None
        bl = P.partir(us, P.PISO_CORTO)
        et = P.etiquetas(bl)
        txt = [P._texto_bloque(b, principal) for b in bl]
        # ── el texto nuevo tiene que ser EL MISMO que el del guión de trabajo
        viejo_pl = " ".join(plano(t) for _, t in viejos)
        nuevo_pl = " ".join(plano(t) for t in txt)
        if viejo_pl != nuevo_pl:
            k = next((i for i, (x, y) in enumerate(zip(viejo_pl, nuevo_pl)) if x != y), min(len(viejo_pl), len(nuevo_pl)))
            sys.exit(f"c{n}: el guión de trabajo NO es el texto del docx partido (difiere en «{viejo_pl[k-30:k+40]}» "
                     f"vs «{nuevo_pl[k-30:k+40]}») — revisar a mano antes de re-partir")
        # posiciones (en caracteres del texto plano) donde arranca cada bloque
        def arranques(textos):
            pos, p = [], 0
            for t in textos:
                pos.append(p); p += len(plano(t)) + 1
            return pos
        pv, pn = arranques([t for _, t in viejos]), arranques(txt)
        cont = lambda pos, x: max(i for i, p in enumerate(pos) if p <= x)
        c = copy.deepcopy(spec["creativos"][str(n)])
        c["clip_s"] = clip
        c.pop("relleno", None)
        for clave in ("mapa", "senala"):
            if clave in c:
                c[clave] = {et[j]: c[clave][viejos[cont(pv, pn[j])][0]] for j in range(len(et))}
        if "mapa" in c:
            usadas = set(c["mapa"].values())
            perdidas = [i for i in range(len(c.get("imagenes", []))) if i not in usadas]
            if perdidas:
                print(f"⚠ c{n}: imágenes SIN bloque a {clip} s: {[c['imagenes'][i][0] for i in perdidas]}")
        nuevo_spec["creativos"][str(n)] = c
        for i, (e, _) in enumerate(viejos):
            remap_para[(n, e)] = et[cont(pn, pv[i])]
        # sección del guión: cabecera igual, bloques nuevos
        lineas, puesto = [], False
        for l in cuerpo.splitlines():
            if BLOQUE.match(l.strip()):
                if not puesto:
                    lineas += [f"`[{e}]` {t}" for e, t in zip(et, txt)]; puesto = True
                continue
            lineas.append(l)
        partes_md.append("\n".join(lineas) + "\n")
        fon = [P.fonemas(plano(t)) for t in txt]
        print(f"c{n}: {len(viejos)} bloques → {len(bl)} a {clip} s · fonemas {fon}")
    # cola del guión (lo que va después de la última pieza: notas, PARTE 2…)
    partes_md.append(md[max(f for _, f in sec.values()):])
    out.mkdir(parents=True, exist_ok=True); (out / "_raw").mkdir(exist_ok=True)
    texto = "".join(partes_md)
    texto = texto.replace("bloques de **8 s**", f"bloques de **{clip} s**", 1)
    nombre = re.sub(r"-\d+\.md$", f"-{clip}s-{len(piezas)}.md", guion.name)
    (out / nombre).write_text(texto, encoding="utf-8")
    # b-roll: sólo las piezas re-partidas, `para` con la etiqueta nueva
    nuevos_bf = []
    for bf in spec.get("broll_files", []):
        lista = json.loads((src / bf).read_text(encoding="utf-8"))
        keep = []
        for e in lista:
            m = re.match(r"c(\d+)\s*\[([^\]]+)\]", e.get("para", ""))
            if not m or int(m.group(1)) not in piezas:
                continue
            n, et_v = int(m.group(1)), m.group(2)
            if (n, et_v) in remap_para:
                e["para"] = e["para"].replace(f"[{et_v}]", f"[{remap_para[(n, et_v)]}]", 1)
            else:
                print(f"⚠ b-roll {e.get('id')}: «{e['para']}» no coincide con ningún bloque de c{n}")
            keep.append(e)
        if keep:
            (out / bf).parent.mkdir(parents=True, exist_ok=True)
            (out / bf).write_text(json.dumps(keep, ensure_ascii=False, indent=2), encoding="utf-8")
            nuevos_bf.append(bf)
    nuevo_spec["broll_files"] = nuevos_bf
    nuevo_spec["broll"] = [e for e in spec.get("broll", [])
                           if (m := re.match(r"c(\d+)", e.get("para", ""))) and int(m.group(1)) in piezas]
    (out / spec_f.name).write_text(json.dumps(nuevo_spec, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"→ {out / nombre}\n→ {out / spec_f.name} · b-roll: {nuevos_bf}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
