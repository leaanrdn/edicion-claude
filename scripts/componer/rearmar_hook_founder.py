# -*- coding: utf-8 -*-
"""rearmar_hook_founder.py — UN comando que rearma un hook de FOUNDER ALEJO COMPLETO
(hook + cuerpo + música + fx) desde `compose.json`, en el orden fijo, con backups y controles.

    python scripts/componer/rearmar_hook_founder.py <adhN> [--salida <mp4>] [--entregar]

Nació 2026-09-27 (auditoría: rearmar 5 hooks a mano costó 229 pasos / 61 M tokens — ~45 pasos por
hook — y las cards reales de lejo1 se perdieron DOS VECES por olvidar re-aplicarlas después de
re-quemar subs). Este script hace la cadena completa DE UNA, sin depender de que alguien recuerde
el orden o los flags de cada paso.

LA CADENA (fija, no improvisar otro orden — ver `Downloads/FOUNDER/ALEJO-EDIT/_SIGUIENTE-SESION.md`
«Cómo se arma un hook» y `_HISTORIAL.md` 2026-09-27 para el porqué de cada paso):
  0. `subs.py <adhN>/pip/job.json`            → master.ass FRESCO (pre-requisito del paso 1)
  1. `alinear_modos_a_subs.py <adhN>`          → mueve el cambio de MODO del compose.json al
                                                  cuadro exacto donde el burn de subs ya cambia
  2. `hook_pip_founder.py <adhN>/edit`         → av_nosubs.mp4 + zonas_sub.json (con gate propio
                                                  de cuadro intruso: si falla, aborta acá)
  3. `subs.py <adhN>/pip/job.json`             → master.ass sin zonificar, sobre el av_nosubs nuevo
  4. `aplicar_zonas_pip.py <adhN>/pip`         → aplica las zonas de sub por tramo, re-quema final.mp4
  5. SÓLO si existe `<adhN>/pip/cards.json`: `aplicar_cards_reales.py <adhN>/pip` (⛔ las cards se
     pierden si no se re-aplican después de cada re-quemado de subs/zonas — ya pasó dos veces)
  6. concat hook+cuerpo (`setsar=1` en los dos, filtro `concat=n=2:v=1:a=1`, re-encode — nunca
     demuxer copy: distinto fps/sar estira, ver CLAUDE.md)
  7. música (réplica de `build.py::music_mux`, leída en vivo, no de memoria): voz
     `loudnorm=I=-14:TP=-1.5:LRA=11` + música (la de compose.json) `atrim→loudnorm I=<lufs>` +
     `afade` in 0,5 s / out últimos 2 s → `amix=inputs=2:duration=first:normalize=0` +
     `alimiter=limit=0.9:level=false`. `-shortest` según `compose.json["musica_shortest"]`
     (default true, réplica exacta de `music_mux`) — con REINTENTO AUTOMÁTICO si la duración no
     matchea la entrega vigente (ver `_reintentar_shortest`, imprevisto adh5: `-shortest` truncó
     el video 4 cuadros ahí; en adh1/adh4 en cambio SÍ hace falta para llegar a la duración
     correcta — el motivo es una diferencia de milisegundos entre el audio mezclado y el video,
     no una regla pareja: por eso se mide y, si no matchea, se prueba el otro valor UNA vez y se
     graba el que funciona en compose.json para no tener que adivinar la próxima vez).
  8. `fx_pass.py --cuts <dur hook medida> --solo-apertura --apertura-sfx Ding.WAV`
  9. CONTROLES (todos deben pasar o no se entrega):
       - `sub_vs_cabeza_pip.py <adhN>/pip` → verde obligatorio
       - `cuadro_intruso.py <entregable> --luz <cortes_forzados>,<dur hook>` → 0
       - `pausas_audio.py <adhN>/pip/av_nosubs.mp4 --en <cortes_forzados>` → todos ✓ (27-09,
         Leandro: el cambio de encuadre va en una MINIPAUSA real de la voz, nunca "cuando se te
         plazca" — se mide en la envolvente, no en Whisper)
       - ninguna línea de `<adhN>/pip/master.ass` queda partida a mitad en un `corte_forzado`
         (el sub tiene que abrir un CHUNK nuevo ahí, no cortar uno viejo)
       - duración del STREAM DE VIDEO idéntica a la entrega vigente en FINAL CLAUDE (si existe)
       - LUFS integrado del mix ≈ −14,5 (±0,3)
 10. sólo con `--entregar`: backup de la entrega vigente FUERA de adhN
     (`FINAL CLAUDE/_BACKUP-PRE-REARMADO-<timestamp>/`) + copia a
     `FINAL CLAUDE/FOUNDER-ALEJO-lejoN.mp4`. Sin `--entregar` escribe en `--salida`
     (default `<adhN>/_rearmado_prueba.mp4`) y NO TOCA `FINAL CLAUDE`.

Si un control da rojo: no se entrega (ni con `--entregar`), se imprime la tabla igual y se sale con
código 1. El video queda en `--salida` (o el default) para poder mirarlo.

⛔ Este script SÍ regenera `<adhN>/pip/av_nosubs.mp4`, `master.ass` y `final.mp4` en el lugar (es
literalmente su trabajo: son archivos derivados de `compose.json`, no la fuente) — hace un backup
fechado de `final.mp4` antes de tocarlo. NO toca `<adhN>/edit/av_nosubs.mp4` (la fuente ya cortada
por `build.py`, con `fin_por_guion`/`tail`/`min_recorte` ya aprobados: «No tocar parámetros») ni
`matte_pip.py` (máscara cacheada).

Parámetros que dependían de memoria y ahora son EXPLÍCITOS en `compose.json` (si faltan, este
script los agrega con el default documentado y avisa — así no hay que recordarlos):
  "musica"          : nombre del archivo en MUSIC/monton/ (obligatorio, no tiene default: es
                      específico de la pieza — si falta, el script corta y pide completarlo)
  "musica_lufs"     : entero, default -32 (la nota de -31 para lejo1 es una excepción de esa
                      pieza, ya escrita en su compose.json)
  "musica_shortest" : bool, default true (réplica de `music_mux`); false en las piezas donde eso
                      truncaba video (adh5/adh7 medido 27-09; adh6 tratado igual por precaución,
                      ver `_HISTORIAL.md`)
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

PROYECTO = Path(r"C:\Users\user\Downloads\FOUNDER\ALEJO-EDIT")
FINAL_CLAUDE = Path(r"C:\Users\user\Downloads\FINAL CLAUDE")
CUERPO = PROYECTO / "CUERPO-CTA-ALEJO-split.mp4"
EDICLAUDE = Path(r"C:\Users\user\Downloads\EdicionClaude")
SKILL = Path(r"C:\Users\user\.claude\skills\edicion-aroll")
SUBS_PY = SKILL / "subs.py"
FX_PASS = SKILL / "scripts" / "fx_pass.py"
COMPONER = EDICLAUDE / "scripts" / "componer"
VERIFICAR = EDICLAUDE / "scripts" / "verificar"
ALINEAR = COMPONER / "alinear_modos_a_subs.py"
HOOK_PIP = COMPONER / "hook_pip_founder.py"
APLICAR_ZONAS = COMPONER / "aplicar_zonas_pip.py"
APLICAR_CARDS = COMPONER / "aplicar_cards_reales.py"
SUB_VS_CABEZA = VERIFICAR / "sub_vs_cabeza_pip.py"
CUADRO_INTRUSO = VERIFICAR / "cuadro_intruso.py"
PAUSAS_AUDIO = VERIFICAR / "pausas_audio.py"
MUSIC_DIR = EDICLAUDE / "MUSIC" / "monton"
DING = EDICLAUDE / "SONIDOS" / "Ding.WAV"

DUR_TOL = 0.05      # s (~1,5 cuadros): por debajo de esto la duración "matchea" la vigente
LUFS_TOL = 0.3      # dB, el pedido de la validación


def sh(cmd, **kw):
    """subprocess.run con PYTHONUTF8 siempre prendido (rutas/acentos en Windows) y check=True."""
    print("+", " ".join(str(c) for c in cmd))
    import os
    env = os.environ.copy(); env["PYTHONUTF8"] = "1"
    return subprocess.run([str(c) for c in cmd], env=env, **kw)


def vdur(path):
    """Duración del STREAM DE VIDEO (nunca la del contenedor: esconde truncados — regla de la casa)."""
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                         "stream=duration", "-of", "default=nw=1:nk=1", str(path)],
                        capture_output=True, text=True).stdout.strip()
    return float(o) if o and o != "N/A" else 0.0


def lufs_integrado(path):
    r = subprocess.run(["ffmpeg", "-i", str(path), "-af", "loudnorm=print_format=summary",
                         "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"Input Integrated:\s*(-?[\d.]+)\s*LUFS", r.stderr)
    return float(m.group(1)) if m else None


def cuadro(cmd):
    """Corre un script del estudio y aborta con el mismo mensaje si falla (NO FALLO: no seguir
    de largo con un paso roto)."""
    r = sh([sys.executable, *cmd])
    if r.returncode:
        sys.exit(f"!! paso falló ({cmd[0].name if hasattr(cmd[0], 'name') else cmd[0]}): "
                  f"no se sigue, no se entrega")


def cambios_de_modo(compose):
    """t1 de cada fondo donde el modo cambia de pip <-> no-pip (mismo criterio que
    `alinear_modos_a_subs.py`): son los cuadros que `cuadro_intruso.py` tiene que EXIMIR con
    `--luz`, porque el corte de fondo se mueve a la minipausa (no es un glitch). Fallback: se usa
    sólo si `pip/job.json` todavía no trae `cortes_forzados` (motor viejo, pre 27-09 tarde)."""
    fondos = compose.get("fondos") or []
    out = []
    for i in range(len(fondos) - 1):
        m0 = fondos[i].get("modo", "pip") == "pip"
        m1 = fondos[i + 1].get("modo", "pip") == "pip"
        if m0 != m1:
            out.append(fondos[i]["t1"])
    return out


def linea_cruza_forzado(ass_path, forzados, eps=0.02):
    """⛔ 27-09 (Leandro: el sub cambia de lugar EN el mismo cuadro que el encuadre, en la
    minipausa que `cortes_forzados` marca): ninguna línea del `master.ass` puede quedar partida a
    mitad — subs.py tiene que abrir un CHUNK nuevo justo ahí, no cortar uno viejo. Devuelve la
    lista de (t, línea) donde una Dialogue arranca ANTES de `t` y termina DESPUÉS (la cruza)."""
    def seg(s):
        h, mm, x = s.split(":")
        return int(h) * 3600 + int(mm) * 60 + float(x)
    malas = []
    for l in Path(ass_path).read_text(encoding="utf-8").splitlines():
        if not l.startswith("Dialogue:"):
            continue
        p = l.split(",", 9)
        st, en = seg(p[1]), seg(p[2])
        for t in forzados:
            if st < t - eps and en > t + eps:
                malas.append((t, l[:80]))
    return malas


def cargar_compose(adh):
    """Lee compose.json y ASIENTA ahí los campos de música que antes vivían en memoria/_HISTORIAL,
    así una corrida futura no depende de que alguien se acuerde. `musica` es obligatorio (es
    específico de la pieza, no hay un default razonable)."""
    comp_path = adh / "edit" / "compose.json"
    C = json.loads(comp_path.read_text(encoding="utf-8"))
    if "musica" not in C:
        sys.exit(f"!! {comp_path} no tiene \"musica\": agregar el archivo de MUSIC/monton/ "
                  f"asignado a esta pieza (ver _SIGUIENTE-SESION.md) antes de rearmar")
    if not (MUSIC_DIR / C["musica"]).exists():
        sys.exit(f"!! {C['musica']} no existe en {MUSIC_DIR}")
    tocado = False
    if "musica_lufs" not in C:
        C["musica_lufs"] = -32
        tocado = True
    if "musica_shortest" not in C:
        C["musica_shortest"] = True
        tocado = True
    if tocado:
        bk = adh.parent / "_BACKUP-COMPOSE"
        bk.mkdir(exist_ok=True)
        shutil.copy2(comp_path, bk / f"{adh.name}-compose-{time.strftime('%Y%m%d-%H%M%S')}-premusica.json")
        comp_path.write_text(json.dumps(C, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"   compose.json: agregado(s) default(s) de música que faltaban -> {comp_path}")
    return C


def concat_hook_cuerpo(hook_final, out):
    fc = ("[0:v]setsar=1[v0];[1:v]setsar=1[v1];"
          "[v0][0:a][v1][1:a]concat=n=2:v=1:a=1[v][a]")
    sh(["ffmpeg", "-y", "-v", "error", "-i", str(hook_final), "-i", str(CUERPO),
        "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-crf", "16", "-preset", "medium",
        "-c:a", "aac", "-b:a", "192k", str(out)], check=True)


def mux_musica(concat_path, musica_file, lufs, shortest, out):
    adur = vdur(concat_path)
    fade_st = max(0.0, adur - 2.0)
    fc = (f"[0:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[v];"
          f"[1:a]atrim=0:{adur:.6f},asetpts=N/SR/TB,"
          f"aformat=sample_rates=48000:channel_layouts=mono,"
          f"loudnorm=I={lufs}:TP=-2.0:LRA=11,aresample=48000,"
          f"afade=t=in:st=0:d=0.5,afade=t=out:st={fade_st:.6f}:d=2.0[m];"
          f"[v][m]amix=inputs=2:duration=first:normalize=0[mx];"
          f"[mx]alimiter=limit=0.9:level=false[a]")
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(concat_path), "-stream_loop", "-1",
           "-i", str(MUSIC_DIR / musica_file), "-filter_complex", fc,
           "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k"]
    if shortest:
        cmd.append("-shortest")
    cmd.append(str(out))
    sh(cmd, check=True)
    return adur


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("adh", help="adhN (relativo a FOUNDER/ALEJO-EDIT) o ruta absoluta")
    ap.add_argument("--salida", default=None, help="mp4 de salida sin --entregar (default: <adhN>/_rearmado_prueba.mp4)")
    ap.add_argument("--entregar", action="store_true", help="backup + copia a FINAL CLAUDE si TODO da verde")
    a = ap.parse_args()

    ADH = Path(a.adh)
    if not ADH.is_absolute():
        ADH = PROYECTO / a.adh
    ADH = ADH.resolve()
    if not ADH.exists():
        sys.exit(f"!! no existe {ADH}")
    m = re.search(r"adh(\d+)$", ADH.name)
    if not m:
        sys.exit(f"!! {ADH.name} no tiene forma adhN (no puedo inferir el lejoN de salida)")
    N = m.group(1)
    lejo = f"lejo{N}"
    EDIT, PIP = ADH / "edit", ADH / "pip"
    t_ini = time.strftime("%H:%M")

    print(f"===== rearmar_hook_founder: {ADH.name} -> {lejo} =====")
    C = cargar_compose(ADH)

    # backup del final.mp4 vigente de la CARPETA (antes de regenerar nada) — rollback si algo sale mal
    if (PIP / "final.mp4").exists():
        ts = time.strftime("%Y%m%d-%H%M%S")
        shutil.copy2(PIP / "final.mp4", PIP / f"final.PRE-REARMAR-{ts}.mp4.bak")

    # 0) subs.py FRESCO (pre-requisito de alinear_modos_a_subs: necesita master.ass sin zonificar)
    cuadro([SUBS_PY, PIP / "job.json"])
    # 1) alinear el cambio de MODO al cuadro donde el burn de subs ya cambia
    r = sh([sys.executable, ALINEAR, ADH])
    if r.returncode not in (0, 1):
        sys.exit("!! alinear_modos_a_subs.py: código de salida inesperado, no seguir")
    # 2) recompone el hook (fondo + pip + gate de cuadro intruso interno)
    cuadro([HOOK_PIP, EDIT])
    # `cortes_forzados` (27-09, minipausa): dónde el encuadre Y el sub cambian juntos — lo escribe
    # hook_pip_founder.py en pip/job.json; si el motor es viejo y no lo trae, se recalcula del compose.
    job_pip = json.loads((PIP / "job.json").read_text(encoding="utf-8"))
    forzados = job_pip.get("cortes_forzados") or cambios_de_modo(json.loads((EDIT / "compose.json").read_text(encoding="utf-8")))
    # 3) subs.py de nuevo, sobre el av_nosubs.mp4 nuevo
    cuadro([SUBS_PY, PIP / "job.json"])
    # 4) aplica las zonas de sub por tramo (chunk-aware) y re-quema final.mp4
    cuadro([APLICAR_ZONAS, PIP])
    # 5) cards reales — SÓLO si esta pieza las tiene (lejo1)
    if (PIP / "cards.json").exists():
        cuadro([APLICAR_CARDS, PIP])
        print("   (cards reales re-aplicadas — la regla que se rompió dos veces)")

    dur_hook = vdur(PIP / "final.mp4")
    print(f"   hook listo: {PIP/'final.mp4'} · {dur_hook:.6f}s")

    salida = Path(a.salida) if a.salida else (ADH / "_rearmado_prueba.mp4")
    salida.parent.mkdir(parents=True, exist_ok=True)
    work = salida.parent / f"_rearmar_{ADH.name}"
    work.mkdir(exist_ok=True)

    # 6) concat hook + cuerpo
    concat_out = work / "concat.mp4"
    concat_hook_cuerpo(PIP / "final.mp4", concat_out)
    dur_concat = vdur(concat_out)
    print(f"   concat: {dur_concat:.6f}s (hook {dur_hook:.6f} + cuerpo {vdur(CUERPO):.6f})")

    # 7) música — con reintento automático de --shortest si la duración no matchea la vigente
    vigente = FINAL_CLAUDE / f"FOUNDER-ALEJO-{lejo}.mp4"
    objetivo = vdur(vigente) if vigente.exists() else None
    shortest = bool(C["musica_shortest"])
    avmusic_out = work / "avmusic.mp4"
    mux_musica(concat_out, C["musica"], C["musica_lufs"], shortest, avmusic_out)
    dur_avmusic = vdur(avmusic_out)
    reintentado = False
    if objetivo is not None and abs(dur_avmusic - objetivo) > DUR_TOL:
        # probar el otro valor de shortest UNA vez (imprevisto adh5/adh7: el valor correcto no es
        # parejo entre piezas — se mide, no se adivina) y, si funciona, se graba en compose.json
        print(f"   ⚠ av_music {dur_avmusic:.6f}s no matchea la vigente {objetivo:.6f}s con "
              f"musica_shortest={shortest} — probando {not shortest}")
        mux_musica(concat_out, C["musica"], C["musica_lufs"], not shortest, avmusic_out)
        dur_avmusic2 = vdur(avmusic_out)
        if abs(dur_avmusic2 - objetivo) < abs(dur_avmusic - objetivo):
            shortest = not shortest
            dur_avmusic = dur_avmusic2
            reintentado = True
            comp_path = EDIT / "compose.json"
            C["musica_shortest"] = shortest
            comp_path.write_text(json.dumps(C, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"   -> musica_shortest={shortest} matchea mejor, grabado en compose.json "
                  f"(no depende de memoria la próxima vez)")
        else:
            # se queda con el primer intento (el que se aleja menos)
            mux_musica(concat_out, C["musica"], C["musica_lufs"], shortest, avmusic_out)
    print(f"   av_music: {dur_avmusic:.6f}s · {C['musica']} I={C['musica_lufs']} · "
          f"shortest={shortest}{' (reintentado)' if reintentado else ''}")

    # 8) fx_pass — apertura con Ding.WAV, sólo la luz en el corte hook->cuerpo (--solo-apertura)
    final_fx = work / "final_fx.mp4"
    cuadro([FX_PASS, avmusic_out, final_fx, "--cuts", f"{dur_hook:.6f}",
            "--solo-apertura", "--apertura-sfx", DING])

    # ---------------- 9) CONTROLES ----------------
    filas = []

    r_cab = sh([sys.executable, SUB_VS_CABEZA, PIP])
    filas.append(("sub_vs_cabeza_pip", "verde" if r_cab.returncode == 0 else "ROJO", "-", "-"))

    luz = ",".join(f"{t:.4f}" for t in forzados)
    luz = (luz + "," if luz else "") + f"{dur_hook:.6f}"
    r_intr = sh([sys.executable, CUADRO_INTRUSO, final_fx, "--luz", luz])
    filas.append(("cuadro_intruso --luz " + luz, "0" if r_intr.returncode == 0 else "ROJO", "-", "-"))

    # ⛔ 27-09 (Leandro: el cambio de encuadre va en una MINIPAUSA real de la voz, nunca "cuando se
    # te plazca"): cada `t` de `cortes_forzados` tiene que caer dentro de una pausa medida en la
    # ENVOLVENTE de av_nosubs.mp4 (no en Whisper, que pega las palabras).
    if forzados:
        r_paus = sh([sys.executable, PAUSAS_AUDIO, PIP / "av_nosubs.mp4", "--en", *[f"{t:.4f}" for t in forzados]])
        filas.append(("pausas_audio --en " + ",".join(f"{t:.3f}" for t in forzados),
                      "✓ todas" if r_paus.returncode == 0 else "ROJO", "-", "-"))
    else:
        r_paus = None
        filas.append(("pausas_audio", "n/a (sin cambios de modo)", "-", "-"))

    # ⛔ ninguna línea del master.ass puede quedar PARTIDA a mitad en un `corte_forzado`: el sub
    # tiene que abrir un CHUNK nuevo ahí, no cortar uno viejo (si no, vuelve la "mancha").
    cruces = linea_cruza_forzado(PIP / "master.ass", forzados) if forzados else []
    filas.append(("master.ass sin línea partida en corte", "ok" if not cruces else "ROJO", "-",
                  "-" if not cruces else f"{len(cruces)} línea(s)"))

    dur_final = vdur(final_fx)
    if objetivo is not None:
        ok_dur = abs(dur_final - objetivo) <= DUR_TOL
        filas.append(("duración (stream video)", "ok" if ok_dur else "ROJO",
                      f"{objetivo:.6f}s", f"{dur_final:.6f}s"))
    else:
        ok_dur = True
        filas.append(("duración (stream video)", "n/a (sin entrega previa)", "-", f"{dur_final:.6f}s"))

    lufs_final = lufs_integrado(final_fx)
    lufs_vig = lufs_integrado(vigente) if vigente.exists() else None
    ok_lufs = lufs_final is not None and abs(lufs_final - (-14.5)) <= LUFS_TOL
    filas.append(("LUFS integrado", "ok" if ok_lufs else "ROJO",
                  f"{lufs_vig:.2f}" if lufs_vig is not None else "-",
                  f"{lufs_final:.2f}" if lufs_final is not None else "-"))

    print(f"\n===== CONTROLES {ADH.name} -> {lejo} =====")
    print(f"{'control':32} {'estado':10} {'vigente':>10} {'rearmado':>10}")
    for nombre, estado, vig, rear in filas:
        print(f"{nombre:32} {estado:10} {vig:>10} {rear:>10}")

    ok_pausas = r_paus is None or r_paus.returncode == 0
    verde = (r_cab.returncode == 0 and r_intr.returncode == 0 and ok_dur and ok_lufs
              and ok_pausas and not cruces)

    if not verde:
        shutil.copy2(final_fx, salida)
        print(f"\n!! ROJO — NO SE ENTREGA. Video de la corrida (para mirar) en {salida}")
        t_fin = time.strftime("%H:%M")
        print(f"⏱ rearmar_hook_founder: {t_ini} → {t_fin}")
        sys.exit(1)

    if a.entregar:
        if vigente.exists():
            bkdir = FINAL_CLAUDE / f"_BACKUP-PRE-REARMADO-{time.strftime('%Y%m%d-%H%M%S')}"
            bkdir.mkdir(exist_ok=True)
            shutil.copy2(vigente, bkdir / vigente.name)
            print(f"   backup de la entrega vigente -> {bkdir / vigente.name}")
        FINAL_CLAUDE.mkdir(exist_ok=True)
        shutil.copy2(final_fx, vigente)
        print(f"\nOK — VERDE. Entregado: {vigente}")
    else:
        shutil.copy2(final_fx, salida)
        print(f"\nOK — VERDE (sin --entregar). Video en {salida} — FINAL CLAUDE no se tocó.")

    t_fin = time.strftime("%H:%M")
    print(f"⏱ rearmar_hook_founder: {t_ini} → {t_fin}")


if __name__ == "__main__":
    main()
