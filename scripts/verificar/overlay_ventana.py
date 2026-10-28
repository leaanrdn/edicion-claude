#!/usr/bin/env python3
"""overlay_ventana.py - ¿el overlay pegado con overlay_alfa.py está EXACTAMENTE en su ventana? (sin mirar cuadros)

(28-10, EDITOR H68-DD ad1: sello 60 DÍAS y flecha se verificaban a mano con ffmpeg blend=difference; 2.ª vez -> script.)

    python scripts/verificar/overlay_ventana.py <video_CON_overlay> <video_SIN_overlay> --caja X,Y,W,H --t0 T0 --hasta T1
        [--umbral 40] [--margen 0.5]

Compara, cuadro a cuadro, SÓLO el recorte --caja (x,y = los de overlay_alfa; W,H = el lienzo del overlay, p. ej. el sello 668x530 en 206,1213;
la flecha 1080x1920 en 0,0 o su region_con_nube 264x382 en 408,1469) entre el video CON el overlay y el mismo video SIN él (p. ej.
FINAL CLAUDE/<T>-<p>.mp4 vs edit/final_flecha_sello.mp4), de t0-margen a hasta+margen. Un cuadro "tiene overlay" si la diferencia máxima de luma
(blend=difference + signalstats YMAX) supera --umbral (default 40: el ruido del re-encode es <= ~12, el overlay >= ~100).
Esperado: con overlay los cuadros round(t0*fps) .. round(hasta*fps)-1 (sale SECO: el 1.er cuadro del tramo siguiente ya no lo lleva) y ninguno fuera.
Los tiempos son del ARMADO (los mismos que --t0/--hasta de overlay_alfa.py).
rc 0 = coincide · rc 1 = no coincide (dice qué cuadros sobran/faltan) · rc 2 = error de medición.
Si el overlay está sobre OTRO overlay ya pegado (flecha + sello), pasá como <video_SIN> el que tiene sólo el anterior.
"""
import argparse
import subprocess
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def fps_de(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                        "-of", "default=nw=1:nk=1", video], capture_output=True, text=True)
    txt = (r.stdout or "").strip().splitlines()
    if not txt:
        raise RuntimeError(f"ffprobe no leyó el fps de {video}: {(r.stderr or '').strip()[:200]}")
    n, _, d = txt[0].partition("/")
    return float(n) / float(d or 1)


def ymax_por_cuadro(con, sin, caja, cuadro0, n, fps):
    """YMAX de |con - sin| en la caja para los cuadros cuadro0 .. cuadro0+n-1.

    Se elige por NÚMERO de cuadro (select n), no por -ss: el seek por tiempo cae medio cuadro corrido según el
    start_time/B-frames de cada archivo (28-10: dio un cuadro de más y un conteo 51 vs 52). Cuesta decodificar desde el
    principio (-t corta en el último cuadro pedido)."""
    x, y, w, h = caja
    sel = f"select='between(n,{cuadro0},{cuadro0 + n - 1})'"
    fc = (f"[0:v]{sel},crop={w}:{h}:{x}:{y}[a];[1:v]{sel},crop={w}:{h}:{x}:{y}[b];"
          "[a][b]blend=all_mode=difference,signalstats,metadata=mode=print:key=lavfi.signalstats.YMAX:file=-")
    corte = f"{(cuadro0 + n + 2) / fps:.4f}"
    cmd = ["ffmpeg", "-v", "error", "-t", corte, "-i", con, "-t", corte, "-i", sin,
           "-filter_complex", fc, "-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    vals = []
    for linea in (r.stdout or "").splitlines():
        if "lavfi.signalstats.YMAX=" in linea:
            vals.append(float(linea.split("=")[1]))
    if r.returncode != 0 or not vals:
        raise RuntimeError(f"ffmpeg falló (rc {r.returncode}): {(r.stderr or '').strip()[:300]}")
    return vals


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("con", help="video CON el overlay pegado")
    ap.add_argument("sin", help="el mismo video SIN el overlay")
    ap.add_argument("--caja", required=True, help="X,Y,W,H del recorte (lienzo del overlay en el cuadro)")
    ap.add_argument("--t0", type=float, required=True, help="segundo del ARMADO donde entra (el --t0 de overlay_alfa)")
    ap.add_argument("--hasta", type=float, required=True, help="segundo donde sale seco (el --hasta de overlay_alfa)")
    ap.add_argument("--umbral", type=float, default=40.0, help="YMAX por encima del cual hay overlay (default 40)")
    ap.add_argument("--margen", type=float, default=0.5, help="segundos a mirar antes/después de la ventana (default 0.5)")
    a = ap.parse_args()
    try:
        caja = [int(v) for v in a.caja.split(",")]
        assert len(caja) == 4
        fps = fps_de(a.con)
        esp_ini = round(a.t0 * fps)
        esp_fin = round(a.hasta * fps) - 1
        c0 = max(0, esp_ini - round(a.margen * fps))
        c1 = esp_fin + round(a.margen * fps)
        n = c1 - c0 + 1
        vals = ymax_por_cuadro(a.con, a.sin, caja, c0, n, fps)
    except Exception as e:  # noqa: BLE001
        print(f"overlay_ventana: ERROR de medición: {e}")
        return 2
    if len(vals) != n:
        print(f"overlay_ventana: ERROR: pedí {n} cuadros y ffmpeg devolvió {len(vals)} (¿los dos videos tienen distinto largo/fps?)")
        return 2
    cuadros = {c0 + i: v for i, v in enumerate(vals)}
    presentes = sorted(c for c, v in cuadros.items() if v > a.umbral)
    esperados = range(esp_ini, esp_fin + 1)
    faltan = [c for c in esperados if c not in presentes]
    sobran = [c for c in presentes if c < esp_ini or c > esp_fin]
    dentro = [cuadros[c] for c in esperados if c in cuadros]
    fuera = [v for c, v in cuadros.items() if c < esp_ini or c > esp_fin]
    t = lambda c: f"{c / fps:.4f}"  # noqa: E731
    print(f"overlay_ventana: caja {a.caja} · ventana esperada {a.t0}-{a.hasta} s = cuadros {esp_ini}-{esp_fin} "
          f"({len(esperados)}) · miré {c0}-{c1} · umbral YMAX {a.umbral:g}")
    if presentes:
        print(f"  con overlay: cuadros {presentes[0]}-{presentes[-1]} (t {t(presentes[0])}-{t(presentes[-1])}) · {len(presentes)} cuadros")
    else:
        print("  con overlay: NINGÚN cuadro supera el umbral")
    if dentro:
        print(f"  YMAX dentro de la ventana: min {min(dentro):g} · max {max(dentro):g} · fuera: max {max(fuera) if fuera else 0:g}")
    if faltan or sobran:
        if faltan:
            print(f"  ROJO: faltan {len(faltan)} cuadros con overlay dentro de la ventana: {faltan[:6]}{'...' if len(faltan) > 6 else ''} "
                  f"(t {t(faltan[0])}-{t(faltan[-1])})")
        if sobran:
            print(f"  ROJO: sobran {len(sobran)} cuadros con overlay FUERA de la ventana: {sobran[:6]}{'...' if len(sobran) > 6 else ''} "
                  f"(t {t(sobran[0])}-{t(sobran[-1])})")
        if faltan == [esp_ini] and sobran == [esp_fin + 1]:
            print("  PISTA: el overlay corrió UN cuadro (t0/hasta redondeados HACIA ARRIBA a 4 decimales: overlay_alfa entra en el 1.er cuadro con "
                  f"t >= t0 y sale con t < hasta). Re-pegá con t0 = {esp_ini / fps - 0.0001:.4f} y hasta = {(esp_fin + 1) / fps - 0.0001:.4f} "
                  "(un poco MENOS que k/fps), y --forzar si la salida ya existe.")
        return 1
    print("  OK: el overlay está en todos los cuadros de la ventana y en ninguno fuera (sale seco en el corte)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
