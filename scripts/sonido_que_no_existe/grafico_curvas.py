"""Compara las curvas de entrada (easing) que usan los editores: expo, quint, Material, cúbica (la nuestra), Easy Ease y back.

Uso: .venv-voz/Scripts/python.exe scripts/sonido_que_no_existe/grafico_curvas.py <salida.png>
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

CURVAS = [  # (nombre, bezier x1,y1,x2,y2, color, grosor)
    ("Ease-out EXPO · 0.16, 1, 0.3, 1 (editorial / cine)", (0.16, 1, 0.3, 1), "#2a6fdb", 2.8),
    ("Ease-out QUINT · 0.22, 1, 0.36, 1", (0.22, 1, 0.36, 1), "#00a3a3", 2.2),
    ("Material emphasized · 0.05, 0.7, 0.1, 1", (0.05, 0.7, 0.1, 1), "#8a5cf6", 2.2),
    ("Ease-out CÚBICA · 0.33, 1, 0.68, 1 (la del video hoy)", (0.33, 1, 0.68, 1), "#e07b39", 2.8),
    ("Easy Ease de After Effects · 0.33, 0, 0.67, 1", (0.33, 0, 0.67, 1), "#9aa1ad", 2.0),
    ("Back / overshoot · 0.34, 1.56, 0.64, 1 (juguetón)", (0.34, 1.56, 0.64, 1), "#d64550", 1.6),
]


def bezier(p, n=400):
    x1, y1, x2, y2 = p
    s = np.linspace(0, 1, 4000)
    bx = 3 * (1 - s) ** 2 * s * x1 + 3 * (1 - s) * s ** 2 * x2 + s ** 3
    by = 3 * (1 - s) ** 2 * s * y1 + 3 * (1 - s) * s ** 2 * y2 + s ** 3
    t = np.linspace(0, 1, n)
    return t, np.interp(t, bx, by)


def main():
    fig, ax = plt.subplots(figsize=(10, 6.6), facecolor="#ffffff")
    for nombre, p, col, lw in CURVAS:
        t, y = bezier(p)
        ax.plot(t, y * 100, color=col, lw=lw, label=nombre)
    ax.axhline(100, color="#e6e8ec", lw=1, zorder=0)
    ax.set_xlim(0, 1)
    ax.set_ylim(-5, 115)
    ax.set_xlabel("tiempo de la entrada (0 = arranca · 1 = termina)", color="#5b6270")
    ax.set_ylabel("% del recorrido", color="#5b6270")
    ax.set_title("Curvas de entrada de texto\nmás arriba a la izquierda = sale más rápido y se asienta más largo",
                 loc="left", fontsize=12, fontweight="bold", pad=12)
    ax.grid(color="#e6e8ec", lw=1)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="lower right", frameon=False, fontsize=9.5)
    fig.tight_layout()
    fig.savefig(sys.argv[1], dpi=130)
    print("ok")


if __name__ == "__main__":
    main()
