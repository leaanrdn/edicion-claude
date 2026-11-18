# merge_0717.py — pasa los cambios del agente (paso1) al árbol vivo con merge de 3 vías (base = paso1-base).
# Respaldo de cada archivo vivo antes; la zona ENGANCHE de content.js tiene que quedar idéntica a la de antes.
import shutil, subprocess, sys, filecmp
from pathlib import Path
S = Path(r'C:\Users\user\AppData\Local\Temp\claude\ec29f026d20d029c\2d6bdebc-34ac-48ae-bdae-e3881c22f09e\scratchpad')
VIVO = Path(r'C:\Users\user\Downloads\EdicionClaude\scripts\flow')
BASE, AGEN, BK = S / 'paso1-base/scripts/flow', S / 'paso1/scripts/flow', S / 'backup-pre-0.7.2.17'
APLICAR = '--aplicar' in sys.argv
INI, FIN = b'async function ponerPromptEnCaja(ed, texto) {', b'async function escribirPrompt('
def zona(b):
    i = b.find(INI); j = b.find(FIN, i)
    return b[i:j] if i >= 0 else None
def eol(b): return 'CRLF' if b'\r\n' in b else 'LF'
cambiados = [p.relative_to(AGEN) for p in AGEN.rglob('*') if p.is_file() and '__pycache__' not in p.parts
             and (BASE / p.relative_to(AGEN)).is_file() and not filecmp.cmp(p, BASE / p.relative_to(AGEN), shallow=False)]
nuevos = [p.relative_to(AGEN) for p in AGEN.rglob('*') if p.is_file() and '__pycache__' not in p.parts and not (BASE / p.relative_to(AGEN)).exists()]
print('nuevos (no se copian solos):', [str(n) for n in nuevos])
mal = 0
for rel in sorted(cambiados):
    v, b, a = VIVO / rel, BASE / rel, AGEN / rel
    vb = v.read_bytes()
    if vb == b.read_bytes():
        out, como = a.read_bytes(), 'vivo = base → el del agente'
    else:
        r = subprocess.run(['git', 'merge-file', '-p', str(v), str(b), str(a)], capture_output=True)
        if r.returncode != 0:
            print(f'✗ CONFLICTO ({r.returncode}) {rel}'); mal += 1; continue
        out, como = r.stdout, 'merge 3 vías limpio'
    if eol(out) != eol(vb):
        print(f'✗ fin de renglón {rel}: {eol(vb)} → {eol(out)}'); mal += 1; continue
    if rel.name == 'content.js' and zona(out) != zona(vb):
        print(f'✗ la zona ENGANCHE cambiaría en {rel}'); mal += 1; continue
    print(f'✓ {rel} · {como} · {eol(out)}')
    if APLICAR:
        (BK / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(v, BK / rel)
        v.write_bytes(out)
print('problemas:', mal, '· aplicado' if APLICAR and not mal else '· (prueba en seco)' if not APLICAR else '')
