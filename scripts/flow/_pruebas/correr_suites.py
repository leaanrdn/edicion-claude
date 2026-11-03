"""correr_suites.py (26-10) — corre TODAS las pruebas de Cola Flow v2 contra el vivo o una COPIA y resume en pocas líneas.
Sin Chrome ni Flow. 0 tokens. Las 6 suites corren a la vez (≈ 2·J + 4 procesos node/python, ≈ 150-250 MB c/u).

  python -I -X utf8 scripts/flow/_pruebas/correr_suites.py [--raiz <carpeta que tiene scripts/flow>] [--rev2c <carpeta>]
      [--solo cortes,flow,rev,puente,control,panel,rev2c] [--j 2] [--puerto 8810] [--base <raiz de la base>/_suites]
(0.6.0 v2n) suite «control» = prueba_control.py (puente_control.py), en el puerto P+11.

--raiz   default = la copia donde vive este archivo (…/scripts/flow/_pruebas/ → 3 carpetas arriba).
--rev2c  carpeta de la maqueta del revisor v2c (maqueta_rev_v2c.js; corre también cada maqueta_<grupo>.js de ahí, con su
         propia lista MAQ_ESCS): default scripts/flow/_pruebas/rev_v2c (si no existe, <raiz>/revision-v2c, la carpeta vieja).
--puerto P = maqueta_flow_v2 en P y prueba_puente en P+1 (COLA_FLOW_MAQUETA_PUERTO / COLA_FLOW_PRUEBA_PUERTO):
         dos copias corriendo a la vez necesitan puertos distintos.
--base   carpeta _suites de OTRA corrida (la base): marca «≠ base» cada escenario cuyo veredicto no coincide y, en
         rev_maqueta (que no imprime veredicto), cada modo cuya firma (sus renglones sin tiempos) cambió.
Escribe <raiz>/_suites/<suite>.log (salida completa) + <raiz>/_suites/firma.json. Sale 1 si algo FALLA.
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


def maquetas_rev2c(rev2c):
    """Las maquetas que rev2c corre sola: todo `maqueta_*.js` de la carpeta menos los ensayos de actualización (ENSAYOS_APARTE)."""
    return [m for m in sorted(Path(rev2c).glob("maqueta_*.js")) if m.name not in ENSAYOS_APARTE]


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


def firma_rev(texto):
    cuerpo = texto.split("NOTAS:")[0]
    lineas = [ln for ln in cuerpo.splitlines()[1:] if ln.strip()]
    return [re.sub(r"\d+(?:[.,]\d+)?\s?s\b", "#s", ln).strip() for ln in lineas]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--raiz", default=str(AQUI.parents[2]))
    ap.add_argument("--rev2c")
    ap.add_argument("--solo", default="cortes,flow,rev,puente,control,panel,rev2c")
    ap.add_argument("--j", type=int, default=2)
    ap.add_argument("--puerto", type=int, default=8810)
    ap.add_argument("--base")
    a = ap.parse_args()
    raiz = Path(a.raiz).resolve()
    flow = raiz / "scripts" / "flow"
    ext, pru = flow / "extension-v2", flow / "_pruebas"
    rev2c = Path(a.rev2c) if a.rev2c else next((p for p in (pru / "rev_v2c", raiz / "revision-v2c") if (p / "maqueta_rev_v2c.js").exists()), None)
    sal = raiz / "_suites"
    sal.mkdir(exist_ok=True)
    solo = [s.strip() for s in a.solo.split(",") if s.strip()]
    env = {**os.environ, "COLA_FLOW_MAQUETA_PUERTO": str(a.puerto), "COLA_FLOW_PRUEBA_PUERTO": str(a.puerto + 1),
           "COLA_FLOW_EXT": str(ext), "COLA_FLOW_SALIDA": str(sal)}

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
        if nombre == "rev2c":   # la del revisor + cada maqueta_<grupo>.js de la misma carpeta (su `todos` = su MAQ_ESCS)
            if not rev2c:
                return 2, "SIN maqueta_rev_v2c.js (--rev2c)", 0.0
            partes, cod, t = [], 0, 0.0
            for m in maquetas_rev2c(rev2c):
                c, o, d = correr(["node", str(m), "todos", str(ext), "--j", str(a.j)], env)
                partes.append(f"### {m.name}\n{o}")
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
        if fallan or cod != 0 or not v:
            malos.append(nombre)
        renglones.append(f"{nombre}: {len(v) - len(fallan)}/{len(v)} OK (código {cod}, {dur:.0f} s)"
                         + (" · FALLAN: " + ", ".join(fallan) if fallan else "") + (" · ≠ base: " + ", ".join(dif) if dif else "")
                         + (" · nuevos: " + ", ".join(nuevos) if nuevos else ""))
        for k in fallan:
            renglones.append("   " + v[k][1][:600])
        if not v:
            renglones.append("   (sin VEREDICTO) " + out.strip()[-500:].replace("\n", " | "))
    (sal / "firma.json").write_text(json.dumps(firma, ensure_ascii=False, indent=1), encoding="utf-8")
    resumen = "\n".join([f"CORRER_SUITES {raiz} · {time.time() - t0:.0f} s · " + ("TODO OK" if not malos else "FALLA: " + ", ".join(malos)),
                         *renglones, f"(logs: {sal})"])
    (sal / "RESUMEN.txt").write_text(resumen + "\n", encoding="utf-8")
    print(resumen)
    sys.exit(1 if malos else 0)


if __name__ == "__main__":
    main()
