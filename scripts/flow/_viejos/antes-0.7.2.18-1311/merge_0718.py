# merge_0718.py — pasa la 0.7.2.18 del agente (paso1bcd) al árbol vivo con merge de 3 vías (base = paso1bcd-base).
# Copia de merge_0717.py. Sólo la lista del informe del agente (+ nuevos explícitos); respaldo de cada vivo antes;
# la zona ENGANCHE de content.js tiene que quedar IDÉNTICA a la viva (Leandro la editó 13-11 17:0x).
import shutil, subprocess, sys, filecmp
from pathlib import Path
S = Path(r'C:\Users\user\AppData\Local\Temp\claude\ec29f026d20d029c\2d6bdebc-34ac-48ae-bdae-e3881c22f09e\scratchpad')
VIVO = Path(r'C:\Users\user\Downloads\EdicionClaude')
BASE, AGEN = S / 'paso1bcd-base/EdicionClaude', S / 'paso1bcd/EdicionClaude'
BK = Path(__file__).parent / 'vivo-antes'
APLICAR = '--aplicar' in sys.argv
LISTA = ['scripts/flow/extension-v2/' + f for f in ('content.js', 'background.js', 'selectores-v2.json', 'comun.js', 'manifest.json', 'README.md')] + \
        ['scripts/flow/' + f for f in ('cola.py', 'brief_tanda_flow.py', 'flow_ids.py', 'cupos_flow.py', 'puente_flow.py')] + \
        ['scripts/flow/_pruebas/maqueta_flow_v2.js', 'scripts/flow/_pruebas/prueba_puente.py']
NUEVOS = ['scripts/verificar/test_cola_desde_doc.py']
INI, FIN = b'async function ponerPromptEnCaja(', b'async function escribirPrompt('
def zona(b):
    i = b.find(INI); j = b.find(FIN, i)
    return b[i:j] if i >= 0 and j > i else None
def eol(b): return 'CRLF' if b'\r\n' in b else 'LF'
if '--auditar' in sys.argv:   # ¿el agente cambió algo fuera de la lista? (sin logs/salidas)
    for p in sorted(AGEN.joinpath('scripts').rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts or 'node_modules' in p.parts: continue
        rel = p.relative_to(AGEN).as_posix(); b = BASE / rel
        if rel in LISTA or rel in NUEVOS: continue
        if not b.exists(): print('NUEVO fuera de lista:', rel)
        elif not filecmp.cmp(p, b, shallow=False): print('CAMBIADO fuera de lista:', rel)
    sys.exit(0)
mal = 0; plan = []
for rel in LISTA:
    v, b, a = VIVO / rel, BASE / rel, AGEN / rel
    vb, bb, ab = v.read_bytes(), b.read_bytes(), a.read_bytes()
    if ab == bb: print(f'= {rel} · el agente no lo cambió'); continue
    if vb == bb: out, como = ab, 'vivo = base → el del agente'
    else:
        r = subprocess.run(['git', 'merge-file', '-p', str(v), str(b), str(a)], capture_output=True)
        if r.returncode != 0: print(f'✗ CONFLICTO ({r.returncode}) {rel}'); mal += 1; continue
        out, como = r.stdout, 'merge 3 vías limpio'
    if eol(out) != eol(vb): print(f'✗ fin de renglón {rel}: {eol(vb)} → {eol(out)}'); mal += 1; continue
    if rel.endswith('content.js') and (zona(vb) is None or zona(out) != zona(vb)):
        print(f'✗ la zona ENGANCHE cambiaría en {rel}'); mal += 1; continue
    print(f'✓ {rel} · {como} · {eol(out)}'); plan.append((v, rel, out))
for rel in NUEVOS:
    v, a = VIVO / rel, AGEN / rel
    if v.exists(): print(f'✗ nuevo ya existe en vivo: {rel}'); mal += 1; continue
    print(f'✓ nuevo {rel}'); plan.append((v, None, a.read_bytes()))
if APLICAR and not mal:   # todo o nada
    for v, rel, out in plan:
        if rel: (BK / rel).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(v, BK / rel)
        else: v.parent.mkdir(parents=True, exist_ok=True)
        v.write_bytes(out)
print('problemas:', mal, '· aplicado' if APLICAR and not mal else '· NADA aplicado' if APLICAR else '· (prueba en seco)')
