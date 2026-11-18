# -*- coding: utf-8 -*-
"""papelera_protegidos.py — ¿hay en la Papelera algo que JAMÁS se borra, y se perdió algo protegido? (04-11)

Leandro 04-11: «entonces recuperaste de la papelera lo que te dije que no se borraba, cierto?». Lo protegido es
`liberar_tandas.motivo_siempre()`: CUERPO EDITADO · CARD · INSERT · CLIP B-ROLL.

    python -P scripts/sistema/papelera_protegidos.py              # sólo lectura: qué hay y qué se perdió
    python -P scripts/sistema/papelera_protegidos.py --restaurar  # devuelve lo protegido a su ruta original (si está libre)

1. Papelera de C: — lee cada `$I` (ruta original exacta; un `$R` carpeta se recorre) y aplica `motivo_siempre`.
2. Lo que `archivar_tandas.py` ya mandó (líneas «· Papelera —» de cada `_ARCHIVADO.md`): ¿sigue en la Papelera, volvió al
   disco, o se fue PARA SIEMPRE (alguien la vació)? Lo protegido perdido se lista con su motivo y, si era «duplicado exacto
   de X», si X sigue (entonces no se perdió nada).
`--restaurar` nunca pisa: ruta ocupada → la deja en la Papelera y lo dice. Restaurar = mover el `$R` y borrar su `$I`.
"""
import datetime as dt
import os
import re
import shutil
import struct
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import liberar_tandas as L  # noqa: E402

D = Path(os.path.expanduser("~")) / "Downloads"
BIN = Path("C:/$Recycle.Bin")
norm = lambda p: os.path.normcase(os.path.abspath(str(p)))  # noqa: E731
LINEA = re.compile(r"^- `(?P<rel>[^`]+)` · (?P<mb>[\d.]+) MB · Papelera — (?P<motivo>.*)$")


def leer_i(i):
    b = Path(i).read_bytes()
    ver, size, ft = struct.unpack_from("<qqq", b, 0)
    if ver == 2:
        ruta = b[28:28 + 2 * struct.unpack_from("<i", b, 24)[0]].decode("utf-16-le").rstrip("\0")
    else:
        ruta = b[24:24 + 520].decode("utf-16-le").split("\0")[0]
    return ruta, size, dt.datetime(1601, 1, 1, tzinfo=dt.timezone.utc) + dt.timedelta(microseconds=ft / 10)


def en_papelera():
    """-> [(ruta_original_de_cada_archivo, $R_de_ese_archivo, $I_del_elemento, $R_del_elemento, fecha)]."""
    out = []
    for sid in BIN.iterdir() if BIN.exists() else []:
        try:
            fichas = list(sid.glob("$I*"))
        except OSError:
            continue                                   # carpeta de otro usuario
        for i in fichas:
            r = i.with_name("$R" + i.name[2:])
            if not r.exists():
                continue
            try:
                orig, _, t = leer_i(i)
            except (OSError, struct.error):
                continue
            if r.is_dir():
                for raiz, _, fs in os.walk(r):
                    for f in fs:
                        p = os.path.join(raiz, f)
                        out.append((os.path.join(orig, os.path.relpath(p, r)), p, i, r, t))
            else:
                out.append((orig, str(r), i, r, t))
    return out


def tipo(p):
    m = L.motivo_siempre(p)
    return None if not m else ("CUERPO EDITADO" if m == L.CUERPO_MOTIVO else L.es_material_guardado(p))


def main(argv):
    restaurar = "--restaurar" in argv
    pap = en_papelera()
    print(f"Papelera de C: {len(pap)} archivos")
    prot = [(o, r, i, re_, t, tipo(o)) for o, r, i, re_, t in pap if tipo(o)]
    for o, r, i, re_, t, ti in prot:
        ocupada = os.path.exists(o)
        print(f"  EN LA PAPELERA  {ti:14} {o}" + ("  (ruta ocupada: no se pisa)" if ocupada else ""))
        if restaurar and not ocupada and Path(re_).is_file():
            os.makedirs(os.path.dirname(o), exist_ok=True)
            shutil.move(str(re_), o)
            Path(i).unlink()
            print("    → restaurado")
    if prot and not restaurar:
        print("  → `--restaurar` los devuelve a su ruta original")
    if not prot:
        print("  nada protegido en la Papelera")
    ruta_pap = {norm(o) for o, *_ in pap}
    est = Counter()
    perdidos = []
    for ind in D.rglob("_ARCHIVADO.md"):
        if len(ind.relative_to(D).parts) > 4:
            continue
        for ln in ind.read_text(encoding="utf-8").splitlines():
            m = LINEA.match(ln)
            if not m:
                continue
            p = D / m["rel"]
            e = "en la Papelera" if norm(p) in ruta_pap else ("de vuelta en el disco" if p.exists() else "PARA SIEMPRE")
            est[e] += 1
            ti = tipo(p)
            if ti and e == "PARA SIEMPRE":
                c = re.search(r"duplicado exacto de (.+)$", m["motivo"])
                queda = c and (D / c[1].strip().replace("\\", "/")).exists()
                perdidos.append((ti, m["rel"], m["motivo"], queda))
    print(f"\nlo que archivar_tandas mandó a la Papelera: " + " · ".join(f"{e} {n}" for e, n in est.most_common()))
    for ti, rel, mot, queda in perdidos:
        print(f"  PERDIDO  {ti:14} {rel}  ({'su copia SIGUE: no se perdió nada' if queda else mot[:70]})")
    if not perdidos:
        print("  nada protegido perdido")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
