# -*- coding: utf-8 -*-
"""cola_actualizar.py — la fila de cada pieza en `<T>/_SIGUIENTE-SESION.md`, reescrita desde el DISCO (sin tokens).

    python scripts/estado/cola_actualizar.py R68 --seco      muestra el cambio (diff) y no escribe nada
    python scripts/estado/cola_actualizar.py R68             reescribe la cola + manda lo viejo al _HISTORIAL.md
    python scripts/estado/cola_actualizar.py H77 --crear     si la tanda no tiene cola, la CREA (esqueleto) y la llena

18-11 (sesión corta, Leandro «si a todo»): `--crear` = la tanda tiene su cola DESDE EL PRINCIPIO (H74-H77 no la
tenían y el relevo a un chat nuevo no tenía qué leer). Esqueleto (forma copiada de `Downloads/H6/_SIGUIENTE-SESION.md`):
1.ª línea = el prompt del chat nuevo «Leé Downloads/<T>/_SIGUIENTE-SESION.md y hacé la próxima tarea pendiente.»
(lo usan `relevo_chat.primera_linea`, `chat_inactivo.py` y `candados.py`), la línea «el próximo es «<T> · chat 1»»
(`nombre_chat.py`) y la tabla `| # | tarea | estado |` con una fila `adN editar` por pieza de `estado_reno`; después
sigue la actualización normal. Con cola propia o compartida (FOUNDER) no crea nada; sin la carpeta de la tanda, rc 2.
Lo llaman `prellenar_edicion.py` (al prellenar) y `.claude/hooks/candados.py` (relevo). `ruta_cola(T)` = qué cola usa T.

⛔ POR QUÉ (04-10, medido en R68): ~20 M tokens se fueron en escribir a mano la cola y el `_HISTORIAL.md` al
terminar cada pieza (leer la cola, redactar la fila ✅, mover el detalle). Lo que la fila dice ya está en el
disco: `estado_reno.py <T> --json` (entregable, duración, cierre, aceptados, próximo) + `<pieza>/_INFORME.json`
del agente `editor` (veredicto, coherencia, pendiente de Leandro, tiempo).

QUÉ HACE
  · Fila de pieza = la fila de la tabla «| # | tarea | estado |» cuya TAREA nombra la pieza en sus 3 primeras
    palabras (`c3 …`, `Editar c1 …`, `ad3 …`; c<N> ≡ ad<N>). Filas generales (guión, generar clips, banco) no se tocan.
  · ✅ entregada → `| # | <tarea corta> | ✅ <fecha> `FINAL CLAUDE/<T>-<p>.mp4` <dur> s · cierre … · (auto) |`
    (tarea corta = hasta el primer « (», «: », « — » o «; »; el detalle de la tarea ya no hace falta).
  · ⏳ no entregada → la TAREA queda entera (es la instrucción de la próxima sesión) y el estado pasa a
    `⏳ <fase> · falta … · próximo: `<comando>` (auto)`.
  · Lo que se reemplaza (fila escrita a mano) va al FINAL de `_HISTORIAL.md` con fecha. Una fila que ya era
    `(auto)` se reescribe sin archivar (se deriva del disco). `PENDIENTE`/estados cortos tampoco se archivan.
  · 05-10: pieza ENTREGADA sin fila → se AGREGA una fila de una línea (`| <k>-adN | adN = cN | ✅ … (auto) |`) debajo de la
    última fila `<k>-adN` (respeta `--seco`). `--cola <archivo>` (sólo con `--seco`) prueba contra otra cola.
  · Tope 8.000 caracteres: si la cola queda más larga, avisa (no recorta lo de arriba: eso lo decide quien coordina).
Sale 0 (también con aviso de tope) · 2 si falta la tanda / la cola / estado_reno falla.
"""
import difflib
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
TOPE = 8000
AUTO = "(auto)"
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def _carpeta_cola(T):
    """19-10 (imprevisto): `cola_actualizar.py H40` / `FOUNDER-CUERPO-FINDEANO` buscaba `Downloads/<T>/` y no `Downloads/FOUNDER/...`
    (y `Downloads/H39/` suelta —clips— le ganaba a la tanda). Devuelve la carpeta que TIENE `_SIGUIENTE-SESION.md`: ruta, el
    resolvedor de la casa, y como último recurso `Downloads/FOUNDER/` por nombre exacto o parcial (`H40` -> `FOUNDER-H40-*`)."""
    if Path(T).is_absolute():
        return Path(T)
    cands = []
    try:
        cands.append(_dlx(T))
    except Exception:  # noqa: BLE001
        pass
    cands.append(DL / T)
    fo = DL / "FOUNDER"
    if fo.is_dir():
        cands.append(fo / T)
        cands += sorted(d for d in fo.iterdir() if d.is_dir() and not re.search(r"-(CRUDOS|10S)$", d.name, re.I)
                        and (d.name.upper().startswith(f"FOUNDER-{T.upper()}") or d.name.upper() == T.upper()
                             or d.name.upper().startswith(T.upper() + "-")))
    for c in cands:
        if (c / "_SIGUIENTE-SESION.md").exists():
            return c
    return cands[0] if cands else DL / T


def _cola_compartida(T, td):
    """`Downloads/FOUNDER/*/_SIGUIENTE-SESION.md` (no la de la propia tanda) cuyo texto nombra la tanda; None si no hay."""
    fo = DL / "FOUNDER"
    nombres = {str(td.name).lower(), Path(str(T)).name.lower()} - {""}
    if not fo.is_dir():
        return None
    for d in sorted(fo.iterdir()):
        q = d / "_SIGUIENTE-SESION.md"
        if d.is_dir() and d.resolve() != Path(td).resolve() and q.is_file():
            try:
                txt = q.read_text(encoding="utf-8", errors="ignore").lower()
            except OSError:
                continue
            if any(re.search(rf"(?<![\w-]){re.escape(n)}(?![\w-])", txt) for n in nombres):
                return q
    return None


def ruta_cola(T):
    """18-11: la `_SIGUIENTE-SESION.md` que usa la tanda: la propia (aunque todavía no exista) o, si no hay propia, la
    compartida de `Downloads/FOUNDER/` que la nombra."""
    td = _carpeta_cola(T)
    propia = td / "_SIGUIENTE-SESION.md"
    return propia if propia.exists() else (_cola_compartida(T, td) or propia)


def esqueleto(td, piezas):
    """18-11: el texto de una cola nueva (forma de `Downloads/H6/_SIGUIENTE-SESION.md` + la tabla que esta herramienta lee)."""
    try:
        rel = "Downloads/" + Path(td).resolve().relative_to(DL.resolve()).as_posix()
    except ValueError:
        rel = Path(td).resolve().as_posix()
    filas = [f"| {i} | {p} editar | PENDIENTE |" for i, p in enumerate(piezas, 1)]
    return "\n".join([f"Leé {rel}/_SIGUIENTE-SESION.md y hacé la próxima tarea pendiente.", "",
                      f"# {Path(td).name} — cola", "",
                      f"Creada sola el {datetime.now():%d-%m %H:%M} (`cola_actualizar.py --crear`; 18-11: una tanda por "
                      f"sesión, cada edición en SESIÓN NUEVA). Chats: el próximo es «{Path(td).name} · chat 1»", "",
                      "| # | tarea | estado |", "|---|---|---|", *filas, ""])


def num(s):
    """68.4 -> «68,4» · 37.17 -> «37,17» (no inventa decimales que la medida no trae)."""
    if not isinstance(s, (int, float)):
        return "?"
    t = f"{s:.2f}".rstrip("0")
    return (t + "0" if t.endswith(".") else t).replace(".", ",")


def estado(T):
    r = subprocess.run([sys.executable, str(EDIC / "scripts" / "estado" / "estado_reno.py"), T, "--json"],
                       capture_output=True, text=True, encoding="utf-8", cwd=str(EDIC))
    try:
        return json.loads(r.stdout)
    except Exception:  # noqa: BLE001
        print(f"!! estado_reno.py {T} --json no devolvió JSON:\n{(r.stdout + r.stderr)[-600:]}")
        sys.exit(2)


def pieza_de_tarea(tarea, piezas):
    """Nombre de la pieza que la TAREA nombra en sus 3 primeras palabras (c3 ≡ ad3), o None."""
    prim = " ".join(re.sub(r"[`*]", "", tarea).split()[:3])
    # (?<!/)…(?!/): «c5/c6» nombra VARIAS piezas, no es la fila de una (05-10: la fila `5b` de R71 «(ya editadas
    # c5/c6…» se tomaba como la de ad5 y se reescribía)
    m = re.search(r"(?<!/)\b(?:c|ad)(\d+)\b(?!/)", prim, re.I)
    if not m:
        return next((p for p in piezas if re.search(rf"\b{re.escape(p)}\b", prim)), None)
    n = m.group(1)
    return next((p for p in piezas if re.fullmatch(rf"(?:c|ad){n}", p, re.I)), None) or \
        next((p for p in piezas if re.sub(r"\D", "", p) == n), None)


def tarea_corta(t):
    cortes = [i for i in (t.find(" ("), t.find(": "), t.find(" — "), t.find("; ")) if i > 0]
    c = t[:min(cortes)] if cortes else t
    return c if len(c) <= 60 else c[:58].rsplit(" ", 1)[0] + "…"


def linea_estado(T, r):
    inf = r.get("informe") or {}
    if r.get("entregable") and not str(r.get("fase", "")).endswith("CON ROJO") \
            and r.get("fase") not in ("FINAL EN ROJO", "SIN CIERRE"):
        nombre = Path(inf.get("entregable") or r["entregable"]).name
        dur = inf.get("duracion_s") or r.get("duracion_s")
        partes = [f"✅ {r.get('fecha') or inf.get('fecha') or ''} `FINAL CLAUDE/{nombre}` {num(dur)} s".replace("  ", " ")]
        ver = str(inf.get("veredicto_cierre") or ((r.get("cierre") or {}).get("veredicto")) or "")
        acept = sorted(set((r.get("aceptados") or []) + list(inf.get("rojos_aceptados") or [])))
        partes.append("cierre " + (ver or "sin log") + (f" (aceptado: {', '.join(acept)})" if acept else ""))
        if inf.get("coherencia"):
            partes.append(f"coherencia {str(inf['coherencia'])[:60]}")
        if inf.get("tiempo"):
            partes.append(f"⏱ {str(inf['tiempo'])[:20]}")
        pend = [str(x) for x in (inf.get("pendiente_leandro") or []) if str(x).strip()]
        if pend:
            partes.append("a ver por Leandro: " + "; ".join(pend)[:160])
        if r.get("falta"):
            partes.append("falta: " + ", ".join(r["falta"])[:80])
        return " · ".join(partes) + f" {AUTO}", True
    partes = [f"⏳ {r.get('fase') or '?'}"]
    rojos = (r.get("cierre") or {}).get("rojos") or []
    if rojos:
        partes.append("ROJO " + ", ".join(rojos)[:80])
    if r.get("falta"):
        partes.append("falta: " + ", ".join(r["falta"])[:100])
    if r.get("proximo") and r["proximo"] != "—":
        partes.append(f"próximo: `{r['proximo']}`")
    return " · ".join(partes) + f" {AUTO}", False


def celdas(linea):
    """'| a | b | c... |' -> [a, b, c] (lo que sobre de '|' queda en la última celda)."""
    s = linea.rstrip("\r\n").strip()
    if not (s.startswith("|") and s.endswith("|")):
        return None
    p = [x.strip() for x in s[1:-1].split("|")]
    if len(p) < 3:
        return None
    return [p[0], p[1], " | ".join(p[2:])]


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    seco = "--seco" in argv
    crear = "--crear" in argv
    otra =argv[argv.index("--cola") + 1] if "--cola" in argv and argv.index("--cola") + 1 < len(argv) else None  # prueba: leer otra cola
    T = [a for a in argv if not a.startswith("-") and a != otra][0]
    td = _carpeta_cola(T)
    cola, hist = (Path(otra) if otra else td / "_SIGUIENTE-SESION.md"), td / "_HISTORIAL.md"
    if otra and not seco:
        print("!! --cola sólo con --seco (no pisa otra cola)")
        return 2
    compartida, est, recien = False, None, False
    if not cola.exists() and not otra:
        # 28-10 (H66): los proyectos FOUNDER de una renovada comparten UNA cola (`FOUNDER/FOUNDER-H66-H69/`) → rc 2 en cada
        # pieza. Se busca la cola que NOMBRA a la tanda; ahí sólo se tocan las filas cuya TAREA nombra la tanda (las piezas
        # adN se repiten entre proyectos) y no se agregan filas. Sin ninguna cola → rc 0 (18-11: con --crear, la crea).
        comp = _cola_compartida(T, td)
        if not comp and crear:
            if not td.is_dir():
                print(f"!! --crear: no existe la carpeta de la tanda ({td}); no se inventa")
                return 2
            est = estado(T if Path(T).is_absolute() else td.name)
            piezas = [r["pieza"] for r in est.get("piezas", [])]
            if seco:
                print(f"(seco) crearía {cola} con {len(piezas)} fila(s): {', '.join(piezas)}")
                return 0
            cola.write_bytes(esqueleto(td, piezas).encode("utf-8"))
            recien = True                 # sus filas «PENDIENTE» no van al _HISTORIAL.md
            print(f"{td.name}: cola CREADA {cola} ({len(piezas)} fila(s); la 1.ª línea es el prompt del chat nuevo)")
        elif not comp:
            print(f"{td.name}: sin cola propia (ni una cola compartida de Downloads/FOUNDER/ que la nombre) — nada que actualizar")
            return 0
        else:
            cola, hist, compartida = comp, comp.parent / "_HISTORIAL.md", True
            print(f"(cola compartida: {comp.parent.name}/_SIGUIENTE-SESION.md nombra a {td.name}; sólo filas que nombran la tanda)")
    if not cola.exists():
        print(f"!! no existe {cola}")
        return 2
    est = est or estado(T if Path(T).is_absolute() else td.name)   # 19-10: el nombre REAL de la carpeta (H40 -> FOUNDER-H40-TAPA-VS-BAJA)
    por_pieza = {r["pieza"]: r for r in est.get("piezas", [])}
    txt = cola.read_bytes().decode("utf-8")
    lineas = txt.splitlines(keepends=True)
    en_tabla, vistas, archivo, cambios = False, set(), [], 0
    nuevas = []
    for ln in lineas:
        c = celdas(ln)
        if c and c[0] == "#" and c[1].lower().startswith("tarea"):
            en_tabla = True
            nuevas.append(ln); continue
        if not c:
            en_tabla = False if ln.strip() == "" or ln.startswith("#") else en_tabla
            nuevas.append(ln); continue
        if not en_tabla or set(c[0]) <= {"-", ":"} or (compartida and td.name.lower() not in c[1].lower()):
            nuevas.append(ln); continue
        p = pieza_de_tarea(c[1], list(por_pieza))
        if not p or p in vistas:
            if p:
                print(f"  ~ fila #{c[0]} también nombra {p}: queda como está")
            nuevas.append(ln); continue
        vistas.add(p)
        est_nuevo, ok = linea_estado(T, por_pieza[p])
        tarea = tarea_corta(c[1]) if ok else c[1]
        eol = ln[len(ln.rstrip("\r\n")):]
        fila = f"| {c[0]} | {tarea} | {est_nuevo} |{eol}"
        if fila.rstrip() == ln.rstrip():
            nuevas.append(ln); continue
        cambios += 1
        viejo_auto = c[2].endswith(AUTO)
        if not viejo_auto and not recien and (ok or len(c[2]) >= 40):
            archivo.append(f"- **fila #{c[0]} · {p}** (antes): {ln.strip()}")
        nuevas.append(fila)
    sin_fila = [p for p in por_pieza if p not in vistas]
    # 05-10 (R70/R71): las piezas ENTREGADAS sin fila se AGREGAN (una línea, formato de `7-ad1`) debajo de la última
    # fila `<k>-adN` de la tabla; antes sólo se avisaba y el coordinador las escribía a mano.
    agregadas = []
    pendientes = sorted((p for p in sin_fila if linea_estado(T, por_pieza[p])[1]), key=lambda p: (int(re.sub(r"\D", "", p) or 0), p))
    if compartida:   # en la cola compartida no se agregan filas: se muestra la línea de estado de cada pieza
        for p in sorted(por_pieza):
            print(f"   {td.name} {p}: {linea_estado(T, por_pieza[p])[0]}")
        pendientes = []
    if pendientes:
        pos, pref = None, None
        for i, ln in enumerate(nuevas):
            c = celdas(ln)
            m = re.fullmatch(r"(.+?)-(?:ad|c)\d+", c[0]) if c else None
            if m:
                pos, pref = i, m.group(1)
        if pos is None:   # sin filas `k-adN`: debajo de la última fila de la tabla de tareas
            ult = None
            for i, ln in enumerate(nuevas):
                c = celdas(ln)
                if c and not (set(c[0]) <= {"-", ":"}) and c[0] != "#":
                    ult = i
                elif c is None and ult is not None and ln.strip() == "":
                    break
            pos, pref = ult, "7"
        if pos is not None:
            eol = nuevas[pos][len(nuevas[pos].rstrip("\r\n")):] or "\n"
            ins = []
            for p in pendientes:
                n = re.sub(r"\D", "", p)
                est_nuevo, _ = linea_estado(T, por_pieza[p])
                ins.append(f"| {pref}-{p} | {p} = c{n} | {est_nuevo} |{eol}")
                agregadas.append(p)
            nuevas[pos + 1:pos + 1] = ins
            sin_fila = [p for p in sin_fila if p not in agregadas]
            cambios += len(ins)
    nuevo = "".join(nuevas)
    ahora = datetime.now()
    bloque = ""
    if archivo:
        bloque = (f"\n\n## {ahora:%Y-%m-%d %H:%M} · cola_actualizar — filas de la cola reemplazadas por su línea ✅/⏳\n\n"
                  + "\n".join(archivo) + "\n")
    print(f"{td.name}: {cambios} fila(s) cambian · {len(archivo)} al _HISTORIAL.md · cola {len(txt)} → {len(nuevo)} caracteres"
          + (f" · {len(agregadas)} fila(s) AGREGADAS (entregadas sin fila): {', '.join(agregadas)}" if agregadas else "")
          + (f" · piezas sin fila en la cola (no entregadas, no se agregan): {', '.join(sin_fila)}" if sin_fila else ""))
    if len(nuevo) > TOPE:
        print(f"⚠ la cola queda en {len(nuevo)} caracteres (tope {TOPE:,}".replace(",", ".")
              + "): pasar al _HISTORIAL.md las notas de arriba que ya no deciden nada")
    if seco:
        for d in difflib.unified_diff(txt.splitlines(), nuevo.splitlines(), lineterm="", n=0):
            if d.startswith(("---", "+++", "@@")):
                continue
            print(d if d.startswith("+") or len(d) <= 140 else d[:139] + "…")
        if bloque:
            print(f"(seco) _HISTORIAL.md recibiría +{len(bloque)} caracteres al final ({len(archivo)} fila(s) viejas)")
        return 0
    if cambios:
        cola.write_bytes(nuevo.encode("utf-8"))
    if bloque:
        h = hist.read_bytes().decode("utf-8") if hist.exists() else f"# {td.name} — HISTORIAL\n"
        hist.write_bytes((h.rstrip("\r\n") + bloque).encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
