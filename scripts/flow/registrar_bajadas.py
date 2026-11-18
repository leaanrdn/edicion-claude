# -*- coding: utf-8 -*-
"""registrar_bajadas.py — anota en `<T>/_flow/estado.json` lo que bajó la extensión «Cola Flow» (o cualquier
`<id>__vK` que haya en `_variantes/`), con el contrato de `elegir.py`. 0 tokens, sin red.

    python -I scripts/flow/registrar_bajadas.py <TANDA|ruta> [--seco] [--elegir-favoritos]

Lee `Downloads/<T>/*/_variantes/<id>__vK.<ext>` + los manifiestos `<T>/_flow/extension/<id>.json` (+ `cola.json`
para avisar ids que no son de la cola) y escribe por ítem:
  · video (a-roll / b-roll): `estado: "bajado"`, `variantes` («Downloads/<T>/<carpeta>/_variantes/…»; si hay
    manifiesto, SÓLO las de esa corrida), `intentos` (+1 si venía de `fallo` y llegaron otras), `favorito_leandro`
    (el ❤ de Flow que trae el manifiesto), `imagen_elegida_flow`.
  · imagen (Leandro la eligió en la corrida): `elegido` + copia a `destino` SI ESTÁ LIBRE; si `destino` ya existe,
    queda `bajado` con `favorito_leandro` y se avisa (lo entregado no se pisa).
  · `--elegir-favoritos`: lo mismo para los videos con ❤ (= criterio del piloto H29 c4: elegido = el ❤ de Leandro).
  · 0.7.1 parte B: video ×1 con `directo_a_destino` en el manifiesto (bajó directo a `destino`, sin `_variantes/`):
    `elegido` si el archivo es justo `destino`; si llegó con « (1)» u otro nombre, aviso y queda `bajado`.
  · Ítems ya `elegido`: NO se tocan nunca.
Un archivo con sufijo de Chrome (`__v1 (1).mp4`) no entra: se avisa (la extensión numera __v4… para no chocar).
Antes de escribir deja `estado.antes-registrar.json`. Salida: 0 ok · 1 hubo avisos ⚠ · 2 uso/carpeta.
"""
import json
import re
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))   # con -I la carpeta del script no está en sys.path
from flow_ids import separar_variante   # noqa: E402  (UNA definición de «<id>__vK»)

DL = Path.home() / "Downloads"
AQUI = Path(__file__).resolve().parent
EXT_OK = {".mp4", ".png", ".jpg", ".jpeg", ".webp"}
SUFIJO_CHROME = re.compile(r" \(\d+\)$")


def cargar(p, defecto):
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except ValueError:
            print(f"⚠ JSON ilegible: {p}")
    return defecto


def rel_dl(p):
    """Path real -> «Downloads/…» (contrato de elegir.py)."""
    try:
        return "Downloads/" + p.resolve().relative_to(DL.resolve()).as_posix()
    except ValueError:
        return p.as_posix()


def real(s):
    """«Downloads/…» -> Path real (relativa al HOME, como `elegir.rp`)."""
    q = Path(s)
    if q.is_absolute():
        return q
    return Path.home() / q if q.parts and q.parts[0].lower() == "downloads" else DL / q


def main(argv):
    seco = "--seco" in argv
    elegir_fav = "--elegir-favoritos" in argv
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    raiz = Path(args[0]) if Path(args[0]).is_absolute() else DL / args[0]
    if not raiz.is_dir():
        print(f"✗ no existe {raiz}")
        return 2
    avisos = []

    # selectores.json de la extensión ACTIVA = copia del vivo (0.7.2 H5: era siempre extension/, la v1, que ya no se usa)
    a = AQUI / "selectores.json"
    activa = next((AQUI / n for n in ("extension-v2", "extension") if (AQUI / n / "manifest.json").exists()), None)
    b = activa / "selectores.json" if activa else None
    if b and a.exists() and b.exists() and a.read_bytes() != b.read_bytes():
        avisos.append(f"⚠ {activa.name}/selectores.json ≠ scripts/flow/selectores.json → copiar el vivo a la extensión y recargarla")

    cola = cargar(raiz / "_flow" / "cola.json", {})
    items = {i["id"]: i for i in cola.get("items", [])}

    # 1) variantes en disco
    disco, raros = {}, []
    for f in sorted(raiz.glob("*/_variantes/*")):
        if not f.is_file() or f.suffix.lower() not in EXT_OK:
            continue
        if SUFIJO_CHROME.search(f.stem):
            raros.append(f.relative_to(raiz).as_posix())
            continue
        id_, k = separar_variante(f.stem)
        if k is None:
            continue
        disco.setdefault(id_, {})[k] = f

    # 2) manifiestos de la extensión
    manifs = {}
    for f in sorted((raiz / "_flow" / "extension").glob("*.json")):
        d = cargar(f, None)
        if isinstance(d, dict) and d.get("id"):
            manifs[d["id"]] = d

    est_p = raiz / "_flow" / "estado.json"
    est = cargar(est_p, {})
    nuevo_est = json.loads(json.dumps(est))
    lineas, copias = [], []

    for id_ in sorted(set(disco) | set(manifs)):
        e = est.get(id_) or {}
        if e.get("estado") == "elegido":
            lineas.append(f"= {id_}: ya elegido, intacto")
            continue
        m = manifs.get(id_) or {}
        it = items.get(id_) or {}
        tipo = m.get("tipo") or it.get("tipo") or ""
        if items and id_ not in items:
            avisos.append(f"⚠ {id_}: no está en cola.json")
        if m.get("variantes"):
            vs_real = [real(v) for v in m["variantes"]]
            faltan = [v for v in vs_real if not v.exists()]
            for v in faltan:
                avisos.append(f"⚠ {id_}: el manifiesto nombra {v.name} y no está en disco")
            vs_real = [v for v in vs_real if v.exists()]
        else:
            vs_real = [f for _, f in sorted(disco.get(id_, {}).items())]
        if not vs_real:
            if m.get("en_flow"):   # 0.6.1 (v2q): «bajar videos» apagado → quedó en Flow; lo baja Leandro (nada que registrar)
                ef = m["en_flow"] if isinstance(m["en_flow"], dict) else {}
                if ef.get("imagen") or tipo == "imagen":   # 0.7.2.13: la imagen elegida queda en Flow (no se baja): no es un faltante
                    lineas.append(f"· {id_}: imagen elegida en Flow (no se baja)")
                else:
                    lineas.append(f"· {id_}: listo en Flow ({ef.get('n') or '?'} videos), sin bajar: los baja Leandro")
            continue
        vs = [rel_dl(v) for v in vs_real]
        intentos = int(e.get("intentos") or 1)
        if e.get("estado") == "fallo" and set(vs) != set(e.get("variantes") or []):
            intentos += 1
        n = {**e, "estado": "bajado", "variantes": vs, "intentos": intentos}
        if set(vs) != set(e.get("variantes") or []):      # otra tanda de variantes: lo puntuado antes no vale
            for k in ("motivo", "regenerar", "puntajes"):
                n.pop(k, None)
        fav = m.get("favorito_leandro")
        if fav and fav in {v.name for v in vs_real}:
            n["favorito_leandro"] = fav
        if m.get("imagen_elegida"):
            n["imagen_elegida_flow"] = m["imagen_elegida"].get("titulo")
        if m:
            n["fuente"] = "extensión Cola Flow " + str(m.get("extension") or "")

        # (0.7.1 parte B, regla 03-11) video ×1: el único bajó DIRECTO a `destino` con su nombre final → elegido (nada que
        # elegir). Si Chrome le sumó « (1)» (destino ocupado) o llegó otra cosa: aviso y queda bajado (lo entregado no se pisa)
        dd = m.get("directo_a_destino")
        if dd and tipo != "imagen":
            dd_f = dd if re.search(r"\.[A-Za-z0-9]{2,4}$", dd) else dd + ".mp4"   # = destinoDirecto() de content.js
            if len(vs_real) == 1 and vs_real[0].resolve() == real(dd_f).resolve():
                n.update(estado="elegido", elegido=vs_real[0].name, elegido_por="×1 directo a destino (extensión)")
            else:
                avisos.append(f"⚠ {id_}: el video ×1 debía bajar directo a {dd_f} y llegó "
                              f"{', '.join(v.name for v in vs_real)}: queda bajado (¿Chrome le sumó « (1)» porque ya había uno?)")

        # imagen (siempre) o video con ❤ (--elegir-favoritos): elegido = el de Leandro, copiado a destino si está libre
        if n.get("favorito_leandro") and (tipo == "imagen" or elegir_fav):
            src = next(v for v in vs_real if v.name == n["favorito_leandro"])
            dest = real(m.get("destino") or it.get("destino") or "") if (m.get("destino") or it.get("destino")) else None
            if dest is None:
                avisos.append(f"⚠ {id_}: sin destino en la cola/manifiesto: queda bajado")
            elif tipo == "imagen" and dest.suffix.lower() != src.suffix.lower():
                dest = dest.with_suffix(src.suffix.lower())
                avisos.append(f"⚠ {id_}: Flow bajó {src.suffix} (la cola esperaba otra extensión) → destino {dest.name}")
            if dest is not None:
                if dest.exists():
                    avisos.append(f"⚠ {id_}: {rel_dl(dest)} ya existe: NO se pisa, queda bajado con ❤ {src.name}")
                else:
                    copias.append((src, dest))
                    n.update(estado="elegido", elegido=src.name,
                             elegido_por="Leandro " + ("en la corrida" if tipo == "imagen" else "❤ en Flow") + " (extensión)")

        if n != e:
            nuevo_est[id_] = n
            fav_txt = f" · ❤ {n['favorito_leandro']}" if n.get("favorito_leandro") else ""
            lineas.append(f"+ {id_}: {n['estado']} · {len(vs)} variante(s){fav_txt}")
        else:
            lineas.append(f"= {id_}: sin cambios")

    for l in lineas:
        print(l)
    for r in raros:
        avisos.append(f"⚠ no entra (sufijo de Chrome): {r}")
    for a in avisos:
        print(a)
    n_var = sum(len(v) for v in disco.values())
    cambios = sum(1 for l in lineas if l.startswith("+"))
    print(f"{'[seco] ' if seco else ''}{raiz.name}: {len(disco)} ítems con variantes · {n_var} variantes · "
          f"{len(manifs)} manifiestos · {cambios} cambios · {len(copias)} copias a destino")
    if seco or not cambios:
        return 1 if avisos else 0
    est_p.parent.mkdir(parents=True, exist_ok=True)
    if est_p.exists():
        shutil.copy2(est_p, est_p.with_name("estado.antes-registrar.json"))
    for src, dest in copias:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        print(f"  copiado {src.name} → {rel_dl(dest)}")
    tmp = est_p.with_suffix(".tmp")
    tmp.write_text(json.dumps(nuevo_est, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(est_p)
    print(f"ok → {rel_dl(est_p)}")
    return 1 if avisos else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
