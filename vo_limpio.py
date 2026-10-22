# -*- coding: utf-8 -*-
"""Extrae el DIÁLOGO EN LIMPIO de todas las voces en off de una tanda, listo para pegar en ElevenLabs.

Por qué existe: los bloques de prompteo traen el texto envuelto en el prompt del motor
(`Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "…  Corte." Voz en off femenina,
de reporte tranquilo… ACCENT: …`). Para grabar un VO hay que sacarlo a mano de cada bloque, y ahí
es donde se cuela texto viejo o se pega el prompt entero por error.

    python vo_limpio.py guiones/R33-DOMINGO/mentra-r33-domingo-avatar-bloques.md
    python vo_limpio.py guiones/<bloques>.md -o guiones/<tanda>-VO.md

REGLA: el VO **no lleva `Corte.`** — el ancla de trim existe para los clips de Veo con lip-sync,
donde el motor pinta la palabra en pantalla. Un VO de ElevenLabs que la diga la va a decir.
"""
import re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))
from fonemas import fonemas   # noqa: E402


def voces_de(md_path):
    """[(creativo, titulo, [(etiqueta, quien, texto)])] — solo los tramos de VOZ EN OFF."""
    md = Path(md_path).read_text(encoding="utf-8")
    out, n, titulo = [], None, ""
    actual = []
    for ln in md.splitlines():
        m = re.match(r"^## (\d+) · (.+)$", ln)
        if m:
            if n and actual:
                out.append((n, titulo, actual))
            n, titulo, actual = int(m.group(1)), m.group(2).strip(), []
            continue
        m = re.match(r"^\*\*\[([^\]]+)\]\*\*\s*`(.+)`\s*$", ln)
        if not (m and n):
            continue
        etq, prompt = m.group(1), m.group(2)
        cuerpo = re.search(r"Audioline:\s*(.*)", prompt)
        if not cuerpo:
            continue
        cuerpo = cuerpo.group(1)
        # cada tramo hablado: <etiqueta de quien>(<tipo>): "<texto>"
        # En un bloque de DOS voces solo el último tramo cierra con `Corte."`, así que el texto se
        # captura entre comillas y el ancla se saca después — si no, el primer tramo se pierde.
        tramos = re.findall(r'([^":]*?)\((no-lipsync|perfect lipsync)\)\s*:\s*"([^"]*)"', cuerpo)
        if tramos:
            for quien, tipo, txt in tramos:
                if tipo != "no-lipsync":                      # SOLO voz en off
                    continue
                txt = re.sub(r"\s*Corte\.?\s*$", "", txt.strip()).strip()
                if txt:
                    actual.append((etq, quien.strip(" ,"), txt))
        elif "[UGC," not in prompt:
            # bloque de una sola voz sin etiqueta de tipo
            m2 = re.search(r'"?(.*?)\s*Corte\."', cuerpo)
            if m2:
                actual.append((etq, "voz en off", m2.group(1).strip().strip('"').strip()))
    if n and actual:
        out.append((n, titulo, actual))
    return [x for x in out if x[2]]


def solo_vo(bloques, n):
    """True si el creativo N no tiene NINGÚN clip con lipsync: entonces su VO es de ElevenLabs.
    Si mezcla (dualcast), la voz en off la genera Veo dentro del mismo clip y NO se graba aparte."""
    md = Path(bloques).read_text(encoding="utf-8")
    m = re.search(r"^## %d · .*?(?=^## \d+ · |\Z)" % n, md, re.S | re.M)
    if not m:
        return True
    s = m.group(0)
    return "(perfect lipsync)" not in s and "[UGC," not in s


def main(bloques, salida=None):
    V = voces_de(bloques)
    L = [f"# VOCES EN OFF — {Path(bloques).name}", "",
         "> Diálogo en limpio. **Sin `Corte.`**: el ancla de trim es para los clips de Veo con",
         "> lip-sync, no para un VO grabado aparte.",
         "> **Los marcados ELEVENLABS son los que hay que grabar** (la pieza entera es voz en off,",
         "> nadie modula en cámara). En los marcados DENTRO DEL CLIP la voz en off la genera Veo",
         "> junto al avatar, así que NO se graba aparte — el texto va igual, para control.",
         "> Generado con `python vo_limpio.py <bloques>.md`.", ""]
    for n, titulo, tramos in V:
        porvoz = {}
        for etq, quien, txt in tramos:
            porvoz.setdefault(quien or "voz en off", []).append((etq, txt))
        eleven = solo_vo(bloques, n)
        L += [f"## Creativo {n} · {titulo}",
              "", ("**→ ELEVENLABS** — la pieza entera es voz en off." if eleven
                   else "**→ DENTRO DEL CLIP** — el VO lo genera Veo con el avatar, no se graba aparte."),
              ""]
        for quien, items in porvoz.items():
            if len(porvoz) > 1:
                L += [f"### {quien}", ""]
            L += ["**Corrido:**", "", " ".join(t for _, t in items), "", "**Por bloque:**", ""]
            for etq, t in items:
                L.append(f"- `[{etq}]` ({fonemas(t)}) {t}")
            L.append("")
    txt = "\n".join(L)
    if salida:
        Path(salida).write_text(txt, encoding="utf-8")
        print(f"-> {salida}  ({len(V)} creativos con voz en off)")

        # …y un .txt PELADO por creativo de ElevenLabs: solo el diálogo, sin etiquetas ni markdown.
        # Es lo que se pega en el motor de voz, así que no puede llevar nada más.
        base = Path(salida).with_suffix("")
        dest = base.parent / f"{base.name}-elevenlabs"
        dest.mkdir(exist_ok=True)
        for viejo in dest.glob("*.txt"):
            viejo.unlink()
        n_txt = 0
        for n, titulo, tramos in V:
            if not solo_vo(bloques, n):
                continue
            corrido = " ".join(t for _, _, t in tramos)
            (dest / f"c{n}.txt").write_text(corrido + "\n", encoding="utf-8")
            n_txt += 1
            print(f"   c{n}.txt  {len(corrido)} caracteres · {titulo[:44]}")
        print(f"-> {dest}  ({n_txt} .txt listos para pegar en ElevenLabs)")
    else:
        print(txt)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    o = sys.argv[sys.argv.index("-o") + 1] if "-o" in sys.argv else None
    main(args[0], o)
