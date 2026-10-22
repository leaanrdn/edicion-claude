"""¿Qué hay en los píxeles que RVM pierde y el viejo conserva (el frasco)? valores de alfa RVM, diff vs placa, elegibilidad."""
import sys
from pathlib import Path
import numpy as np
sys.argv = [sys.argv[0], sys.argv[1]]
exec(open(Path(__file__).parent / "proto_placa.py", encoding="utf-8").read().split("# candidato:")[0])
old = leer(D / "tramo_alfa.mp4", pw, ph)[..., 0][:n] > 127
conobj = np.asarray(obj_sam).reshape(n, -1).any(1)
idx = np.where(conobj)[0][::12]
okn = ok.cpu().numpy()
for i in idx:
    f = old[i] & ~al[i]
    f = ndimage.binary_opening(f, iterations=2)
    if f.sum() < 200:
        print(i, "falta chica", int(f.sum()))
        continue
    v = np.asarray(rvm[i])[f]
    x = torch.from_numpy(fr[i]).to(dev).permute(2, 0, 1).float()
    xs = F.avg_pool2d(x[None], 5, 1, 2)[0]
    d = (xs - pl).abs().amax(0).cpu().numpy()[f]
    print(f"cuadro {i}: falta {int(f.sum())} px ({100 * f.mean():.2f}%) rvm alfa med {np.median(v):.0f} p90 {np.percentile(v, 90):.0f} | diff placa med {np.median(d):.0f} | elegible {100 * okn[f].mean():.0f}% | dentro de silueta cerrada: {100 * (ndimage.binary_fill_holes(al[i]) & f).sum() / f.sum():.0f}%")
