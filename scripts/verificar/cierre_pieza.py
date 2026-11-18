# -*- coding: utf-8 -*-
"""cierre_pieza.py — UN comando, TODOS los controles de cierre de una pieza ya editada.

    python scripts/verificar/cierre_pieza.py <TANDA> <pieza>
    python editar.py <TANDA> <pieza> --solo cierre        (mismo control, desde el orquestador)

⛔ POR QUÉ EXISTE (auditoría 27-09): los agentes venían corriendo los controles de cierre UNO POR
UNO, a mano, copiando invocaciones de memoria — R67-c4 corrió 29 pasos de control (~10,7 M tokens),
FOUNDER 38 (~10 M), y en sesiones anteriores se saltaba alguno sin que nadie lo notara (el defecto
se rompe en silencio: nadie mira frames, así que sólo un gate en texto lo agarra). Un solo comando
que corre TODO y muestra SÓLO lo rojo (+1 línea de resumen por control) es ~90 % menos pasos y
saltearse un control deja de ser una opción — no hay «uno por uno» que saltear.

QUÉ CORRE (en este orden; cada uno es la MISMA invocación que usa `editar.py` o el runbook — no se
reinventa ninguna):
  1. qa_cortes.py                              (vía cmds_pieza("qa_build",…): 0 muerde / 0 chasquido)
  2. aire_bloques.py [--vo]                    (la costura; --vo si hay storyboard.json = VO/b-roll)
  · qa_orden_bloques.py / qa_subs_guion.py     (bonus: los trae la MISMA llamada a qa_build)
  3. qa_contraste_render.py                    (vía cmds_pieza("qa_subs",…))
  4. subs_vs_guion.py                          (el .ass QUEMADO contra los bloques)
  5. freezedetect −60dB/d=1.0 sobre el ENTREGABLE (el umbral que de hecho usan los agentes al cerrar
     un a-roll — R67 `_HISTORIAL.md`: «freezedetect 0 a −60dB/1s», «a −60dB/d=1.0 (más estándar) →
     0» — NO el `d=0.1` de `build_av.py`, que es interno de ESE script para cazar el clon de 1-2
     cuadros de `zoompan` en un packshot fijo: sobre a-roll normal, `d=0.1` marca CADA micro-pausa
     natural de la fuente Veo como «congelado» — R66-c5, 9 «freezes» de 0,10-0,17 s en el medio de
     un solo take hablado, ya presentes en `av_nosubs.mp4` (antes de subs/fx): no es un defecto de
     la edición, es la fuente. Medido: a `d=1.0` las 5 piezas de validación (R67 c2-c4, R65-c5,
     R66-c5) dan 0; a `d=0.1` sólo c2 da 0 y las otras 4 tiran de 3 a 13 — IMPREVISTOS.md §1) +
     `ver_freeze.py` si el timeline declara una `pausa` (ésa sí a `d` chico: mide que la pausa
     DECLARADA dure lo declarado, no barre el resto del video)
  6. cuadro_intruso.py --luz <cortes del timeline>   (mismos tiempos que usa `fx_pass` para la luz)
  7. capa_vs_persona.py — CARTEL (final_txt.mp4 vs final.mp4, ventana de `cartel_opts`)
  8. capa_vs_persona.py — INSERTS (av_nosubs.mp4 vs av_nosubs_preinsert.mp4, si existe)
  9. sub_vs_cabeza_pip.py                      (si hay `<pieza>/pip/`, formato FOUNDER)
  9b. pausas_audio.py --en <cambios de modo>   (si `edit/compose.json` trae `fondos[].modo`: el PIP
      croma sólo puede cambiar de modo en una minipausa/recorte — Leandro 27-09; rojo si algún
      cambio cae «EN PLENA VOZ»)
  10. qa_caption_face.py / qa_final_video.py  (vía cmds_pieza("qa_final",…); `cortes_al_compas` SALIÓ del cierre el
      02-11 (OK Leandro: desde el 27-09 nunca frenó ni contó) — queda suelto: `scripts/musica/cortes_al_compas.py`)
  11. tamano_texto.py <entregable> <referencia>  (04-10: texto ≥ 85 % del de SU referencia + piso de lectura; OCR
      local con `.venv-voz`; sólo si la pieza tiene referencia — la resuelve `cartel_auto.referencia`)
  12. coherencia.py <T> <p>                     (si existe: rc 0 verde · 1 rojo «⚠ …» · 2 no aplica)
  13. voz_vs_ficha.py / audio_vs_sub.py <T> <p>  (18-11, NO declarables: sexo de la voz por toma · el sub quemado
      contra lo que DICE el audio del entregable, Whisper sin prompt; audio_vs_sub sólo en el cierre completo)

⛔ NO mira frames (Leandro 27-09): todo se mide en texto — transcripciones, gates, cajas medidas,
freezedetect. Un hecho visual sin gate queda fuera de este script (se dice, no se inventa).

DECLARADOS: un control en rojo se busca en `_edicion.json` y `_SIGUIENTE-SESION.md` de la tanda
(«la cola») por una línea que diga ACEPTAD… y mencione la pieza + una palabra del control (p. ej.
«costura» para `aire_bloques`). Si aparece, el control pasa a ACEPTADO citando esa línea. Si no
aparece, se imprime ROJO con la nota «¿declarado en la cola?» — nunca se inventa una aceptación.

Salida: una tabla de 1 línea por control (estado + resumen) y, debajo, sólo las líneas rojas de
cada control que quedó en rojo de verdad. Sale 1 si algún control real quedó en rojo.

REGISTRO (02-11, F0): cada corrida (cierre y etapas) agrega sus ROJO/ACEPTADO + 1 fila `_corrida` (OK y SIN DATOS) a
`analisis/_gates/rojos.jsonl` (append-only, UNA escritura; si falla, se traga: nunca frena el cierre). Lo cuenta
`scripts/estado/rojos_por_gate.py`. Sólo tandas bajo Downloads/; `ROJOS_REGISTRO=<ruta>` lo redirige, `ROJOS_REGISTRO=0`
lo apaga.
"""
import json
import os
import re
import subprocess
import sys
import time as _time
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import editar  # noqa: E402  ⛔ se REUSA cmds_pieza/Cfg/rutas: no se reinventa la invocación

sys.stdout.reconfigure(encoding="utf-8")
ENV = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}

# ── líneas que importan cuando un control quedó ROJO (el detalle) y cuando quedó VERDE (el resumen)
PROBLEMA = re.compile(
    r"!!|⚠⚠|ROJO\b|MUERDE|CHASQUIDO|CUADRO INTRUSO|CONGELADO|CON DEFECTO|choques?\b|"
    r"\bPEGADO\b|\bLARGO\b|CAPTION SOBRE|piden más sombra|faltan?\b", re.I)
CONTEXTO = re.compile(
    r"cabezas justas|fuera de banda|palabras de guión|en banda \d|intruso\(s\)|"
    r"congelados medidos|holgura|peor holgura|contraste núcleo|takes ·|instrumento:|"
    r"pieza\(s\) piden", re.I)
VERDE = re.compile(
    r"^\s*(OK\b|verde\s*—|TODO (EN ORDEN|LIMPIO)|.*en verde$|.*el sub dice el guión.*|"
    r".*ning[uú]n caption.*|.*limpio\b.*|.*ok tal cual.*|.*costuras en verde.*)", re.I)

# palabra(s) que tiene que traer la línea «ACEPTAD…» de la cola para que cuente como ESTE control
KEYWORDS = {
    "qa_cortes": ["corte", "muerde", "chasquido"],
    "aire_bloques": ["costura", "hueco", "cabeza", "aire"],
    "qa_orden_bloques": ["orden"],
    "qa_subs_guion": ["subs", "guion", "guión"],
    "qa_contraste_render": ["contraste", "sombra", "silueta"],
    "subs_vs_guion": ["sub", "subtítulo", "subtitulo"],
    "freezedetect": ["freeze", "congelado"],
    "ver_freeze": ["freeze", "congelado", "pausa"],
    "cuadro_intruso": ["cuadro", "intruso"],
    "capa_vs_persona(cartel)": ["cartel"],
    "capa_vs_persona(inserts)": ["insert"],
    "detras_visible": ["detrás", "detras"],                  # 30-10: inserts DETRÁS de la persona (inserts_detras.py)
    "detras_vs_texto": ["detrás", "detras"],
    "sub_vs_cabeza_pip": ["pip", "sub"],
    "qa_final_video": ["corte", "relleno", "duplicad"],
    "qa_caption_face": ["caption"],
    "pausas_audio(pip)": ["pausa", "pip", "minipausa"],
    "tamano_texto": ["tamaño", "tamano", "letra", "legib"],
    "coherencia": ["coherencia", "lectura"],
}
# ⛔⛔ gates NO declarables (CLAUDE.md «Gates NO declarables del cierre»): rojo = no se entrega, ninguna línea «aceptado» vale
NO_DECLARABLES = {"musica", "costura_degrade", "texto_vs_cara_final", "bordes_broll", "parche_integridad", "broll_vs_reglas",
                  "subs_vs_guion", "cuadro_intruso", "micro_plano", "sub_vs_cabeza_pip", "broll_reuso_founder",
                  "karaoke_vs_kbold", "sub_vs_texto", "cards_presentes", "presencia_capas", "ocultar_sub_huerfano",
                  "huecos_broll",                # 21-10 (Leandro, FOUNDER): cada 3 s de a-roll full pasa algo (huecos_broll.py)
                  "huecos_broll_4s",             # 21-10 (Leandro, FOUNDER-CUERPO-*): Gonza en a-roll full nunca > ~4 s seguidos (--legacy --max 4.0)
                  "aroll_escala",                # 21-10 (Leandro, H36 ad1): a-roll JAMAS achicado / borde blureado
                  "texto_min_vs_sub",            # 21-10 (Leandro): ningún texto (ASS/cartel/preset) con letra menor que el subtítulo
                  "cartel_centro_hueco",         # 21-10 (Leandro): cartel centro-centro del hueco entre y=0 y el pelo (±12 px)
                  "cartel_lado_aire",            # 22-10 (Leandro, CLAVE): el cartel del lado de la cabeza con MÁS aire (arriba 0→pelo vs abajo mentón→1920; zona segura FUERA, T1)
                  "cartel_caracteres",          # 22-10 noche (T2): REEMPLAZA a cartel_max_renglones — MAYÚS ≤15 / oración ≤22 car., ≤3 renglones, 75 % (caja si hay fondo), tope 140 px, mínimo por tipografía. Sólo piezas NUEVAS
                  "interlineado_cartel",        # 22-10 (Leandro, H46 ad9-v3): renglones del cartel JUNTOS (hueco <= 1,1 x letra base)
                  "cartel_contraste",           # 22-10 noche (Leandro: «poco contraste con el fondo»): WCAG ≥ 4,5 sobre el fondo real; en split, las 2 mitades. Sólo piezas NUEVAS (misma marca que cartel_caracteres)
                  "eventual_serif_un_renglon",  # 31-10 (Leandro): texto EVENTUAL de 1 renglón NUNCA en tipografía B (Instrument Serif cursiva)
                  "caja_seleccion",             # 01-11 (Leandro, H67-R3): caja de selección del cartel — contraste del trazo, cuadro, cara, cortes
                  "voz_vs_ficha",               # 18-11 (H77 ad6 V2): toma con voz del OTRO sexo que el avatar/personaje de la ficha
                  "audio_vs_sub",               # 18-11 (H77 ad3 V2): el sub quemado muestra palabras que el audio NO dice (`fix` que cambia lo dicho, sub duplicado)
                  "cartel_hook_una_altura"}    # 16-10 (Leandro, R75-H19 ad5): el cartel del hook en UNA sola altura      # 15-10 (Leandro, H35, 2.ª vez): CERO cuadros con subtítulo mientras hay texto/preset
# 02-11: `VENV_VOZ=<python.exe>` = el venv por RUTA ABSOLUTA (un worktree no tiene `.venv-voz`: no está en git; sin él
# texto_vs_cara_final/cartel_centro_hueco/cartel_lado_aire revientan el hilo y el cierre entero cae sin tabla)
VENV_VOZ = Path(os.environ.get("VENV_VOZ") or EDIC / ".venv-voz" / "Scripts" / "python.exe")

# ⭐ 11-10 (Leandro: «en el mientras haces cada tarea, lo identifiques y lo hagas bien al tiro»; medido: 86/93 piezas
# con rojo en el 1.er cierre, ~10 cierres por pieza). `--etapa` corre, ANTES del render siguiente, los controles del
# cierre cuya entrada ya existe, sobre el archivo INTERMEDIO (lo llama `editar.py` vía `etapa_pieza.py`):
#   av    → antes de `subs`: sobre edit/av_nosubs.mp4 (lo que dice, cortes, b-roll, pip) — ya compuesto (split/verde)
#   texto → antes de `fx`:   sobre final_txt.mp4 (o final.mp4): subs, cartel, texto sobre caras
# Los mismos scripts, mismos umbrales, mismos DECLARADOS. El cierre completo (sin `--etapa`) no cambia.
ETAPAS = {
    "av": {"freezedetect", "cuadro_intruso", "capa_vs_persona(inserts)", "pausas_audio(pip)", "qa_final_video",
           "coherencia", "costura_degrade", "bordes_broll", "micro_plano", "voz_escondida", "broll_reuso_founder",
           "broll_3s", "tramos_minipausa", "aroll_escala", "huecos_broll", "huecos_broll_4s",
           "musica",                      # 28-10: cuerpo/hook suelto con canción frena ANTES de subs (H66)
           "detras_visible",              # 30-10: inserts DETRÁS (tapa 2-20 %, presentes en av_nosubs)
           "voz_vs_ficha"},               # 18-11: el sexo de la voz por toma (mide edit/spine.wav, no el video) antes de subs
    "texto": {"karaoke_vs_kbold", "capa_vs_persona(cartel)", "sub_vs_cabeza_pip", "qa_caption_face", "tamano_texto",
              "texto_vs_cara_final", "preset_abajo_mayus", "sub_un_renglon", "sub_vs_texto",
              "cartel_hook_una_altura", "ocultar_sub_huerfano", "texto_min_vs_sub", "cartel_caracteres",
              "interlineado_cartel", "cartel_contraste", "eventual_serif_un_renglon",
              "caja_seleccion",             # 01-11: la caja de selección del cartel, sobre final_txt.mp4 antes de fx
              "detras_vs_texto"},           # 30-10: ningún sub/cartel ENCIMA de un insert detrás
}
# controles que aceptan `--video <mp4>` (con `<T> <pieza>`) para medir el intermedio en vez del entregable
CON_VIDEO = {"costura_degrade", "bordes_broll", "micro_plano", "voz_escondida"}
# 31-10 (HERRAMIENTA): etapas que se pueden SALTEAR enteras con la huella `firma_etapa`. La `av` NO: `broll_reuso_founder` lee el
# uso de b-roll de TODAS las otras renovadas FOUNDER (otra tanda que usa el mismo clip la vuelve roja sin tocar esta pieza) y
# `huecos_broll` lee lo que dejan subs/cartel — no se declaran de antemano. En la `av` se reusa POR CONTROL (`CACHE_CONTROLES`).
ETAPA_SALTEABLE = {"texto"}


def _cartel_caracteres_activo(tanda, folder, edir):
    """`cartel_caracteres` (T2 22-10) corre SÓLO en piezas NUEVAS: las ya entregadas no se juzgan con la regla nueva.
    `_edicion.json[<pieza>]["gate_cartel_caracteres"]` (true/false) manda; sin marca vale la fecha del render
    (final_txt.mp4 o, si no, final.mp4, con mtime >= 2026-10-23 00:00 local)."""
    try:
        ed = json.loads((Path(tanda) / "_edicion.json").read_text(encoding="utf-8"))
        m = (ed.get(folder) or {}).get("gate_cartel_caracteres")
        if m is not None:
            return bool(m)
    except Exception:  # noqa: BLE001
        pass
    import time as _t
    corte = _t.mktime((2026, 10, 23, 0, 0, 0, 0, 0, -1))
    for n in ("final_txt.mp4", "final.mp4"):
        f = Path(edir) / n
        if f.exists():
            return f.stat().st_mtime >= corte
    return False


def video_de_etapa(edit, etapa):
    """El archivo que la etapa mide: el MISMO que consume el render siguiente (fx parte de final_txt si existe)."""
    if etapa == "av":
        return edit / "av_nosubs.mp4"
    txt = edit / "final_txt.mp4"
    return txt if txt.exists() else edit / "final.mp4"


def firma_etapa(tanda, folder, etapa, vid):
    """Huella de TODO lo que una etapa lee: si no cambió desde la última corrida VERDE, no se repite (ahorro en
    correcciones `--desde subs/fx`). Entradas (tamaño+mtime), la config de la pieza, la cola (declarados) y los
    scripts de control (un gate nuevo o cambiado invalida la huella). 31-10: sólo saltea las etapas de `ETAPA_SALTEABLE`."""
    import hashlib
    e = tanda / folder / "edit"
    fs = [vid, e / "av_nosubs.mp4", e / "final.mp4", e / "final_txt.mp4", e / "timeline.json", e / "split.json",
          e / "compose.json", e / "job.json", e / "master.ass", e / "_remotion" / "props.json",
          e / "storyboard.json", tanda / folder / "storyboard.json", tanda / "_SIGUIENTE-SESION.md",
          e / "_texto_cara_vistos.json", e / "_voz_escondida_vistos.json", e / "rojos_entrega.json",
          e / "_musica_mezclada.json"]
    # 31-10 (HERRAMIENTA, auditoría de lo que LEE cada control de la etapa texto): entradas que la huella no tenía — matte y alfa
    # del pip (sub_vs_cabeza_pip, detras_vs_texto), bases pre-b-roll/insert (texto_vs_cara_final), zooms/desenfoque/encuadres,
    # inserts del oído y detrás, cards, presets_meta, los .json/.png del cartel, la referencia de tamano_texto.
    fs += [e / "_compose" / "matte.mp4", e / "_compose" / "video_concat_alfa.mp4", e / "_compose" / "av_nosubs_ORIGINAL.mp4",
           e / "av_nosubs_prebroll.mp4", e / "av_nosubs_prebroll_enc.mp4", e / "av_nosubs_preinsert.mp4",
           e / "zooms.json", e / "_desenfoque.json", e / "encuadres.json", e / "_insert_oido.json", e / "inserts_detras.json",
           e / "_broll_extra.json", e / "_remotion" / "presets_meta.json", tanda / folder / "cards" / "cards.json",
           tanda / "_referencias" / "_musica.json"]
    fs += sorted(e.glob("final_txt*.json")) + sorted(e.glob("final_txt*.png")) + sorted((tanda / folder / "pip").glob("*"))
    fs += sorted((tanda / "_referencias").glob("*.mp4"))
    partes = [etapa]
    for f in fs:
        try:
            st = f.stat()
            partes.append(f"{f.name}:{st.st_size}:{st.st_mtime_ns}")
        except OSError:
            partes.append(f"{f.name}:-")
    try:
        ed = json.loads((tanda / "_edicion.json").read_text(encoding="utf-8"))
        partes.append(json.dumps([ed.get(folder), ed.get("_default")], sort_keys=True, ensure_ascii=False))
    except Exception:
        partes.append("ed:-")
    for d in (EDIC / "scripts" / "verificar", EDIC / "scripts" / "watcher", EDIC / "scripts" / "banco",
              EDIC / "scripts" / "comun"):                 # 31-10: + comun (gpu_lock, pip_estandar… los importan los controles)
        partes.append(str(max((p.stat().st_mtime_ns for p in d.glob("*.py")), default=0)))
    partes.append(str(max((p.stat().st_mtime_ns for p in (EDIC / "scripts" / "comun" / "decisiones").glob("*.json")),
                          default=0)))                     # 31-10: umbrales como DATOS (cartel_contraste.json…)
    return hashlib.md5("|".join(partes).encode("utf-8")).hexdigest()[:16]


ROJO_ETAPA = "_etapas_rojo.json"   # en <pieza>/edit/: {etapa: {firma, rojos, cuando}} de la última corrida en ROJO


def rojo_previo(edit, etapa, firma):
    """⛔ 18-11 (HERRAMIENTA «sin rojo», H77): la última corrida ROJA de esta etapa con la MISMA huella (`firma_etapa`), o
    None. Sólo las etapas de `ETAPA_SALTEABLE` (la `av` lee estado de otras renovadas que la huella no ve, ver arriba).
    Mismas entradas = mismo rojo: se imprime el anterior y qué cambiar, sin re-correr. Forma copiada del sello VERDE
    (`_etapas.json`, más abajo en `_main`)."""
    if etapa not in ETAPA_SALTEABLE or not firma:
        return None
    try:
        d = json.loads((edit / ROJO_ETAPA).read_text(encoding="utf-8")).get(etapa) or {}
    except Exception:
        return None
    return d if d.get("firma") == firma else None


def sellar_rojo(edit, etapa, firma, rojos):
    """Anota (rojos ≠ []) o borra (verde) el rojo de la etapa con su huella. Nunca frena."""
    if etapa not in ETAPA_SALTEABLE or not firma:
        return
    f = edit / ROJO_ETAPA
    try:
        d = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    except Exception:
        d = {}
    if rojos:
        import time as _t
        d[etapa] = {"firma": firma, "rojos": rojos, "cuando": _t.strftime("%Y-%m-%d %H:%M:%S")}
    else:
        d.pop(etapa, None)
    try:
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    except OSError:
        pass


def ref_de_pieza(tanda, folder, ref_winner=None):
    """El video de la REFERENCIA de la pieza, como lo resuelve `cartel_auto.py` (se importa su función:
    `_referencias/_musica.json` `mapa` → `estructura_referencia.winner_de`). Sin referencia → None."""
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "componer"))
        import cartel_auto  # noqa: E402
        f = cartel_auto.referencia(tanda, folder, None)
        if f:
            return Path(f)
    except BaseException:  # noqa: BLE001  (cartel_auto puede hacer sys.exit si algo no está)
        pass
    if ref_winner:
        f = tanda / "_referencias" / f"{ref_winner}.mp4"
        if f.exists():
            return f
    return None


def control_tamano(tanda, folder, pieza_nombre, ent, logdir, ref_winner=None, ignorar=None, extra=None):
    """⛔ 04-10 (Leandro: «poco legibles»): el TAMAÑO del texto del entregable ≥ 85 % del de SU referencia y sobre el
    piso de lectura — `tamano_texto.py` (OCR local con `.venv-voz`, sin Claude ni Gemini). Sólo con referencia.
    Texto de FONDO que no es de edición (lámina del consultorio de R68-ad5: «INFLAMACIÓN DEL NERVIO AUDITIVO» da
    rojo por piso de lectura) → `"tamano_ignorar": "inflamacion|vestibular"` en la pieza (`--ignorar`).
    Declarable: `"_cierre_tamano": "<pieza> tamano_texto aceptado (…)"` en `_edicion.json`."""
    label = "tamano_texto"
    ref = ref_de_pieza(tanda, folder, ref_winner)
    if not ref:
        return R(label, "SIN DATOS", "la pieza no tiene referencia (`_musica.json` mapa / winner_de)")
    if not VENV_VOZ.exists():
        return R(label, "SIN DATOS", f"falta {VENV_VOZ} (OCR RapidOCR)")
    print(f"\n-- {label}  (contra {ref.name}, OCR local)")
    c = [VENV_VOZ, EDIC / "scripts" / "verificar" / "tamano_texto.py", ent, ref]
    if (Path(tanda) / folder / "edit").is_dir():   # 16-11: sólo el texto de EDICIÓN (master.ass + carteles), no el rótulo del frasco
        c += ["--edit-dir", Path(tanda) / folder / "edit"]
    if ignorar:
        c += ["--ignorar", str(ignorar)]
    c += list(extra or [])
    rc, texto = correr(c, label, logdir=logdir)
    return evaluar(tanda, folder, pieza_nombre, label, rc, texto, logdir)


def control_coherencia(tanda, folder, pieza_nombre, logdir, video=None):
    """La LECTURA DE COHERENCIA del entregable (Leandro 30-09) en local: `coherencia.py <T> <p>` — contrato: rc 0
    verde · rc 1 rojo con líneas «⚠ …» · rc 2 no aplica. Si el script todavía no existe, se saltea con aviso."""
    label = "coherencia"
    script = EDIC / "scripts" / "verificar" / "coherencia.py"
    if not script.exists():
        print(f"\n-- {label}  ⚠ {script.name} todavía no existe — se saltea")
        return R(label, "SIN DATOS", "scripts/verificar/coherencia.py todavía no existe")
    print(f"\n-- {label}")
    rc, texto = correr([sys.executable, script, str(tanda), folder] + (["--video", str(video)] if video else []),
                       label, logdir=logdir)
    if rc == 2:
        return R(label, "SIN DATOS", resumen_de(texto, 0) or "no aplica")
    r = evaluar(tanda, folder, pieza_nombre, label, rc, texto, logdir)
    if r.estado == "ROJO":
        avisos = [l.strip() for l in texto.splitlines() if l.strip().startswith("⚠")]
        r.rojas = (avisos[:25] or r.rojas)
    return r


def _nums(l):
    return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", l)]


def _igual_aceptada(linea, acept, tol=0.034):
    """Misma línea roja que una aceptada: mismo esqueleto de texto y cada número a ±1 cuadro (0,034 s)."""
    a, b = _nums(linea), _nums(acept)
    if len(a) != len(b) or re.sub(r"[\d.]+", "#", linea) != re.sub(r"[\d.]+", "#", acept):
        return False
    return all(abs(x - y) <= tol for x, y in zip(a, b))


def _es_conteo(linea):
    """26-10: la línea-resumen de un gate («!! X.mp4: 1 intruso(s)») no es un hallazgo: sólo cuenta el detalle."""
    return bool(re.match(r"^!!\s+\S+\.\w{2,4}:\s*\d+\s+\w+\(s\)\s*$", linea.strip()))


def _lineas_rojas(texto):
    """30-10 (H68-R2 ad1/ad3): las líneas-hallazgo de un gate = las «!!»; si el gate no emite «!!» (`cartel_hook_una_altura`,
    `cartel_centro_hueco`, `cartel_lado_aire` emiten «ROJO: …»), las «ROJO:». Antes sólo «!!» → el registro nunca casaba.
    30-10 (H69-R2 ad6): `cartel_caracteres` emite «[ROJO] …» → también cuenta."""
    ls = [l.strip() for l in texto.splitlines()]
    act = [l for l in ls if l.startswith("!!") and not _es_conteo(l)]
    return act or [l for l in ls if l.startswith(("ROJO:", "[ROJO]"))]


def rojo_aceptado_en_entrega(edir, label, texto):
    """11-10: `edit/rojos_entrega.json` = {gate: {"lineas": ["!! MICRO-PLANO 17.692-17.700 = …", …], "nota": …}} lo que se
    ACEPTÓ en la entrega de ESTA pieza (Leandro). Sólo lo usan las ETAPAS. Devuelve la cantidad aceptada si TODAS las
    líneas «!!» actuales del gate están en el registro (±1 cuadro); si hay una nueva/distinta → None (sigue ROJO)."""
    try:
        reg = json.loads((edir / "rojos_entrega.json").read_text(encoding="utf-8")).get(label) or {}
    except Exception:
        return None
    acep = [l.strip().lstrip("!").strip() for l in (reg.get("lineas") or [])]
    act = [l.lstrip("!").strip() for l in _lineas_rojas(texto)]
    if not act or not acep or not str(reg.get("nota") or "").strip():   # 26-10: sin nota («Leandro DD-MM vio MUESTRA-…») no vale
        return None
    return len(act) if all(any(_igual_aceptada(l, a) for a in acep) for l in act) else None


def lineas_sin_aceptar(edir, label, texto):
    """26-10: líneas «!!» actuales del gate que NO están en `rojos_entrega.json` (vacío si el archivo no registra el gate)."""
    try:
        reg = json.loads((edir / "rojos_entrega.json").read_text(encoding="utf-8")).get(label) or {}
    except Exception:
        return []
    acep = [l.strip().lstrip("!").strip() for l in (reg.get("lineas") or [])]
    if not acep:
        return []
    act = _lineas_rojas(texto)
    return [l for l in act if not any(_igual_aceptada(l.lstrip("!").strip(), a) for a in acep)]


class R:
    """Un control ya corrido: label, estado (OK/ROJO/ACEPTADO/SIN DATOS), resumen, líneas rojas."""

    def __init__(self, label, estado, resumen, rojas=None, cmd=None):
        self.label, self.estado, self.resumen = label, estado, resumen
        self.rojas = rojas or []
        self.cmd = cmd


def registrar_rojos(tanda, folder, pieza_nombre, etapa, resultados, rc):
    """02-11 (F0 «controles bien de entrada»): UNA escritura append-only por corrida en `analisis/_gates/rojos.jsonl`:
    cada ROJO/ACEPTADO (control · cómo: rojo|entrega|declarado|aviso · si es no declarable) + 1 fila `_corrida` con los
    OK y SIN DATOS (para saber después si el rojo se ARREGLÓ). Lo cuenta `scripts/estado/rojos_por_gate.py`.
    ⛔ Nunca frena ni demora el cierre: cualquier falla se traga. Sólo tandas bajo Downloads/ (los tests en %TEMP% y las
    tandas dentro del repo no ensucian); `ROJOS_REGISTRO=<ruta>` lo redirige (y registra cualquier tanda), `=0` lo apaga."""
    try:
        env = os.environ.get("ROJOS_REGISTRO", "").strip()
        if env.lower() in ("0", "no", "off"):
            return
        t = Path(tanda).resolve()
        try:
            dir_ = t.relative_to(EDIC.parent.resolve()).as_posix()
            if dir_.lower().startswith("edicionclaude") and not env:
                return
        except ValueError:
            if not env:
                return
            dir_ = t.as_posix()
        base = {"ts": _time.strftime("%Y-%m-%d %H:%M:%S"), "tanda": t.name, "dir": dir_, "pieza": folder,
                "nombre": pieza_nombre, "etapa": etapa or "cierre"}
        filas = [{**base, "control": "_corrida", "rc": rc, "n": len(resultados),
                  "rojos": sum(1 for r in resultados if r.estado == "ROJO"),
                  "ok": [r.label for r in resultados if r.estado == "OK"],
                  "sin_datos": [r.label for r in resultados if r.estado == "SIN DATOS"]}]
        for r in resultados:
            if r.estado not in ("ROJO", "ACEPTADO"):
                continue
            s = "".join(c if c >= " " else " " for c in str(r.resumen or "")).strip()   # NUL/ANSI del log fuera
            como = ("rojo" if r.estado == "ROJO" else "entrega" if s.startswith("rojo aceptado en la entrega")
                    else "aviso" if (s.startswith("AVISO") or "decisión 27-09" in s) else "declarado")
            filas.append({**base, "control": r.label, "estado": r.estado, "como": como,
                          "nd": r.label in NO_DECLARABLES, "resumen": s[:160]})
        ruta = Path(env) if env else EDIC / "analisis" / "_gates" / "rojos.jsonl"
        ruta.parent.mkdir(parents=True, exist_ok=True)
        try:   # 03-11 (Leandro, Q2 de F0): el registro va en git → pasado 50 MB se rota a `rojos-<fecha>.jsonl` (lo lee rojos_por_gate)
            if ruta.exists() and ruta.stat().st_size > 50 * 1024 * 1024:
                ruta.replace(ruta.with_name(f"{ruta.stem}-{_time.strftime('%Y-%m-%d_%H%M%S')}{ruta.suffix}"))
        except OSError:   # otro cierre lo tiene abierto: se rota en la próxima corrida
            pass
        data = "".join(json.dumps(f, ensure_ascii=False) + "\n" for f in filas).encode("utf-8")
        fd = os.open(str(ruta), os.O_WRONLY | os.O_APPEND | os.O_CREAT | getattr(os, "O_BINARY", 0), 0o644)
        try:
            os.write(fd, data)            # UNA escritura: dos editores a la vez no se intercalan a media fila
        finally:
            os.close(fd)
    except Exception:  # noqa: BLE001  ⛔ el registro jamás rompe el cierre
        pass


def resumen_de(texto, rc):
    lineas = [l for l in texto.splitlines() if l.strip()]
    if rc == 0:
        for l in reversed(lineas):
            if VERDE.search(l):
                return l.strip()[:160]
        return (lineas[-1].strip()[:160] if lineas else "(sin salida)")
    for l in reversed(lineas):
        if PROBLEMA.search(l) or CONTEXTO.search(l):
            return l.strip()[:160]
    return (lineas[-1].strip()[:160] if lineas else f"(sin salida, rc={rc})")


def rojas_de(texto):
    out, vistas = [], set()
    for l in texto.splitlines():
        l = l.strip()
        if not l or l in vistas:
            continue
        if PROBLEMA.search(l) or CONTEXTO.search(l):
            out.append(l)
            vistas.add(l)
    if len(out) > 25:
        out = out[:25] + [f"… {len(out) - 25} línea(s) roja(s) más — ver el log"]
    return out


# «declarado» = «aceptad…» o «falso positivo» (misma idea: ya se miró y se dejó así) PEGADO al
# control — la cola de Leandro suele apilar varios gates en la MISMA línea («gates verdes salvo
# `cortes_al_compas` (aceptado) y `qa_contraste_render` SIN MEDIR … (falso positivo)»): buscar el
# disparador EN CUALQUIER PARTE de la línea confundía cortes_al_compas con qa_contraste_render
# (R67-c3, medido en la validación de este script). El control tiene que nombrarse en la ventana
# INMEDIATA ANTES del disparador — así es como se escribe siempre («‹gate› (aceptado)», «‹gate›
# … (falso positivo)»), nunca al revés.
DISPARADOR = re.compile(r"aceptad\w*|falsos?\s+positivos?", re.I)
VENTANA_DECLARADO = 55
# ✅ 04-10 (R68-ad2): la ventana de 55 caracteres aceptaba `aire_bloques` por «aire 35/35 · … qa_cortes/orden
# ACEPTADOS» (otro gate) y `qa_cortes` por «`cortes_al_compas` aceptado» (la palabra «corte» DENTRO del nombre de
# otro gate). Ahora, leyendo hacia ATRÁS desde el disparador (dentro de los 55 caracteres):
#   · el NOMBRE de este gate (`qa_contraste_render` SIN MEDIR … (falso positivo)) cuenta a cualquier distancia;
#   · una palabra clave suelta («costura», «corte») cuenta sólo a ≤ PALABRAS_DECLARADO palabras;
#   · el nombre de OTRO gate corta la búsqueda, salvo que sea una lista («qa_cortes (corte) y qa_orden_bloques
#     (orden) ACEPTADO», «`qa_cortes`/`qa_orden_bloques` ACEPTADO», «qa_cortes, qa_orden_bloques aceptados»).
PALABRAS_DECLARADO = 4
IDENT_GATE = re.compile(r"[a-z0-9]+(?:_[a-z0-9]+)+")
COORDINA = {"y", "e", "o", "and"}
PIEZA_ID = re.compile(r"\b(ad[a-z]*\d+|adh\d+|lejo\d+|c\d+)\b")
# 18-11 (HERRAMIENTA «sin rojo», H77: 6 piezas con `"_cierre_tamano"`): la clave que DOCUMENTA `control_tamano` no era el slug
# (`_cierre_tamano_texto`) y sólo valía si el texto nombraba «adN tamano_texto». Sola en la pieza, ahora declara. Etapa y cierre
# la leen con esta misma `buscar_declarado`. Test: scripts/verificar/test_sin_rojo_1811.py tamano.
ALIAS_CIERRE = {"tamano_texto": ("_cierre_tamano",)}


def _nombra_control(pre, label, kws):
    """¿El texto inmediatamente antes del disparador nombra ESTE control? (ver arriba)"""
    items = [(r, r.strip("`«»\"'()[]{}.,;:·—–-…*|")) for r in pre.split()]
    items = [(r, t) for r, t in items if re.search(r"\w", t)]
    base = label.split("(")[0].lower()
    n = len(items)
    for i in range(n - 1, -1, -1):
        r, t = items[i]
        ids = IDENT_GATE.findall(t)
        if ids:
            if base in ids:
                if "(" not in label or any(k.lower() in t for k in kws):
                    return True                 # «capa_vs_persona(cartel)» exige además el calificador
                continue
            prev = items[i - 1] if i > 0 else None
            if prev and (prev[1] in COORDINA or prev[0].endswith(",") or IDENT_GATE.findall(prev[1])):
                continue                        # lista de gates: el de más atrás puede ser éste
            return False                        # nombra OTRO gate: lo de antes no es de éste
        if n - i <= PALABRAS_DECLARADO and any(k.lower() in t for k in kws):
            return True
    return False


def buscar_declarado(tanda_dir, folder, pieza_nombre, label):
    """¿Hay, en `_edicion.json`/`_SIGUIENTE-SESION.md`, un «aceptado»/«falso positivo» con el
    NOMBRE DE ESTE CONTROL justo antes, en una línea que además mencione esta pieza? Devuelve
    (archivo, línea) o None. NUNCA inventa: si no aparece pegado al control, no cuenta."""
    # ⛔ 12-10: los gates NO declarables de CLAUDE.md NUNCA se aceptan por una línea «aceptado»
    # (texto_vs_cara_final sólo cierra con `--visto` firmado en `_texto_cara_vistos.json`, que lo deja en rc 0).
    if label.split("(")[0] in NO_DECLARABLES:
        return None
    # 30-10 (H68-R2 ad4): la CLAVE `_cierre_<control>` DENTRO del objeto de la pieza en `_edicion.json` (control con «(x)» → «_x»:
    # `_cierre_capa_vs_persona_cartel`) declara ese control para esa pieza si su texto trae «aceptado»/«falso positivo». Antes
    # sólo contaba una línea que nombrara la pieza Y el control pegado al disparador: la clave sola (sin «ad4» en el texto) no valía.
    slug = "_cierre_" + label.replace("(", "_").replace(")", "")
    try:
        _ed = json.loads((tanda_dir / "_edicion.json").read_text(encoding="utf-8"))
        _p = _ed.get(folder) if isinstance(_ed.get(folder), dict) else {}
        for _k in (slug, *ALIAS_CIERRE.get(label, ())):   # 18-11: + la clave que documenta el control (`_cierre_tamano`)
            _v = _p.get(_k)
            if isinstance(_v, str) and DISPARADOR.search(_v):
                return "_edicion.json", f"{folder}.{_k}: {_v.strip()}"
    except Exception:
        pass
    kws = KEYWORDS.get(label, [])
    objetivos = {folder.lower(), (pieza_nombre or "").lower()}
    for fn in ("_edicion.json", "_SIGUIENTE-SESION.md"):
        p = tanda_dir / fn
        if not p.exists():
            continue
        try:
            texto = p.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        for linea in texto.splitlines():
            low = linea.lower()
            if not any(re.search(rf"\b{re.escape(o)}\b", low) for o in objetivos if o):
                continue
            for m in DISPARADOR.finditer(low):
                pre = low[max(0, m.start() - VENTANA_DECLARADO):m.start()]
                # ⛔ 30-09 (R2-GON ad7): «ad1 cuadro intruso aceptado … ad2-ad7 PENDIENTES» aceptaba ad7 porque la
                # línea NOMBRA ad7 en otro lado. La pieza nombrada MÁS CERCA antes del «aceptado» tiene que ser ésta.
                ids = PIEZA_ID.findall(low[:m.start()])
                if ids and ids[-1] not in objetivos:
                    continue
                # ⛔ 12-10: un gate SIN keywords antes quedaba aceptado con cualquier «aceptado» que nombrara la
                # pieza. Ahora el NOMBRE del control (o su `_cierre_<control>`) tiene que estar pegado al disparador.
                if _nombra_control(pre, label, kws):
                    return fn, linea.strip()
    return None


def _ejecutar(argv, label, cwd=None):
    """Corre UN control (subprocess) y devuelve (rc, texto). Es lo único que se paraleliza."""
    # 19-10 (H40 ad1: `texto_vs_cara_final` se colgó ~1 h, python hijo de 3,6 GB sin avanzar y el candado impedía re-correr):
    # tope por control (default 25 min; env CIERRE_TIMEOUT_S). Vencido = el hijo se mata (árbol) y el control queda ROJO «COLGADO».
    _tope = float(os.environ.get("CIERRE_TIMEOUT_S", "1500"))
    # (20-10, velocidad) Popen + taskkill /T: `subprocess.run(timeout=)` mata sólo el launcher del venv y deja al python hijo
    # vivo reteniendo VRAM (exp4). Misma salida (stdout+stderr, rc) que antes.
    # 24-10 (REFORMAS chat 3, réplica en sombra: `texto_vs_cara_final` 17 min con TODO el árbol a 0 % de CPU y un ffmpeg
    # `-f rawvideo -` quieto; misma firma que 04-10 cartel_auto, 06-10 cuadro_intruso, 19-10 y 21-10): VIGÍA. Si el árbol del
    # control no gasta CPU en CIERRE_VIGIA_S (default 300) y no está ESPERANDO un turno de GPU/Whisper que tiene otro proceso
    # (esperar el turno también es 0 % de CPU; 31-10: cuenta la marca de espera de su árbol, no que otro tenga el turno), se
    # anota qué hacía cada proceso (+ pilas py-spy + lo que imprimió), se mata y se re-corre UNA vez; 2.º cuelgue = rc 124.
    # stdin=DEVNULL: un ffmpeg sin `-nostdin` que hereda un stdin-pipe con otra lectura pendiente se traba para siempre (medido).
    _vigia = float(os.environ.get("CIERRE_VIGIA_S", "300"))
    _t0 = _time.time()
    for _intento in (1, 2):
        try:
            p = subprocess.Popen([str(a) for a in argv], env=ENV, cwd=str(cwd or EDIC), stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE, stdin=subprocess.DEVNULL, text=True, encoding="utf-8", errors="replace")
        except OSError as e:   # 03-11 (Q4 de F0): intérprete o script que no existe = aviso del control, no WinError 2 que tira el cierre
            return 127, f"!! no se pudo lanzar {label}: {e}"
        _cpu, _quieto_desde = -1.0, _time.time()
        while True:
            _resta = _tope - (_time.time() - _t0)
            try:
                _out, _err = p.communicate(timeout=max(1.0, min(30.0, _vigia / 4, _resta)))
                _pre = "" if _intento == 1 else "(vigía: 1.er intento COLGADO y cancelado; éste es el reintento)\n"
                return p.returncode, _pre + (_out or "") + (_err or "")
            except subprocess.TimeoutExpired:
                pass
            if _resta <= min(30.0, _vigia / 4):
                _matar_arbol(p)
                return 124, f"!! COLGADO: {label} superó {_tope:.0f} s y se canceló (rc 124). Re-correr `--solo cierre`; si se repite, medir a mano."
            _c = _cpu_arbol(p.pid)
            if _c is None or _c > _cpu + 0.05 or _turno_ajeno(p.pid):
                _cpu, _quieto_desde = (_c if _c is not None else _cpu), _time.time()
            elif _time.time() - _quieto_desde >= _vigia:
                _fila = _foto_colgado(label, argv, p.pid, _intento)      # antes de matar: el árbol vivo + sus pilas
                _anotar_colgado(_fila, _matar_arbol(p))                    # y lo que alcanzó a escribir (31-10)
                print(f"   !! vigía: {label} {_vigia:.0f} s sin CPU (intento {_intento}) → cancelado"
                      + (" y re-corrido" if _intento == 1 else ""), flush=True)
                break
    return 124, (f"!! COLGADO (vigía): {label} se trabó 2 veces ({_vigia:.0f} s sin CPU cada una); qué hacía cada proceso: "
                 f"analisis/_tiempos/cierre_colgados.jsonl. Buscar la firma en IMPREVISTOS antes de re-correr.")


def _arbol(pid):
    try:
        import psutil
        r = psutil.Process(pid)
        return [r] + r.children(recursive=True)
    except Exception:
        return []


def _cpu_arbol(pid):
    """CPU (user+system, s) sumada de todo el árbol; None si no se puede medir (sin psutil → el vigía no actúa)."""
    t = 0.0
    ps = _arbol(pid)
    if not ps:
        return None
    for q in ps:
        try:
            c = q.cpu_times()
            t += c.user + c.system
        except Exception:
            pass
    return t


def _turno_ajeno(pid):
    """¿Algún proceso del ÁRBOL de este control está ESPERANDO un candado (GPU o turno de Whisper) que tiene OTRO proceso
    vivo? Entonces estar a 0 % de CPU es legítimo y el vigía no lo cuenta.
    31-10 (HERRAMIENTA, H69-R2 ad2 etapa texto 1405,9 s): antes bastaba con que OTRO proceso tuviera un candado, sin mirar si
    este control lo esperaba. Con 3 piezas en paralelo casi siempre alguna lo tiene → el vigía quedaba ciego:
    `capa_vs_persona(cartel)` (no usa GPU) estuvo 23 min a 0 % de CPU hasta el tope de 25 min. Ahora cuenta sólo la marca
    que deja `gpu_lock._tomar` mientras espera (`gpu_lock.ESPERANDO/<pid>.<gpu|whisper>`) de un pid de ESTE árbol."""
    try:
        from scripts.comun import gpu_lock as _gl
        import psutil
        arbol = {q.pid: q for q in _arbol(pid)}
        mios = {str(x) for x in arbol} | {str(os.getpid())} | {str(a.pid) for a in psutil.Process().parents()}
        candado = {"gpu": _gl.LOCK, "whisper": _gl.WLOCK}
        for m in (_gl.ESPERANDO.glob("*.*") if _gl.ESPERANDO.is_dir() else []):
            spid, _, nombre = m.name.partition(".")
            q = arbol.get(int(spid)) if spid.isdigit() else None
            if q is None or nombre not in candado:
                continue
            try:
                if m.stat().st_mtime + 2 < q.create_time():     # marca huérfana de un pid ya reusado
                    continue
            except (OSError, psutil.Error):
                continue
            d, _ = _gl._dueno(candado[nombre])
            if d and d not in mios and _gl._pid_vivo(d):
                return True
        return False
    except Exception:
        pass
    try:                     # sin poder mirar las marcas: la regla de antes (dueño vivo de afuera) — nunca matar a ciegas
        from scripts.comun import gpu_lock as _gl
        import psutil
        mios = {str(q.pid) for q in _arbol(pid)} | {str(os.getpid())} | {str(a.pid) for a in psutil.Process().parents()}
        for lk in (_gl.LOCK, _gl.WLOCK):
            d, _ = _gl._dueno(lk)
            if d and d not in mios and _gl._pid_vivo(d):
                return True
    except Exception:
        return True          # sin poder mirarlo, no se mata nada
    return False


def _py_spy():
    """Ruta de py-spy (gratis, local; `pip install py-spy`) o None. Va en el Scripts del usuario si pip no pudo escribir en
    Program Files."""
    import shutil
    c = shutil.which("py-spy")
    if c:
        return c
    v = f"Python{sys.version_info.major}{sys.version_info.minor}"
    for d in (Path(sys.executable).parent / "Scripts", Path(os.environ.get("APPDATA", "")) / "Python" / v / "Scripts"):
        if (d / "py-spy.exe").is_file():
            return str(d / "py-spy.exe")
    return None


def _pilas(pid):
    """31-10: las PILAS de todos los hilos de un python trabado (`py-spy dump --native`), para PROBAR la causa del cuelgue
    (7 casos desde el 04-10 sin causa probada: la sospecha —el hilo lector de `subprocess.run(capture_output=True)` que
    se cae y deja a ffmpeg bloqueado escribiendo en la tubería llena— no se demuestra sin esto). None si no hay py-spy."""
    exe = _py_spy()
    if not exe:
        return None
    for extra in (["--native"], []):
        try:
            r = subprocess.run([exe, "dump", "--pid", str(pid)] + extra, capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=25, creationflags=0x08000000, stdin=subprocess.DEVNULL)
            if r.returncode == 0 and r.stdout.strip():
                return r.stdout[-4000:]
        except Exception:
            pass
    return None


def _foto_colgado(label, argv, pid, intento):
    """Qué hacía cada proceso del árbol al trabarse (para cazar la causa: 7 casos desde el 04-10 sin causa probada).
    31-10: + memoria privada (la RSS de Windows es el working set: 14 MB no dice si el proceso tenía 200 MB paginados),
    + las pilas de cada python del árbol (py-spy). Se saca ANTES de matar."""
    fila = {"cuando": _time.strftime("%Y-%m-%d %H:%M:%S"), "control": label, "intento": intento, "argv": [str(a) for a in argv][:6]}
    try:
        import psutil
        procs = []
        for q in _arbol(pid):
            try:
                io = q.io_counters()
                mi = q.memory_info()
                d = {"pid": q.pid, "cmd": " ".join(q.cmdline())[:300], "cpu_s": round(sum(q.cpu_times()[:2]), 1),
                     "rss_mb": mi.rss >> 20, "privada_mb": getattr(mi, "private", getattr(mi, "vms", 0)) >> 20,
                     "lee_mb": io.read_bytes >> 20, "escribe_mb": io.write_bytes >> 20,
                     "hilos": q.num_threads(), "estado": q.status()}
                if "python" in q.name().lower() and sum(1 for x in procs if "pilas" in x) < 3:
                    d["pilas"] = _pilas(q.pid)
                procs.append(d)
            except Exception:
                pass
        fila.update(commit_pct=round(_commit_pct(), 1), ram_libre_gb=round(psutil.virtual_memory().available / 2**30, 1),
                    procesos=procs)
    except Exception:
        pass
    return fila


def _anotar_colgado(fila, salida=""):
    """Escribe la fila del colgado (+ la cola de lo que el control alcanzó a imprimir antes de matarlo: un «Exception in
    thread … MemoryError» del hilo lector sale ACÁ; antes se tiraba)."""
    try:
        fila = dict(fila, salida_cola=(salida or "")[-2000:])
        f = Path(os.environ.get("CIERRE_COLGADOS") or EDIC / "analisis" / "_tiempos" / "cierre_colgados.jsonl")
        f.parent.mkdir(parents=True, exist_ok=True)
        with open(f, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(fila, ensure_ascii=False) + "\n")
    except Exception:
        pass


def _matar_arbol(p):
    """Mata el árbol del control y devuelve lo que alcanzó a escribir (stdout + stderr) o ''."""
    try:
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True, creationflags=0x08000000, timeout=60)
    except Exception:
        p.kill()
    try:
        _o, _e = p.communicate(timeout=30)
        return (_o or "") + (_e or "")
    except Exception:
        return ""


# ⭐ 20-10 (PLAYGROUND velocidad): los controles son independientes → se lanzan EN PARALELO sin tocar la salida.
# Dos pasadas sobre el MISMO main: (colectar) correr() sólo anota cada subprocess y devuelve un OK falso, sin imprimir;
# se ejecutan todos en paralelo (los de GPU/Whisper/OCR en UN carril serie, en su orden original); (repetir) el main
# real vuelve a correr y correr() devuelve el resultado guardado → tabla, logs y orden idénticos. `CIERRE_SERIE=1` = como antes.
_MODO = "serie"          # serie | colectar | repetir
_TRABAJOS = {}           # clave -> (argv, label, cwd)   (en orden de aparición)
_CACHE_RES = {}          # clave -> (rc, texto)
GPU_SCRIPTS = {"coherencia.py", "qa_final_video.py", "voz_escondida.py", "tamano_texto.py", "texto_vs_cara_final.py",
               "audio_vs_sub.py"}     # 18-11: Whisper (caché de coherencia + re-transcripción aislada) → carril serie

# ⭐ 31-10 (HERRAMIENTA, Leandro aprobó «saltear lo que no cambió, exacto, riesgo cero»): REUSO POR CONTROL dentro de una ETAPA.
# Medido en H69-R2 ad5: ~10 vueltas «etapa av → subs → qa_subs → cartel → etapa texto» por rojos de TEXTO; cada vuelta re-corría
# la etapa av ENTERA (7-344 s) con av_nosubs.mp4 sin tocar: la huella de etapa mezcla final.mp4/master.ass/la cola. La etapa av
# entera NO se puede saltear (lee cosas que no se declaran de antemano: `broll_reuso_founder` las OTRAS renovadas, `huecos_broll`
# lo que dejan subs/cartel) → `ETAPA_SALTEABLE`. Sí cada control de esta lista: en una ETAPA (nunca en el cierre completo), con las
# MISMAS entradas que su última corrida VERDE (contenido del video y de cada archivo declarado, claves de `_edicion.json`, sha1 de
# su código, ffmpeg) reusa esa salida. Lo que lee cada uno se declaró leyendo el código y se confirma con un rastreo de lecturas
# (`cache_etapa_verificar.py <T> <p> --guardar`, que fija el sha1 de su código en `_cache_etapa_verificado.json`): código cambiado
# y sin re-verificar = ese control corre FRESCO (nunca a ciegas). La evaluación (declarados, rojos_entrega) es siempre fresca y
# sólo se reusa una salida rc 0. Apagar: CIERRE_SIN_REUSO=1 (WHISPER_SIN_CACHE=1 apaga los de Whisper).
# SIEMPRE frescos: broll_reuso_founder, bordes_broll (bases, zooms, luces del fx), huecos_broll(_4s), broll_3s, tramos_minipausa,
# aroll_escala, coherencia, capa_vs_persona, pausas_audio, detras_visible, musica y TODA la etapa texto.
# archivos: relativos a <tanda>/<pieza>/ · claves: de la vista _default+pieza de _edicion.json · guion: el .md de `guion`
# sin_si_existe: con eso en la pieza no se reusa (pieza PEGADA: lee el guión del cuerpo de otra carpeta)
CACHE_CONTROLES = {
    "freezedetect": {"archivos": [], "claves": [], "modulos": []},          # ffmpeg puro sobre el video
    "cuadro_intruso": {"archivos": [], "claves": [], "modulos": ["scripts/verificar/cuadro_intruso.py"]},
    "micro_plano": {"archivos": ["edit/timeline.json", "edit/split.json", "edit/compose.json", "edit/job.json",
                                 "edit/_broll_extra.json"], "claves": [],
                    "modulos": ["scripts/verificar/micro_plano.py", "scripts/verificar/bordes_broll.py",
                                "scripts/comun/cortes_aroll.py", "scripts/verificar/_ruta.py", "scripts/comun/tanda_nombre.py"]},
    "costura_degrade": {"archivos": ["edit/split.json", "edit/compose.json"], "claves": [],
                        "modulos": ["scripts/verificar/costura_degrade.py", "scripts/verificar/_ruta.py",
                                    "scripts/comun/tanda_nombre.py"]},
    "voz_escondida": {"archivos": ["edit/timeline.json", "edit/_voz_escondida_vistos.json"],
                      "claves": ["sin_voz", "guion", "n", "cuerpo", "cuerpo_guion"], "guion": True, "sin_si_existe": ["_pegado"],
                      # de subs_vs_guion sólo llama `bloques_md` (texto del .md): `estilo`/`ocultar_sub`/`sub` viven en `revisar`/main
                      "claves_no_edicion": ["estilo", "ocultar_sub", "sub"],
                      "modulos": ["scripts/verificar/voz_escondida.py", "scripts/comun/voz_intentos.py",
                                  "scripts/comun/voz_pedacitos.py", "scripts/verificar/subs_vs_guion.py", "fonemas.py",
                                  "scripts/verificar/coherencia.py",     # voz_pedacitos toma coherencia.ALUCINA
                                  "scripts/verificar/_ruta.py", "scripts/comun/tanda_nombre.py", "scripts/comun/gpu_lock.py"]},
    "qa_final_video": {"archivos": [], "claves": [], "modulos": ["scripts/watcher/qa_final_video.py", "scripts/comun/gpu_lock.py"]},
}
# lecturas que el rastreo ve y NO cambian la salida (con su porqué; `cache_etapa_verificar.py` las acepta sin declarar)
LECTURAS_SIN_EFECTO = {
    "scripts/comun/decisiones/gpu_lock.json": "sólo tiempos de espera del turno de Whisper (turno ocupado = rc 75, no se reusa)",
    "RENOVADAS-REGISTRO.json": "alias de carpetas de tanda_nombre; la tanda llega con ruta absoluta y no se resuelve por alias",
}
VERIFICADO = Path(__file__).resolve().parent / "_cache_etapa_verificado.json"
REUSO_ARCHIVO = "_etapas_controles.json"       # en <pieza>/edit/: {label: {clave, rc, texto, cuando}}
_REUSO_CTX = [None]      # (tanda, folder) mientras corre una ETAPA; None en el cierre completo (ahí no se reusa NADA)
_REUSADOS = set()        # labels reusados en esta corrida (marca ↺ en la tabla)
_AVISOS_REUSO = set()
_HUELLAS = {}            # (ruta, tamaño, mtime_ns) -> sha1 del contenido


def _huella_archivo(p):
    """sha1 del CONTENIDO (memo por ruta+tamaño+mtime); «-» si no existe; «dir» si es carpeta."""
    try:
        st = p.stat()
    except (OSError, TypeError, ValueError):
        return "-"
    if p.is_dir():
        return "dir"
    k = (str(p), st.st_size, st.st_mtime_ns)
    h = _HUELLAS.get(k)
    if h is None:
        import hashlib
        m = hashlib.sha1()
        with open(p, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""):
                m.update(b)
        h = _HUELLAS[k] = m.hexdigest()
    return h


def _verificados():
    try:
        return json.loads(VERIFICADO.read_text(encoding="utf-8")).get("controles") or {}
    except Exception:  # noqa: BLE001
        return {}


def _aviso_reuso(msg):
    if msg not in _AVISOS_REUSO:
        _AVISOS_REUSO.add(msg)
        print(msg)


def _clave_reuso(argv, label):
    """Huella de TODO lo que lee `label` en esta etapa, o None = no se reusa (cierre completo, control fuera de la lista, código
    sin verificar, pieza pegada, algo que no se pudo leer). Cualquier duda → None: el control corre fresco."""
    ctx, spec = _REUSO_CTX[0], CACHE_CONTROLES.get(label)
    if ctx is None or spec is None or os.environ.get("CIERRE_SIN_REUSO") == "1":
        return None
    if label in ("qa_final_video", "voz_escondida") and os.environ.get("WHISPER_SIN_CACHE"):
        return None
    tanda, folder = ctx
    pz = tanda / folder
    try:
        if any((pz / x).exists() for x in spec.get("sin_si_existe", ())):
            return None
        partes = [label, json.dumps([str(a) for a in argv], ensure_ascii=False)]
        fij = _verificados().get(label) if spec["modulos"] else {}
        if fij is None:
            _aviso_reuso(f"   ⓘ {label}: sin verificar (`cache_etapa_verificar.py`) → corre fresco")
            return None
        for m in spec["modulos"]:
            h = _huella_archivo(EDIC / m)
            if fij.get(m) != h:
                _aviso_reuso(f"   ⓘ {label}: {m} cambió desde su verificación → corre fresco "
                             f"(re-verificar: scripts/verificar/cache_etapa_verificar.py <T> <p> --guardar)")
                return None
            partes.append(f"{m}={h}")
        for a in argv:                           # el video, el intérprete, el script: por CONTENIDO
            s = str(a)
            if (os.sep in s or "/" in s) and len(s) < 400:
                partes.append(f"{s}={_huella_archivo(Path(s))}")
        import shutil
        for exe in ("ffmpeg", "ffprobe"):
            w = shutil.which(exe)
            try:
                st = Path(w).stat()
                partes.append(f"{exe}={w}:{st.st_size}:{st.st_mtime_ns}")
            except (OSError, TypeError):
                partes.append(f"{exe}=-")
        for x in spec["archivos"]:
            partes.append(f"{x}={_huella_archivo(pz / x)}")
        if spec["claves"] or spec.get("guion"):
            ed = json.loads((tanda / "_edicion.json").read_text(encoding="utf-8"))
            vista = dict(ed.get("_default") or {})
            vista.update(ed.get(folder) or {})
            partes.append(json.dumps({k: vista.get(k) for k in spec["claves"]}, sort_keys=True, ensure_ascii=False))
            if spec.get("guion"):
                g = vista.get("guion")
                gp = (Path(g) if Path(g).is_absolute() else EDIC / g) if g else None
                partes.append(f"guion={gp}={_huella_archivo(gp) if gp else '-'}")
        import hashlib
        return hashlib.sha1("|".join(partes).encode("utf-8")).hexdigest()[:20]
    except Exception:  # noqa: BLE001
        return None


def _reuso_leer(clave, label):
    if clave is None:
        return None
    tanda, folder = _REUSO_CTX[0]
    try:
        d = json.loads((tanda / folder / "edit" / REUSO_ARCHIVO).read_text(encoding="utf-8")).get(label) or {}
    except Exception:  # noqa: BLE001
        return None
    if d.get("clave") == clave and d.get("rc") == 0 and isinstance(d.get("texto"), str):
        return d
    return None


def _verde_crudo(label, rc, texto):
    """Sólo se guarda lo VERDE: rc 0 (y en freezedetect, ningún congelado en la salida de ffmpeg)."""
    return rc == 0 and len(texto or "") < 400_000 and not (label == "freezedetect" and "freeze_start" in (texto or ""))


def _reuso_guardar(clave, label, rc, texto):
    if clave is None or not _verde_crudo(label, rc, texto):
        return
    tanda, folder = _REUSO_CTX[0]
    f = tanda / folder / "edit" / REUSO_ARCHIVO
    try:
        try:
            d = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
        except Exception:  # noqa: BLE001
            d = {}
        d[label] = {"clave": clave, "rc": rc, "cuando": _time.strftime("%Y-%m-%d %H:%M:%S"), "texto": texto}
        tmp = f.with_name(f"{f.name}.{os.getpid()}.tmp")
        tmp.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        os.replace(tmp, f)
    except Exception:  # noqa: BLE001  (el reuso nunca rompe un control)
        pass


_CLAVES_PRE = {}         # clave de _TRABAJOS -> huella de reuso tomada ANTES de correr (pasada colectar)


def _clave(argv, label, cwd):
    return (label, tuple(str(a) for a in argv), str(cwd or ""))


def correr(argv, label, cwd=None, logdir=None):
    k = _clave(argv, label, cwd)
    if _MODO == "colectar":
        cr = _clave_reuso(argv, label)
        if _reuso_leer(cr, label) is None:        # sin salida verde con estas mismas entradas → se programa
            _TRABAJOS.setdefault(k, (argv, label, cwd))
            if cr is not None:
                _CLAVES_PRE[k] = cr
        return 0, ""
    print(f"   $ {' '.join(str(a) for a in argv)}")
    nota = ""
    hecho = _CACHE_RES.pop(k, None)
    if hecho is not None:                          # corrió fresco en el paralelo
        rc_, texto = hecho
        pre = _CLAVES_PRE.pop(k, None)
        if pre is not None and _clave_reuso(argv, label) == pre:    # entradas iguales antes y después de correr
            _reuso_guardar(pre, label, rc_, texto)
    else:
        cr = _clave_reuso(argv, label)
        r = _reuso_leer(cr, label)
        if r is not None:
            rc_, texto = 0, r["texto"]
            _REUSADOS.add(label)
            nota = f"(↺ reusado: mismas entradas que su corrida VERDE del {r.get('cuando', '?')}, huella {cr})\n"
            print(f"   ↺ {label}: mismas entradas que su última corrida VERDE ({r.get('cuando', '?')}) — se reusa (huella {cr})")
        else:
            rc_, texto = _ejecutar(argv, label, cwd)
            if cr is not None and _clave_reuso(argv, label) == cr:
                _reuso_guardar(cr, label, rc_, texto)
    if logdir is not None:
        try:
            logdir.mkdir(parents=True, exist_ok=True)
            (logdir / f"{label}.log").write_text(f"$ {' '.join(str(a) for a in argv)}\n{nota}\n{texto}",
                                                 encoding="utf-8")
            if _MODO == "repetir":
                # la pasada «repetir» escribe todos los logs en milisegundos: mtime estrictamente creciente en el orden del
                # main (el de la serie), para que diagnostico_rojo (ordena por mtime) elija el mismo «primer rojo»
                import time as _t
                _m = max(_t.time(), _ULT_LOG[0] + 0.05)
                _ULT_LOG[0] = _m
                os.utime(logdir / f"{label}.log", (_m, _m))
        except Exception:
            pass
    return rc_, texto


_RAM = []


def _ram():
    """12-11: tope y medición del commit ÚNICOS = `scripts/comun/ram_commit.py` (antes: struct propio acá + «90» a mano
    en CIERRE_RAM_MAX; noche.py mezclaba 85/90). Mismo patrón de import que `comun.fx_default` más abajo."""
    if not _RAM:
        _s = str(EDIC / "scripts")
        if _s not in sys.path:
            sys.path.insert(0, _s)
        from comun import ram_commit  # noqa: E402
        _RAM.append(ram_commit)
    return _RAM[0]


def _commit_pct():
    try:
        return _ram().commit_pct() or 0.0
    except Exception:
        return 0.0


# 31-10 (HERRAMIENTA, concurrencia 2 vs 3 — lo lee `concurrencia_piezas` en scripts/analisis): la espera por RAM de
# `_ejecutar_paralelo` (≤ 300 s POR CONTROL mientras commit ≥ CIERRE_RAM_MAX; en los carriles GPU se SUMA control tras
# control) fue el mayor costo medido de editar 3 piezas a la vez y no quedaba en ningún registro: el paso de 5-6 min parecía
# un cuelgue. Ahora cada espera ≥ 3 s deja UNA fila en `analisis/_tiempos/ram_esperas.jsonl` (archivo propio: no cambia lo
# que suman los lectores de gpu_esperas.jsonl). Sólo registra; un fallo al escribir NUNCA toca el cierre.
# Campo `modo` (31-10 noche, espera-ram): «control» = la espera vieja (≤ 300 s por control, CIERRE_ESPERA_RAM_POR_CONTROL=1;
# las filas SIN `modo` son de este tipo) · «pieza» = UNA fila por invocación con la espera compartida (unión de lo que esperaron
# los controles dentro del presupuesto) · «reintento» = un control que murió por falta de RAM y se re-corrió en serie al final.
RAM_ESPERAS = EDIC / "analisis" / "_tiempos" / "ram_esperas.jsonl"


def _anotar_espera_ram(label, espera_s, c_ini, c_fin, tope, **extra):
    try:
        import threading
        pos, saltar = [], False
        for x in sys.argv[1:]:
            if saltar:
                saltar = False
            elif x == "--etapa":
                saltar = True
            elif not x.startswith("--"):
                pos.append(x)
        etapa = sys.argv[sys.argv.index("--etapa") + 1] if "--etapa" in sys.argv[1:-1] else None
        fila = {"ts": _time.strftime("%Y-%m-%d %H:%M:%S"), "control": label, "espera_s": round(espera_s, 1),
                "motivo": "ram", "commit_ini": round(c_ini, 1), "commit_fin": round(c_fin, 1), "tope": tope,
                "tanda": Path(pos[0]).name if pos else None, "pieza": pos[1] if len(pos) > 1 else None,
                "etapa": etapa, "pid": os.getpid()}
        fila.update(extra)          # modo, presupuesto_s, controles… (y `ts` = fin de la espera si se pasa)
        with _RAM_LOCK.setdefault("l", threading.Lock()):
            RAM_ESPERAS.parent.mkdir(parents=True, exist_ok=True)
            with open(RAM_ESPERAS, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(fila, ensure_ascii=False) + "\n")
    except Exception:
        pass


_RAM_LOCK = {}           # un candado por proceso para que dos hilos no intercalen filas


_OOM = []                # claves que murieron por falta de VRAM en el paralelo
_OOM_RAM = []            # claves que murieron por falta de RAM del sistema en el paralelo (modo pieza: se re-corren)
_ULT_LOG = [0.0]         # último mtime fijado a un .log (pasada «repetir»)


def _es_oom(texto):
    t = (texto or "").lower()
    return "out of memory" in t or "cuda error" in t


# Firmas de falta de RAM del SISTEMA (no VRAM) vistas en los logs del cierre 24-30/10: numpy `_ArrayMemoryError: Unable to
# allocate`, `MemoryError` (también la que voz_escondida atrapa y reporta como ROJO), onnxruntime `bad allocation` /
# `BFCArena::Allocate`, `WinError 1455` / «El archivo de paginación es demasiado pequeño» (hasta en `import cv2`), malloc.
_FIRMA_RAM = re.compile(r"MemoryError|Unable to allocate|bad.alloc|BFCArena::Allocat|Failed to allocate|Insufficient memory|"
                        r"WinError 1455|archivo de paginaci|paging file|malloc failed|memory allocation failed|"
                        r"cannot allocate memory", re.I)


def _es_oom_ram(rc, texto):
    return rc != 0 and bool(_FIRMA_RAM.search(texto or ""))


def _presupuesto_ram():
    """s que UNA invocación del cierre puede esperar en total a que el commit baje de CIERRE_RAM_MAX (default 30)."""
    try:
        return max(0.0, float(os.environ.get("CIERRE_ESPERA_RAM_S", "30") or 30))
    except ValueError:
        return 30.0


def _es_vision(argv):
    return any(Path(str(a)).name in ("tamano_texto.py", "texto_vs_cara_final.py") for a in argv)


def _es_gpu(argv):
    for a in argv:
        if Path(str(a)).name in GPU_SCRIPTS:
            return True
    return False


def _ejecutar_paralelo(n):
    """Ejecuta _TRABAJOS: GPU/Whisper/OCR en 1 carril serie (orden original), el resto en un pool de `n` hilos.

    ESPERA POR RAM (31-10 noche, Leandro 18:50 «arreglar la espera por RAM del cierre y re-medir»): antes cada control esperaba
    ≤ 300 s mientras commit ≥ CIERRE_RAM_MAX y en los carriles serie las esperas se SUMABAN (etapas de 5-6 min parados que
    después corrían igual). Medido en los logs 24-30/10 (1286 corridas de cierre/etapa, 6,9 h con commit muestreado): esperar
    NO evita los fallos por memoria — corridas con RAM alta fallan ~6 % aunque la espera haya terminado por una bajada (84
    corridas) y ~10 % con la espera vencida (10); las bajadas del commit duran 3 s de mediana (74 % ≤ 10 s), así que el control
    que arranca en la bajada corre igual con la RAM alta. Ahora: UN presupuesto por invocación (CIERRE_ESPERA_RAM_S, default
    30 s: el 62 % de las veces el commit baja en ≤ 30 s), compartido por TODOS los controles y carriles (fecha tope absoluta: el
    reloj de la invocación crece ≤ 30 s), y lo que sí protege: un control que muere por falta de RAM (firma `_FIRMA_RAM`) se
    re-corre UNA vez en serie al final, ya sin los otros controles, con otro presupuesto igual de espera (como el OOM de VRAM).
    `CIERRE_ESPERA_RAM_POR_CONTROL=1` = exactamente lo viejo (≤ 300 s por control, sin reintento). Copia previa:
    `_backup-motor/2026-10-31-espera-ram/`."""
    import threading
    import time
    from concurrent.futures import ThreadPoolExecutor
    tope_ram = float(os.environ.get("CIERRE_RAM_MAX") or _ram().UMBRAL_COMMIT_PCT)  # 12-11: default = comun/ram_commit
    por_control = os.environ.get("CIERRE_ESPERA_RAM_POR_CONTROL") == "1"
    presupuesto = _presupuesto_ram()
    esperas = []                     # modo pieza: (ini, fin, label, commit_ini) de cada control que esperó
    l_esperas = threading.Lock()

    def _esperar_hasta(hasta):
        """Espera mientras commit ≥ tope y no se pasó la fecha tope ABSOLUTA `hasta` (nunca la corre más allá)."""
        while time.time() < hasta and _commit_pct() >= tope_ram:    # mira cada 1 s (leer el commit cuesta µs): la bajada
            time.sleep(min(1.0, max(0.05, hasta - time.time())))    # dura 3 s de mediana, con 3 s de sondeo se perdía

    def uno(k):
        argv, label, cwd = _TRABAJOS[k]
        t0 = time.time()
        _c_ini = _commit_pct()
        if por_control:
            while _commit_pct() >= tope_ram and time.time() - t0 < 300:    # respeta el tope de RAM (espera ≤5 min)
                time.sleep(3)
        else:
            _esperar_hasta(_LIMITE[0])                      # el presupuesto COMPARTIDO de la invocación
        _t1 = time.time()
        if por_control:
            if _t1 - t0 >= 3:                               # 31-10: la espera queda en ram_esperas.jsonl
                _anotar_espera_ram(label, _t1 - t0, _c_ini, _commit_pct(), tope_ram, modo="control")
        elif _t1 - t0 >= 0.5:
            with l_esperas:
                esperas.append((t0, _t1, label, _c_ini))
        _CACHE_RES[k] = _ejecutar(argv, label, cwd)
        _r = _CACHE_RES[k]
        if _r[0] != 0 and _es_oom(_r[1]):     # falso rojo por VRAM compartida: se re-corre en serie al final
            _OOM.append(k)
        elif not por_control and _es_oom_ram(_r[0], _r[1]):   # falso rojo por RAM del sistema: ídem, en serie al final
            _OOM_RAM.append(k)
        _tf = os.environ.get("CIERRE_TIEMPOS")      # diagnóstico opcional: archivo donde se anota inicio/duración de cada control
        if _tf:
            with open(_tf, "a", encoding="utf-8") as _f:
                _f.write(f"{label}\tinicio+{_t1 - _T0[0]:.1f}\tdur {time.time() - _t1:.1f}\n")

    _T0 = [time.time()]
    _LIMITE = [_T0[0] + presupuesto]          # fecha tope ABSOLUTA de espera por RAM para toda la invocación
    _OOM_RAM.clear()
    claves = list(_TRABAJOS)
    gpu = [k for k in claves if _es_gpu(_TRABAJOS[k][0])]
    resto = [k for k in claves if k not in gpu]
    # 2 carriles (cada uno SERIE): Whisper (turno `whisper` de gpu_lock) y visión (OCR/YuNet, fuera del candado). Nunca dos
    # Whisper ni dos de visión a la vez. `CIERRE_UN_CARRIL=1` = todos los de GPU en uno solo.
    if os.environ.get("CIERRE_UN_CARRIL") == "1":
        carriles = [gpu]
    else:
        carriles = [[k for k in gpu if not _es_vision(_TRABAJOS[k][0])], [k for k in gpu if _es_vision(_TRABAJOS[k][0])]]
    hilos = [threading.Thread(target=lambda c=c: [uno(k) for k in c], daemon=True) for c in carriles if c]
    for th in hilos:
        th.start()
    with ThreadPoolExecutor(max_workers=max(1, n)) as ex:
        list(ex.map(uno, resto))
    for th in hilos:
        th.join()
    # modo pieza: UNA fila con la espera compartida = unión de los tramos en que algún control esperó (no la suma por hilo)
    if esperas:
        tramos = sorted((a, b) for a, b, _l, _c in esperas)
        union, (cur_a, cur_b) = 0.0, tramos[0]
        for a_, b_ in tramos[1:]:
            if a_ > cur_b:
                union += cur_b - cur_a
                cur_a, cur_b = a_, b_
            else:
                cur_b = max(cur_b, b_)
        union += cur_b - cur_a
        fin_u = max(b for _a, b in tramos)
        vencida = fin_u >= _LIMITE[0] - 0.5
        if union >= 1 or vencida:                   # (lo viejo anotaba ≥ 3 s porque sondeaba cada 3 s)
            _anotar_espera_ram("(pieza)", union, min(c for _a, _b, _l, c in esperas), _commit_pct(), tope_ram,
                               modo="pieza", presupuesto_s=presupuesto, n_controles=len(esperas),
                               controles=sorted({l for _a, _b, l, _c in esperas}),
                               vencida=vencida, ts=_time.strftime("%Y-%m-%d %H:%M:%S", _time.localtime(fin_u)))
    # OOM de CUDA por competir por la VRAM con el otro carril: ya sin nadie más, UNA repetición en serie (como la base)
    for k in list(_OOM):
        argv, label, cwd = _TRABAJOS[k]
        print(f"   (OOM de VRAM en {label} dentro del paralelo: se re-corre en serie)", file=sys.stderr)
        _CACHE_RES[k] = _ejecutar(argv, label, cwd)
    _OOM.clear()
    # Falta de RAM del sistema (modo pieza): ya sin los otros controles, UNA repetición en serie, tras esperar a que el commit
    # baje con UN presupuesto más para todos los reintentos juntos. Si vuelve a morir, queda el ROJO con su MemoryError (como hoy).
    if _OOM_RAM:
        hasta = time.time() + presupuesto
        for k in list(_OOM_RAM):
            argv, label, cwd = _TRABAJOS[k]
            rc0 = _CACHE_RES[k][0]
            t_e, c_e = time.time(), _commit_pct()
            _esperar_hasta(hasta)
            f_e = time.time()
            print(f"   (falta de RAM en {label} dentro del paralelo: se re-corre en serie)", file=sys.stderr)
            _CACHE_RES[k] = _ejecutar(argv, label, cwd)
            rc1, tx1 = _CACHE_RES[k]
            _anotar_espera_ram(label, f_e - t_e, c_e, _commit_pct(), tope_ram, modo="reintento", presupuesto_s=presupuesto,
                               rc_antes=rc0, rc_despues=rc1, sin_ram_otra_vez=_es_oom_ram(rc1, tx1),
                               ts=_time.strftime("%Y-%m-%d %H:%M:%S", _time.localtime(f_e)))
        _OOM_RAM.clear()


def evaluar(tanda_dir, folder, pieza_nombre, label, rc, texto, logdir, fijo_aceptado=None, motivo_fijo=""):
    """De un (rc, texto) crudo a un `R` ya clasificado ROJO/ACEPTADO/SIN DATOS/OK."""
    if rc == 0:
        return R(label, "OK", resumen_de(texto, rc))
    if fijo_aceptado and fijo_aceptado(texto):
        return R(label, "ACEPTADO", f"{motivo_fijo} · {resumen_de(texto, rc)}")
    # 26-10 (Leandro): un rojo NO declarable que Leandro ya vio en su MUESTRA vive en `edit/rojos_entrega.json`; el cierre lo
    # acepta (igual que las etapas) SÓLO si TODAS las líneas «!!» actuales están registradas; si no, sigue ROJO y dice cuáles.
    # 30-10 (H68-R2 ad4): también los DECLARABLES (`capa_vs_persona(cartel)`…) — líneas exactas registradas = aceptado, igual que
    # los no declarables (antes sólo miraba `rojos_entrega.json` para NO_DECLARABLES y la etapa frenaba con el registro hecho).
    _sin_acep = []
    _ed = Path(tanda_dir) / folder / "edit"
    _n = rojo_aceptado_en_entrega(_ed, label, texto)
    if _n:
        return R(label, "ACEPTADO", f"rojo aceptado en la entrega (igual): {label} ×{_n}")
    _sin_acep = lineas_sin_aceptar(_ed, label, texto)
    dec = buscar_declarado(tanda_dir, folder, pieza_nombre, label)
    rojas = rojas_de(texto)
    resumen = resumen_de(texto, rc)
    if _sin_acep:
        rojas = [f"(NO está en rojos_entrega.json) {l}" for l in _sin_acep] + rojas
    if dec:
        fn, linea = dec
        return R(label, "ACEPTADO", f"declarado en {fn}: «{linea[:140]}» · {resumen}")
    return R(label, "ROJO", resumen + "  (¿declarado en la cola? no encontrado en "
             "_edicion.json/_SIGUIENTE-SESION.md)", rojas)


def label_de(argv):
    """El nombre del control = el script que corre (sin extensión)."""
    return Path(str(argv[1])).stem


def veredicto_freeze(stderr, tl, fin):
    """14-11 (Ola 1 · 4c, H74 ad4: «!! CONGELADO medido: 5.77s (1.00s), 6.77s (1.00s), 7.77s (1.80s)» = las tarjetas
    quietas del SUFIJO de prefijo_sufijo.py, declaradas a mano). (rc, texto) del freezedetect: lo que cae ENTERO en la
    endcard o en el sufijo declarado (`timeline.json` `tl`, video de `fin` s) es dato; lo demás, rc 4 como siempre.
    Helper compartido con build_av: `scripts/comun/quieto_declarado.py`. Sin el helper → todo congelado es rojo."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
        import quieto_declarado as QD
    except Exception:  # noqa: BLE001
        QD = None
    if QD is None:
        fs = re.findall(r"freeze_start: ([\d.]+)", stderr or "")
        fd = re.findall(r"freeze_duration: ([\d.]+)", stderr or "")
        if fs:
            return 4, "!! CONGELADO medido: " + ", ".join(f"{float(s):.2f}s ({float(dd):.2f}s)" for s, dd in zip(fs, fd))
        return 0, "congelados (freezedetect −60dB, d=1.0): 0"
    rojos, quietos = QD.separar(QD.congelados(stderr, fin=fin), QD.ventanas(tl, fin=fin))
    dato = QD.linea_quietos(quietos, "s")
    if rojos:
        # el dato ANTES: `resumen_de` toma la última línea de problema → la «!!» (y el dato no trae palabras de rojo)
        return 4, (f"{dato}\n" if dato else "") + "!! CONGELADO medido: " + ", ".join(QD.fmt(a, b, "s") for a, b in rojos)
    return 0, "congelados (freezedetect −60dB, d=1.0): 0" + (f" · {dato}" if dato else "")


def ffprobe_dur(v):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                            "-of", "csv=p=0", str(v)], capture_output=True, text=True)
        return float(r.stdout.strip())
    except Exception:
        return None


def cuts_de_timeline(tl_path):
    """Los MISMOS tiempos de corte que usa `fx_pass.py` para la luz — se importa la función,
    no se reimplementa (una tanda con `salto_plano` movería la luz y este gate mediría otro punto)."""
    try:
        sys.path.insert(0, str(editar.SKILL / "scripts"))
        from fx_pass import cuts_from_timeline  # noqa: E402
        return cuts_from_timeline(tl_path)
    except Exception as e:
        print(f"   ⚠ no pude sacar los cortes del timeline para --luz ({e}) — cuadro_intruso corre sin filtrar luces")
        return []


def luces_reales(cfg, folder, tl_path):
    """Las luces que `fx_pass` PONE de verdad (para eximir en `cuadro_intruso`), con los mismos argumentos que le pasa
    `editar.py` (`--cuts-from-timeline` + `fx` de la pieza, default «--every 1 --solo-apertura»).
    ⛔ 20-10 (Leandro, corte bug R74-H16 ad3 one-shot v2): antes se eximían TODOS los cortes del timeline + `--cuts`, pero
    con `--solo-apertura` (default Mentra) no hay NINGUNA luz en las costuras y con `--min-sep`/`--salvo` algunas van
    secas → los intrusos de costura pasaban como «los tapa la luz». Ahora: `--solo-apertura` = ninguna; si no, la
    función `plan_luces` del propio fx_pass (misma fuente que el render)."""
    import argparse
    # 20-10 («nunca luz»): sin `fx` explícito, el MISMO default que editar.py (pieza nueva = --every 0; ya editada = --every 1).
    # Misma fuente: scripts/comun/fx_default.py.
    sys.path.insert(0, str(EDIC / "scripts"))
    from comun import fx_default as _fxd  # noqa: E402
    _fx = str(cfg.get(folder, "fx", None) or _fxd.fx_por_defecto(Path(tl_path).parent)).split()
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--cuts", nargs="*", type=float, default=None)
    ap.add_argument("--every", type=int, default=1)
    ap.add_argument("--salvo", nargs="*", type=float, default=None)
    ap.add_argument("--min-sep", type=float, default=None)
    ap.add_argument("--solo-apertura", action="store_true")
    try:
        a, _ = ap.parse_known_args(_fx)
    except SystemExit:
        print(f"   ⚠ no pude leer el `fx` de la pieza ({' '.join(_fx)}) — cuadro_intruso corre sin eximir luces")
        return []
    # 20-10 (corrección): `--solo-apertura` NO quita las luces VISUALES, sólo su sonido (fx_pass: `solo_apertura` solo toca
    # el audio; `--every 0` es el que pone cero luces). Por eso NO se devuelve [] acá: la luz de un salto de plano dentro de
    # la voz ya sale por `cuts_from_timeline` (`salto_plano`) + `plan_luces`.
    # 20-10: con `--every 0` quedan igual las luces de SALTO DE PLANO dentro de la voz (`saltos_from_timeline` + `plan_luces(saltos=)`,
    # como el fx). Sin cortes ni saltos → [].
    try:
        sys.path.insert(0, str(editar.SKILL / "scripts"))
        from fx_pass import plan_luces, saltos_from_timeline, MIN_SEP  # noqa: E402
        cuts = a.cuts or (cuts_de_timeline(tl_path) if (a.every != 0 and tl_path.exists()) else [])
        saltos = saltos_from_timeline(tl_path) if (a.every == 0 and not a.cuts and tl_path.exists()
                                                    and _fxd.saltos_activos(Path(tl_path).parent)) else None
        import contextlib, io  # noqa: E401
        with contextlib.redirect_stdout(io.StringIO()):     # el aviso «van SECOS» ya lo da el fx; acá no ensucia el cierre
            leaks, _, _ = plan_luces(cuts, a.every, a.salvo, MIN_SEP if a.min_sep is None else a.min_sep, saltos)
        return list(leaks)
    except Exception as e:
        print(f"   ⚠ no pude calcular las luces con plan_luces ({e}) — cuadro_intruso corre sin eximir luces")
        return []


def gate_sin_musica(edir, tipo, T="<T>", p="<pieza>"):
    """28-10 (Leandro, PERMANENTE; H66: cuerpo + hooks ad1/ad3 entregados CON música): CUERPO o HOOK FOUNDER suelto = SIN
    música (la canción va sólo en el completo). ROJO NO declarable si el job.json o la mezcla del último build traen canción
    (`musica_registro.cancion_mezclada`). -> R."""
    sys.path.insert(0, str(EDIC / "scripts" / "componer"))
    import musica_registro as _mr
    can, de = _mr.cancion_mezclada(edir)
    if can:
        return R("musica", "ROJO", f"{tipo} suelto con canción ({can!r} en {de})  (NO declarable: va SIN música — "
                 f"`python editar.py {T} {p} --desde build`; la música sólo en el completo)",
                 [f"!! MÚSICA en un {tipo} suelto: {can} ({de}) — regla 28-10: cuerpo/hook suelto = SIN música"])
    return R("musica", "OK", f"SIN música ({tipo} suelto, regla 28-10)")


def pip_box_de_compose(compose_path):
    """-> argumentos para `capa_vs_persona` por el PIP de croma ([] si no hay), con la MISMA geometría que
    `sub_vs_cabeza_pip.py::main`. Formato VIEJO (`matte` + `pip`, AUTORIDAD ANIMADA / croma-pip): `--sin-caja <caja>` (se
    BORRA del alfa, como siempre). Formato NUEVO (`pips[]`, 28-10 H66 cuerpo «6 ACTIVOS MÁS»: el pip de esquina se fundía con
    la persona del fondo y la «cabeza» saltaba a y 164-1002 → falso rojo): por cada pip ACHICADO (alto < 70 % del cuadro)
    `--cortar-caja <caja>@<t0>-<t1>` = el alfa se CORTA en el borde de la caja sólo en su tramo (pip y fondo se miden como
    dos personas; el pip no se borra). Un pip al centro (≈ cuadro entero) no se toca: ES la persona."""
    W, H = 1080, 1920
    try:
        C = json.loads(Path(compose_path).read_text(encoding="utf-8"))
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
        from pip_estandar import hook_pip_tam, pips_ancho
        if "matte" in C:
            M, P = C["matte"], C.get("pip", {})
            cx, cy, cw, ch = M["crop"]
            pw, ph = hook_pip_tam(P, cw, ch, W, H)
            px, py = P.get("x", 0), H - ph - P.get("abajo", 0)
            return ["--sin-caja", f"{px},{py},{px + pw},{py + ph}"]
        out = []
        for q in C.get("pips") or []:
            cx, cy, cw, ch = q.get("crop") or [0, 0, W, H]
            pw = pips_ancho(q, cw, ch, H)
            ph = int(pw * ch / max(1, cw))
            px, py = int(q.get("x", 0)), int(q.get("y", H - ph))
            if ph >= 0.7 * H:
                continue
            x0, y0, x1, y1 = max(0, px), max(0, py), min(W, px + pw), min(H, py + ph)
            out += ["--cortar-caja", f"{x0},{y0},{x1},{y1}@{float(q.get('t0', 0)):.3f}-{float(q.get('t1', 1e6)):.3f}"]
        return out
    except Exception:
        return []


class _StdoutTragado(__import__("io").StringIO):
    """12-11: el stdout de la pasada «colectar». Acepta `reconfigure` (no-op): `fx_pass` (skill) y `prellenar_edicion` hacen
    `sys.stdout.reconfigure(...)` al IMPORTARSE; con un StringIO pelado reventaban → `luces_reales` daba [] → la pasada colectar
    programaba cuadro_intruso SIN `--luz`, la real CON `--luz` → no coincidía la clave y corría 2 veces (test_cierre_colectar.py)."""

    def reconfigure(self, *_a, **_k):
        pass


def main(argv):
    """Cierre con los controles en paralelo (ver `_MODO`). `CIERRE_SERIE=1` = serie como antes; `CIERRE_PAR=N` = hilos
    del pool (default 6; el carril GPU/Whisper/OCR es aparte y serie)."""
    global _MODO
    if os.environ.get("CIERRE_SERIE") == "1":
        return _main(argv)
    n = int(os.environ.get("CIERRE_PAR", "6") or 6)
    import contextlib
    import io
    _MODO = "colectar"
    _TRABAJOS.clear()
    _CACHE_RES.clear()
    _CLAVES_PRE.clear()
    try:
        with contextlib.redirect_stdout(_StdoutTragado()):
            _main(list(argv))
        ok = bool(_TRABAJOS)
    except KeyboardInterrupt:
        raise
    except BaseException as ex:      # cualquier falla de la pasada 1 → serie, nada se pierde
        print(f"   (cierre en paralelo no disponible: {type(ex).__name__}: {ex} — corre en serie)")
        ok = False
    _MODO = "serie"
    if ok:
        _MODO = "repetir"
        _ejecutar_paralelo(n)
    try:
        return _main(list(argv))
    finally:
        _MODO = "serie"


def _main(argv):
    argv = list(argv)
    etapa = None
    _REUSO_CTX[0] = None          # el cierre completo NUNCA reusa (se fija abajo sólo para una etapa)
    _REUSADOS.clear()
    _AVISOS_REUSO.clear()
    if "--etapa" in argv:
        i = argv.index("--etapa")
        etapa = argv[i + 1] if i + 1 < len(argv) else ""
        del argv[i:i + 2]
        if etapa not in ETAPAS:
            print(f"!! --etapa «{etapa}» desconocida (válidas: {', '.join(ETAPAS)})")
            return 2
    if len(argv) < 2:
        print(__doc__)
        return 2
    tanda_arg, folder = argv[0], argv[1]
    tanda = Path(tanda_arg)
    if not tanda.is_absolute():
        for base in (Path.cwd(), EDIC, Path.home() / "Downloads"):
            if (base / tanda_arg).is_dir():
                tanda = (base / tanda_arg).resolve()
                break
    if not tanda.is_dir():
        print(f"!! no encuentro la tanda «{tanda_arg}»")
        return 2
    d = tanda / folder
    if not d.is_dir():
        print(f"!! no encuentro la pieza «{folder}» en {tanda}")
        return 2
    edit = d / "edit"
    # ⛔ las etapas loguean APARTE: `estado_reno` y `diagnostico_rojo` leen `<pieza>_cierre/` como verdad del CIERRE
    logdir = tanda / "_logs" / (f"{folder}_etapa_{etapa}" if etapa else f"{folder}_cierre")

    cfg = editar.Cfg(tanda)
    pieza_nombre = cfg.pieza_nombre(folder)
    ent, _, ref_winner = editar.entregable(tanda, folder, cfg)     # réplica sin todo el material → <T>/<pieza>/<T>-<pieza>-PROVISORIO.mp4

    def quiere(label):
        return etapa is None or label in ETAPAS[etapa]

    firma = None
    if etapa:
        ent = video_de_etapa(edit, etapa)
        print(f"\n===== {tanda.name}/{folder} (pieza «{pieza_nombre}») · etapa {etapa} (antes de "
              f"{'subs' if etapa == 'av' else 'fx'})")
        if not ent.exists():
            print(f"   – no existe {ent.name} todavía: la etapa {etapa} no aplica (la mide el cierre)")
            return 0
        firma = firma_etapa(tanda, folder, etapa, ent)
        sello = edit / "_etapas.json"
        try:
            prev = json.loads(sello.read_text(encoding="utf-8")) if sello.exists() else {}
        except Exception:
            prev = {}
        if etapa in ETAPA_SALTEABLE and prev.get(etapa) == firma:
            print(f"   ✓ etapa {etapa}: nada cambió desde la última corrida VERDE (huella {firma}) — no se repite")
            return 0
        rp = rojo_previo(edit, etapa, firma)
        if rp and "--forzar" not in argv:
            print(f"   !! etapa {etapa}: MISMAS entradas que la corrida en ROJO de {rp.get('cuando', '?')} (huella {firma}) "
                  f"— no se repite (daría el mismo rojo). Lo que dio:")
            for x in rp.get("rojos", []):
                print(f"   !! {x}")
            print(f"   → cambiá lo que lee ese control (job/subs/cartel/`_cierre_tamano`/declaración en el doc) y re-corré; "
                  f"forzar igual: etapa_pieza.py … {etapa} --forzar")
            return 1
        _REUSO_CTX[0] = (tanda, folder)          # 31-10: reuso POR CONTROL (ver CACHE_CONTROLES)
        print(f"   mide: {ent}")
        if logdir.is_dir():          # sólo los logs de ESTA corrida (diagnostico_rojo los lee como verdad de la etapa)
            for f in logdir.glob("*"):
                try:
                    f.unlink()
                except OSError:
                    pass
    else:
        print(f"\n===== {tanda.name}/{folder} (pieza «{pieza_nombre}») · cierre")
        if not ent.exists():
            print(f"!! no existe el entregable {ent} — corré `fx` antes de cerrar")
            return 2
        print(f"   entregable: {ent}")

    resultados = []

    # ── 1/2/orden/subs_guion: EXACTAMENTE lo que corre editar.py en el paso `qa_build` ──────────
    # (en una etapa no: `qa_build`/`qa_subs` ya corrieron como pasos de editar.py)
    for c in (editar.cmds_pieza("qa_build", tanda, folder, cfg, {}, False) if not etapa else []):
        label = label_de(c)
        print(f"\n-- {label}")
        rc, texto = correr(c, label, logdir=logdir)
        resultados.append(evaluar(tanda, folder, pieza_nombre, label, rc, texto, logdir))

    # VO sobre b-roll (build_av): cmds_pieza NO conoce este tipo (no pasa por armar_job.py), así
    # que si hay storyboard.json se corre `aire_bloques --vo` acá — no se duplica: para VO,
    # `job.json` no trae `"type": "aroll"` y cmds_pieza NO agrega `aire_bloques` por su cuenta.
    if not etapa and ((edit / "storyboard.json").exists() or (d / "storyboard.json").exists()):
        label = "aire_bloques"
        if not any(r.label == label for r in resultados):
            print(f"\n-- {label} --vo  (VO sobre b-roll: storyboard.json presente)")
            c = editar.py(EDIC / "scripts" / "verificar" / "aire_bloques.py", str(tanda), folder, "--vo")
            rc, texto = correr(c, label + "_vo", logdir=logdir)
            resultados.append(evaluar(tanda, folder, pieza_nombre, label, rc, texto, logdir))

    # ── 3/4: EXACTAMENTE lo que corre editar.py en el paso `qa_subs` ─────────────────────────────
    for c in (editar.cmds_pieza("qa_subs", tanda, folder, cfg, {}, False) if not etapa else []):
        label = label_de(c)
        print(f"\n-- {label}")
        rc, texto = correr(c, label, logdir=logdir)
        resultados.append(evaluar(tanda, folder, pieza_nombre, label, rc, texto, logdir))

    # ── 5: freeze — el umbral que USAN los agentes sobre un ENTREGABLE a-roll (−60dB, d=1.0; NO el
    #      d=0.1 interno de build_av.py, calibrado para su propio zoompan — ver docstring) + Ademas
    #      `ver_freeze.py` si el timeline declara una pausa (mide que dure lo declarado) ──────────
    label = "freezedetect"
    if quiere(label):
        print(f"\n-- {label}  (−60dB, d=1.0, sobre {'el entregable' if not etapa else ent.name})")
        argv_fz = ["ffmpeg", "-v", "info", "-i", str(ent), "-vf", "freezedetect=n=-60dB:d=1.0", "-f", "null", "-"]
        _rc_fz, stderr = correr(argv_fz, "freezedetect")
        try:      # 14-11: la endcard y el sufijo declarado son quietos A PROPÓSITO (`veredicto_freeze`)
            _tl_fz = json.loads((edit / "timeline.json").read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            _tl_fz = {}
        rc_fz, texto = veredicto_freeze(stderr, _tl_fz, ffprobe_dur(ent) if "freeze_start" in (stderr or "") else None)
        if rc_fz:
            resultados.append(evaluar(tanda, folder, pieza_nombre, label, rc_fz, texto, logdir))
        else:
            resultados.append(R(label, "OK", texto))
    tl_path = edit / "timeline.json"
    tl = None
    if tl_path.exists():
        try:
            tl = json.loads(tl_path.read_text(encoding="utf-8"))
        except Exception:
            tl = None
    if not etapa and tl and tl.get("pausa"):
        label = "ver_freeze"
        print(f"\n-- {label}  (el timeline declara una pausa)")
        c = editar.py(EDIC / "scripts" / "verificar" / "ver_freeze.py", str(tanda), folder)
        rc, texto = correr(c, label, logdir=logdir)
        resultados.append(evaluar(tanda, folder, pieza_nombre, label, rc, texto, logdir))

    # ── 6: cuadro_intruso — con --luz en los cortes del timeline (mismos que usa fx_pass) ────────
    label = "cuadro_intruso"
    if quiere(label):
        # (etapa av) mismos cortes con luz excluidos: lo que la luz del fx va a tapar no es rojo tampoco acá
        luz = luces_reales(cfg, folder, tl_path)
        print(f"\n-- {label}" + (f"  (--luz en {len(luz)} corte(s) de toma)" if luz else ""))
        c = [sys.executable, str(EDIC / "scripts" / "verificar" / "cuadro_intruso.py"), str(ent)]
        if luz:
            c += ["--luz", ",".join(f"{t:.3f}" for t in luz)]
        rc, texto = correr(c, label, logdir=logdir)
        resultados.append(evaluar(tanda, folder, pieza_nombre, label, rc, texto, logdir))

    # ── 7: capa_vs_persona — el CARTEL (final_txt.mp4 vs final.mp4, ventana de `cartel_opts`) ────
    compose_json = edit / "compose.json"
    sin_caja = pip_box_de_compose(compose_json) if compose_json.exists() else []   # lista de args (28-10: + pips[])
    if cfg.get(folder, "cartel") and quiere("capa_vs_persona(cartel)"):
        label = "capa_vs_persona(cartel)"
        con, sin = edit / "final_txt.mp4", edit / "final.mp4"
        if con.exists() and sin.exists():
            opts = str(cfg.get(folder, "cartel_opts", "--banda arriba"))
            m_d, m_h = re.search(r"--desde\s+([\d.]+)", opts), re.search(r"--hasta\s+([\d.]+)", opts)
            desde = float(m_d.group(1)) if m_d else 0.0
            hasta = float(m_h.group(1)) if m_h else 3.0
            origen = "cartel_opts"
            # ✅ 04-10 (R68-ad3): con `cartel` en LISTA ({"texto","opts"} encadenados) no hay `cartel_opts` y la
            # ventana quedaba 0-3 s: medía sólo el hook. Ahora va del primer `--desde` al FIN del último cartel
            # (sin `--hasta` = hasta el final del video). Un `cartel_opts` con --desde/--hasta explícito sigue mandando.
            cart = cfg.get(folder, "cartel")
            if isinstance(cart, list) and not (m_d or m_h):
                ds, hs = [], []
                for it in cart:
                    o_ = str(it.get("opts", "")) if isinstance(it, dict) else ""
                    a_, b_ = re.search(r"--desde\s+([\d.]+)", o_), re.search(r"--hasta\s+([\d.]+)", o_)
                    ds.append(float(a_.group(1)) if a_ else 0.0)
                    hs.append(float(b_.group(1)) if b_ else (ffprobe_dur(con) or 3.0))
                if ds:
                    desde, hasta, origen = min(ds), max(hs), f"{len(cart)} carteles en lista"
            print(f"\n-- {label}  (ventana {desde:.1f}-{hasta:.1f}s de {origen})")
            c = [sys.executable, str(EDIC / "scripts" / "verificar" / "capa_vs_persona.py"),
                str(con), str(sin), "--desde", str(desde), "--hasta", str(hasta), "--pisa-pelo"]
            # 30-10 (H68-R2 ad4 / H66-R3 ad1, Leandro: cartel + eventual simultáneos = falso positivo obvio): con un TEXTO EVENTUAL
            # en la lista, cada capa (cartel arriba, eventual abajo) se mide SOLA contra la persona, nunca la caja unida.
            if isinstance(cart, list) and any(isinstance(it, dict) and (it.get("eventual") or re.search(r"--eventual\b", str(it.get("opts", ""))))
                                              for it in cart):
                c += ["--por-franja", "160"]
            c += sin_caja
            rc, texto = correr(c, label.replace("(", "_").replace(")", ""), logdir=logdir)
            resultados.append(evaluar(tanda, folder, pieza_nombre, label, rc, texto, logdir))
        else:
            # declarado y no aplicado = defecto, no «no aplica» (R67-c5 27-09)
            resultados.append(R(label, "ROJO", "declara cartel pero falta final_txt.mp4/final.mp4 — ¿se aplicó?"))
    # ⛔ 28-09 (Leandro: «esa regla de la casa eliminala. el cartel va solo cuando el documento o yo lo
    # diga»): ya NO es rojo que una pieza no tenga cartel. Sigue siendo rojo el cartel DECLARADO y no
    # aplicado (arriba). Antes (R67-c5, 27-09) todo talking-head sin `cartel`/`_cartel`/`sin_cartel` era rojo.
    # 12-11: la regla de 28-09 está PISADA por SUBS-CARTELES-OVERLAYS § 29-10 20:2x (cartel en TODOS los videos). No vuelve
    # como gate del cierre (controles bien de entrada, 02-11): el texto lo asegura ANTES el coordinador, con la línea
    # «CARTEL OBLIGATORIO» de la ficha y el aviso de prellenar_edicion (`scripts/comun/cartel_obligatorio.py`).

    # ── 8: capa_vs_persona — INSERTS (av_nosubs.mp4 vs av_nosubs_preinsert.mp4, si existe) ───────
    pre = edit / "av_nosubs_preinsert.mp4"
    if pre.exists() and quiere("capa_vs_persona(inserts)"):
        label = "capa_vs_persona(inserts)"
        con = edit / "av_nosubs.mp4"
        D = ffprobe_dur(con) or ffprobe_dur(pre) or 3.5
        print(f"\n-- {label}  (0-{D:.1f}s, toda la pieza)")
        c = [sys.executable, str(EDIC / "scripts" / "verificar" / "capa_vs_persona.py"),
            str(con), str(pre), "--desde", "0", "--hasta", f"{D:.2f}"]
        c += sin_caja
        rc, texto = correr(c, label.replace("(", "_").replace(")", ""), logdir=logdir)
        resultados.append(evaluar(tanda, folder, pieza_nombre, label, rc, texto, logdir))

    # ── 8b: inserts DETRÁS de la persona (30-10, Leandro: «se debe tapar apenas para percibir que está detrás pero sin
    #      bloquear visibilidad»). Sólo si `edit/inserts_detras.json` declara inserts. NO es capa_vs_persona: solaparse con
    #      la cabeza es lo pedido; rojo si la persona tapa > 20 % (≥ 3 cuadros) o < 2 % de mediana, si el insert no está en
    #      av_nosubs (un build lo pisó) y, en la etapa texto, si un sub/cartel cae ENCIMA. Python con cv2 no hace falta (numpy).
    if (edit / "inserts_detras.json").exists():
        _dv = EDIC / "scripts" / "verificar" / "detras_visible.py"
        for label, modo in (("detras_visible", "visible"), ("detras_vs_texto", "texto")):
            if quiere(label):
                print(f"\n-- {label}  (inserts detrás · {modo})")
                rc, texto = correr([sys.executable, str(_dv), str(edit), "--modo", modo], label, logdir=logdir)
                resultados.append(evaluar(tanda, folder, pieza_nombre, label, rc, texto, logdir))

    # ── 9b: el PIP croma sólo cambia de MODO en una minipausa o recorte (Leandro 27-09: «el pip
    #      croma no lo puedes switchear cuando se te plazca, sino en una minipausa o recorte por lo
    #      menos») — sólo aplica si `edit/compose.json` trae `fondos[].modo` (FOUNDER/croma-pip). El
    #      instante de cada cambio es el `t1` del fondo ANTERIOR (fin de ese tramo = arranque del
    #      que sigue), sólo donde el `modo` realmente cambia (dos fondos seguidos con el MISMO modo
    #      no son un switch).
    pip_dir = d / "pip"
    if compose_json.exists() and quiere("pausas_audio(pip)"):
        try:
            comp = json.loads(compose_json.read_text(encoding="utf-8"))
            fondos = comp.get("fondos") or []
            cambios = [round(float(fondos[i]["t1"]), 3) for i in range(len(fondos) - 1)
                       if fondos[i].get("modo") != fondos[i + 1].get("modo")]
        except Exception as e:
            print(f"   ⚠ no pude leer `fondos` de {compose_json} ({e})")
            cambios = []
        if cambios:
            label = "pausas_audio(pip)"
            pip_av = pip_dir / "av_nosubs.mp4"
            if pip_av.exists():
                print(f"\n-- {label}  ({len(cambios)} cambio(s) de modo → ¿cae en una minipausa?)")
                c = [sys.executable, str(EDIC / "scripts" / "verificar" / "pausas_audio.py"),
                    str(pip_av), "--en"] + [str(t) for t in cambios]
                rc, texto = correr(c, label.replace("(", "_").replace(")", ""), logdir=logdir)
                resultados.append(evaluar(tanda, folder, pieza_nombre, label, rc, texto, logdir))
            else:
                resultados.append(R(label, "SIN DATOS",
                    f"compose.json declara {len(cambios)} cambio(s) de modo pero falta {pip_av}"))

    # ── 9: sub_vs_cabeza_pip — si la pieza es formato FOUNDER (`<pieza>/pip/`) ───────────────────
    if pip_dir.is_dir() and quiere("sub_vs_cabeza_pip"):
        label = "sub_vs_cabeza_pip"
        print(f"\n-- {label}")
        c = editar.py(EDIC / "scripts" / "verificar" / "sub_vs_cabeza_pip.py", str(pip_dir))
        rc, texto = correr(c, label, logdir=logdir)
        resultados.append(evaluar(tanda, folder, pieza_nombre, label, rc, texto, logdir))

    # ── 10: EXACTAMENTE lo que corre editar.py en el paso `qa_final` ─────────────────────────────
    if not etapa:
        cs_final = editar.cmds_pieza("qa_final", tanda, folder, cfg, {}, False) or []
    elif etapa == "av":      # «Corte» audible / relleno / oración duplicada: se oye igual en av_nosubs
        cs_final = [editar.py(EDIC / "scripts" / "watcher" / "qa_final_video.py", str(ent))]
    else:                    # el caption sobre la cara: final.mp4 contra av_nosubs (lo mismo que qa_final)
        cs_final = ([editar.py(EDIC / "scripts" / "watcher" / "qa_caption_face.py", str(edit / "final.mp4"),
                               str(edit / "av_nosubs.mp4"))]
                    if (edit / "final.mp4").exists() and (edit / "av_nosubs.mp4").exists() else [])
    for c in cs_final:
        label = label_de(c)
        if label == "cortes_al_compas":   # 02-11 (F0, OK Leandro): SALE del cierre — desde el 27-09 se imprimía ACEPTADO
            continue                      # siempre (nunca frenó ni contó); queda suelto: `cortes_al_compas.py … --ajustar`
        print(f"\n-- {label}")
        rc, texto = correr(c, label, logdir=logdir)
        resultados.append(evaluar(tanda, folder, pieza_nombre, label, rc, texto, logdir))

    # ── 11: tamano_texto (vs. SU referencia, OCR local) · 12: coherencia (si ya existe el script) ─────
    if quiere("tamano_texto"):
        # (etapa) `--sin-estandar` = lo que el cierre hace DE HECHO: sobre FINAL CLAUDE no hay master.ass al lado y el
        # chequeo del estándar se omite; con el intermedio en edit/ lo encuentra y `_presets_de` cae (TypeError, 11-10 R74 ad2)
        resultados.append(control_tamano(tanda, folder, pieza_nombre, ent, logdir, ref_winner,
                                         cfg.get(folder, "tamano_ignorar"),
                                         extra=["--sin-estandar"] if etapa else None))
    if quiere("coherencia"):
        resultados.append(control_coherencia(tanda, folder, pieza_nombre, logdir, video=ent if etapa else None))

    # ── 13-15 (07-10, Leandro: «VIENES OLVIDANDO MUCHÍSIMO: EL BLUR/DEGRADÉ/MERGE, NO TAPAR CARAS CON TEXTOS EN PANTALLA,
    #    NO SUPERPONER TEXTO-SUBTÍTULO» + «el b-roll no coincide con el corte»). Sobre el ENTREGABLE. ⛔ NO DECLARABLES:
    #    rojo = no se entrega (las reglas ya existían; se rompían porque los rojos se «aceptaban»). ─────────────────────
    edir = tanda / folder / "edit"
    nuevos = []
    if (edir / "split.json").exists() or (edir / "compose.json").exists():
        nuevos.append(("costura_degrade", EDIC / "scripts" / "verificar" / "costura_degrade.py"))
        nuevos.append(("bordes_broll", EDIC / "scripts" / "verificar" / "bordes_broll.py"))
    # 10-10 (H22 ad6 «corte bug»): ningún PLANO del entregable < 0,3 s (a-roll o b-roll entre dos cortes, contando inicio y fin).
    # NO declarable. Timeline real + scene-detect (`micro_plano.py`).
    # 21-10 (H36 ad1/ad7, H45 ad8: a-roll achicado con borde blureado, ningún gate lo veía): NO declarable. Mide split.json.
    ae_ = EDIC / "scripts" / "verificar" / "aroll_escala.py"
    if ae_.exists() and (edir / "split.json").exists():
        nuevos.append(("aroll_escala", ae_))
    # 21-10 (Leandro: «jamás textos menores al tamaño del subtítulo»): PISO = SUB para ASS, cartel y presets. NO declarable.
    tms_ = EDIC / "scripts" / "verificar" / "texto_min_vs_sub.py"
    if tms_.exists() and (edir / "master.ass").exists():
        nuevos.append(("texto_min_vs_sub", tms_))
    # 22-10 noche (Leandro, T2): REEMPLAZA a `cartel_max_renglones` (el archivo queda). Car./renglón, ≤3 renglones, 75 % del ancho
    # (con fondo = la CAJA), tope 140 px, mínimo por tipografía. NO declarable. SÓLO piezas NUEVAS (ver `_cartel_caracteres_activo`).
    ccr_ = EDIC / "scripts" / "verificar" / "cartel_caracteres.py"
    if ccr_.exists() and (list(edir.glob("final_txt*.json")) or cfg.get(folder, "cartel")) and _cartel_caracteres_activo(tanda, folder, edir):
        nuevos.append(("cartel_caracteres", ccr_))
    # 22-10 noche (Leandro: «textos iniciales demasiado chicos o con poco contraste con el fondo»): tinta real final_txt − final,
    # WCAG ≥ 4,5 en 3 instantes por cartel; en split cada mitad por separado. NO declarable. Misma activación (piezas NUEVAS).
    cco_ = EDIC / "scripts" / "verificar" / "cartel_contraste.py"
    if cco_.exists() and (list(edir.glob("final_txt*.json")) or cfg.get(folder, "cartel")) and _cartel_caracteres_activo(tanda, folder, edir):
        nuevos.append(("cartel_contraste", cco_))
    # 01-11 (OK de Leandro 01-11 19:0x, H67-R3 choque 4): CAJA DE SELECCIÓN del cartel (`texto_pantalla.py --caja-seleccion`): pedida =
    # hecha, una por renovada, dentro del cuadro, sin pisar letras, contraste del trazo ≥ 3:1 sobre el fondo real, no toca la cara, no
    # cruza un corte. NO declarable. Corre sólo si la config la pide o un sidecar final_txt*.json la trae.
    csel_ = EDIC / "scripts" / "verificar" / "caja_seleccion.py"
    if csel_.exists() and ("--caja-seleccion" in (json.dumps(cfg.get(folder, "cartel") or "", ensure_ascii=False)
                                                  + str(cfg.get(folder, "cartel_opts", "") or ""))
                           or any("caja_seleccion" in f.read_text(encoding="utf-8", errors="ignore") for f in edir.glob("final_txt*.json"))):
        nuevos.append(("caja_seleccion", csel_))
    mp_ = EDIC / "scripts" / "verificar" / "micro_plano.py"
    if mp_.exists() and (edir / "timeline.json").exists():
        nuevos.append(("micro_plano", mp_))
    # 11-10 (V11b, Leandro: «los subtítulos NO deben tener 2 renglones; se organizan UNO A LA VEZ»): ningún evento del
    # subtítulo quemado se dibuja en 2 renglones (libass WrapStyle 0 vs 2). NO declarable. Sin master.ass = no aplica.
    sur_ = EDIC / "scripts" / "verificar" / "sub_un_renglon.py"
    if sur_.exists() and (edir / "master.ass").exists():
        nuevos.append(("sub_un_renglon", sur_))
    # 15-10 (Leandro, H35, 2.ª vez): subtítulo y texto/preset NUNCA a la vez — se mide sobre el master.ass quemado. NO declarable.
    svt_ = EDIC / "scripts" / "verificar" / "sub_vs_texto.py"
    if svt_.exists() and (edir / "master.ass").exists():
        nuevos.append(("sub_vs_texto", svt_))
    # 19-10 (FINDEANO v4: `ocultar_sub` sobrante de una leyenda ya quitada tapó el CTA y ningún gate lo vio): todo intervalo de
    # `job.ocultar_sub` necesita un cartel/rótulo/preset/card/insert. Salida: quitarlo del job o `_edicion.json[adN].ocultar_sub_ok`.
    osh_ = EDIC / "scripts" / "verificar" / "ocultar_sub_huerfano.py"
    if osh_.exists() and (edir / "job.json").exists():
        nuevos.append(("ocultar_sub_huerfano", osh_))
    # 16-10 (Leandro, R75-H19 ad5 partido en 2 alturas): el cartel del hook en UNA sola altura (config + caja medida). NO declarable.
    chu_ = EDIC / "scripts" / "verificar" / "cartel_hook_una_altura.py"
    if chu_.exists() and cfg.get(folder, "cartel"):
        nuevos.append(("cartel_hook_una_altura", chu_))
    # 22-10 (Leandro, H46 ad9-v3: «los renglones siempre deben estar juntos»): hueco de tinta entre renglones del cartel. NO declarable.
    ilc_ = EDIC / "scripts" / "verificar" / "interlineado_cartel.py"
    if ilc_.exists() and cfg.get(folder, "cartel") and list((edir).glob("final_txt*.png")):
        nuevos.append(("interlineado_cartel", ilc_))
    # 21-10 (Leandro: «POSICIÓN DEL CARTEL = CENTRO-CENTRO del HUECO»): aire arriba = aire abajo (±12 px), sin pisar el pelo. NO declarable.
    cch_ = EDIC / "scripts" / "verificar" / "cartel_centro_hueco.py"
    if cch_.exists() and etapa is None and cfg.get(folder, "cartel") and (edir / "final_txt.mp4").exists():
        nuevos.append(("cartel_centro_hueco", cch_))
    # 22-10 (Leandro, CLAVE): el cartel va del LADO DE LA CABEZA CON MÁS AIRE (arriba 0→pelo vs abajo mentón→1920; zona segura fuera). NO declarable.
    cla_ = EDIC / "scripts" / "verificar" / "cartel_lado_aire.py"
    if cla_.exists() and etapa is None and cfg.get(folder, "cartel") and (edir / "final_txt.mp4").exists():
        nuevos.append(("cartel_lado_aire", cla_))
    tvc = EDIC / "scripts" / "verificar" / "texto_vs_cara_final.py"
    if tvc.exists():
        nuevos.append(("texto_vs_cara_final", tvc))
    # 08-10 (R4-MADRE ad2: 3 intentos repetidos entregados): voz escondida por Whisper. NO declarable. v2 (08-10): corre SIEMPRE
    # sobre el entregable (con o sin timeline); ya no hay rc 2 «no aplica» mudo: sin voz medible = rc 1 «NO VERIFICADO» (el
    # coordinador lo marca `--visto todo`) y pieza sin voz = `"sin_voz": true` en _edicion.json (rc 0 con su línea visible).
    vesc = EDIC / "scripts" / "verificar" / "voz_escondida.py"
    if vesc.exists():
        nuevos.append(("voz_escondida", vesc))
    # 18-11 (H77 ad6 V2: VELIA-6 salió de Veo con voz de HOMBRE en un personaje «voz de mujer»; ni el pick, ni qa_clips, ni
    # mapear_pieza, ni el cierre miraban el sexo de la voz). Graves 60-160/60-1000 Hz por toma de `edit/spine.wav` contra el
    # sexo de la ficha (_edicion voz_sexo · cola de Flow · guion · avatar · PLANOS). NO declarable. Apagado: `voz_sexo: "mixta"`.
    vvf_ = EDIC / "scripts" / "verificar" / "voz_vs_ficha.py"
    if vvf_.exists() and (edir / "timeline.json").exists() and (edir / "spine.wav").exists():
        nuevos.append(("voz_vs_ficha", vvf_))
    # 18-11 (H77 ad3 V2: un `fix` del job cambió «les respondo» por «respondimos así» en el sub; subs_vs_guion verde, coherencia
    # «aceptada»): el sub quemado (master.ass) contra lo que DICE el audio del entregable (Whisper sin prompt, caché de coherencia;
    # cada duda se re-oye AISLADA). NO declarable. Sólo cierre completo (en la etapa `texto` el audio todavía no es el final).
    avs_ = EDIC / "scripts" / "verificar" / "audio_vs_sub.py"
    if avs_.exists() and etapa is None and (edir / "master.ass").exists():
        nuevos.append(("audio_vs_sub", avs_))
    # 21-10 (H36 ad2: k-bold + karaoke heredado del job viejo): karaoke y k-bold jamás juntos; FOUNDER H36/45/46/49 ninguno. NO declarable.
    kk_ = EDIC / "scripts" / "verificar" / "karaoke_vs_kbold.py"
    if kk_.exists():
        nuevos.append(("karaoke_vs_kbold", kk_))
    # 31-10 (Leandro): texto EVENTUAL que se VE en 1 renglón NUNCA en tipografía B (Instrument Serif cursiva). NO declarable.
    esr_ = EDIC / "scripts" / "verificar" / "eventual_serif_un_renglon.py"
    if esr_.exists():
        nuevos.append(("eventual_serif_un_renglon", esr_))
    # 11-10 (H21/H22: 18 b-rolls ya usados en otras renovadas FOUNDER, ningun gate lo medía): NO declarable.
    sys.path.insert(0, str(EDIC / "scripts"))
    from comun import tipo_pieza as _tpz  # noqa: E402  12-11: la condición FOUNDER es UNA (plan_broll usa la misma)
    if _tpz.es_founder(tanda):
        brf = EDIC / "scripts" / "banco" / "broll_reuso_founder.py"
        if brf.exists():
            nuevos.append(("broll_reuso_founder", brf))
        # 21-10 (Leandro, FOUNDER): CADA 3 s de a-roll full pasa algo (zoom · texto · insert · b-roll · formato). NO declarable.
        hb_ = EDIC / "scripts" / "verificar" / "huecos_broll.py"
        if hb_.exists() and (edir / "timeline.json").exists():
            nuevos.append(("huecos_broll", hb_))
            # 21-10 (Leandro): en el CUERPO FOUNDER, a-roll full (sin b-roll/pip/croma/split) nunca > ~4 s; zoom y texto NO cortan la cuenta
            if cfg.tipo_founder == "cuerpo":     # 28-10: misma fuente que editar/BRF (scripts/comun/tipo_pieza.py)
                nuevos.append(("huecos_broll_4s", hb_))
    # 15-10 (H35 ad2: la card del comentario REAL desapareció en un re-render y ningún gate lo vio): cada card de
    # `<pieza>/cards/cards.json` debe estar en el entregable, en su caja y ventana. NO declarable. Sólo cierre completo.
    cpr_ = EDIC / "scripts" / "verificar" / "cards_presentes.py"
    if cpr_.exists() and (edir.parent / "cards" / "cards.json").exists() and etapa is None:
        nuevos.append(("cards_presentes", cpr_))
    # 24-10 (§ G / B2): PRESENCIA de lo declarado — post_fx (recuadros, oído, tono) en el entregable, zooms.json aplicado en
    # av_nosubs, final_sinmusica no más viejo que el entregable. NO declarable. Sólo cierre completo. Sin declaración = «no aplica».
    pcp_ = EDIC / "scripts" / "verificar" / "presencia_capas.py"
    if pcp_.exists() and etapa is None:
        nuevos.append(("presencia_capas", pcp_))
    for label, script in nuevos:
        if not quiere(label):
            continue
        py = VENV_VOZ if label in ("texto_vs_cara_final", "cartel_centro_hueco", "cartel_lado_aire") else sys.executable
        if py == VENV_VOZ and not VENV_VOZ.exists():   # 03-11 (Q4 de F0): avisa y sigue el cierre
            print(f"   !! {label}: falta el venv de voz {VENV_VOZ} → SIN DATOS (env VENV_VOZ=<python.exe> por ruta absoluta)")
            resultados.append(R(label, "SIN DATOS", f"!! falta el venv de voz {VENV_VOZ} (env VENV_VOZ=<python.exe>)"))
            continue
        args = [str(tanda), folder]
        if etapa and label in CON_VIDEO:
            args += ["--video", str(ent)]
        elif etapa and label == "texto_vs_cara_final":
            # modo ruta: el intermedio + su base a-roll + el .ass quemado + la carpeta edit (tramos split/verde, vistos)
            args = [str(ent), "--edit", str(edir)]
            if (edir / "av_nosubs.mp4").exists():
                args += ["--base", str(edir / "av_nosubs.mp4")]
            if (edir / "master.ass").exists():
                args += ["--ass", str(edir / "master.ass")]
        if label == "huecos_broll_4s":
            args += ["--legacy", "--max", "4.0"]
        rc, texto = correr([py, str(script)] + args, label, logdir=logdir)
        if rc == 0:
            resultados.append(R(label, "OK", resumen_de(texto, rc)))
        elif rc == 2 and label in ("cartel_centro_hueco", "cartel_lado_aire"):   # 03-11 (F1): sin modelo YuNet = SIN DATOS, no OK
            resultados.append(R(label, "SIN DATOS", resumen_de(texto, rc)))
        else:
            n_ac = rojo_aceptado_en_entrega(edir, label, texto)
            if n_ac:
                print(f"   ~~ rojo aceptado en la entrega (igual): {label} ×{n_ac}")
                resultados.append(R(label, "ACEPTADO", f"rojo aceptado en la entrega (igual): {label} ×{n_ac}"))
            else:
                resultados.append(R(label, "ROJO", resumen_de(texto, rc) + "  (NO declarable: corregir)", rojas_de(texto)))

    # ── 13a (11-10, H22 ad2/ad5 entregados con el cierre limpio): el sub NO tapa cabeza+cuello del PIP. `sub_vs_cabeza_pip`
    #    sólo corría si existía `<pieza>/pip/` (formato viejo); con `compose.json` de `pips[]`/`pip` (FOUNDER actual) no corría.
    #    NO declarable: la salida es mover el sub (`mv_zonas`), nunca achicar el pip. ─────────────────────────────────────────
    try:
        _cj = json.loads((edir / "compose.json").read_text(encoding="utf-8")) if (edir / "compose.json").exists() else {}
    except Exception:
        _cj = {}
    if (_cj.get("pips") or _cj.get("pip")) and (edir / "final.mp4").exists() and not pip_dir.is_dir() \
            and quiere("sub_vs_cabeza_pip"):
        rc, texto = correr([sys.executable, str(EDIC / "scripts" / "verificar" / "sub_vs_cabeza_pip.py"), str(edir)],
                           "sub_vs_cabeza_pip", logdir=logdir)
        if rc == 0:
            resultados.append(R("sub_vs_cabeza_pip", "OK", resumen_de(texto, rc)))
        else:
            resultados.append(R("sub_vs_cabeza_pip", "ROJO", resumen_de(texto, rc) + "  (NO declarable: mover el sub con mv_zonas, nunca achicar el pip)",
                                rojas_de(texto)))

    # ── 13b-d (07-10, Leandro): (1) NINGÚN b-roll > 3,0 s en pantalla (todo clip full/cutaway/split/verde; endcard afuera;
    #    17-11 «si, pasalo»: sin tope fijo → ningún b-roll cruza el FIN DE FRASE, caminando ≤ 2,0 s) y
    #    (2) renglón de abajo de un preset de dos renglones en MAYÚSCULAS — NO declarables · (3) TRAMOS POR MINIPAUSA: AVISO
    #    (no corta) hasta probarlo sobre las piezas entregadas ─────────────────────────────────────────────────────────────
    if (edir / "timeline.json").exists() and quiere("broll_3s"):
        rc, texto = correr([sys.executable, str(EDIC / "scripts" / "verificar" / "broll_vs_reglas.py"), str(tanda), folder,
                            "--solo-duracion"], "broll_3s", logdir=logdir)
        if rc == 0:
            resultados.append(R("broll_3s", "OK", resumen_de(texto, rc)))
        else:
            n_ac = rojo_aceptado_en_entrega(edir, "broll_3s", texto)
            if n_ac:
                print(f"   ~~ rojo aceptado en la entrega (igual): broll_3s ×{n_ac}")
                resultados.append(R("broll_3s", "ACEPTADO", f"rojo aceptado en la entrega (igual): broll_3s ×{n_ac}"))
            else:
                resultados.append(R("broll_3s", "ROJO", resumen_de(texto, rc) + "  (NO declarable, 17-11: ningún b-roll cruza el fin de frase · caminando ≤ 2,0 s → cortarlo en el punto o 2.º clip · "
                                    "01-11: un INSERT no tiene tope pero abarca ≤ 3 tramos → cortarlo en el cambio de objeto)",
                                    [l.strip() for l in texto.splitlines() if "!!" in l][:25] or rojas_de(texto)))
    # props.json = lo QUEMADO (SUSC ad4 07-10 no tenía presets_meta.json y el gate se salteaba)
    if (edir / "job.json").exists() and ((edir / "_remotion" / "props.json").exists()
                                         or (edir / "_remotion" / "presets_meta.json").exists()) \
            and quiere("preset_abajo_mayus"):
        rc, texto = correr([sys.executable, str(EDIC / "scripts" / "verificar" / "preset_abajo_mayus.py"), str(tanda), folder],
                           "preset_abajo_mayus", logdir=logdir)
        if rc == 0:
            resultados.append(R("preset_abajo_mayus", "OK", resumen_de(texto, rc)))
        elif rc == 1:
            resultados.append(R("preset_abajo_mayus", "ROJO", resumen_de(texto, rc) + "  (NO declarable: renglón de abajo en MAYÚSCULAS)",
                                [l.strip() for l in texto.splitlines() if "!!" in l][:25] or rojas_de(texto)))
    if (edir / "timeline.json").exists() and ((edir / "split.json").exists() or (edir / "compose.json").exists()
                                              or (edir / "_remotion" / "presets_meta.json").exists()) \
            and quiere("tramos_minipausa"):
        # 03-11 (F2, OK de Leandro): la regla vive en plan_broll/split_aroll (anclar_broll); acá sólo la ALARMA de bordes de
        # B-ROLL en plena voz (`--alarma`): zooms/presets/«sin compartir» salen como info en el log y no ensucian el cierre.
        rc, texto = correr([sys.executable, str(EDIC / "scripts" / "verificar" / "tramos_minipausa.py"), str(tanda), folder,
                            "--alarma"], "tramos_minipausa", logdir=logdir)
        if rc == 0:
            resultados.append(R("tramos_minipausa", "OK", resumen_de(texto, rc)))
        elif rc == 1:
            resultados.append(R("tramos_minipausa", "ACEPTADO", "ALARMA borde de b-roll en plena voz (la herramienta no lo ancló): "
                                + resumen_de(texto, rc)))

    # (HF 22-10, Leandro) insert flotante APILADO pegado a cabeza/sub/cartel. 03-11 (F1): la REGLA vive en la herramienta
    # (espacio_insert.decidir = zonas.insert_pegado, hueco ≤ zonas.INSERT_HUECO_MAX): este control queda como ALARMA SILENCIOSA:
    # rc 2 (no aplica) no deja línea, salvo SUPERPUESTO a la cara (SIN DATOS, 03-11); rc 1 = insert EN EL ESPACIO con hueco = ROJO
    # (declarable en rojos_entrega.json).
    ic_ = EDIC / "scripts" / "verificar" / "insert_cerca.py"
    if ic_.exists() and (edir / "_insert_oido.json").exists() and etapa is None and quiere("insert_cerca"):
        rc, texto = correr([str(VENV_VOZ) if VENV_VOZ.exists() else sys.executable, str(ic_), str(tanda), folder], "insert_cerca", logdir=logdir)   # cv2 (YuNet/rembg) sólo en .venv-voz
        if rc == 0:
            resultados.append(R("insert_cerca", "OK", resumen_de(texto, rc)))
        elif rc == 1:
            if rojo_aceptado_en_entrega(edir, "insert_cerca", texto):
                resultados.append(R("insert_cerca", "ACEPTADO", "rojo aceptado en la entrega: " + resumen_de(texto, rc)))
            else:
                resultados.append(R("insert_cerca", "ROJO", resumen_de(texto, rc) + "  (re-pegar con insert_oido.py \"y\": \"auto\")",
                                    rojas_de(texto)))
        elif "superpuesto a la cara" in texto:   # 03-11 (Leandro): modo FOCO = no aplica acá (tope de foco ⏳), nunca verde
            resultados.append(R("insert_cerca", "SIN DATOS", resumen_de(texto, rc)))

    # ── la tabla ──────────────────────────────────────────────────────────────────────────────
    # ── 16 (07-10): pieza CORREGIDA POR VENTANA (`edit/_parche.json` lo deja `parche_ventana.py --aplicar`): los gates del
    #    parche (cuadros idénticos fuera de la ventana, empalme, música constante, voz) sobre el entregable, NO declarables ─
    pj = edir / "_parche.json"
    if pj.exists() and not etapa:
        try:
            d = json.loads(pj.read_text(encoding="utf-8"))
            prev = Path(d.get("viejo") or "")
            if prev.exists():
                cmd = [sys.executable, str(EDIC / "scripts" / "verificar" / "parche_integridad.py"), "--viejo", str(prev),
                       "--nuevo", str(ent), "--ventana", str(d["ventana"][0]), str(d["ventana"][1]), "--cambio",
                       str(d["cambio"][0]), str(d["cambio"][1]), "--edit", str(edir), "--musica-offset", "auto"]
                rc, texto = correr(cmd, "parche_integridad", logdir=logdir)
                resultados.append(R("parche_integridad", "OK" if rc == 0 else "ROJO", resumen_de(texto, rc) +
                                    ("" if rc == 0 else "  (NO declarable: el parche por ventana movió algo)"), None if rc == 0 else rojas_de(texto)))
            else:
                resultados.append(R("parche_integridad", "SIN DATOS", f"falta el entregable anterior {prev} (_parche.json)"))
        except Exception as ex:   # noqa: BLE001
            resultados.append(R("parche_integridad", "ROJO", f"no pude leer edit/_parche.json: {ex}", [str(ex)]))

    # (etapa) un rojo «NO declarable» que la cola/_edicion.json DECLARA (Leandro pidió dejarlo, p. ej. H21 ad5
    # broll_reuso_founder) no frena el render: `estado_reno` —la verdad que ve el coordinador y `entregar.py`— ya lo
    # cuenta aceptado con esta MISMA función. El cierre completo no cambia (lo sigue mostrando ROJO).
    # ── 14 (26-10, H49: ad1/ad3/ad4 salieron con la música de ad7 y ningún gate lo vio): la música MEZCLADA en el entregable
    #    (`edit/_musica_mezclada.json`, la deja `editar.py` tras el build / `musica_cambiar.py`) tiene que ser la de
    #    `_edicion.json[pieza].music`. NO declarable. Sin registro (pieza anterior al 26-10) → AVISO, salvo que el job.json
    #    ya difiera de `_edicion.json` (la próxima mezcla saldría mal) → ROJO. ──────────────────────────────────────────────
    if quiere("musica"):
        try:
            sys.path.insert(0, str(EDIC / "scripts" / "componer"))
            import musica_registro as _mr
            _ed =cfg.ed.get(folder) or {}
            _quiere = _mr.norm(_ed.get("music"))
            if getattr(cfg, "tipo_founder", None):
                resultados.append(gate_sin_musica(edir, cfg.tipo_founder, tanda.name, folder))
            elif _quiere:
                _reg = _mr.leer(edir)
                try:
                    _job = _mr.norm(json.loads((edir / "job.json").read_text(encoding="utf-8")).get("music"))
                except Exception:
                    _job = ""
                if _reg and _mr.norm(_reg.get("archivo")) != _quiere:
                    resultados.append(R("musica", "ROJO", f"la mezcla del entregable usa {_mr.norm(_reg.get('archivo'))!r} y "
                                        f"_edicion.json pide {_quiere!r}  (NO declarable: musica_cambiar.py <T> <pieza> o --desde build)",
                                        [f"!! MÚSICA mezclada {_mr.norm(_reg.get('archivo'))} ≠ _edicion.json {_quiere}"]))
                elif not _reg and _job and _job != _quiere:
                    resultados.append(R("musica", "ROJO", f"sin registro de mezcla y job.json trae {_job!r} ≠ _edicion.json {_quiere!r}  "
                                        "(NO declarable: musica_cambiar.py <T> <pieza>)",
                                        [f"!! MÚSICA job {_job} ≠ _edicion.json {_quiere}"]))
                elif not _reg:
                    resultados.append(R("musica", "OK", f"AVISO: sin edit/_musica_mezclada.json (pieza anterior al 26-10); "
                                        f"job.json = _edicion.json = {_quiere!r}"))
                else:
                    resultados.append(R("musica", "OK", f"música mezclada = _edicion.json ({_quiere})"))
        except Exception as e:
            print(f"   ⚠ gate musica no corrió: {e}")

    if etapa:
        for r in resultados:
            if r.estado == "ROJO":
                dec = buscar_declarado(tanda, folder, pieza_nombre, r.label)
                if dec:
                    r.estado = "ACEPTADO"
                    r.resumen = f"declarado en {dec[0]}: «{dec[1][:120]}» (en el cierre sigue ROJO) · {r.resumen}"

    if _MODO == "colectar":      # pasada 1: sólo se anotaron los subprocess; nada se imprime ni se escribe
        return 0
    print(f"\n{'='*70}\n{tanda.name}/{folder} · {len(resultados)} control(es)\n")
    marca = {"OK": "✓", "ROJO": "!!", "ACEPTADO": "~~", "SIN DATOS": "··"}
    ancho = max((len(r.label) for r in resultados), default=10)
    for r in resultados:
        print(f"  {marca[r.estado]:3} {r.label:{ancho}}  {r.estado:9}  {r.resumen}"
              + ("  (↺ reusado: mismas entradas)" if r.label in _REUSADOS else ""))
    if _REUSADOS:
        print(f"\n↺ {len(_REUSADOS)} control(es) reusados de su última corrida VERDE con las mismas entradas "
              f"({', '.join(sorted(_REUSADOS))}); el cierre completo los vuelve a correr todos. Apagar: CIERRE_SIN_REUSO=1")
    rojos_reales = [r for r in resultados if r.estado == "ROJO"]
    if rojos_reales:
        print(f"\n{'-'*70}\nROJO de verdad ({len(rojos_reales)}):")
        for r in rojos_reales:
            print(f"\n  ▶ {r.label}")
            for l in r.rojas:
                print(f"      {l}")
    aceptados = [r for r in resultados if r.estado == "ACEPTADO"]
    if aceptados:
        print(f"\n{len(aceptados)} control(es) ACEPTADO(S) (no cuentan como falla): "
              + ", ".join(r.label for r in aceptados))
    sin_datos = [r for r in resultados if r.estado == "SIN DATOS"]
    if sin_datos:
        print(f"{len(sin_datos)} control(es) SIN DATOS (no aplican a esta pieza): "
              + ", ".join(r.label for r in sin_datos))

    print(f"\nlogs: {logdir}")
    registrar_rojos(tanda, folder, pieza_nombre, etapa, resultados, 1 if rojos_reales else 0)
    if etapa:
        try:
            logdir.mkdir(parents=True, exist_ok=True)
            (logdir / "_estado.json").write_text(json.dumps(
                {r.label.replace("(", "_").replace(")", ""): r.estado for r in resultados}, ensure_ascii=False, indent=1),
                encoding="utf-8")
        except OSError:
            pass
        sellar_rojo(edit, etapa, firma, [f"{r.label}: {r.resumen}"[:300] for r in rojos_reales])   # 18-11
        if rojos_reales:
            print(f"\n!! etapa {etapa}: {len(rojos_reales)} control(es) en ROJO — se arregla ACÁ, antes de renderizar "
                  f"{'subs' if etapa == 'av' else 'fx'} (después el cierre daría el mismo rojo).")
            return 1
        sello = edit / "_etapas.json"
        try:
            prev = json.loads(sello.read_text(encoding="utf-8")) if sello.exists() else {}
        except Exception:
            prev = {}
        prev[etapa] = firma
        try:
            sello.write_text(json.dumps(prev, indent=1), encoding="utf-8")
        except OSError:
            pass
        for r in resultados:
            if r.estado == "ACEPTADO" and r.resumen.startswith("rojo aceptado en la entrega"):
                print(f"OK — {r.resumen}")      # `OK —` pasa el filtro de editar.py: se ve en su salida
        print(f"\nOK — etapa {etapa} limpia ({len(resultados)} control(es) verdes o declarados).")
        return 0
    if rojos_reales:
        print(f"\n!! {len(rojos_reales)} control(es) en ROJO — no se entrega.")
        return 1
    print("\nOK — cierre limpio (todo verde o declarado).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
