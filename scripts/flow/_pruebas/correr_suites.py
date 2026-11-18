"""correr_suites.py (26-10) — corre TODAS las pruebas de Cola Flow v2 contra el vivo o una COPIA y resume en pocas líneas.
Sin Chrome ni Flow. 0 tokens. Las 6 suites corren a la vez (≈ 2·J + 4 procesos node/python, ≈ 150-250 MB c/u).

  python -I -X utf8 scripts/flow/_pruebas/correr_suites.py [--raiz <carpeta que tiene scripts/flow>] [--rev2c <carpeta>]
      [--solo cortes,flow,rev,puente,control,panel,instancias,abrir,rev2c] [--j 2] [--puerto 8810] [--base <raiz de la base>/_suites]
      [--dom 0311] [--rev2c-maq rev_v2c,bajada,freno,…]
(0.6.0 v2n) suite «control» = prueba_control.py (puente_control.py), en el puerto P+11.
(0.7.1 parte B) suite «instancias» = prueba_instancias.py (dos Cola Flow contra un puente + el escaneo de la regla 03-11 e),
en el puerto P+13. (17-11, HERRAMIENTA I) suite «abrir» = prueba_abrir.py (abrir sin url / --ventana / --cerrar-huerfanas /
el puente apagado / el lanzador del navegador fijado a mano, opción A de Leandro 17-11), en el puerto P+15. El grupo «cuentas» de rev2c (maqueta_cuentas.js) corre también con --dom (REV2C_DOM).

--raiz   default = la copia donde vive este archivo (…/scripts/flow/_pruebas/ → 3 carpetas arriba).
--rev2c  carpeta de la maqueta del revisor v2c (maqueta_rev_v2c.js; corre también cada maqueta_<grupo>.js de ahí, con su
         propia lista MAQ_ESCS): default scripts/flow/_pruebas/rev_v2c (si no existe, <raiz>/revision-v2c, la carpeta vieja).
--puerto P = maqueta_flow_v2 en P y prueba_puente en P+1 (COLA_FLOW_MAQUETA_PUERTO / COLA_FLOW_PRUEBA_PUERTO):
         dos copias corriendo a la vez necesitan puertos distintos.
--base   carpeta _suites de OTRA corrida (la base): marca «≠ base» cada escenario cuyo veredicto no coincide y, en
         rev_maqueta (que no imprime veredicto), cada modo cuya firma (sus renglones sin tiempos) cambió.
--dom    (0.7.0) la Flow FALSA en otro idioma (variante_flow.js): COLA_FLOW_DOM=<dom> para las maquetas (0311 = es-419 del
         03-11, 0311-gratis = además la cuenta gratis) y la salida en <raiz>/_suites-<dom>/. Sin --dom la variable se BORRA del
         entorno (la de siempre, aunque la consola la tenga puesta). Con --dom y sin --solo: cortes,flow,rev2c (las que arman su
         página con variante_flow.js) y, sin --rev2c-maq, el subconjunto REV2C_DOM.
--rev2c-maq  (0.7.0) sólo esas maquetas de rev2c (por grupo: «freno» = maqueta_freno.js; «rev_v2c» = maqueta_rev_v2c.js).
  0311:  python -I -X utf8 scripts/flow/_pruebas/correr_suites.py --dom 0311 --j 1
Escribe <raiz>/_suites/<suite>.log (salida completa) + <raiz>/_suites/firma.json. Sale 1 si algo FALLA.
(0.7.2.13) Una suite — o UNA maqueta de rev2c — que no carga, se cae o deja escenarios sin veredicto sale «NO CORRIÓ» (en el
renglón, en el encabezado FALLA y, en la consola, en rojo), no «N/N OK»: ver no_corrio(). Prueba: ib/prueba_nocorrio.py.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
REV_MODOS = ["reintentar", "clicperdido", "rerender", "pausa", "pausasec", "pausacambio", "errorcodigo", "doble"]
ROJO_REV = re.compile(r"EXCEPCI[OÓ]N|EQUIVOCAD|\bFALLA\b|DUPLICAD|2 veces|CRUZAD", re.I)   # (26-10) \bFALLA\b: «reintentar FALLADOS →» daba un rojo falso
SIN_VENTANA = 0x08000000 if os.name == "nt" else 0
# (0.6.1 fusión 28-10) ENSAYOS de actualización 0.4.0 → 0.6.1 (T2 / T2-bis): maqueta_v2s.js y maqueta_v2b.js necesitan un storage REAL
# generado con la 0.4.0 + insumos de H29 (_ensayo/, _ensayo2/) que NO viven en el árbol, fijan puertos 9010-9029 y tardan; el glob
# `maqueta_*.js` de rev2c los habría corrido y dado un rojo falso («falta el storage»). Se corren aparte (ver el encabezado de cada una).
ENSAYOS_APARTE = {"maqueta_v2s.js", "maqueta_v2b.js"}
# (0.7.0) el subconjunto de rev2c que se corre en la Flow es-419 (--dom): los grupos cuyas etiquetas salen de variante_flow.L
# (descarga, freno de costo, nombres de la lente, mirar/costo del puente) + la del revisor. Los demás grupos siguen con
# etiquetas «es» escritas a mano: en es-419 darían rojos de la PRUEBA, no de la extensión
REV2C_DOM = "rev_v2c,bajada,freno,frenoadv,lentenombres,v2l,cuentas,navorden,clases,pasajero,bloqueo,modelos,cupos,vista,m13"   # (0.7.2.13) + m13 · (0.7.1 parte B) + cuentas · (0.7.2 T1) + clases · (T2) + pasajero · (T3) + bloqueo · (T4) + modelos · (T5) + cupos · (H5) + vista


def maquetas_rev2c(rev2c, grupos=None):
    """Las maquetas que rev2c corre sola: todo `maqueta_*.js` de la carpeta menos los ensayos de actualización (ENSAYOS_APARTE);
    (0.7.0) con grupos (lista de nombres), sólo ésas."""
    ms = [m for m in sorted(Path(rev2c).glob("maqueta_*.js")) if m.name not in ENSAYOS_APARTE]
    if grupos is None:
        return ms
    faltan = [g for g in grupos if not (Path(rev2c) / f"maqueta_{g}.js").exists()]
    if faltan:
        sys.exit("--rev2c-maq: no existe maqueta_" + ", maqueta_".join(faltan) + ".js en " + str(rev2c))
    return [m for m in ms if m.name[len("maqueta_"):-3] in grupos]


def correr(cmd, env=None, timeout=1800):
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env,
                           timeout=timeout, creationflags=SIN_VENTANA)
        return p.returncode, (p.stdout or "") + (p.stderr or ""), time.time() - t0
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b"").decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        return 124, out + f"\nTIMEOUT {timeout} s", time.time() - t0


def veredictos(texto):
    """{escenario: (OK|FALLA, renglón + detalle)} de los «VEREDICTO <esc> OK|FALLA …» (+ sus renglones «  - …»)."""
    res, ult = {}, None
    for ln in texto.splitlines():
        m = re.match(r"^VEREDICTO (\S+) (OK|FALLA)\b(.*)$", ln)
        if m:
            ult = m.group(1)
            res[ult] = [m.group(2), ln.strip()]
        elif ult and ln.startswith("  - ") and res[ult][0] == "FALLA":
            res[ult][1] += "\n      " + ln.strip()
    return {k: tuple(v) for k, v in res.items()}


def no_corrio(texto, cod, fuente=None):
    """(0.7.2.13) Por qué una suite (o UNA maqueta de rev2c) NO CORRIÓ entera, o None si corrió. Antes una maqueta que no
    cargaba (la v2l de la completa 0.7.2.12: «DBG» declarado dos veces, arnés + escenarios → SyntaxError) no imprimía ningún
    VEREDICTO y el renglón decía «381/381 OK (código 1)»: 0 fallas a la vista con 22 escenarios sin correr.
      · 0 veredictos                                  → no cargó / se cayó antes del primero;
      · el resumen del lote «N/M OK» con menos de M  → faltan escenarios;
      · código ≠ 0 sin ninguna FALLA en sus veredictos → se cayó después (el lote no terminó).
    fuente = el .js de la maqueta: su MAQ_ESCS literal da cuántos escenarios esperaba (sólo para el aviso)."""
    v = veredictos(texto)
    m = re.findall(r"^(\d+)/(\d+) OK\b", texto, re.M)
    esp = int(m[-1][1]) if m else None
    if esp is None and fuente is not None:
        try:
            lit = re.search(r"process\.env\.MAQ_ESCS\s*=\s*'([^']*)'", Path(fuente).read_text(encoding="utf-8"))
            esp = len([e for e in lit.group(1).split(",") if e.strip()]) if lit else None
        except OSError:
            pass
    de = f"{len(v)}/{esp}" if esp else f"{len(v)}"
    error = next((ln.strip() for ln in reversed(texto.splitlines())
                  if re.search(r"Error\b|TIMEOUT|EXCEPCI", ln) and not ln.strip().startswith("at ")), "")
    error = (" · " + error[:240]) if error else ""
    if not v:
        return f"{de} veredictos (código {cod}){error}"
    if esp and len(v) < esp:
        return f"{de} veredictos: faltan {esp - len(v)} (código {cod}){error}"
    if cod != 0 and all(x[0] == "OK" for x in v.values()):
        return f"{de} veredictos, todos OK, pero salió con código {cod}: no terminó{error}"
    return None


def firma_rev(texto):
    cuerpo = texto.split("NOTAS:")[0]
    lineas = [ln for ln in cuerpo.splitlines()[1:] if ln.strip()]
    return [re.sub(r"\d+(?:[.,]\d+)?\s?s\b", "#s", ln).strip() for ln in lineas]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--raiz", default=str(AQUI.parents[2]))
    ap.add_argument("--rev2c")
    ap.add_argument("--solo")
    ap.add_argument("--j", type=int, default=2)
    ap.add_argument("--puerto", type=int, default=8810)
    ap.add_argument("--base")
    ap.add_argument("--dom", default="")
    ap.add_argument("--rev2c-maq", dest="rev2c_maq")
    a = ap.parse_args()
    dom = a.dom.strip().lower()
    if a.solo is None:
        a.solo = "cortes,flow,rev2c" if dom else "cortes,flow,rev,puente,control,panel,instancias,abrir,rev2c"
    if a.rev2c_maq is None and dom:
        a.rev2c_maq = REV2C_DOM
    grupos = [g.strip() for g in a.rev2c_maq.split(",") if g.strip()] if a.rev2c_maq else None
    raiz = Path(a.raiz).resolve()
    flow = raiz / "scripts" / "flow"
    ext, pru = flow / "extension-v2", flow / "_pruebas"
    rev2c = Path(a.rev2c) if a.rev2c else next((p for p in (pru / "rev_v2c", raiz / "revision-v2c") if (p / "maqueta_rev_v2c.js").exists()), None)
    sal = raiz / ("_suites-" + dom if dom else "_suites")
    sal.mkdir(exist_ok=True)
    solo = [s.strip() for s in a.solo.split(",") if s.strip()]
    env = {**os.environ, "COLA_FLOW_MAQUETA_PUERTO": str(a.puerto), "COLA_FLOW_PRUEBA_PUERTO": str(a.puerto + 1),
           "COLA_FLOW_EXT": str(ext), "COLA_FLOW_SALIDA": str(sal)}
    env.pop("COLA_FLOW_DOM", None)   # (0.7.0) sin --dom, la Flow de siempre aunque la consola tenga la variable
    if dom:
        env["COLA_FLOW_DOM"] = dom

    def suite(nombre):
        if nombre == "cortes":
            return correr(["node", str(pru / "maqueta_cortes_v2.js"), "todos", str(ext), "--j", str(a.j)], env)
        if nombre == "flow":
            return correr(["node", str(pru / "maqueta_flow_v2.js"), "todos"], env)
        if nombre == "puente":
            return correr([sys.executable, "-I", "-X", "utf8", str(pru / "prueba_puente.py")], env, 600)
        if nombre == "control":   # 0.6.0 (v2n): mirar · captura · pestanas · f5 · enfocar · abrir · huellas · modelo fijo (puerto P+11)
            return correr([sys.executable, "-I", "-X", "utf8", str(pru / "prueba_control.py")], env, 600)
        if nombre == "panel":
            return correr(["node", str(pru / "prueba_panel.js")], env, 600)
        if nombre == "instancias":   # (0.7.1 parte B) dos instancias contra un puente + regla 03-11 e (puerto P+13)
            return correr([sys.executable, "-I", "-X", "utf8", str(pru / "prueba_instancias.py")], env, 600)
        if nombre == "abrir":   # (17-11, HERRAMIENTA I) abrir sin url / ventana / huérfanas / puente apagado / lanzador (puerto P+15)
            return correr([sys.executable, "-I", "-X", "utf8", str(pru / "prueba_abrir.py")], env, 600)
        if nombre == "rev2c":   # la del revisor + cada maqueta_<grupo>.js de la misma carpeta (su `todos` = su MAQ_ESCS)
            if not rev2c:
                return 2, "SIN maqueta_rev_v2c.js (--rev2c)", 0.0
            partes, cod, t = [], 0, 0.0
            for m in maquetas_rev2c(rev2c, grupos):
                c, o, d = correr(["node", str(m), "todos", str(ext), "--j", str(a.j)], env)
                nc = no_corrio(o, c, m)   # (0.7.2.13) una maqueta que no carga ya no se esconde en el «N/N OK» de las otras
                partes.append(f"### {m.name}\n{o}" + (f"\nNO CORRIÓ: {m.name} · {nc}" if nc else ""))
                cod, t = max(cod, c), t + d
            return cod, "\n".join(partes), t
        if nombre == "rev":
            partes, cod, t = [], 0, 0.0
            for m in REV_MODOS:
                c, o, d = correr(["node", str(pru / "rev_maqueta.js"), m, str(ext)], env, 600)
                partes.append(o)
                cod, t = max(cod, c), t + d
            return cod, "\n".join(partes), t
        return 2, "suite desconocida: " + nombre, 0.0

    t0 = time.time()
    with ThreadPoolExecutor(len(solo)) as pool:
        res = dict(zip(solo, pool.map(suite, solo)))
    base = json.loads((Path(a.base) / "firma.json").read_text(encoding="utf-8")) if a.base else {}
    firma, malos, renglones = {}, [], []
    for nombre in solo:
        cod, out, dur = res[nombre]
        (sal / f"{nombre}.log").write_text(out, encoding="utf-8")
        if nombre == "rev":
            bloques = {b.split(" · ")[0].strip(): b for b in out.split("=== ")[1:]}
            f = {m: firma_rev(bloques.get(m, "")) for m in REV_MODOS}
            firma[nombre] = f
            rojos = [m for m in REV_MODOS if not bloques.get(m) or ROJO_REV.search("\n".join(f[m]))]
            dif = [m for m in REV_MODOS if base.get(nombre) and f[m] != base[nombre].get(m)]
            if rojos:
                malos.append(nombre)
            renglones.append(f"rev_maqueta: {len(REV_MODOS) - len(rojos)}/{len(REV_MODOS)} sin rojo ({dur:.0f} s)"
                             + (" · ROJO: " + ", ".join(rojos) if rojos else "") + (" · ≠ base: " + ", ".join(dif) if dif else ""))
            for m in rojos + [d for d in dif if d not in rojos]:
                renglones.append(f"   {m}: " + " | ".join(f[m])[:400])
            continue
        v = veredictos(out)
        firma[nombre] = {k: x[0] for k, x in v.items()}
        fallan = [k for k, x in v.items() if x[0] != "OK"]
        dif = [k for k in v if base.get(nombre) and base[nombre].get(k) not in (None, v[k][0])]
        nuevos = [k for k in v if base.get(nombre) is not None and k not in base[nombre]]
        # (0.7.2.13) NO CORRIÓ va ANTES que el conteo y en el encabezado: no es «0 fallas» (ver no_corrio)
        nc = re.findall(r"^NO CORRIÓ: (.+)$", out, re.M) if nombre == "rev2c" else []   # una por maqueta: «maqueta_x.js · motivo»
        quien = [x.split(" · ")[0] for x in nc]
        if not nc:
            x = no_corrio(out, cod)
            nc = [x] if x else []
        if fallan or cod != 0 or not v or nc:
            malos.append(nombre + (" (NO CORRIÓ" + (": " + ", ".join(quien) if quien else "") + ")" if nc else ""))
        renglones.append(f"{nombre}: " + (f"NO CORRIÓ {', '.join(quien)} · " if quien else "NO CORRIÓ · " if nc else "")
                         + f"{len(v) - len(fallan)}/{len(v)} OK" + (" de lo que corrió" if nc and v else "") + f" (código {cod}, {dur:.0f} s)"
                         + (" · FALLAN: " + ", ".join(fallan) if fallan else "") + (" · ≠ base: " + ", ".join(dif) if dif else "")
                         + (" · nuevos: " + ", ".join(nuevos) if nuevos else ""))
        for x in nc:
            renglones.append("   NO CORRIÓ: " + x[:600])
        for k in fallan:
            renglones.append("   " + v[k][1][:600])
        if not v:
            renglones.append("   (sin VEREDICTO) " + out.strip()[-500:].replace("\n", " | "))
    (sal / "firma.json").write_text(json.dumps(firma, ensure_ascii=False, indent=1), encoding="utf-8")
    resumen = "\n".join([f"CORRER_SUITES {raiz}" + (f" · DOM {dom}" if dom else "") + (f" · rev2c {','.join(grupos)}" if grupos else "")
                         + f" · {time.time() - t0:.0f} s · " + ("TODO OK" if not malos else "FALLA: " + ", ".join(malos)),
                         *renglones, f"(logs: {sal})"])
    (sal / "RESUMEN.txt").write_text(resumen + "\n", encoding="utf-8")
    rojo = ("\x1b[31m", "\x1b[0m") if sys.stdout.isatty() else ("", "")   # (0.7.2.13) en la consola, NO CORRIÓ en rojo
    print("\n".join(rojo[0] + ln + rojo[1] if "NO CORRIÓ" in ln else ln for ln in resumen.splitlines()))
    sys.exit(1 if malos else 0)


if __name__ == "__main__":
    main()
