# -*- coding: utf-8 -*-
"""generar_ruidos_blancos.py — biblioteca de ruidos blancos (Leandro 20-10): TELE, MAQUINA, VENTILADOR generados con ffmpeg
(código propio, nada de terceros). LLUVIA = el `Ruido Blanco Lluvia.mp3` que ya existía (no se regenera).
Salida: `<EDIC>/SONIDOS-PG/ruido blanco/` (el playground no puede escribir en `SONIDOS/`, que es un junction al vigente).
Cada archivo: 24 s, loopeable (el final sigue sin salto en el principio), mismo RMS que la lluvia, mp3 48 kHz estéreo.
    python scripts/componer/generar_ruidos_blancos.py [--muestras]    (--muestras: 6 s de cada uno en Downloads/MUESTRA-RUIDO-<TIPO>.mp3)
"""
import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
DEST = EDIC / "SONIDOS-PG" / "ruido blanco"
LLUVIA = EDIC / "SONIDOS" / "ruido blanco" / "Ruido Blanco Lluvia.mp3"
SR = 48000
D = 24      # segundos generados; el loop se cierra con 2 s de crossfade → 22 s

# fuente (lavfi) + filtros de cada tipo
FUENTES = {
    # estática de TV analógica: blanco con banda alta + chisporroteo (clics sueltos) + leve zumbido de 15,7 kHz de barrido
    "tele": ("anoisesrc=c=white:r=48000:a=0.5:s=11:d=%d,highpass=f=1200,lowpass=f=16000[n];"
             "aevalsrc='if(lt(random(0),0.0006),(random(1)-0.5)*2.4,0)':s=48000:d=%d,highpass=f=2000[c];"
             "[n][c]amix=inputs=2:normalize=0" % (D, D)),
    # máquina de ruido blanco: rosa/blanco parejo, banda ancha sin picos
    "maquina": ("anoisesrc=c=pink:r=48000:a=0.5:s=22:d=%d,highpass=f=80,lowpass=f=9000[p];"
                "anoisesrc=c=white:r=48000:a=0.12:s=23:d=%d,lowpass=f=7000[w];[p][w]amix=inputs=2:normalize=0" % (D, D)),
}     # el ventilador (v3, 20-10) se sintetiza en numpy: `generar_ventilador()`


def lazo(x):
    """Cierra el loop: devuelve 22 s cuyo final sigue sin salto en su principio (crossfade lineal de 2 s, como `acrossfade`)."""
    n2, nA = 2 * SR, (D - 2) * SR
    A, B = x[:nA], x[nA:nA + n2]
    f = np.linspace(0, 1, n2)[:, None]
    return np.concatenate([B * (1 - f) + A[:n2] * f, A[n2:]])


def generar_ventilador():
    """Ventilador de pie (v3, Leandro 20-10: «no parece ventilador»): soplido de aire PAREJO y ancho (rosa, paso de banda
    150 Hz-6 kHz, sin graves) + «batido» de las aspas (AM suave 5 % a 55 Hz = 3 aspas × ~18 rev/s, y 3 % lento a 1,5 Hz
    «wom-wom») + zumbido de motor tenue (100/200 Hz a −30 dB del aire) + leve resonar de rejilla (pico estrecho ~1,5 kHz).
    Frecuencias con ciclos enteros en 22 s → el lazo no rompe la modulación."""
    t = np.arange(D * SR) / SR
    canales = []
    for semilla in (41, 42):          # dos ruidos independientes = aire ancho (estéreo)
        graf = ("anoisesrc=c=pink:r=48000:a=0.5:s=%d:d=%d,highpass=f=150:poles=2,highpass=f=150:poles=2,"
                "lowpass=f=6000:poles=2,lowpass=f=6000:poles=2,equalizer=f=1500:width_type=q:w=5:g=6" % (semilla, D))
        r = subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", graf, "-f", "f32le", "-ar", str(SR), "-ac", "1", "-"],
                           capture_output=True)
        if r.returncode or not r.stdout:
            sys.exit("!! ffmpeg falló: " + r.stderr.decode(errors="ignore")[-500:])
        aire = np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)[:len(t)]
        aire *= 1 + 0.05 * np.sin(2 * np.pi * 55 * t) + 0.03 * np.sin(2 * np.pi * 1.5 * t + 1.1)
        motor = np.sin(2 * np.pi * 100 * t) + 0.5 * np.sin(2 * np.pi * 200 * t + 0.7)
        motor *= (np.sqrt(np.mean(aire ** 2)) / np.sqrt(np.mean(motor ** 2))) * 10 ** (-30 / 20)
        canales.append(aire + motor)
    return np.stack(canales, axis=1).astype(np.float32)


def normalizar(x, ref_db, ref_pico):
    x = x * 10 ** ((ref_db - rms_db(x)) / 20)
    if np.max(np.abs(x)) > 0.98:
        x = x * 0.98 / np.max(np.abs(x))
    return x


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)


def leer(src):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2)


def generar(tipo, ref_db, ref_pico):
    graf = FUENTES[tipo] + "[x];[x]asplit[a][b];[a]atrim=0:%d,asetpts=N/SR/TB[a1];[b]atrim=%d:%d,asetpts=N/SR/TB[b1];" \
                            "[b1][a1]acrossfade=d=2,aformat=channel_layouts=stereo[o]" % (D - 2, D - 2, D)
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-filter_complex", graf, "-map", "[o]", "-f", "f32le", "-ar", str(SR), "-"],
                       capture_output=True)
    if r.returncode or not r.stdout:
        sys.exit("!! ffmpeg falló: " + r.stderr.decode(errors="ignore")[-500:])
    x = np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2).copy()
    x *= 10 ** ((ref_db - rms_db(x)) / 20)
    if np.max(np.abs(x)) > ref_pico * 1.0 and np.max(np.abs(x)) > 0.98:       # sólo evita clipping
        x *= 0.98 / np.max(np.abs(x))
    return x


def escribir(x, ruta, dur=None):
    if dur:
        x = x[:int(dur * SR)]
    ruta.parent.mkdir(parents=True, exist_ok=True)
    p = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "libmp3lame",
                        "-q:a", "2", str(ruta)], input=x.astype(np.float32).tobytes(), capture_output=True)
    if p.returncode:
        sys.exit("!! ffmpeg mp3 falló: " + p.stderr.decode(errors="ignore")[-400:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--muestras", action="store_true")
    ap.add_argument("--solo", help="regenerar sólo este tipo (tele|maquina|ventilador)")
    a = ap.parse_args()
    ll = leer(LLUVIA)
    ref_db, ref_pico = rms_db(ll), float(np.max(np.abs(ll)))
    print(f"lluvia: RMS {ref_db:.1f} dB, pico {ref_pico:.2f}, {len(ll) / SR:.1f} s")
    for t in list(FUENTES) + ["ventilador"]:
        if a.solo and t != a.solo:
            continue
        x = normalizar(lazo(generar_ventilador()), ref_db, ref_pico) if t == "ventilador" else generar(t, ref_db, ref_pico)
        escribir(x, DEST / f"Ruido Blanco {t.capitalize()}.mp3")
        print(f"{t}: {len(x) / SR:.1f} s, RMS {rms_db(x):.1f} dB, pico {np.max(np.abs(x)):.2f}")
        if a.muestras:
            escribir(x, EDIC.parent / f"MUESTRA-RUIDO-{t.upper()}.mp3", 6)


if __name__ == "__main__":
    main()
