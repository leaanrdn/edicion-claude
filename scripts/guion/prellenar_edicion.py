# -*- coding: utf-8 -*-
"""prellenar_edicion.py — completa en `<TANDA>/_edicion.json` lo DERIVABLE de cada pieza, sin pisar nada.

    python scripts/guion/prellenar_edicion.py <TANDA> [--seco] [--piezas ad1,ad3] [--sin-musica]

Nació el 04-10 (R68: ~30 M tokens escribiendo configs a mano). Por pieza (carpetas `adN`/`cN` de la tanda + las que
ya están en el json), agrega SÓLO las claves que faltan (ni en la pieza ni en `_default` cuando aplica):
  · `n`        = el número de la carpeta.
  · `guion`    = si falta también en `_default`: el `.md` de `guiones/<TANDA>/` que tiene la sección `## n ·` (va a
                 `_default` si sirve para todas).
  · `music`    = la de SU referencia (`_referencias/_musica.json` `piezas`, Leandro 30-09); si la referencia no tiene
                 música → la propuesta de `scripts/musica/elegir_musica.py <T> --todas` (tono × ánimo, sin repetir);
                 si la tiene PARCIAL → "" = SIN música de fondo (Leandro 16-11, `comun/musica_ref_pendiente.pista_de_ref`).
  · `estilo`   = la regla de la casa (también en RÉPLICA, Leandro 03-10 noche): VO sobre b-roll o > 4 b-rolls →
                 `montserrat2` · 1-4 b-rolls → kbold = `"estilo": "5"` + `"karaoke_caja"` (naranja·azul·amarillo·
                 rosa·verde, ALTERNANDO con lo que ya usa la tanda; el contraste lo confirma `qa_contraste_render`)
                 · sin b-roll → karaoke `"estilo": "2"` naranja / `"1"` amarillo alternando, con `"karaoke": true`.
                 B-rolls = los del spec (`c<n>-…` en `broll`/`broll_files`) o los `inserts` del `edit/job.json`.
  · `cartel`   = el «TEXTO HOOK» del guión de la pieza, VERBATIM. Si el guión no lo trae, no se inventa: AVISO ⛔
                 «CARTEL OBLIGATORIO: falta texto → el coordinador lo completa en `_edicion.json`» (12-11: la regla vigente
                 es cartel en TODOS los videos, SUBS-CARTELES-OVERLAYS § 29-10 20:2x; la de 28-09 está derogada;
                 `scripts/comun/cartel_obligatorio.py`, la misma línea que la ficha).
                 Con `"cartel_auto": true` (lo mide y ubica `cartel_auto.py` dentro de `editar.py`) SÓLO cuando la
                 pieza no tiene `cartel_opts` hechos a mano: `cartel_auto --aplicar` los pisaría.
  · `pausas_ref` = (16-11, Leandro) la pieza REPLICA una ref PAUSADA (`_referencias/_cadencia.json`) → `{"aparte_s": su
                 `pausa_mediana_s`, "ref", "cadencia", "pausas_por_min"}`: el punto y aparte dura eso (costura y fin de
                 frase dentro de la toma) en vez de 0,185; la coma no cambia. `null` a mano = apagado. `comun/costura.py`.
  · `eventual_a` = (02-11) la letra A del TEXTO DINÁMICO de la pieza (`eventual_tipografia.py`: una por video, sin repetir
                 en la renovada, determinista); no a las piezas ya editadas (`edit/final.mp4`).
05-10 (R70/R71): · pieza SIN VOZ («(sin voz»/«MUDO» en el título de su `## n ·` y sin bloques `[ETIQUETA]` hablados) → `sin_voz`,
`pieza`, `_formato` y `cartel_auto: false`, sin estilo/karaoke/cartel (12-11: ya NO `_cierre_orden`/`_cierre_subs`
«ACEPTADO» a mano: `editar._cmds_pieza` no arma los gates de voz/sub con `comun/tipo_pieza.sin_voz`) · música por la
línea `REFERENCIA: Gn` → `MUSIC/referencias/<T>-<Gn>-sin-aroll.wav` si existe, si no `referencias[Gn].archivo` de
`_musica.json` (el mapa `piezas` de ese json usa otra numeración y mentía) · sin `<T>/_edicion.json` lo CREA con
`_default` {guion con `# PARTE 1`, estilo montserrat2, fx `--every 0 --solo-apertura`}.
Lo que contradice la regla vigente y ya está escrito NO se toca: se avisa (p. ej. `"estilo": "caja"` de réplica).
`--seco` imprime lo que agregaría. Sin `--seco` escribe con backup en `<TANDA>/_backup/`.
18-11: sin `--seco`/`--comparar` también ASEGURA la cola `<TANDA>/_SIGUIENTE-SESION.md` (`cola_actualizar.py --crear`):
cada tanda tiene su cola desde el principio, y el relevo de `candados.py` (una tanda por sesión) abre el chat nuevo con ella.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

try:   # 12-11: lo importa comun/tipo_pieza.sin_voz desde el cierre, con stdout en un StringIO (sin reconfigure)
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass
EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
PY = sys.executable
KBOLD = ["naranja", "azul", "amarillo", "rosa", "verde"]
KARAOKE = ["2", "1"]          # naranja, amarillo
ESTILOS_CASA = {"palabra", "single", "1palabra", "montserrat2","poppins", "montserrat", "inter", "1", "2", "3", "5", "ugc-dinamico", "robles"}


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def leer(p):
    return json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else {}


def num(p):
    return int(re.sub(r"\D", "", p) or 0)


def spec_de(T):
    g = EDIC / "guiones" / Path(T).name
    sp = next(iter(sorted(g.glob("_bloques-*.json"))), None) if g.exists() else None
    if not sp:
        return {}, []
    sj = leer(sp)
    todos = list(sj.get("broll", []))
    for bf in sj.get("broll_files", []):
        if (sp.parent / bf).exists():
            todos += leer(sp.parent / bf)
    return sj, todos


def seccion(md_txt, n):
    m = re.search(rf"^## {n} ·.*?$(.*?)(?=^## \d+ ·|\Z)", md_txt, re.S | re.M)
    return m.group(1) if m else None


def guion_candidato(T, n):
    g = EDIC / "guiones" / Path(T).name
    for md in sorted(g.glob("*.md")) if g.exists() else []:
        if re.search(r"bloques|placas|produccion", md.name):
            continue
        if seccion(md.read_text(encoding="utf-8"), n) is not None:
            return md.relative_to(EDIC).as_posix()
    return None


def titulo(md_txt, n):
    m = re.search(rf"^## {n} ·.*?$", md_txt, re.M)
    return m.group(0) if m else ""


CARTEL_SOLO = re.compile(r"^`\[[^\]]+\]`\s*(?:«[^»]*»\s*/?\s*)+$")


def es_sin_voz(md_txt, n):
    """Pieza SIN VOZ (slideshow de textos, 05-10): «(sin voz» o «MUDO» (12-11, H74 ad2 «TEXT-STACK MUDO») en el título
    y ningún bloque `[ETIQUETA]` HABLADO: un bloque que es sólo carteles «…» / «…» es texto quemado, no voz.
    Única regla: la consulta `scripts/comun/tipo_pieza.sin_voz` (declarado → si no, esto), y de ahí editar.py, cierre,
    ficha_pieza, coherencia, voz_escondida y estado_reno. Test: scripts/verificar/test_prellenar_sin_voz.py."""
    sec = seccion(md_txt, n)
    if sec is None:
        return False
    tit = titulo(md_txt, n)
    if not (re.search(r"\(sin voz", tit, re.I) or re.search(r"\bMUDO\b", tit)):
        return False
    return not [ln for ln in re.findall(r"^`\[[^\]]+\]`.*$", sec, re.M) if not CARTEL_SOLO.match(ln.strip())]


def ref_de(sec):
    m = re.search(r"^REFERENCIA:\s*(G\d+)", sec or "", re.M)
    return m.group(1) if m else None


def musica_de_ref(T, musica, gn):
    """Pista de la referencia `gn` (ruta relativa a MUSIC/): `<T>-<Gn>-sin-aroll.wav` si existe (sin la voz de la
    referencia), si no `referencias[Gn].archivo` de `_musica.json`. None si no hay (o no existe el archivo)."""
    if not gn:
        return None, ""
    from comun import musica_ref_pendiente as MRP   # 16-11: ref PARCIAL → "" = sin música de fondo (Leandro, H77)
    r = (musica.get("referencias") or {}).get(gn)
    if r and MRP.pista_de_ref(r) == "":
        return "", (f"{gn} tiene música sólo en {r.get('fraccion_con_musica')} de sus tramos (PARCIAL) → SIN música "
                    "de fondo (Leandro 16-11)")
    sin = EDIC / "MUSIC" / "referencias" / f"{Path(T).name}-{gn}-sin-aroll.wav"
    if sin.exists():
        return f"referencias/{sin.name}", f"pista de {gn} SIN la voz de la referencia (`-sin-aroll.wav`)"
    arch = ((musica.get("referencias") or {}).get(gn) or {}).get("archivo")
    if arch and (EDIC / "MUSIC" / arch).exists():
        return arch, f"la de {gn} (`_musica.json` referencias[{gn}].archivo; la línea `REFERENCIA:` manda sobre `piezas`)"
    return None, ""


def es_vo(tdir, p, cr):
    return (tdir / p / "storyboard.json").exists() or bool(re.search(r"VO sobre b-roll|VO SOBRE B-ROLL",
                                                                    json.dumps(cr, ensure_ascii=False)))


def n_broll(tdir, p, n, todos):
    br = [b for b in todos if b.get("id", "").startswith(f"c{n}-") or f"c{n} " in b.get("para", "")]
    if br:
        return len(br), "spec"
    job = leer(tdir / p / "edit" / "job.json")
    if job.get("inserts") is not None:
        return len(job["inserts"]), "edit/job.json"
    return 0, "ninguno en spec ni job"


def musica_propuesta(T):
    """Corre elegir_musica.py (propone, no escribe) -> {pieza: (pista, tono)}."""
    try:
        r = subprocess.run([PY, str(EDIC / "scripts" / "musica" / "elegir_musica.py"), T, "--todas"],
                           capture_output=True, text=True, encoding="utf-8", timeout=300, cwd=str(EDIC))
    except Exception as ex:  # noqa: BLE001
        print(f"   ⚠ elegir_musica.py no corrió ({ex})")
        return {}
    out = {}
    for ln in r.stdout.splitlines():
        m = re.match(r"^(\S+)\s+(\w+)\s+(\w+)\s+(.+?\.(?:WAV|wav|mp3|MP3))\s+(-?[\d.]+)", ln)
        if m:
            out[m.group(1)] = (m.group(4).strip(), m.group(2))
    return out


def asegurar_cola(tdir):
    """18-11 (sesión corta, Leandro «si a todo»): la tanda tiene su `_SIGUIENTE-SESION.md` desde el prellenado (H74-H77
    no la tenían: el relevo a un chat nuevo no tenía qué leer). `cola_actualizar.py <tdir> --crear` la crea si falta y
    actualiza sus filas; nunca frena el prellenado (forma copiada de `musica_propuesta`)."""
    try:
        r = subprocess.run([PY, str(EDIC / "scripts" / "estado" / "cola_actualizar.py"), str(tdir), "--crear"],
                           capture_output=True, text=True, encoding="utf-8", timeout=120, cwd=str(EDIC))
        ult = [ln for ln in (r.stdout or "").splitlines() if ln.strip()]
        print(f"   cola: {ult[-1][:160] if ult else '(sin salida)'}" + (f" (rc {r.returncode})" if r.returncode else ""))
    except Exception as ex:  # noqa: BLE001
        print(f"   ⚠ cola_actualizar.py --crear no corrió ({ex})")


def calcular(T, tdir, ecfg, piezas, sin_musica, prop_cache):
    """-> (agrega {pieza: {clave: (valor, por qué)}}, avisos)."""
    d = ecfg.setdefault("_default", {})
    sj, todos = spec_de(T)
    crs = sj.get("creativos") or {}
    musica = leer(tdir / "_referencias" / "_musica.json")
    agrega, avisos = {}, []
    if str(EDIC / "scripts") not in sys.path:
        sys.path.insert(0, str(EDIC / "scripts"))
    from comun import cartel_obligatorio as CO   # 12-11: la línea del cartel obligatorio (también la usa la ficha)
    from comun import musica_ref_pendiente as MRP  # 14-11: refs sin medir → el aviso sale ACÁ (también lo usa editar)
    from comun import costura as COS               # 16-11: réplica de una ref PAUSADA → `pausas_ref` (el aparte de su ref)
    ref_pend, falta_medir = bool(MRP.sin_medir(tdir)), []
    # guion a _default si falta
    if not d.get("guion"):
        g = guion_candidato(T, num(piezas[0])) if piezas else None
        if g:
            agrega.setdefault("_default", {})["guion"] = (g, "el .md de la tanda con las secciones `## n ·`")
    # lo que ya usa la tanda (para alternar), en orden de pieza
    usados_caja = [ecfg[p].get("karaoke_caja") for p in piezas if isinstance(ecfg.get(p), dict) and ecfg[p].get("karaoke_caja")]
    usados_kar = [str(ecfg[p].get("estilo")) for p in piezas if isinstance(ecfg.get(p), dict) and ecfg[p].get("karaoke")]
    for p in piezas:
        e = ecfg.get(p, {}) if isinstance(ecfg.get(p), dict) else {}
        n = e.get("n", num(p))
        cr = crs.get(str(n), {})
        add = {}
        if "n" not in e:
            add["n"] = (n, "número de la carpeta")
        gmd = e.get("guion") or d.get("guion") or (agrega.get("_default", {}).get("guion") or (None,))[0]
        sec = seccion((EDIC / gmd).read_text(encoding="utf-8"), n) if gmd and (EDIC / gmd).exists() else None
        if gmd and sec is None and not e.get("sin_voz"):
            g2 = guion_candidato(T, n)
            if g2 and g2 != gmd:
                add["guion"] = (g2, f"`{gmd}` no tiene `## {n} ·`")
                sec = seccion((EDIC / g2).read_text(encoding="utf-8"), n)
        # pieza SIN VOZ (05-10): patrón de R70 ad1; sin estilo/karaoke/cartel
        md_g = None
        if gmd and (EDIC / gmd).exists():
            md_g = (EDIC / (add.get("guion", (gmd,))[0])).read_text(encoding="utf-8")
        sv = bool(e.get("sin_voz"))
        if not sv and md_g and es_sin_voz(md_g, n):
            sv = True
            add["sin_voz"] = (True, "título «(sin voz»/«MUDO» y ningún bloque `[ETIQUETA]` hablado (sólo carteles «…»)")
            add["pieza"] = (p, "patrón sin voz")
            add["cartel_auto"] = (False, "sin voz: no hay cartel de hook automático")
            gref = ref_de(sec)
            add["_formato"] = (f"SLIDESHOW SIN VOZ (replica {gref or '?'}): scripts/componer/slideshow_sin_voz.py con {p}/slideshow.json. Correccion de textos: --solo texto.", "patrón R70 ad1")
        e = dict(e, sin_voz=True) if sv else e
        # música
        if "music" not in e:
            gref = ref_de(sec)
            mref, porque = musica_de_ref(T, musica, gref)
            if mref is None and not gref:   # sin línea REFERENCIA: -> mapa viejo por pieza
                pz = MRP.piezas_musica(musica)   # 16-11: ref PARCIAL → "" (sin música de fondo), no su pista entera
                mref = pz.get(p, pz.get(f"ad{num(p)}"))
                porque = ("la de SU referencia sin voz (`_musica.json` piezas)" if mref else
                          "SU referencia tiene música PARCIAL → SIN música de fondo (Leandro 16-11)")
            if mref == "":
                add["music"] = ("", porque)
            elif mref:
                add["music"] = (mref, porque + " (Leandro 30-09)")
            elif ref_pend:
                # 14-11 (revisión real B.7): con referencias SIN MEDIR no se elige del montón a ciegas — la "music"
                # escrita gana para siempre y la de SU referencia no entraría nunca. Se avisa UNA vez (abajo).
                falta_medir.append(p)
            elif not sin_musica and not e.get("sin_voz"):
                if "m" not in prop_cache:
                    prop_cache["m"] = musica_propuesta(T)
                prop_mus = prop_cache["m"]
                if p in prop_mus:
                    add["music"] = ("monton/" + prop_mus[p][0], f"ref sin música → elegir_musica.py (tono {prop_mus[p][1]})")
                else:
                    avisos.append(f"{p}: sin música → `python scripts/musica/elegir_musica.py {T}` (declarar `tono` en la pieza)")
        # estilo de subtítulo por regla
        if not e.get("sin_voz"):
            vo = es_vo(tdir, p, cr)
            nb, fuente = n_broll(tdir, p, n, todos)
            if vo or nb > 4:
                regla = ("montserrat2", None, "VO sobre b-roll" if vo else f"{nb} b-rolls ({fuente}) > 4")
            elif nb >= 1:
                regla = ("5", "kbold", f"{nb} b-rolls ({fuente}) ≤ 4 → kbold")
            else:
                regla = ("karaoke", None, "sin b-roll → karaoke")
            if "estilo" not in e:
                if regla[0] == "5":
                    c = next((x for x in KBOLD if x not in usados_caja), KBOLD[len(usados_caja) % len(KBOLD)])
                    usados_caja.append(c)
                    add["estilo"] = ("5", regla[2])
                    add["karaoke_caja"] = (c, "alterna con la tanda (confirmar contraste en `qa_contraste_render`)")
                elif regla[0] == "karaoke":
                    k = KARAOKE[len(usados_kar) % 2]
                    usados_kar.append(k)
                    add["estilo"] = (k, regla[2] + (" naranja" if k == "2" else " amarillo") + " (alterna)")
                    add["karaoke"] = (True, "sin b-roll")
                elif d.get("estilo") != "montserrat2":
                    add["estilo"] = ("montserrat2", regla[2])
            else:
                est = str(e["estilo"])
                esperado = {"montserrat2": {"montserrat2", "poppins", "inter", "montserrat", "ugc-dinamico", "robles"},
                            "5": {"5"}, "karaoke": {"1", "2", "3"}}[regla[0]]
                if est == "caja":
                    avisos.append(f"{p}: `\"estilo\": \"{est}\"` lleva FONDO detrás del sub — prohibido desde 11-11 "
                                  "(Leandro); subs.py lo fuerza a montserrat2: cambialo en `_edicion.json`")
                elif est not in esperado:
                    avisos.append(f"{p}: `\"estilo\": \"{est}\"` ya escrito y la regla dice {regla[0]} ({regla[2]}) — NO se pisa"
                                  + (" (estilo de la referencia: la regla 03-10 noche pide el ESTÁNDAR de la casa)" if est not in ESTILOS_CASA else ""))
        # cartel = TEXTO HOOK verbatim
        comp = leer(tdir / p / "edit" / "compose.json")
        if comp.get("carteles"):
            pass   # pieza con PIP (marco_pip): el cartel vive en `edit/compose.json` y `cartel_auto` lo lee de ahí (R68-ad5)
        elif sec is not None and not e.get("sin_voz"):
            hook = re.search(r"TEXTO HOOK[^:]*:\s*(.+)", sec)
            if hook and "cartel" not in e:
                add["cartel"] = (hook.group(1).strip(), "TEXTO HOOK del guión, verbatim")
                add["cartel_auto"] = (True, "cartel_auto.py mide tamaño y espacio dentro de editar.py")
            elif hook and "cartel_auto" not in e and not e.get("cartel_opts") and "cartel" in e:
                add["cartel_auto"] = (True, "hay cartel sin `cartel_opts`")
            elif hook and e.get("cartel") and isinstance(e["cartel"], str) and e["cartel"].strip() != hook.group(1).strip():
                avisos.append(f"{p}: el `cartel` escrito NO es el TEXTO HOOK verbatim («{hook.group(1).strip()[:60]}») — no se pisa")
            elif not hook and not CO.escrito(ecfg, p):
                # 12-11: cartel en TODOS los videos (§ 29-10 20:2x); sin texto en el guión lo escribe el coordinador
                avisos.append(f"{p}: ⛔ {CO.FALTA}" + (f" (tipo ya decidido: {CO.tipo(ecfg, p)})" if CO.tipo(ecfg, p) else
                              " y su tipo en `_diversificacion.carteles`"))
        # 16-11 (Leandro, H77 ad6): RÉPLICA de una ref PAUSADA → el punto y aparte dura la pausa de SU ref
        # (`comun/costura.py`: el mismo valor que leen build.py, aire_bloques, build_av, cortar_entregable y la ficha).
        if "pausas_ref" not in e and not e.get("sin_voz"):
            pr = COS.pausas_ref_pieza(tdir, p)
            if pr:
                add["pausas_ref"] = (pr, f"ref {pr['ref']} PAUSADA ({pr.get('pausas_por_min')} pausas/min): punto y aparte "
                                         f"{pr['aparte_s']:.2f} s en vez de 0,185 · coma 0,080 (Leandro 16-11)")
        if add:
            agrega[p] = add
    if falta_medir:
        avisos.append("⛔ " + MRP.linea(tdir, falta_medir) + " → después volver a correr este prellenado")
    # ⛔⛔ 02-11 (Leandro): letra A del TEXTO DINÁMICO (= eventual) — UNA por video, sin repetir en la renovada, determinista;
    # la aplica texto_pantalla.py sola. Pieza ya editada (edit/final.mp4) → sin A (sigue con su letra de antes).
    if str(EDIC / "scripts" / "comun") not in sys.path:
        sys.path.append(str(EDIC / "scripts" / "comun"))
    import eventual_tipografia as ET
    a_add, a_av = ET.asignar(ecfg, piezas, tdir.name, tdir)
    for p, (arch, por) in a_add.items():
        agrega.setdefault(p, {})[ET.CLAVE] = (arch, f"letra A del texto dinámico: {por}")
    ed = [x.split(":")[0] for x in a_av if "ya editada" in x]
    if ed:
        avisos.append(f"{', '.join(ed)}: ya editada(s) → sin `{ET.CLAVE}` (sus textos dinámicos siguen con la letra de antes)")
    avisos += [x for x in a_av if "ya editada" not in x]
    return agrega, avisos


CLAVES_CMP = ("n", "guion", "music", "estilo", "karaoke", "karaoke_caja", "cartel", "cartel_auto")


def comparar(T, tdir, ecfg, piezas, sin_musica, prop_cache):
    """Deriva cada pieza COMO SI estuviera vacía y la compara con lo escrito a mano."""
    vacio = {"_default": {k: v for k, v in (ecfg.get("_default") or {}).items() if k == "guion"}}
    for p in piezas:
        e = ecfg.get(p) or {}
        vacio[p] = {k: e[k] for k in ("sin_voz",) if k in e}
    der, _ = calcular(T, tdir, vacio, piezas, sin_musica, prop_cache)
    iguales = total = nuevos = 0
    print(f"# COMPARAR {T}: derivado (pieza vacía) vs `_edicion.json` real")
    for p in piezas:
        real = dict(ecfg.get("_default") or {}, **(ecfg.get(p) or {}))
        dp = der.get(p, {})
        efectivo = dict(vacio["_default"], **{k: v[0] for k, v in dp.items()})   # lo heredado de _default cuenta
        filas = []
        for k in CLAVES_CMP:
            if k not in dp and k not in (ecfg.get(p) or {}):
                continue
            if k == "cartel_auto" and k not in (ecfg.get(p) or {}):
                nuevos += 1          # clave nueva del 04-10: las piezas de R68 son anteriores
                continue
            v_d = efectivo.get(k)
            v_r = real.get(k)
            if k == "cartel" and isinstance(v_r, list):
                v_r = " ".join(x.get("texto", "") for x in v_r)
            total += 1
            ok = v_d == v_r or (k == "estilo" and str(v_d) == str(v_r))
            iguales += ok
            if not ok:
                filas.append(f"{k}: derivado {json.dumps(v_d, ensure_ascii=False)[:60]} · real {json.dumps(v_r, ensure_ascii=False)[:60]}")
        print(f"- {p}: " + ("IGUAL" if not filas else " | ".join(filas)))
    print(f"= {iguales}/{total} claves iguales" + (f" · `cartel_auto` nuevo en {nuevos} pieza(s) (no existía al editarlas)" if nuevos else ""))


def main():
    ap = argparse.ArgumentParser(description="prellena _edicion.json (crea `_default` si el archivo no existe)")
    ap.add_argument("tanda")
    ap.add_argument("--seco", action="store_true")
    ap.add_argument("--piezas")
    ap.add_argument("--sin-musica", action="store_true", help="no correr elegir_musica.py")
    ap.add_argument("--comparar", action="store_true", help="derivar cada pieza como vacía y comparar con lo escrito (no escribe)")
    a = ap.parse_args()
    T = a.tanda
    tdir = Path(T) if Path(T).is_absolute() else _dlx(T, True)
    dst = tdir / "_edicion.json"
    ecfg = leer(dst)
    creado = False
    if not dst.exists():
        g = EDIC / "guiones" / tdir.name
        md = next((m.relative_to(EDIC).as_posix() for m in sorted(g.glob("*.md"))
                   if re.search(r"^# PARTE 1", m.read_text(encoding="utf-8"), re.M)), None) if g.exists() else None
        ecfg = {"_default": {**({"guion": md} if md else {}), "estilo": "montserrat2", "fx": "--every 0 --solo-apertura"}}
        creado = True
        print(f"(no existía {dst.name}: se crea con _default = {json.dumps(ecfg['_default'], ensure_ascii=False)})")
    piezas = sorted({x.name for x in tdir.iterdir() if x.is_dir() and re.fullmatch(r"(ad|c)\d+", x.name)}
                    | {k for k in ecfg if not k.startswith("_") and isinstance(ecfg[k], dict)}, key=lambda p: (num(p), p))
    if a.piezas:
        piezas = [p for p in piezas if p in a.piezas.split(",")]
    cache = {}
    if a.comparar:
        comparar(T, tdir, json.loads(json.dumps(ecfg)), piezas, a.sin_musica, cache)
        return 0
    agrega, avisos = calcular(T, tdir, ecfg, piezas, a.sin_musica, cache)
    # informe
    print(f"# prellenar_edicion {T} — {len(piezas)} piezas · {sum(len(v) for v in agrega.values())} claves a agregar")
    for p, add in agrega.items():
        print(f"- {p}: " + " · ".join(f"+{k}={json.dumps(v[0], ensure_ascii=False)[:70]} ({v[1]})" for k, v in add.items()))
    for p in piezas:
        if p not in agrega:
            print(f"- {p}: nada que agregar")
    for x in avisos:
        print(f"  ⚠ {x}")
    if a.seco:
        print("(--seco: no se escribe nada)")
        return 0
    asegurar_cola(tdir)            # 18-11: la cola existe desde el prellenado (relevo a sesión nueva)
    if not agrega and not creado:
        return 0
    if dst.exists():
        bk = tdir / "_backup"
        bk.mkdir(exist_ok=True)
        shutil.copy2(dst, bk / f"_edicion.{time.strftime('%m%d-%H%M%S')}.json")
    for p, add in agrega.items():
        tgt = ecfg.setdefault(p, {})
        for k, v in add.items():
            tgt.setdefault(k, v[0])
    dst.write_text(json.dumps(ecfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"OK -> {dst} (backup en {tdir / '_backup'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
