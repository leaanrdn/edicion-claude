"""md5_vs_crudos.py — ¿algún crudo de una carpeta *-CRUDOS nueva ya existe en los *-CRUDOS anteriores? (21-10, 0 tokens)
Uso: python scripts/crudo/md5_vs_crudos.py <CARPETA-CRUDOS-NUEVA> [--raiz Downloads/FOUNDER]
Prefiltra por tamaño (rápido) y confirma por md5. Imprime IGUAL a → b; rc 1 si hay coincidencias.
"""
import glob
import hashlib
import os
import sys


def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 24), b''):
            h.update(b)
    return h.hexdigest()


def main():
    nueva = os.path.abspath(sys.argv[1])
    raiz = os.path.dirname(nueva)
    if '--raiz' in sys.argv:
        raiz = sys.argv[sys.argv.index('--raiz') + 1]
    new = glob.glob(os.path.join(nueva, '*.mp4'))
    old = {}
    for d in glob.glob(os.path.join(raiz, '*-CRUDOS')):
        if os.path.abspath(d) == nueva:
            continue
        for p in glob.glob(os.path.join(d, '*.mp4')):
            old.setdefault(os.path.getsize(p), []).append(p)
    hits = 0
    for p in new:
        for q in old.get(os.path.getsize(p), []):
            if md5(p) == md5(q):
                print('IGUAL', os.path.basename(p), '->', q)
                hits += 1
    print(f'{len(new)} crudos nuevos · {sum(len(v) for v in old.values())} anteriores · coincidencias: {hits}')
    sys.exit(1 if hits else 0)


main()
