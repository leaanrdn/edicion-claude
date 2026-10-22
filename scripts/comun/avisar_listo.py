"""Sonido en la PC cuando un video queda listo (hook, cuerpo o completo).

Leandro 20-10: «haz un sonido en el dispositivo siempre que termines de editar un hook, cuerpo o completo. así me
entero». Lo llaman `scripts/entregar.py` (toda pieza entregada) y `scripts/componer/hook_mas_cuerpo.py` (completo).
Sin ventana de consola (winsound, en el mismo proceso). `AVISO_SONIDO=0` lo apaga (pruebas, PLAYGROUND).

    python scripts/comun/avisar_listo.py      # prueba el sonido
"""
import os


def sonar():
    if os.environ.get("AVISO_SONIDO") == "0":
        return
    try:
        import winsound
        for f, ms in ((880, 160), (1175, 160), (1568, 260)):   # tres notas que suben
            winsound.Beep(f, ms)
    except Exception:
        pass   # sin parlante / no Windows: el aviso nunca rompe la entrega


if __name__ == "__main__":
    sonar()
