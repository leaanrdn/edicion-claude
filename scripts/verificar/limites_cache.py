"""limites_cache.py - calcula y guarda las senales por cuadro de `limites_plano.rasgos` de cada video (pickle), para iterar reglas de fusion
sin volver a decodificar. Uso: python scripts/verificar/limites_cache.py <carpeta_videos> <carpeta_cache> [patron]
"""
import pickle
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import limites_plano as lp  # noqa: E402


def main(a):
    vids, out = Path(a[0]), Path(a[1])
    pat = a[2] if len(a) > 2 else "R68-jj*.mp4"
    out.mkdir(parents=True, exist_ok=True)
    for v in sorted(vids.glob(pat)):
        dst = out / (v.stem + ".pkl")
        if dst.exists():
            continue
        t = time.time()
        R = lp.rasgos(str(v))
        R["t_total"] = round(time.time() - t, 1)
        dst.write_bytes(pickle.dumps(R))
        print(v.stem, R["n"], {k: x for k, x in R.items() if k.startswith("t_")}, flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
