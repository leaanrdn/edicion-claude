# merge_0720.py — pasa la 0.7.2.20 del agente («acceso completo por el puente», 15-11) al árbol vivo con merge de 3 vías.
# Copia de merge_0718.py (antes-0.7.2.18-1311). base = cf-acceso-base (el vivo de las 14:21) · ours = el vivo · theirs = cf-acceso.
# TODO O NADA: primero el plan entero (sin conflictos, mismo fin de renglón, zona ENGANCHE idéntica a la viva); después el respaldo
# de CADA vivo en _viejos/antes-0.7.2.20-1511/vivo-antes/; después la escritura; después node --check / py_compile de lo escrito.
# Si algo falla en la escritura o en el chequeo, se vuelve TODO al respaldo. Nada se borra (un nuevo que falló se mueve a _viejos).
#   python -P merge_0720.py              → prueba en seco (no escribe nada)
#   python -P merge_0720.py --auditar    → ¿el agente cambió algo fuera de la lista?
#   python -P merge_0720.py --aplicar    → aplica (sólo si la prueba en seco da 0 problemas)
# ⚠ Aplicarlo con NADA en vuelo: el puente vivo (8790) tiene el código viejo en memoria y la Cola Flow de Chrome la versión vieja →
#   después: apagar/prender el puente y `recargar` la extensión (la traba de versión no deja escribir hasta entonces).
import filecmp
import shutil
import subprocess
import sys
from pathlib import Path

S = Path(r'C:\Users\user\AppData\Local\Temp\claude\ec29f026d20d029c\61fce5df-a64f-4877-bc72-4a7ece0a7b32\scratchpad')
VIVO = Path(r'C:\Users\user\Downloads\EdicionClaude')
BASE, AGEN = S / 'cf-acceso-base/EdicionClaude', S / 'cf-acceso/EdicionClaude'
VIEJOS = VIVO / 'scripts/flow/_viejos/antes-0.7.2.20-1511'
BK = VIEJOS / 'vivo-antes'   # el respaldo va al árbol VIVO (este script vive en la copia del agente)
APLICAR = '--aplicar' in sys.argv
LISTA = ['scripts/flow/extension-v2/' + f for f in ('content.js', 'background.js', 'comun.js', 'manifest.json')] + \
        ['scripts/flow/puente_flow.py', 'scripts/flow/_pruebas/maqueta_flow_v2.js', 'scripts/verificar/test_reintento_rechazado_pedido.py']
NUEVOS = ['scripts/verificar/test_puente_acceso_0720.py']
# ⛔ zona ENGANCHE de Leandro: de ponerPromptEnCaja hasta la función siguiente. Tiene que quedar IDÉNTICA a la viva (se compara en
# bytes, sin leerla ni mostrarla) y el agente no la tocó (la suya = la de la base)
INI, FIN = b'async function ponerPromptEnCaja(', b'async function escribirPrompt('


def zona(b):
    i = b.find(INI)
    j = b.find(FIN, i)
    return b[i:j] if i >= 0 and j > i else None


def eol(b):
    crlf, lf = b.count(b'\r\n'), b.count(b'\n')
    return 'LF' if not crlf else 'CRLF' if crlf == lf else 'MIXTO'


if '--auditar' in sys.argv:   # ¿el agente cambió algo fuera de la lista? (sin logs/salidas)
    for p in sorted(AGEN.joinpath('scripts').rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts or 'node_modules' in p.parts:
            continue
        rel = p.relative_to(AGEN).as_posix()
        b = BASE / rel
        if rel in LISTA or rel in NUEVOS or rel.startswith('scripts/flow/_viejos/antes-0.7.2.20-1511/'):
            continue
        if not b.exists():
            print('NUEVO fuera de lista:', rel)
        elif not filecmp.cmp(p, b, shallow=False):
            print('CAMBIADO fuera de lista:', rel)
    sys.exit(0)

mal = 0
plan = []   # (vivo, rel o None si es nuevo, bytes)
for rel in LISTA:
    v, b, a = VIVO / rel, BASE / rel, AGEN / rel
    vb, bb, ab = v.read_bytes(), b.read_bytes(), a.read_bytes()
    if ab == bb:
        print(f'= {rel} · el agente no lo cambió')
        continue
    if vb == bb:
        out, como = ab, 'vivo = base → el del agente'
    elif vb == ab:
        print(f'= {rel} · el vivo ya es el del agente')
        continue
    else:
        r = subprocess.run(['git', 'merge-file', '-p', str(v), str(b), str(a)], capture_output=True)
        if r.returncode != 0:
            print(f'✗ CONFLICTO ({r.returncode}) {rel}')
            mal += 1
            continue
        out, como = r.stdout, 'merge 3 vías limpio'
    if eol(out) != eol(vb) or eol(out) == 'MIXTO':
        print(f'✗ fin de renglón {rel}: {eol(vb)} → {eol(out)}')
        mal += 1
        continue
    if rel.endswith('content.js'):
        if zona(vb) is None or zona(out) != zona(vb):
            print(f'✗ la zona ENGANCHE cambiaría en {rel}')
            mal += 1
            continue
        if zona(ab) != zona(bb):
            print(f'✗ el agente tocó la zona ENGANCHE en {rel} (no se pasa)')
            mal += 1
            continue
    print(f'✓ {rel} · {como} · {eol(out)}')
    plan.append((v, rel, out))
for rel in NUEVOS:
    v, a = VIVO / rel, AGEN / rel
    if v.exists():
        print(f'✗ nuevo ya existe en vivo: {rel}')
        mal += 1
        continue
    print(f'✓ nuevo {rel}')
    plan.append((v, None, a.read_bytes()))
if APLICAR and not mal and BK.exists() and any(BK.rglob('*')):
    print(f'✗ ya hay un respaldo en {BK} (¿ya se aplicó?): no lo piso')
    mal += 1


def chequear(rels):
    """node --check / py_compile de lo escrito (python -P: nunca -I en esta PC)."""
    fallo = []
    for rel in rels:
        p = VIVO / rel
        if rel.endswith('.js'):
            r = subprocess.run(['node', '--check', str(p)], capture_output=True, text=True)
        elif rel.endswith('.py'):
            r = subprocess.run([sys.executable, '-P', '-m', 'py_compile', str(p)], capture_output=True, text=True)
        elif rel.endswith('.json'):
            r = subprocess.run([sys.executable, '-P', '-c', 'import json,sys; json.load(open(sys.argv[1], encoding="utf-8"))', str(p)], capture_output=True, text=True)
        else:
            continue
        if r.returncode != 0:
            fallo.append(f'{rel}: {(r.stderr or r.stdout).strip()[:300]}')
    return fallo


if APLICAR and not mal:   # todo o nada
    hechos = []
    try:
        for v, rel, _ in plan:   # 1) TODOS los respaldos antes de escribir nada
            if rel:
                (BK / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(v, BK / rel)
        for v, rel, out in plan:   # 2) la escritura
            v.parent.mkdir(parents=True, exist_ok=True)
            v.write_bytes(out)
            hechos.append((v, rel))
        fallo = chequear([rel or v.relative_to(VIVO).as_posix() for v, rel, _ in plan])
        if fallo:
            raise RuntimeError('chequeo: ' + ' · '.join(fallo))
        VIEJOS.mkdir(parents=True, exist_ok=True)
        if Path(__file__).resolve() != (VIEJOS / Path(__file__).name).resolve():
            shutil.copy2(__file__, VIEJOS / Path(__file__).name)   # el registro de cómo se pasó (como merge_0718.py)
    except Exception as e:   # vuelve TODO como estaba: los cambiados desde el respaldo; los nuevos a _viejos (no se borra nada)
        print(f'✗ falló al aplicar ({e}): vuelvo todo al respaldo')
        mal += 1
        for v, rel in hechos:
            if rel:
                shutil.copy2(BK / rel, v)
            elif v.exists():
                dst = VIEJOS / 'nuevo-que-fallo' / v.relative_to(VIVO)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(v), str(dst))
print('problemas:', mal, '· aplicado' if APLICAR and not mal else '· NADA aplicado' if APLICAR else '· (prueba en seco)')
sys.exit(1 if mal else 0)
