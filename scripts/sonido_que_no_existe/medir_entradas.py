"""MIDE en el video las entradas de título y las compara con la curva PROGRAMADA; arma cuadros recortados + gráfico.

Por título: 8 cuadros reales recortados al texto (con su segundo) y un gráfico con:
  · px que faltan recorrer según la curva programada (línea fina) · lo MEDIDO en el video (línea gruesa)
  · opacidad programada (naranja). La medición sigue el texto blanco: sólo «ve» el texto cuando ya es bastante opaco.
Uso: .venv-voz/Scripts/python.exe scripts/sonido_que_no_existe/medir_entradas.py <video.mp4> <salida.png>
"""
import subprocess
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

W, H, FPS = 1080, 1920, 30
# (título, inicio del renglón, curva, duración, recorrido px, eje, franja y0-y1, recorte x0-x1)
ENTRADAS = [
    ("01 · «¿Y si el silencio» → (expo 0,9 s)", 1.6, "expo", 0.9, 160, "x", 300, 430, 60, 1020),
    ("02 · «Un sonido» ↓ (quint 0,5 s)", 6.0, "quint", 0.5, 110, "y", 180, 440, 200, 880),
    ("03 · «Tu cerebro» ← (expo 0,8 s)", 16.5, "expo", 0.8, 160, "x", 280, 450, 60, 1020),
    ("01 · «no existiera?» ↑ (expo 0,9 s)", 2.05, "expo", 0.9, 110, "y", 430, 680, 150, 930),
    ("02 · «EXTERNA.» ↑ (quint 0,5 s) — la franja incluye «sin fuente», ya quietas", 7.15, "quint", 0.5, 110, "y", 430, 680, 600, 1060),
    ("03 · «también escucha.» → (expo 0,8 s)", 16.9, "expo", 0.8, 160, "x", 440, 610, 30, 1050),
    ("05 · «The science» ↓ (expo 1,2 s)", 30.6, "expo", 1.2, 110, "y", 180, 440, 200, 880),
    ("05 · «of sound.» ↑ (expo 1,2 s)", 31.1, "expo", 1.2, 110, "y", 430, 680, 200, 880),
]
FALTA = {"expo": lambda p: 2 ** (-10 * p), "quint": lambda p: (1 - p) ** 5, "cubica": lambda p: (1 - p) ** 3}


def cuadros(video, t0, t1):
    n = int(round((t1 - t0) * FPS))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", video, "-frames:v", str(n), "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)


def main():
    video, salida = sys.argv[1], sys.argv[2]
    fig = plt.figure(figsize=(14, 4.6 * len(ENTRADAS)))
    gs = fig.add_gridspec(len(ENTRADAS), 2, width_ratios=[1.25, 1], hspace=0.45, wspace=0.12)
    for i, (nom, t0, curva, dur, dist, eje, y0, y1, x0, x1) in enumerate(ENTRADAS):
        a, b = t0 - 0.1, t0 + dur + 0.4
        fr = cuadros(video, a, b)
        t = a + np.arange(len(fr)) / FPS
        banda = fr[:, y0:y1, x0:x1, :].astype(np.int32)
        # texto = lo que CAMBIA contra el cuadro de antes de la entrada (sirve para texto de cualquier color);
        # en fondos que se mueven mucho (oído con zoom, cerebro) puede sumar algo de ruido
        blanco = np.abs(banda - banda[0]).sum(axis=3) > 150
        pos = np.array([(np.nonzero(m)[1].mean() if eje == "x" else np.nonzero(m)[0].mean()) if m.sum() > 60 else np.nan
                        for m in blanco])
        final = np.nanmedian(pos[-6:])
        medido = np.abs(pos - final)
        p = np.clip((t - t0) / dur, 0, 1)
        prog = dist * FALTA[curva](p)
        prog[t < t0] = dist
        opa = np.clip((t - t0) / 0.3, 0, 1)
        # cuadros recortados: 8 repartidos en la entrada (2 filas × 4)
        sel = np.linspace(0, len(fr) - 1, 8).astype(int)
        filas = []
        for r in range(2):
            filas.append(np.concatenate([np.pad(fr[k, y0:y1, x0:x1, :], ((4, 4), (4, 4), (0, 0)), constant_values=40)
                                         for k in sel[r * 4:(r + 1) * 4]], axis=1))
        grilla = np.concatenate(filas, axis=0)
        ax0 = fig.add_subplot(gs[i, 0])
        ax0.imshow(grilla)
        ch, cw = (y1 - y0) + 8, (x1 - x0) + 8
        for j, k in enumerate(sel):
            ax0.text((j % 4) * cw + 10, (j // 4) * ch + 22, f"{t[k]:.2f} s", color="#ffd166", fontsize=8.5)
        ax0.set_title(nom + " — cuadros reales recortados", loc="left", fontsize=11, fontweight="bold")
        ax0.set_xticks([])
        ax0.set_yticks([])
        ax1 = fig.add_subplot(gs[i, 1])
        ax1.plot(t, prog, color="#2a6fdb", lw=1.4, ls="--", label=f"programado ({curva}): px que faltan")
        ax1.plot(t, medido, color="#2a6fdb", lw=3, label="medido en el video: px que faltan")
        ax1.plot(t, opa * dist, color="#e07b39", lw=1.8, label="opacidad programada (0→100 %)")
        ax1.axvline(t0, color="#cfd3da", lw=1)
        ax1.set_ylim(-5, dist * 1.08)
        ax1.set_xlabel("segundo del video")
        ax1.set_ylabel("px")
        ax1.grid(color="#eceef1")
        for s in ("top", "right"):
            ax1.spines[s].set_visible(False)
        ax1.legend(frameon=False, fontsize=8.5, loc="upper right")
        visto = np.nanmax(medido) if np.isfinite(medido).any() else 0
        ax1.set_title(f"se programaron {dist} px · se VEN {visto:.0f} px", loc="left", fontsize=10.5)
        print(f"{nom}: programado {dist} px · visto {visto:.0f} px")
    fig.savefig(salida, dpi=105, bbox_inches="tight")
    print("ok", salida)


if __name__ == "__main__":
    main()
