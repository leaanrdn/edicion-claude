"""Fusiona N copias arregladas de un árbol en un destino, en 3 vías contra la base común.

Por qué (28-10, Cola Flow 0.6.1): los arreglos se hacen en paralelo, cada uno en su copia
(`v2q-G1`, `v2q-G2`, …) sacada de la MISMA foto; después hay que juntarlos en la candidata
sin perder lo que cambió en ella mientras tanto. A mano = 2.ª vez (F-fusion, G-fusion) → script.

Qué hace, archivo por archivo de cada copia (en el orden dado, cada una sobre lo que dejó la anterior):
- igual a la base → nada.
- cambiado: si el destino sigue igual a la base → se copia; si no → `git merge-file`
  destino/base/copia (3 vías). Con conflicto NO toca el destino: deja `<archivo>.conflicto-<copia>`.
- nuevo en la copia: si el destino no lo tiene (o es idéntico) → se copia; si es distinto → conflicto.
- borrado en la copia: si el destino sigue igual a la base → se borra; si no → conflicto.

Uso:
    python scripts/sistema/fusionar_copias.py --base <foto> --destino <candidata> <copia1> [<copia2> ...]
        [--sub scripts/flow] [--probar] [--excluir PATRON ...]
    --sub: subcarpeta común a todos (p. ej. scripts/flow; por defecto la raíz de cada uno).
    --probar: fusiona en una copia temporal del destino (ve también los choques ENTRE copias) y no escribe nada.
Sale 0 si todo entró limpio; 1 si hubo conflictos (lo demás igual se aplicó, salvo con --probar).
"""
import argparse
import filecmp
import fnmatch
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # scripts/ -> sistema.sin_ventana
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402

EXCLUIR = ["__pycache__", "*.pyc", "_suites", "_suites*", "node_modules", "*.conflicto-*"]


def _excluido(rel, patrones):
    return any(fnmatch.fnmatch(parte, p) for parte in Path(rel).parts for p in patrones)


def _archivos(raiz, patrones):
    if not raiz.is_dir():
        return set()
    return {p.relative_to(raiz).as_posix() for p in raiz.rglob("*")
            if p.is_file() and not _excluido(p.relative_to(raiz).as_posix(), patrones)}


def _iguales(a, b):
    return a.is_file() and b.is_file() and filecmp.cmp(a, b, shallow=False)


def _merge3(destino, base, copia, etiqueta):
    """Devuelve (n_conflictos, bytes). n < 0 = git no pudo (binario, error)."""
    with tempfile.TemporaryDirectory() as tmp:
        actual = Path(tmp) / "actual"
        shutil.copyfile(destino, actual)
        r = subprocess.run(["git", "merge-file", "-p", "-L", "destino", "-L", "base", "-L", etiqueta,
                            str(actual), str(base), str(copia)],
                           capture_output=True, **kwargs_sin_ventana())
        return r.returncode, r.stdout


def fusionar(base, destino, copias, sub, patrones):
    choques, hechos = [], []
    for copia in copias:
        nombre = copia.name
        b, d, c = base / sub, destino / sub, copia / sub
        en_base, en_copia = _archivos(b, patrones), _archivos(c, patrones)
        for rel in sorted(en_copia | en_base):
            fb, fd, fc = b / rel, d / rel, c / rel
            if rel in en_copia and rel in en_base:
                if _iguales(fb, fc) or _iguales(fd, fc):
                    continue
                if not fd.is_file():
                    choques.append((nombre, rel, "cambiado en la copia y borrado en el destino"))
                elif _iguales(fd, fb):
                    hechos.append((nombre, rel, "copiado"))
                    shutil.copyfile(fc, fd)
                else:
                    n, salida = _merge3(fd, fb, fc, nombre)
                    if n == 0:
                        hechos.append((nombre, rel, "fusionado 3 vías"))
                        fd.write_bytes(salida)
                    else:
                        choques.append((nombre, rel, f"{n} conflicto(s)" if n > 0
                                        else "git merge-file no pudo (¿binario?)"))
                        if n > 0:
                            (fd.parent / f"{fd.name}.conflicto-{nombre}").write_bytes(salida)
            elif rel in en_copia:
                if not fd.is_file():
                    hechos.append((nombre, rel, "nuevo"))
                    fd.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(fc, fd)
                elif not _iguales(fd, fc):
                    choques.append((nombre, rel, "nuevo en la copia y distinto en el destino"))
            elif fd.is_file():
                if _iguales(fd, fb):
                    hechos.append((nombre, rel, "borrado"))
                    fd.unlink()
                else:
                    choques.append((nombre, rel, "borrado en la copia y cambiado en el destino"))
    return hechos, choques


def main():
    ap = argparse.ArgumentParser(description="Fusiona copias arregladas en 3 vías contra la base común.")
    ap.add_argument("--base", required=True, type=Path)
    ap.add_argument("--destino", required=True, type=Path)
    ap.add_argument("copias", nargs="+", type=Path)
    ap.add_argument("--sub", default="")
    ap.add_argument("--probar", action="store_true")
    ap.add_argument("--excluir", action="append", default=[])
    a = ap.parse_args()
    if not shutil.which("git"):
        sys.exit("falta git en el PATH")
    for p in [a.base, a.destino, *a.copias]:
        if not (p / a.sub).is_dir():
            sys.exit(f"no existe: {p / a.sub}")
    patrones = EXCLUIR + a.excluir
    if a.probar:
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copytree(a.destino / a.sub, Path(tmp) / a.sub, dirs_exist_ok=True,
                            ignore=lambda _d, nombres: [n for n in nombres if _excluido(n, patrones)])
            hechos, choques = fusionar(a.base, Path(tmp), a.copias, a.sub, patrones)
    else:
        hechos, choques = fusionar(a.base, a.destino, a.copias, a.sub, patrones)
    modo = "PRUEBA (no se escribió nada)" if a.probar else "aplicado"
    print(f"fusionar_copias · {modo} · {len(hechos)} cambio(s) · {len(choques)} conflicto(s)")
    for nombre, rel, que in hechos:
        print(f"  ✓ {nombre}: {rel} — {que}")
    for nombre, rel, que in choques:
        print(f"  ✗ {nombre}: {rel} — {que}")
    sys.exit(1 if choques else 0)


if __name__ == "__main__":
    main()
