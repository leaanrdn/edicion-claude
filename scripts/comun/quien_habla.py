# -*- coding: utf-8 -*-
"""quien_habla.py — el que HABLA domina el cuadro de la imagen que anima su clip; si no, se pide un CLOSE-UP de ese
personaje SOLO (derivado de la madre, los demás off-screen) y el clip se genera con esa imagen (Leandro 16-11, H77 ad6).

POR QUÉ: en H77 ad6 (VELIA, juzgado Pixar) J1 salió de la madre A: plano general, el paquete con la etiqueta «en primer
plano» y la jueza chiquita al fondo. El prompt decía «Habla SOLO la jueza … los demás personajes escuchan callados» y
Veo le puso «¿En serio?» en la boca al paquete: anima a quien domina el cuadro. Leandro: «debes hacer una imagen close-up
de la jueza, sin otro personaje/persona en el encuadre. y generas el clip con esa imagen close-up de la jueza». Resuelto
a mano en cola-h77-v3 (ref6-IMG-J + J1r); acá sale solo.

Ítems = los de la cola de Cola Flow (cola.json). Quién habla: `voz` = [QUIÉN, descripción] y «Habla SOLO el/la X».
Quién domina una imagen (lo off-screen no cuenta): (1) encuadre explícito «primer plano / close-up / plano medio / plano
cercano / plano detalle … de el/la X»; (2) el trozo «X … en primer plano»; (3) el único personaje nombrado. Si no se
puede saber, no se marca (no adivina).

API:
    hablante(item) -> dict|None              {"clave", "desc", "nucleo", "fem", "alias"}
    dominante(texto, personajes) -> clave|None
    revisar(items) -> [(id, motivo)]         piezas con ≥2 que hablan (o «los demás personajes» en el prompt)
    close_up(items, vid_id) -> (imagen, video)   la imagen nueva (adjunta la madre) y el clip re-cableado a ella
    arreglar(items) -> (items, cambios)      close_up de cada rojo (una imagen por personaje y madre)
Lo usa: scripts/flow/cola.py (`alarma_quien_habla` en la cola desde el doc H78+; `--revisar` / `--arreglar`).
Prueba: `python -P scripts/comun/quien_habla.py` (autotest) · scripts/verificar/test_manos_quien_habla.py.
"""
import copy
import re
import sys
import unicodedata
from pathlib import PurePosixPath

_HABLA = re.compile(r"Habla SOLO (el|la|los|las) ([^,;.]+)")
_OFF = re.compile(r"[^.;:]*\boff-screen\b[^.;]*", re.I)
_ENC = re.compile(r"(?<!en )\b(?:primer plano|close-up|plano medio|plano cercano|plano detalle|plano americano)\b"
                  r"[^.;:]{0,40}?\bde\s+(?:(?:el|la|los|las)\s+)?([\wáéíóúñ]+)", re.I)


def _n(s):
    return "".join(c for c in unicodedata.normalize("NFD", s or "") if unicodedata.category(c) != "Mn").lower()


def hablante(it):
    pv, voz = it.get("prompt_video") or "", it.get("voz")
    m = _HABLA.search(pv)
    voz = voz if isinstance(voz, list) and voz else None
    if not (m or voz):
        return None
    desc = m.group(2).strip() if m else voz[0].lower()
    nucleo = desc.split()[0]
    alias = {_n(nucleo)} | {_n(w) for w in re.findall(r"\b[A-ZÁÉÍÓÚÑ]{3,}\b", desc)}
    if voz and len(voz[0]) >= 4:
        alias.add(_n(voz[0]))
    return {"clave": (voz[0] if voz else nucleo).upper(), "desc": desc, "nucleo": nucleo,
            "fem": bool(m) and m.group(1) in ("la", "las"), "alias": alias}


def _personajes(items):
    """{pieza: {clave: hablante}} (alias sumados de todos sus clips)."""
    P = {}
    for it in items:
        h = hablante(it) if str(it.get("tipo", "")).startswith("video") else None
        if h:
            d = P.setdefault(it.get("pieza"), {})
            d.setdefault(h["clave"], h)["alias"] |= h["alias"]
    return P


def _nombra(texto, h):
    t = _n(texto)
    return any(re.search(rf"\b{re.escape(a)}\b", t) for a in h["alias"])


def dominante(texto, P):
    t = _OFF.sub(" ", texto or "")
    for m in _ENC.finditer(t):
        k = [k for k, h in P.items() if _n(m.group(1)) in h["alias"]]
        if k:
            return k[0]
    for trozo in re.split(r"[,;:.]", t):
        if re.search(r"\ben primer plano\b", trozo, re.I):
            k = [k for k, h in P.items() if _nombra(trozo, h)]
            if len(k) == 1:
                return k[0]
    k = [k for k, h in P.items() if _nombra(t, h)]
    return k[0] if len(k) == 1 else None


def _imagen_de(it, items):
    por_id = {x["id"]: x for x in items}
    for d in it.get("depende_de") or []:
        if (por_id.get(d) or {}).get("tipo") == "imagen":
            return por_id[d]
    por_ren = {x.get("ren"): x for x in items if x.get("tipo") == "imagen" and x.get("ren")}
    return next((por_ren[r] for r in [it.get("iniciar")] + list(it.get("ingredientes") or []) if r in por_ren), None)


def _art(h):
    return "la" if h["fem"] else "el"


def revisar(items):
    P, out = _personajes(items), []
    for it in items:
        h = hablante(it) if str(it.get("tipo", "")).startswith("video") else None
        pv, Pp = it.get("prompt_video") or "", P.get(it.get("pieza"), {})
        if not h or (len(Pp) < 2 and not re.search(r"los demás personajes", pv, re.I)):
            continue
        img = _imagen_de(it, items)
        dom = dominante(img["prompt_imagen"] if img else pv.split("Habla SOLO")[0], Pp)
        if dom and dom != h["clave"]:
            d = Pp[dom]
            out.append((it["id"], f"habla {_art(h)} {h['desc']} y en «{img['ren'] if img else 'su escena'}» domina "
                                  f"{_art(d)} {d['desc']}: Veo le pone la voz a quien domina (H77 ad6 J1) → close-up "
                                  f"de {_art(h)} {h['nucleo']} {'sola' if h['fem'] else 'solo'}, los demás off-screen"))
    return out


def _aspecto(nucleo, texto):
    m = re.search(rf"\b{re.escape(nucleo)}\s+(de\s+[^,;.:]+)", texto or "", re.I)
    return f" {m.group(1).strip()}" if m else ""


def close_up(items, vid_id):
    vid = next(x for x in items if x["id"] == vid_id)
    h, src = hablante(vid), _imagen_de(vid, items)
    otros = [d for k, d in _personajes(items).get(vid.get("pieza"), {}).items() if k != h["clave"]]
    pv = vid.get("prompt_video") or ""
    art, nuc, f = _art(h), h["nucleo"], h["fem"]
    sola, ella, misma = ("sola", "ella", "MISMA") if f else ("solo", "él", "MISMO")
    asp = _aspecto(nuc, pv) or _aspecto(nuc, src.get("prompt_imagen"))
    pixar = ", el estilo de animación 3D tipo Pixar" if "pixar" in _n(pv + (src.get("prompt_imagen") or "")) else ""
    iid = f"{vid.get('pieza')}-IMG-{h['clave']}-CERCA"
    ren = re.sub(r"\S+ MADRE$", f"{h['clave']} CERCA", src["ren"]) if src["ren"].endswith(" MADRE") \
        else f"{src['ren']} {h['clave']} CERCA"
    img = copy.deepcopy(src)
    img.update(id=iid, ren=ren, titulo=ren, etiqueta=f"{h['clave']} CERCA", adjuntos=[src["ren"]], derivada_de=None,
               depende_de=[src["id"]], destino=str(PurePosixPath(src["destino"]).parent / f"{iid}.jpg")
               if src.get("destino") else None,
               prompt_imagen=(f"Usá la imagen adjunta como referencia del lugar, la luz{pixar} y de {art} {nuc}: {art} "
                              f"{misma} {nuc}{asp} (misma cara, misma edad, misma ropa). Cambio: ahora es un PRIMER PLANO "
                              f"(close-up) de {art} {nuc} {sola} en el cuadro, de frente a cámara, la cara grande en la "
                              f"mitad de arriba del cuadro. Los demás personajes y el público, off-screen: en el cuadro "
                              f"sólo está {ella}. Boca cerrada, mirada atenta a cámara, sin nada en las manos. Sin "
                              f"carteles, sin subtítulos, no text. NO BLUR, 9:16."))
    hd = re.match(r"\s*\[[^\]]*\]\s*", pv)
    head, i = (hd.group(0) if hd else ""), pv.find("Audioline:")
    medio, cola = pv[len(head) if hd else 0:i if i >= 0 else len(pv)], pv[i:] if i >= 0 else ""
    es_otro = lambda s: any(_nombra(s, d) for d in otros) or re.search(r"\bdemás\b|\bescuchan\b", s, re.I)  # noqa: E731
    hs = re.search(r"Habla SOLO[^.]*\.", medio)
    habla = ""
    if hs:
        partes = [p for p in hs.group(0).rstrip(".").split(";") if not es_otro(p)]
        habla = re.sub(r"mirando a [^,;.]*? y a cámara", "mirando a cámara", ";".join(partes)).strip() + ". "
    resto = [s for s in re.split(r"(?<=\.)\s+", medio[hs.end():] if hs else "") if s.strip() and not es_otro(s)]
    nuevo = (f"{head}Escena: el mismo lugar, la misma luz y el mismo estilo de la imagen adjunta. Primer plano fijo de "
             f"{art} {nuc}{asp}, {sola} en el cuadro, de frente a cámara. Los demás personajes y el público, off-screen "
             f"todo el clip: en el cuadro sólo está {ella} y nadie entra. {habla}{' '.join(resto)} {cola}")
    keep = [a for a in vid.get("adjuntos") or [] if not any(_nombra(re.sub(r"[-_.]", " ", a), d) for d in otros)]
    v = copy.deepcopy(vid)
    v.update(prompt_video=re.sub(r"\s{2,}", " ", nuevo).strip(), depende_de=[iid], ingredientes=[ren] + keep,
             iniciar=ren, adjuntos=keep)
    return img, v


def arreglar(items):
    items, cambios = copy.deepcopy(items), []
    for vid_id, motivo in revisar(items):
        img, vid = close_up(items, vid_id)
        j = next(k for k, x in enumerate(items) if x["id"] == vid_id)
        if img["id"] not in {x["id"] for x in items}:
            items.insert(j, img)
            j += 1
            cambios.append(f"+ {img['id']} «{img['ren']}» (adjunta «{img['adjuntos'][0]}»): close-up, demás off-screen")
        items[j] = vid
        cambios.append(f"~ {vid_id}: ahora sale de «{img['ren']}» ({motivo.split(':')[0]})")
    return items, cambios


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    A = {"id": "p-IMG-A", "pieza": "p", "tipo": "imagen", "ren": "X p A MADRE", "destino": "D/p/p-IMG-A.jpg",
         "prompt_imagen": "Plano general fijo: el gato a la izquierda, la etiqueta del gato en primer plano; al fondo la "
                          "jueza. NO BLUR, 9:16."}
    G = {"id": "p-aroll-G", "pieza": "p", "tipo": "video_aroll", "depende_de": ["p-IMG-A"], "voz": ["GATO", "x"],
         "adjuntos": ["gato.png"], "prompt_video": "[ANIMADO.] Escena: sala. Habla SOLO el gato, mirando a cámara; los "
                                                   "demás escuchan. Audioline: \"Miau.\""}
    J = dict(G, id="p-aroll-J", voz=["JUEZA", "y"], prompt_video="[ANIMADO.] Escena: sala, la jueza de toga negra. "
             "Habla SOLO la jueza, mirando a la jueza y a cámara; los demás escuchan. El gato no cambia. Sin texto. "
             "Audioline: \"¿En serio?\"")
    assert [i for i, _ in revisar([A, G, J])] == ["p-aroll-J"], revisar([A, G, J])
    img, v = close_up([A, G, J], "p-aroll-J")
    assert img["ren"] == "X p JUEZA CERCA" and img["adjuntos"] == ["X p A MADRE"] and img["destino"] == \
        "D/p/p-IMG-JUEZA-CERCA.jpg" and "PRIMER PLANO (close-up) de la jueza sola" in img["prompt_imagen"]
    assert "gato" not in v["prompt_video"] and "mirando a cámara." in v["prompt_video"] and v["adjuntos"] == []
    assert v["prompt_video"].endswith('Audioline: "¿En serio?"') and "jueza de toga negra" in v["prompt_video"]
    nuevos, c = arreglar([A, G, J])
    assert [x["id"] for x in nuevos] == ["p-IMG-A", "p-aroll-G", "p-IMG-JUEZA-CERCA", "p-aroll-J"] and revisar(nuevos) == []
    print("quien_habla: autotest OK ·", c[0])
