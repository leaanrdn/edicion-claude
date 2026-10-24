"""g10: fin de frase por energía en el audio del material. Uso: python g10_fin.py [clave ...]"""
import subprocess, sys, numpy as np
D = 'C:/Users/user/Downloads/'; FO = D + 'FOUNDER/'
A = D + '_PRUEBA-SISTEMA-22-10/ad4/edit/_compose/voz.wav'
CD = FO + 'FOUNDER-CUERPO-ESCEPTICOS/ad1/03.mp4'; CC = FO + 'FOUNDER-CUERPO-ESCEPTICOS/ad1/02.mp4'
CF = FO + 'FOUNDER-R4-JOACO/ad6/03.mp4'
B = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_work/B_12.9.mp4'
M = {'CIFRA': (B, 0, 4.6), 'ESCALA': (CD, 7.0, 6.2), 'POPOUT': (A, 1.5, 3.0), 'TARJETA': (CD, 4.0, 7.9),
     'X2': (CD, 8.0, 3.0), 'X3': (FO + 'FOUNDER-H39-FIN-DE-ANIO/ad10/01.mp4', 3.6, 5.3), 'v01d': (A, 1.1, 3.6),
     'v08a': (A, 5.1, 2.96), 'v08b': (A, 0.9, 3.0), 'v10c': (CC, 20.9, 3.6), 'v11a': (A, 1.6, 5.6),
     'CTA': (CF, 16.3, 3.2), 'v11c': (CF, 16.5, 3.0)}


def env(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32)
    return np.array([np.sqrt(np.mean(a[i:i + 320] ** 2)) for i in range(0, len(a) - 319, 320)])


if __name__ == '__main__':
    for k, (p, t0, d) in M.items():
        if len(sys.argv) > 1 and k not in sys.argv[1:]:
            continue
        e = env(p); tot = len(e) * 0.02; ref = np.percentile(e, 90); thr = 0.12 * ref
        end = t0 + d
        sil = []; i = 0
        while i < len(e):
            if e[i] < thr:
                j = i
                while j < len(e) and e[j] < thr:
                    j += 1
                if (j - i) * 0.02 >= 0.15:
                    sil.append((round(i * .02, 2), round(j * .02, 2)))
                i = j
            else:
                i += 1
        near = [s for s in sil if s[1] > end - 0.8 and s[0] < end + 3]
        l4 = e[int((end - 0.4) / .02):int(end / .02)].mean() / ref if end <= tot else -1
        print(k, 'src', round(tot, 2), 'end', round(end, 2), 'voz%.2f' % l4, 'sil', near)
