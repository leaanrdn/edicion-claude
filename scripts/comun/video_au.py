# -*- coding: utf-8 -*-
"""video_au.py — el EMPALME sin re-codificar del parche por ventana (07-10, scripts/componer/parche_ventana.py).

Qué resuelve: reemplazar los cuadros [f0, f1) de un entregable H.264 por otros recién codificados SIN tocar ni un bit de
los demás. Se trabaja por UNIDAD DE ACCESO (un cuadro = una AU) sobre el flujo Annex-B, nunca por segundos:

  1. `ffmpeg -c copy -bsf:v h264_mp4toannexb,h264_metadata=aud=insert` → flujo con un delimitador (NAL 9) por cuadro.
  2. se parte en AUs; una AU es IDR si trae un NAL tipo 5. Con `open_gop=0` (x264 por default) cada IDR reinicia el orden de
     visualización: los cuadros ANTERIORES en orden de decodificación son también los anteriores en pantalla →
     índice de AU == índice de cuadro, y un IDR es un punto de corte limpio.
  3. salida = AUs viejas [0, f0) + AUs nuevas (la ventana, que empieza en IDR) + AUs viejas [f1, N) → se vuelven a
     empaquetar en MP4 con `-c copy` (la 1.ª AU nueva y la f1 vieja son IDR, que lleva su SPS/PPS adelante).
Todo en memoria / por pipe: no escribe archivos intermedios (el disco de esta máquina anda en ~0 libres).

API: leer_au(mp4) · idr(aus) · empalmar(viejo, nuevo_ventana, f0, f1, audio, salida) · info_codificacion(mp4)
"""
import re
import subprocess
from pathlib import Path

BSF = "h264_mp4toannexb,h264_metadata=aud=insert"


def volcar(mp4):
    """Annex-B del primer stream de video, con AUD, en bytes."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-map", "0:v:0", "-c", "copy", "-bsf:v", BSF,
                        "-f", "h264", "pipe:1"], capture_output=True)
    if r.returncode or not r.stdout:
        raise RuntimeError(f"no pude volcar {mp4}: {r.stderr[-300:].decode(errors='replace')}")
    return r.stdout


def partir(data):
    """[(inicio, fin, es_idr)] por AU. Una AU empieza en cada NAL tipo 9 (AUD)."""
    # posiciones de los start codes 00 00 01 (el 4.º byte 00 de un start code de 4 queda del lado de la AU anterior: ok)
    pos = [m.start() for m in re.finditer(b"\x00\x00\x01", data)]
    nals = [(p, data[p + 3] & 0x1F) for p in pos if p + 3 < len(data)]
    aus, ini, idr, vcl = [], None, False, False
    for i, (p, t) in enumerate(nals):
        if t == 9:
            if ini is not None and not vcl:
                continue          # AUD repetido (el flujo ya traía el suyo y se insertó otro): sigue la MISMA AU
            if ini is not None:
                aus.append((ini, p_start(data, p), idr))
            ini, idr, vcl = p_start(data, p), False, False
        elif 1 <= t <= 5:
            vcl = True
            if t == 5:
                idr = True
    if ini is not None:
        aus.append((ini, len(data), idr))
    return aus


def p_start(data, p):
    """inicio real del start code (3 o 4 bytes) que empieza en p"""
    return p - 1 if p > 0 and data[p - 1] == 0 else p


def leer_au(mp4):
    d = volcar(mp4)
    return d, partir(d)


def idr(aus):
    return [i for i, a in enumerate(aus) if a[2]]


def empalmar(viejo, nuevo, f0, f1, audio, salida, fps=30):
    """viejo: mp4 entregable · nuevo: mp4 de la ventana (n = f1−f0 cuadros, 1.º IDR) · audio: archivo de audio completo
    → salida mp4 (video: copia de los bits viejos fuera de [f0,f1)). Devuelve dict con los conteos."""
    dv, av = leer_au(viejo)
    dn, an = leer_au(nuevo)
    iv = idr(av)
    if not (f0 == 0 or f0 in iv):
        raise ValueError(f"f0={f0} no es un cuadro clave (IDR) del video viejo: {iv[:40]}…")
    if not (f1 == len(av) or f1 in iv):
        raise ValueError(f"f1={f1} no es un cuadro clave (IDR) del video viejo (n={len(av)}): …{iv[-20:]}")
    if len(an) != f1 - f0:
        raise ValueError(f"la ventana nueva tiene {len(an)} cuadros y se esperaban {f1 - f0}")
    if not an[0][2]:
        raise ValueError("la ventana nueva no empieza en un cuadro IDR")
    # El empalme se hace por PAQUETES del contenedor (PyAV), NO re-empaquetando un H.264 crudo: un Annex-B crudo pierde el orden
    # de visualización de los cuadros B (medido 07-10: salían 967 de 969 cuadros). Los paquetes viejos conservan su pts/dts; los
    # de la ventana se desplazan F0 cuadros exactos (un cuadro = `tick` unidades de la base de tiempo, entero).
    import av as pyav
    from fractions import Fraction
    ci, cw, ca = pyav.open(str(viejo)), pyav.open(str(nuevo)), pyav.open(str(audio))
    vs, ws, as_ = ci.streams.video[0], cw.streams.video[0], ca.streams.audio[0]
    if bytes(vs.codec_context.extradata or b"") != bytes(ws.codec_context.extradata or b""):
        raise ValueError("SPS/PPS de la ventana ≠ los del entregable (¿otro codificador/perfil?): no se puede empalmar sin recodificar")
    tick = Fraction(1, fps) / vs.time_base
    if tick.denominator != 1:
        raise ValueError(f"un cuadro no es un nº entero de unidades de la base de tiempo ({tick})")
    tick = int(tick)
    ratio = ws.time_base / vs.time_base
    pv = [p for p in ci.demux(vs) if p.size]
    pw = [p for p in cw.demux(ws) if p.size]
    if len(pv) != len(av) or len(pw) != len(an):
        raise ValueError(f"paquetes {len(pv)}/{len(pw)} ≠ AUs {len(av)}/{len(an)}")
    out = pyav.open(str(salida), "w", format="mp4", options={"movflags": "+faststart"})
    ov, oa = out.add_stream_from_template(vs), out.add_stream_from_template(as_)
    orden = pv[:f0]
    for p in pw:
        if p.pts is not None: p.pts = int(round(p.pts * ratio)) + f0 * tick
        if p.dts is not None: p.dts = int(round(p.dts * ratio)) + f0 * tick
        p.duration = tick
        orden.append(p)
    orden += pv[f1:]
    ult = None
    for p in orden:
        if ult is not None and p.dts is not None and p.dts <= ult:
            raise ValueError(f"dts no creciente en el empalme ({p.dts} ≤ {ult})")
        ult = p.dts if p.dts is not None else ult
        p.stream = ov
        p.time_base = vs.time_base
        out.mux(p)
    for p in ca.demux(as_):
        if p.size:
            p.stream = oa
            out.mux(p)
    out.close(); ci.close(); cw.close(); ca.close()
    return {"cuadros_viejo": len(av), "cuadros_ventana": len(an), "idr_viejo": len(iv)}


def info_codificacion(mp4):
    """Codificación del entregable, leída del propio archivo (ffprobe + la cadena SEI de x264): lo que hay que repetir
    para que la ventana salga con el MISMO codificador/crf/preset/pix_fmt/fps."""
    import json
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=codec_name,profile,pix_fmt,r_frame_rate,width,height,nb_frames,has_b_frames,level",
                        "-of", "json", str(mp4)], capture_output=True, text=True)
    s = json.loads(r.stdout)["streams"][0]
    n, m = s["r_frame_rate"].split("/")
    out = {"codec": s["codec_name"], "profile": s.get("profile"), "pix_fmt": s["pix_fmt"], "fps": float(n) / float(m),
           "w": s["width"], "h": s["height"], "nb": int(s.get("nb_frames") or 0), "x264": None}
    cab = Path(mp4).open("rb").read(1_500_000)
    mm = re.search(rb"x264 - core [ -~]*options: ([ -~]*)", cab)
    if mm:
        opt = dict(kv.split("=", 1) for kv in mm.group(1).decode().split() if "=" in kv)
        out["x264"] = opt
        out["crf"] = float(opt.get("crf", 18))
        out["keyint"] = int(opt.get("keyint", 250)); out["keyint_min"] = int(opt.get("keyint_min", 25))
        out["bframes"] = int(opt.get("bframes", 3)); out["ref"] = int(opt.get("ref", 3))
        # preset por la firma de x264 (subme/me/ref/b-adapt/trellis/rc_lookahead): medium es el default de libx264
        sig = (opt.get("me"), opt.get("subme"), opt.get("ref"), opt.get("trellis"), opt.get("rc_lookahead"))
        out["preset"] = {("hex", "7", "3", "1", "40"): "medium", ("hex", "6", "2", "1", "30"): "fast",
                         ("hex", "4", "1", "0", "10"): "veryfast", ("umh", "8", "5", "2", "50"): "slow"}.get(sig, "medium")
    return out
