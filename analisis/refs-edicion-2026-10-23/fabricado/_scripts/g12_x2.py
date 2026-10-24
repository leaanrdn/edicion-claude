"""G10 (23-10) · v01b_REPETIDA-X2 hasta el fin de la frase: «...a la mañana y 15 gotas a la noche,» (coma + silencio 11,18-11,52) -> corta en 11,28.
Idéntico a eventual_lote1.v01b salvo dur 3,0 -> 3,28. Python: .venv-voz."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eventual_lote1 import *


def v01b():
    s0, dur = 8.0, 4.95      # g12: hasta el fin de la ORACION «...debajo de la lengua» (12,88; silencio hasta 13,10)
    s_sub = 60
    s_num = int(round(110 / 0.727))
    mkS = lambda t: mk(t, fnt(INTER, s_sub, [14, 600]), BLANCO, shadow=(7, .35, 2))
    chin = 940
    y_sub = chin + 270
    pal = [('son', 8.50, 8.92), ('gotas', 8.92, 9.22), ('a la', 9.22, 9.50), ('mañana', 9.50, 9.76), ('y', 9.76, 10.04), ('gotas', 10.38, 10.72),
           ('a la', 10.72, 10.94), ('noche', 10.94, 11.30), ('muy', 7.68, 7.92), ('fácil', 7.92, 8.50),
           ('debajo', 11.68, 12.06), ('de la', 12.06, 12.38), ('lengua', 12.38, 12.95)]
    sub = Sub(pal, mkS, 540, y_sub, s0, fade=0)
    num = mk('15', fnt(INTER, s_num, [14, 800]), BLANCO, shadow=(8, .4, 3))
    ev = [(f_(8.58, s0), (830, 250)), (f_(10.04, s0), (300, 545))]
    f_end = f_(10.78, s0)

    def pf(n, fr):
        sub.draw(fr, n)
        if n < f_end:
            for f0, (x, y) in ev:
                if n >= f0:
                    place(fr, num, x, y)
        return fr
    seg = renderizar('v01b_REPETIDA-X2', CLIP_D, s0, dur, pf)
    par('v01b_REPETIDA-X2', 'Palabra repetida x2', 'v01', 34.4, 37.4, '15', 8.58 - s0)
    return seg


if __name__ == '__main__':
    print('x2 render s:', v01b())
