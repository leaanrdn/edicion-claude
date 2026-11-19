# -*- coding: utf-8 -*-
"""test_ram_commit.py — el tope de commit de RAM es UNO (`scripts/comun/ram_commit.py`, 90 % desde el 10-11) (12-11, H74).

Copia la forma de test_bajadas_a_pieza.py (chk + fallas + exit 1). Lo que rompía:
  1. noche.py entraba a esperar con commit ≥ 90 pero salía de la espera sólo con < 85 y saltaba la pieza «RAM ≥ 85 %»:
     con commit 87 % (bajo el tope vigente) la pieza quedaba SALTADA después de 10 min.
  2. el 85/90 estaba escrito a mano en noche.py, cierre_pieza.py (CIERRE_RAM_MAX) y quien_frena.py (TOPE), y la medición
     copiada en noche, cierre_pieza y muestreo_maquina (+ PowerShell en quien_frena) → el coordinador midió a mano y frenó
     editores con commit 89 % creyendo que el tope era 85.
  3. el CLI de una línea para el coordinador: «commit 67 % · OK lanzar (< 90)».
No lanza nada (claude/subprocess se interceptan) ni toca piezas.
"""
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts"))
sys.path.insert(0, str(EDIC / "scripts" / "noche"))

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


# ---------------------------------------------------------------- 1 · la fuente única
try:
    from comun import ram_commit as RC  # noqa: E402
except ImportError as e:
    RC = None
    chk("existe scripts/comun/ram_commit.py (UMBRAL_COMMIT_PCT, commit_pct, puede_lanzar, linea)", False, f"({e})")

if RC:
    chk("UMBRAL_COMMIT_PCT = 90 (decisiones/ram_commit.json)", RC.UMBRAL_COMMIT_PCT == 90, f"→ {RC.UMBRAL_COMMIT_PCT}")
    chk("linea(67) = «commit 67 % · OK lanzar (< 90)»", RC.linea(67) == "commit 67 % · OK lanzar (< 90)", RC.linea(67))
    chk("linea(89.6) trunca: «commit 89 % · OK lanzar (< 90)»", RC.linea(89.6) == "commit 89 % · OK lanzar (< 90)",
        RC.linea(89.6))
    chk("linea(90) = «commit 90 % · ESPERAR (≥ 90)»", RC.linea(90) == "commit 90 % · ESPERAR (≥ 90)", RC.linea(90))
    chk("puede_lanzar: 89 sí · 90 no · sin medición no frena",
        RC.puede_lanzar(89) and not RC.puede_lanzar(90) and RC.puede_lanzar.__defaults__ == (None,))
    c = RC.commit_pct()
    chk("commit_pct() mide (0-100)", c is not None and 0 < c <= 100, f"→ {c}")
    r = subprocess.run([sys.executable, str(EDIC / "scripts" / "comun" / "ram_commit.py")], capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    out = r.stdout.strip()
    ok_fmt = re.fullmatch(r"commit \d+ % · (OK lanzar \(< 90\)|ESPERAR \(≥ 90\))", out)
    chk("CLI: una línea «commit N % · OK lanzar (< 90)» y rc 0/1 coherente",
        bool(ok_fmt) and r.returncode == (0 if "OK lanzar" in out else 1), f"→ «{out}» rc {r.returncode}")

    # 1b · --esperar <seg> (18-11, H77): UNA espera en primer plano que vuelve cuando commit < 90. Antes el coordinador
    #      armaba loops de RAM en segundo plano y cada vuelta lo despertaba (24 % de sus pasos en H77 fueron avisos).
    esperar = getattr(RC, "esperar", None)
    chk("existe ram_commit.esperar(seg, …)", callable(esperar))
    if callable(esperar):
        serie, dormidas = [95, 93, 88], []

        def medir_falso():
            return serie.pop(0) if len(serie) > 1 else serie[0]

        ok, pct, seg = esperar(600, cada=30, medir=medir_falso, dormir=dormidas.append)
        chk("esperar: 95 → 93 → 88 vuelve OK con 88 tras 2 siestas de 30 s",
            ok and pct == 88 and dormidas == [30, 30] and seg == 60, f"→ ok={ok} pct={pct} dormidas={dormidas} seg={seg}")
        dormidas.clear()
        ok, pct, seg = esperar(100, cada=30, medir=lambda: 95, dormir=dormidas.append)
        chk("esperar: 95 fijo con tope 100 s → no OK y duerme justo 100 s (30+30+30+10)",
            (not ok) and pct == 95 and dormidas == [30, 30, 30, 10], f"→ ok={ok} pct={pct} dormidas={dormidas}")
        dormidas.clear()
        ok, pct, seg = esperar(600, medir=lambda: 50, dormir=dormidas.append)
        chk("esperar: ya bajo el tope → vuelve al toque sin dormir", ok and not dormidas)
        ok, pct, seg = esperar(600, medir=lambda: None, dormir=dormidas.append)
        chk("esperar: sin medición no frena (como puede_lanzar)", ok and not dormidas)
    r = subprocess.run([sys.executable, str(EDIC / "scripts" / "comun" / "ram_commit.py"), "--esperar", "2"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
    out = r.stdout.strip()
    chk("CLI --esperar 2: una línea con «esperó» y rc 0/1 coherente",
        len(out.splitlines()) == 1 and "esperó" in out and r.returncode == (0 if "OK lanzar" in out else 1),
        f"→ «{out}» rc {r.returncode}")

# ---------------------------------------------------------------- 2 · noche.py con commit 87 % (bajo el tope)
import noche as N  # noqa: E402


class Lanzado(Exception):
    pass


def correr_con(serie):
    """commit falso = `serie` (el último se repite); sleep no espera; lanzar = excepción Lanzado."""
    vals = list(serie)
    orig = (N.commit_pct, N.time.sleep, N.shutil.which)

    def falso():
        return vals.pop(0) if len(vals) > 1 else vals[0]

    def no_lanza(*_a, **_k):
        raise Lanzado()
    N.commit_pct, N.time.sleep, N.shutil.which = falso, (lambda s: None), no_lanza
    try:
        return N.correr("HTEST", "ad1", None, None)
    except Lanzado:
        return "LANZA"
    finally:
        N.commit_pct, N.time.sleep, N.shutil.which = orig


r = correr_con([92, 92, 87])
chk("noche: entra con 92 %, baja a 87 % (< 90) → LANZA (antes: SALTADA «RAM ≥ 85 %»)", r == "LANZA", f"→ {r}")
r = correr_con([95])
chk("noche: 95 % los 10 min → SALTADA y el motivo dice el tope vigente (90)",
    isinstance(r, dict) and "90" in r.get("estado", "") and "85" not in r.get("estado", ""), f"→ {r}")
chk("noche: 89 % → LANZA sin esperar", correr_con([89]) == "LANZA")

# ---------------------------------------------------------------- 3 · nadie trae su número ni su medición
CONSUMIDORES = ("scripts/noche/noche.py", "scripts/verificar/cierre_pieza.py", "scripts/estado/quien_frena.py",
                "scripts/estado/muestreo_maquina.py")
NUMERO = re.compile(r"commit_pct\(\)\s*[<>]=?\s*\d|CIERRE_RAM_MAX\",\s*\"\d|^TOPE\s*=\s*\d|RAM\s*[≥>]=?\s*8\d\s*%", re.M)
for f in CONSUMIDORES:
    src = (EDIC / f).read_text(encoding="utf-8")
    propio = NUMERO.findall(src) + re.findall(r"GlobalMemoryStatusEx|PercentCommittedBytesInUse", src)
    chk(f"{f}: usa comun.ram_commit y no trae umbral ni medición propia", "ram_commit" in src and not propio, f"{propio[:3]}")

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
