"""Gráfico del ARCO DE ANIMACIÓN de apertura de los textos de «EL SONIDO QUE NO EXISTE» (lo que hace armar_video.py).

Panel 1: cómo entra UN renglón — recorrido (ease-out cúbico, 0,65 s) y opacidad (lineal, 0,45 s).
Panel 2: la secuencia de entradas de cada título (desde dónde y cuándo entra cada renglón/palabra).

Uso: .venv-voz/Scripts/python.exe scripts/sonido_que_no_existe/grafico_animacion.py <salida.png>
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

T_ENT, T_FADE = 0.65, 0.45
TINTA, TINTA2, GRILLA, FONDO = "#1f2329", "#5b6270", "#e6e8ec", "#ffffff"
AZUL, NARANJA = "#2a6fdb", "#e07b39"

# (título, [(renglón/palabra, desde_s relativo al título, dirección)])
SECUENCIA = [
    ("01 · ¿Y si el silencio / no existiera?", [("¿Y si el silencio", 0.0, "→"), ("no existiera?", 0.45, "↑")]),
    ("02 · Un sonido / sin fuente EXTERNA.", [("Un sonido", 0.0, "↓"), ("sin", 0.45, "←"), ("fuente", 0.80, "←"), ("EXTERNA.", 1.15, "↑")]),
    ("03 · Tu cerebro / también escucha.", [("Tu cerebro", 0.0, "←"), ("también escucha.", 0.40, "→")]),
    ("05 · The science / of sound.", [("The science", 0.0, "↓"), ("of sound.", 0.50, "↑")]),
]


def main():
    salida = sys.argv[1]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": TINTA,
                         "axes.labelcolor": TINTA2, "xtick.color": TINTA2, "ytick.color": TINTA2})
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 10.5), gridspec_kw={"height_ratios": [1, 1.15]}, facecolor=FONDO)

    # ---- panel 1: un renglón ----
    t = np.linspace(0, 0.9, 400)
    rec = 1 - (1 - np.clip(t / T_ENT, 0, 1)) ** 3
    opa = np.clip(t / T_FADE, 0, 1)
    a1.plot(t, rec * 100, color=AZUL, lw=2.4)
    a1.plot(t, opa * 100, color=NARANJA, lw=2.4)
    a1.text(0.66, 92, "recorrido (ease-out cúbico, 0,65 s)", color=TINTA, fontsize=10.5, va="top")
    a1.text(0.47, 70, "opacidad (lineal, 0,45 s)", color=TINTA, fontsize=10.5)
    for x, et in ((T_FADE, "0,45 s\nya opaco"), (T_ENT, "0,65 s\nen su lugar")):
        a1.axvline(x, color=GRILLA, lw=1.2, zorder=0)
        a1.text(x, 4, et, ha="center", fontsize=9, color=TINTA2, bbox=dict(fc=FONDO, ec="none", pad=1))
    a1.text(0.02, 52, "arranca rápido\ny frena suave", fontsize=9.5, color=TINTA2)
    a1.set_xlim(0, 0.9)
    a1.set_ylim(0, 105)
    a1.set_xlabel("segundos desde que entra el renglón")
    a1.set_ylabel("% del recorrido / de la opacidad")
    a1.set_title("Cómo entra un renglón  ·  recorrido: 160 px de costado · 110 px desde arriba o abajo",
                 loc="left", fontsize=12.5, fontweight="bold", pad=12)
    a1.grid(axis="y", color=GRILLA, lw=1)
    for s in ("top", "right"):
        a1.spines[s].set_visible(False)
    a1.legend(["recorrido", "opacidad"], loc="lower right", frameon=False)

    # ---- panel 2: secuencia por título ----
    y = 0
    yt, yl = [], []
    for tit, items in SECUENCIA:
        a2.text(-0.02, y + 0.15, tit, ha="left", fontsize=10.5, fontweight="bold", transform=a2.get_yaxis_transform())
        y -= 0.55
        for txt, t0, d in items:
            a2.barh(y, T_ENT, left=t0, height=0.38, color=AZUL, alpha=0.18, edgecolor="none")
            a2.barh(y, T_FADE, left=t0, height=0.38, color=AZUL, alpha=0.35, edgecolor="none")
            a2.plot([t0], [y], marker="o", ms=7, color=AZUL)
            a2.text(t0 + T_ENT + 0.04, y, f"{d}  {txt}", va="center", fontsize=10)
            yt.append(y)
            y -= 0.5
        y -= 0.35
    a2.text(0.02, y + 0.1, "05: además, slow push-in del título (+7 %) y de la onda azul (+12 %) hasta el final",
            fontsize=9.5, color=TINTA2)
    a2.set_ylim(y - 0.2, 0.5)
    a2.set_xlim(-0.05, 2.6)
    a2.set_yticks([])
    a2.set_xlabel("segundos desde que arranca el título  ·  punto = arranca · tramo oscuro = se vuelve opaco · claro = termina de llegar")
    a2.set_title("Secuencia de entradas  ·  flecha = hacia dónde se mueve al entrar", loc="left", fontsize=12.5,
                 fontweight="bold", pad=12)
    a2.grid(axis="x", color=GRILLA, lw=1)
    for s in ("top", "right", "left"):
        a2.spines[s].set_visible(False)
    a2.text(1.45, yt[3], "palabras repartidas en el plano;\nla última deja ≥ 1,9 s de lectura",
            fontsize=9, color=TINTA2, va="center")

    fig.tight_layout(h_pad=3)
    fig.savefig(salida, dpi=130, facecolor=FONDO)
    print("ok", salida)


if __name__ == "__main__":
    main()
