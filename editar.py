# -*- coding: utf-8 -*-
"""editar.py — ORQUESTADOR de la ruta de edición a-roll.

Corre la secuencia de `RUNBOOK-EDITAR-ADN.md` sobre una pieza o una tanda entera,
resolviendo solo dónde vive cada herramienta: los gates acá, el motor en
`~/.claude/skills/edicion-aroll/`, los QA finales en `scripts/watcher/`.

⛔ NO reemplaza al runbook: lo EJECUTA. El runbook sigue siendo el porqué de cada paso
y la tabla de qué declarar cuando un gate se pone rojo.

POR QUÉ EXISTE (CLAUDE.md, 2026-09-16): la causa de que una sesión entregue con «Corte»
o una palabra mordida no es que falte el runbook — es que cada sesión se escribe su
`edit_rNN.sh` y **ese script se saltea el gate**. Acá `cortes` es un paso de la ruta,
no algo que haya que acordarse de correr, y `job` no se puede pisar por accidente.

NO ES CERRADO. Todo paso se corre suelto, se saltea, se reanuda o se mira sin ejecutar,
así que desviarse de la ruta cuesta un flag y no un script nuevo:

    python editar.py <TANDA>                      ruta completa, toda la tanda
    python editar.py <TANDA> ad3 ad5              sólo esas piezas
    python editar.py <TANDA> --estado             dónde quedó cada pieza
    python editar.py <TANDA> --plan               qué haría, paso por paso
    python editar.py <TANDA> --init               escribe el _edicion.json esqueleto
    python editar.py <TANDA> ad3 --desde subs     reanudar desde un paso
    python editar.py <TANDA> ad3 --hasta build    cortar antes de los subs
    python editar.py <TANDA> ad3 --solo fx        un paso solo
    python editar.py <TANDA> --saltear cartel
    python editar.py <TANDA> ad3 -n               imprime los comandos, no corre nada
    python editar.py <TANDA> ad3 -o fx:--crf=16   pasa flags sueltos a un paso
    python editar.py <TANDA> ad3 --rehacer-job    desbloquea pisar un job existente
    python editar.py <TANDA> ad3 --verbose        volcado completo (default: SILENCIOSO,
                                                  sólo rojos/avisos; todo va a <tanda>/_logs/)

LOS PASOS (ámbito entre paréntesis):

    listar      (tanda)  el listado RECURSIVO: a-roll 8 s vs. b-roll 4 s
    transcribir (tanda)  Whisper medium
    anclar      (tanda)  normaliza el ancla «Corte» — PASO FIJO desde el relleno
    qa_clips    (tanda)  guiones DISTINTOS vs. bloques — UNA vez por set de clips; sus rojos (del clip/doc) van a
                         <T>/_CLIPS-A-DECIDIR.md y NO frenan la pieza (14-11, scripts/comun/qa_clips_tanda.py)
    job         (pieza)  arma edit/job.json          [protegido: ver --rehacer-job]
    build       (pieza)  spine -> av_nosubs.mp4 + timeline.json
    cortes      (pieza)  qa_cortes hasta 0 muerde · 0 chasquido
    subs        (pieza)  quema los subtítulos -> final.mp4
    qa_subs     (pieza)  contraste + subs_vs_guion (el .ass contra los bloques; rojo = no se entrega)
    cartel      (pieza)  texto en pantalla, si la pieza lo lleva
    fx          (pieza)  apertura (+ luz sólo en saltos de plano dentro de la voz; 20-10 «nunca luz») -> entregable en _FINAL/
    qa_final    (pieza)  transcribe el entregable + caption sobre la cara
    cierre      (pieza)  UN comando, TODOS los controles de cierre (scripts/verificar/cierre_pieza.py)

⭐ 11-10 ETAPAS (solas, sin pedirlas): ANTES de `subs` corre `etapa_pieza.py <T> <p> av` (controles del cierre sobre
av_nosubs: b-roll, cortes, coherencia, cuadro intruso, voz escondida…) y ANTES de `fx` `etapa_pieza.py <T> <p> texto`
(sobre final_txt/final: cartel, texto sobre caras, sub sobre la cabeza del pip, tamaño, presets). ROJO = ese render NO
corre (se arregla ahí; `--seguir` pasa a la pieza siguiente). Sin cambios desde la última etapa verde → no se repite
(`edit/_etapas.json`). `--sin-etapas` o EDITAR_SIN_ETAPAS=1 las apagan (emergencia). El cierre completo sigue igual.

⛔⛔ 02-11 noche (choque D, Leandro): LETRA A del TEXTO DINÁMICO antes de editar. Si un paso que arma/quema texto (job, build,
subs, cartel, fx) va a correr y la pieza no tiene `"eventual_a"` ni `edit/final.mp4`, se la da `eventual_tipografia.
asignar_y_escribir` (la misma de prellenar/ficha: sin repetir en TODA la H, determinista) y lo dice en UNA línea `+ adN: letra
A…`. Lo editado/entregado (final.mp4) no se toca; `--solo cierre`/qa_* no asignan; `-n` dice cuál pondría sin escribir.

CONFIGURACIÓN POR PIEZA — `_edicion.json` en la raíz de la tanda (opcional).
Es el reemplazo declarativo del `edit_rNN.sh` escrito a mano: lo que antes vivía en un
script de una tanda, acá es data que el orquestador lee.

    {
      "_default": { "estilo": "montserrat2", "fx": "--every 0 --solo-apertura" },   (20-10: NUNCA luz; ver fx_default.py)
      (22-10 noche: sin `"mv": 470` por defecto — la altura del sub sale de la cara MEDIDA (`mv_zonas`); `mv` va
       sólo si se declara a mano; sin ninguna de las dos, subs.py da ROJO)
      "ad3": { "guion": "guiones/R61-LUNES/mentra-r61-lunes-10.md", "n": 3,
               "karaoke": true, "cartel": "EL PITIDO NO SE TAPA",
               "cartel_opts": "--banda arriba --desde 0 --hasta 3.0" }
    }

`"estilo": "ugc-dinamico"` (sólo a pedido de Leandro, 28-09) = toda la pieza con PRESETS de texto:
`scripts/presets/ugc_dinamico.py <T> <p> --plan` → revisar → `--aplicar` (parchea "presets" en el job);
el paso `subs` corre antes su `--verificar` y para en rojo si los presets no cubren el 100 %.
⭐ 02-10: el quemado de ugc-dinámico lo hace REMOTION (`scripts/remotion/render_ugc.py`: palabra por palabra +
`"placas"` de la pieza con gate de lectura; doc analisis/UGC-DINAMICO-REMOTION.md); `"motor": "ass"` = el de antes.

⭐ 08-10: `"autocorregir": true` (pieza o `_default`; APAGADO por default) → ante un ROJO de qa_subs/qa_final/cierre se corre
`scripts/verificar/autocorregir.py <T> <pieza>` (máx. 2 vueltas): arregla SÓLO lo determinista y con la condición de su PORQUÉ
(sub sobre la cara · contraste · cuadro intruso en luz · borde en plena voz · palabra de 0 s · casi-homófono · toma sin su
última palabra → sólo mide) y deja `<pieza>/edit/_AUTOCORRECCION.md`; lo que pide criterio queda en rojo. `--sin-autocorregir`
o `EDITAR_SIN_AUTOCORREGIR=1` lo apagan (así lo llama el propio autocorregir, sin recursión).

⭐ 01-11 15:1x (Leandro: «primero cartel, luego subs»): ORDEN DE CAPAS = el SUB va DELANTE de la caja/texto del cartel, POR
DEFAULT (`"sub_encima_cartel": false` en la pieza o `_default` = el orden viejo). En el paso `cartel` la cadena de rótulos +
carteles parte de la base SIN subtítulos (`av_nosubs[_detras].mp4`) y cierra con `scripts/componer/sub_encima_cartel.py`
(quema master.ass encima de final_txt.mp4, mismo filtro/codificador que subs.py, una sola vez). `final.mp4` no cambia.
Quién decide = `sub_encima_cartel.decidir` (única fuente) y el paso lo DICE en el log: sin la clave queda el orden VIEJO con
subtítulo de Remotion, en una pieza YA ENTREGADA en el orden viejo (final_txt.mp4 sin `edit/_sub_encima_marca.json`: toda
corrección conserva su orden) o si final.mp4 no sale de la base; `true` explícito pasa una entregada al nuevo y, si no se
puede (Remotion…), el paso queda en ROJO. Lo respetan `--desde subs|cartel`, fx, parche_ventana y el completo.

Si la tanda ya trae `_mapa.json` (folder -> [pieza, avatar, avatar2, karaoke]) se usa
para el nombre del entregable y el color del karaoke, sin duplicar nada.
"""
import atexit
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

EDIC = Path(__file__).resolve().parent
SKILL = Path(os.environ.get("EDICION_AROLL") or Path.home() / ".claude" / "skills" / "edicion-aroll")
WATCH = EDIC / "scripts" / "watcher"
# El entregable NO vive en `<tanda>/_FINAL/` (eso es staging de una sesión): la tanda se da por
# editada cuando está `FINAL CLAUDE/<TANDA>-<PIEZA>.mp4` — es lo que mide `estado_tanda.py`.
UGC_DINAMICO = "ugc-dinamico"   # estilo de subtítulo de presets (scripts/presets/ugc_dinamico.py), sólo a pedido
ROBLES = "robles"               # (03-10) las órdenes del ejemplo de Remotion SIN ugc-dinámico: render_ugc.py --robles
ALIAS_ESTILO = {"single": "palabra", "1palabra": "palabra"}   # (07-10, Leandro) nombres del estilo de 1 palabra a la vez
ENTREGA = Path(os.environ.get("FINAL_CLAUDE") or Path.home() / "Downloads" / "FINAL CLAUDE")

# La consola es cp1252 y un print con «·» mata el script a mitad ([[shell-windows-trampas]]).
ENV = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}

# (09-10, Leandro: «no quiero ventanas de consola») todo subprocess sale con CREATE_NO_WINDOW.
try:
    sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
    from sistema.sin_ventana import kwargs_sin_ventana as _ksv
except Exception:  # fallback sin dependencias
    def _ksv(detach=False):
        if sys.platform != "win32":
            return {}
        si = subprocess.STARTUPINFO()
        si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        si.wShowWindow = 0
        return {"startupinfo": si}  # sin CREATE_NO_WINDOW: perdía la salida heredada (09-10)
_SV = _ksv()
# 20-10: default del `fx` (nueva = sin luces · ya editada = como vino) — ÚNICA fuente, la comparten cierre_pieza/bordes_broll/parche_ventana
sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
from comun import fx_default as _fxd  # noqa: E402
from comun import apertura_fx as _apf  # noqa: E402
# 17-11 (XC consolidación): claves XCEPTION de `_edicion.json[adN]` → comandos de sus herramientas en cada paso (sin claves = nada)
from comun import claves_xc as _xc  # noqa: E402

# Sin esto el padre bufferea y el log sale DESORDENADO: la salida del subproceso aparece
# antes del encabezado que la anuncia, y un rojo parece pertenecer al paso equivocado.
try:
    sys.stdout.reconfigure(line_buffering=True, encoding="utf-8")
except Exception:
    pass

# ⛔ SILENCIOSO POR DEFAULT (Leandro, 2026-09-25 — costo de tokens por sesión). Cada línea que un
# paso imprime entra al contexto del agente y se re-paga en CADA request siguiente: un build +
# Whisper + qa sueltan cientos de líneas que nadie lee. La salida completa va a
# `<tanda>/_logs/<pieza>_<paso>.log`; a la consola sólo llega lo que pide acción (rojos, avisos,
# el entregable) y, si el paso falla, la cola del log. `--verbose` devuelve el volcado entero.
VERBOSE = False
LOGDIR = None
# 14-11: sin «COLA CERO» — build.py la juzga con qa_cortes y sólo la que muerde sale con «!!»;
# la que midió 0 mordidas es dato (antes subía siempre y el agente re-corría build/anclar).
IMPORTA = re.compile(r"!!|⚠|⛔|Traceback|Error|ERROR|FAIL|ROJO|MUERDE|muerde|chasquido|"
                     r"LEAK|ancla reubicada|entregable|estilo:|OK —|en rojo|verde")

# ⛔ El orden NO es libre: `anclar` va DESPUÉS de `job` (necesita el `g` de cada take, que el
# job trae) y ANTES de `build`. Ponerlo antes falla con FileNotFoundError sobre job.json.
PASOS = ["listar", "transcribir", "qa_clips",
         "job", "anclar", "build", "qa_build", "subs", "qa_subs", "cartel", "fx", "qa_final", "cierre"]
TANDA = {"listar", "transcribir", "qa_clips"}
# 11-10: antes de estos pasos (renders que consumen lo anterior) corre `etapa_pieza.py <etapa>`
ETAPA_ANTES = {"subs": "av", "fx": "texto"}
# «cortes» era el nombre viejo de qa_build: se acepta para no romper la costumbre.
ALIAS = {"cortes": "qa_build", "contraste": "qa_subs"}
DESC = {
    "listar":      "listado recursivo · a-roll 8 s vs. b-roll 4 s",
    "transcribir": "Whisper medium  (re-corrido da «0 clips»: SALTA los .json que ya existen)",
    "qa_clips":    "guiones DISTINTOS vs. bloques (una vez por set de clips → _CLIPS-A-DECIDIR.md, no frena)",
    "job":        "arma edit/job.json",
    "anclar":      "corrige el transcript con el doc y deja las anclas (PASO FIJO)",
    "build":       "spine -> av_nosubs.mp4 + timeline.json",
    "qa_build":    "cortes + costura (aire_bloques) + orden_bloques + subs_guion",
    "subs":        "quema subtítulos -> final.mp4",
    "qa_subs":     "contraste del subtítulo + el sub QUEMADO contra los bloques (subs_vs_guion)",
    "cartel":      "texto en pantalla (si la pieza lo lleva)",
    "fx":          "luz en cada corte + apertura -> entregable",
    "qa_final":    "transcribe el entregable + caption sobre la cara",
    "cierre":      "UN comando, TODOS los controles de cierre (cierre_pieza.py) — muestra sólo lo rojo",
}


# ─────────────────────────────────────────────────────────── infraestructura

def q(s):
    """Cita para que el comando impreso se pueda pegar tal cual."""
    s = str(s)
    return f'"{s}"' if (" " in s or "(" in s) else s


def linea(argv):
    return " ".join(q(a) for a in argv)


def test_cortes_al_dia():
    """True si la batería de cortes pasó con el `build.py` y el `qa_cortes.py` de HOY. Si alguno
    cambió desde el último verde (o nunca corrió), la corre ahora y sella el resultado."""
    sello = EDIC / "scripts" / "verificar" / ".test_cortes_ok"
    firma = " ".join(f"{p.name}:{p.stat().st_mtime_ns}" for p in
                     (SKILL / "build.py", EDIC / "qa_cortes.py") if p.exists())
    if sello.exists() and sello.read_text(encoding="utf-8").strip() == firma:
        print("-- test_cortes: al día (motor y control sin cambios desde el último verde)")
        return True
    print("-- test_cortes: build.py o qa_cortes.py cambiaron → corre la batería (~25 s)")
    rc = subprocess.run([sys.executable, str(EDIC / "scripts" / "verificar" / "test_cortes.py")],
                        env={**os.environ, "PYTHONUTF8": "1"}, **_SV).returncode
    if rc == 0:
        sello.write_text(firma, encoding="utf-8")
    return rc == 0


def tiempo_paso(tanda, pieza, paso, t0, rc, dry, extra=None):
    """⛔ 20-10 (Leandro: «SI O SI se registren los tiempos de CADA PROCESO»): una línea por paso en
    `<tanda>/_logs/_tiempos_pasos.jsonl`. Sólo escribe; nunca frena la edición. `extra` (18-11): campos de más
    ({"repetido": true, "firma": …} = un rebuild/etapa que NO se corrió por tener las mismas entradas —
    `scripts/analisis/tasa_rojos_gates.py` sección PASOS lo cuenta como «no re-corrida»)."""
    if dry:
        return
    try:
        t1 = time.time()
        (tanda / "_logs").mkdir(exist_ok=True)
        with open(tanda / "_logs" / "_tiempos_pasos.jsonl", "a", encoding="utf-8") as fh:
            fh.write(json.dumps({"pieza": pieza, "paso": paso, "rc": rc,
                                 "ini": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t0)),
                                 "fin": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t1)),
                                 "seg": round(t1 - t0, 1), **(extra or {})}, ensure_ascii=False) + "\n")
    except Exception:
        pass


BUILD_FIRMA = "_build_firma.json"     # en <pieza>/edit/: {"firma", "cuando"} del último build VERDE


def firma_build(tanda, pieza):
    """⛔ 18-11 (HERRAMIENTA «sin rojo», H77: 21 rebuilds IDÉNTICOS = 19,9 min + 164 controles repetidos con la misma
    salida): huella de lo que lee el paso `build` — job.json y split.json (contenido), cada archivo que el job nombra
    (tamaño+mtime: clips, b-roll, música, transcripts), edit/transcripts y anclas, la config de la pieza en
    `_edicion.json`, y el CÓDIGO (build.py, split_aroll.py, aire_bloques.py, scripts/comun). Misma huella = mismo
    av_nosubs: el rebuild no cambia nada. Copié la forma de `cierre_pieza.firma_etapa` (tamaño+mtime → md5[:16])."""
    import hashlib
    e = tanda / pieza / "edit"
    partes = []
    for f in (e / "job.json", e / "split.json"):
        try:
            partes.append(hashlib.md5(f.read_bytes()).hexdigest())
        except OSError:
            partes.append(f"{f.name}:-")
    rutas = set()

    def juntar(v):
        if isinstance(v, dict):
            for x in v.values():
                juntar(x)
        elif isinstance(v, list):
            for x in v:
                juntar(x)
        elif isinstance(v, str) and ("\\" in v or "/" in v) and len(v) < 400:
            rutas.add(v)
    try:
        juntar(json.loads((e / "job.json").read_text(encoding="utf-8")))
    except Exception:
        pass
    fs = [Path(r) for r in sorted(rutas)]
    fs += sorted((e / "transcripts").glob("*")) + sorted(e.glob("anclas*")) + sorted((tanda / pieza).glob("*.mp4"))
    fs += [Path.home() / ".claude" / "skills" / "edicion-aroll" / "build.py",
           EDIC / "scripts" / "componer" / "split_aroll.py", EDIC / "scripts" / "verificar" / "aire_bloques.py"]
    fs += sorted((EDIC / "scripts" / "comun").glob("*.py"))
    for f in fs:
        try:
            st = f.stat()
            partes.append(f"{f}:{st.st_size}:{st.st_mtime_ns}")
        except OSError:
            partes.append(f"{f}:-")
    try:
        ed = json.loads((tanda / "_edicion.json").read_text(encoding="utf-8"))
        partes.append(json.dumps([ed.get(pieza), ed.get("_default")], sort_keys=True, ensure_ascii=False))
    except Exception:
        partes.append("ed:-")
    return hashlib.md5("|".join(partes).encode("utf-8")).hexdigest()[:16]


def sellar_build(tanda, pieza, dry=False):
    """Anota la huella del build recién hecho (VERDE) en `edit/_build_firma.json`. Nunca frena."""
    if dry:
        return
    try:
        (tanda / pieza / "edit" / BUILD_FIRMA).write_text(json.dumps(
            {"firma": firma_build(tanda, pieza), "cuando": time.strftime("%Y-%m-%d %H:%M:%S")}), encoding="utf-8")
    except Exception:
        pass


def build_igual(tanda, pieza):
    """(True, huella) si el último build verde se hizo con ESTAS MISMAS entradas → rebuild inútil (misma salida)."""
    f = firma_build(tanda, pieza)
    try:
        prev = json.loads((tanda / pieza / "edit" / BUILD_FIRMA).read_text(encoding="utf-8")).get("firma")
    except Exception:
        prev = None
    return prev == f, f


def volcar_gates(tanda, pieza, etapa, rc, dry):
    """24-10 (auditoría): historial de gates SIN pisar en `<tanda>/_logs/_gates.jsonl` (una fila por control evaluado).
    El veredicto por control sólo existe en el `_estado.json` que deja `cierre_pieza.py --etapa`; se vuelca ese json
    (sin motivo: el texto vive en el log de la etapa). Sin json → una fila de la etapa entera. Nunca frena la edición."""
    if dry:
        return
    try:
        ts = time.strftime("%Y-%m-%d %H:%M:%S")
        filas = []
        est = tanda / "_logs" / f"{pieza}_etapa_{etapa}" / "_estado.json"
        d = {}
        if est.exists() and time.time() - est.stat().st_mtime < 3600:
            d = json.loads(est.read_text(encoding="utf-8"))
        for gate, e in d.items():
            ver = {"OK": "verde", "ROJO": "rojo", "ACEPTADO": "declarado"}.get(e)
            if ver:                                    # SIN DATOS = no aplicó: no es un veredicto
                filas.append({"ts": ts, "pieza": pieza, "gate": gate, "rc": rc, "veredicto": ver,
                              "declarado": e == "ACEPTADO", "motivo": f"etapa {etapa}"})
        if not filas:
            filas.append({"ts": ts, "pieza": pieza, "gate": f"etapa_{etapa}", "rc": rc,
                          "veredicto": "verde" if rc == 0 else "rojo", "declarado": False,
                          "motivo": f"etapa {etapa} (sin _estado.json)"})
        (tanda / "_logs").mkdir(exist_ok=True)
        with open(tanda / "_logs" / "_gates.jsonl", "a", encoding="utf-8") as fh:
            for f in filas:
                fh.write(json.dumps(f, ensure_ascii=False) + "\n")
    except Exception:
        pass


AVISO_RC = {"cortes_al_compas.py": 3}   # 24-10 (X12): rc de AVISO (no falla) por script; todo otro rc ≠ 0 sigue siendo rojo


def correr_gate(argv, dry, cwd=None):
    """`correr` para los pasos de varios controles: un rc de AVISO propio del script (cortes_al_compas «rojo» = decisión 27-09,
    nunca cuenta) se imprime y vale 0; cualquier otro rc ≠ 0 sigue siendo rojo."""
    rc = correr(argv, dry, cwd)
    if rc and any(AVISO_RC.get(Path(str(a)).name) == rc for a in argv[:3]):
        print(f"   ~~ AVISO (rc={rc}, no es falla): {Path(str(argv[1])).name}")
        return 0
    return rc


def correr(argv, dry, cwd=None, salida=None):
    """Devuelve el exit code. Imprime SIEMPRE el comando: nada corre a escondidas.
    `salida` (lista, 14-11): el que llama se queda con la salida y decide qué mostrar (qa_clips → la lista de la tanda);
    el log queda igual que siempre."""
    print(f"   $ {linea(argv)}")
    if dry:
        return 0
    if salida is None and (VERBOSE or LOGDIR is None):
        r = subprocess.run([str(a) for a in argv], env=ENV, cwd=str(cwd or EDIC), **_SV)
        return r.returncode
    t_ini = time.time()
    r = subprocess.run([str(a) for a in argv], env=ENV, cwd=str(cwd or EDIC),
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, encoding="utf-8", errors="replace", **_SV)
    log = None
    if LOGDIR is not None:
        LOGDIR.mkdir(exist_ok=True)
        nombre = re.sub(r"[^\w.-]+", "_", Path(str(argv[1] if len(argv) > 1 else argv[0])).stem)
        log = LOGDIR / f"{nombre}.log"
        with open(log, "a", encoding="utf-8") as fh:
            # 24-10 (auditoría): fecha de inicio, rc y duración en el renglón del comando (lo demás, igual)
            fh.write(f"\n$ [{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(t_ini))} rc={r.returncode} "
                     f"dur={time.time() - t_ini:.1f}] {linea(argv)}\n{r.stdout}")
    if salida is not None:
        salida.append(r.stdout)
        if VERBOSE:
            print(r.stdout)
        return r.returncode
    lineas = r.stdout.splitlines()
    clave = [l for l in lineas if IMPORTA.search(l)]
    for l in clave[-15:]:
        print(f"     {l}")
    if len(clave) > 15:
        print(f"     … {len(clave) - 15} líneas clave más en el log")
    if r.returncode != 0:
        print(f"   !! rc={r.returncode} · últimas líneas:")
        for l in lineas[-20:]:
            print(f"     {l}")
    print(f"   (log completo: {log})")
    return r.returncode


MP4_PASOS = ("build", "subs", "cartel", "fx")


def mp4_malos(paso, tanda, folder, cfg, t0):
    """⛔ 11-10 (Leandro): después de CADA paso que renderiza, el mp4 que dejó tiene que estar SANO (> 10 kB y stream de
    video ≈ la duración de su entrada; con NVENC un ffmpeg que cae deja 48 bytes y nadie lo ve hasta el final).
    Devuelve [(ruta, motivo)] de los mp4 de ESTE paso (modificados desde t0) que no lo están."""
    if str(SKILL) not in sys.path:
        sys.path.insert(0, str(SKILL))
    from venc import mp4_sano, vdur
    edit = tanda / folder / "edit"
    nuevos = lambda pats: [f for pat in pats for f in sorted(edit.glob(pat)) if f.stat().st_mtime >= t0 - 1]
    items = []                                    # (mp4, duración esperada | None = la de su audio)
    if paso == "build":
        items = [(f, None) for f in nuevos(["av_nosubs.mp4"])]
    elif paso == "subs":
        av = edit / "av_nosubs.mp4"
        D = vdur(av) if av.exists() else None
        items = [(f, D) for f in nuevos(["final.mp4"])]
    elif paso == "cartel":
        fin = edit / "final.mp4"
        D = vdur(fin) if fin.exists() else None
        items = [(f, D) for f in nuevos(["final_txt*.mp4", "final_rot_*.mp4"])]
    elif paso == "fx":
        out, _, _ = entregable(tanda, folder, cfg)
        src = edit / "final_txt.mp4"
        src = src if src.exists() else edit / "final.mp4"
        if out.exists() and out.stat().st_mtime >= t0 - 1:
            items = [(out, vdur(src) if src.exists() else None)]
    malos = []
    for f, D in items:
        ok, why = mp4_sano(f, D)
        if not ok:
            malos.append((f, why))
    return malos


def verificar_mp4_paso(paso, tanda, folder, cfg, cs, t0, dry):
    """Chequea los mp4 del paso; si alguno está roto lo borra y repite el paso UNA vez con libx264
    (`EDICION_NO_NVENC=1`). Devuelve 0 (sano) o 1 (rojo claro). Si todo está sano: ~0,1 s por mp4 y nada impreso."""
    if dry or paso not in MP4_PASOS:
        return 0
    malos = mp4_malos(paso, tanda, folder, cfg, t0)
    if not malos:
        return 0
    for f, why in malos:
        print(f"   ⚠ {folder}/{paso}: {f.name} NO está sano ({why}) — se borra y se repite el paso con libx264")
        f.unlink(missing_ok=True)
    antes = ENV.get("EDICION_NO_NVENC")
    ENV["EDICION_NO_NVENC"] = "1"
    if paso == "cartel" and any("sub_encima_cartel.py" in str(x) for c in cs for x in c):
        # 01-11: la cadena se repite desde la base sin subs → la marca vuelve a «pendiente» (si no, el sub no se re-quema)
        sys.path.insert(0, str(EDIC / "scripts" / "componer"))
        import sub_encima_cartel as _SEC
        _SEC.fijar_orden(tanda / folder / "edit", _SEC.NUEVO)
    try:
        t1 = time.time()
        rc = 0
        for c in cs:
            rc = correr(c, dry) or rc
    finally:
        if antes is None:
            ENV.pop("EDICION_NO_NVENC", None)
        else:
            ENV["EDICION_NO_NVENC"] = antes
    malos = mp4_malos(paso, tanda, folder, cfg, t1) if rc == 0 else [(Path("?"), f"el reintento salió con rc={rc}")]
    if malos:
        for f, why in malos:
            print(f"   !! {folder}/{paso}: MP4 ROTO ({f.name}: {why}) también con libx264 — NO se sigue con un archivo roto. "
                  f"Mirá el log del paso y re-corré `--desde {paso}`.")
        return 1
    print(f"   ✓ {folder}/{paso}: el reintento con libx264 dejó el mp4 sano")
    return 0


def diagnostico_rojo(tanda, pieza, paso):
    """⛔ 04-10 (R68: los `editor` gastaron ~22 M tokens leyendo `_logs/` + grep de IMPREVISTOS.md para entender un
    rojo). Un paso en rojo → `diagnostico_rojo.py` escribe `<pieza>/edit/_ROJO.md` (gate · qué dijo · filas de
    IMPREVISTOS · comando) y acá se muestran ≤ 15 líneas. Un fallo del diagnóstico NUNCA frena la edición."""
    t_dg = time.time()
    try:
        r = subprocess.run([sys.executable, str(EDIC / "scripts" / "verificar" / "diagnostico_rojo.py"),
                            str(tanda), pieza, "--paso", paso], env=ENV, cwd=str(EDIC), capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=90, **_SV)
        ls = [l for l in (r.stdout or "").splitlines() if l.strip()]
        if ls:
            print("   ── diagnóstico (leer esto, no los logs):")
            for l in ls[:15]:
                print(f"     {l}")
    except Exception as e:  # noqa: BLE001
        print(f"   ⚠ diagnostico_rojo no corrió ({type(e).__name__}) — se sigue")
    tiempo_paso(tanda, pieza, f"diagnostico_rojo({paso})", t_dg, 0, False)


def _autocorregir_activo(cfg, pieza):
    """`"autocorregir": true` en `_edicion.json` (pieza o `_default`). Apagado por default; `EDITAR_SIN_AUTOCORREGIR=1` lo apaga
    para los `editar.py` que lanza el propio autocorregir (sin recursión)."""
    if os.environ.get("EDITAR_SIN_AUTOCORREGIR") or "--sin-autocorregir" in sys.argv:
        return False
    return bool(cfg.get(pieza, "autocorregir", False))


def _autocorregir(tanda, pieza):
    """Corre `scripts/verificar/autocorregir.py <tanda> <pieza>` (arregla lo determinista, hasta 2 vueltas, escribe
    `<pieza>/edit/_AUTOCORRECCION.md`). True = el cierre quedó sin ROJO."""
    print(f"   ↻ autocorregir {pieza} (probando los arreglos deterministas; `_AUTOCORRECCION.md` dice qué hizo)")
    r = subprocess.run([PY_PASOS, str(EDIC / "scripts" / "verificar" / "autocorregir.py"), str(tanda), pieza], env=ENV,
                       cwd=str(EDIC), capture_output=True, text=True, encoding="utf-8", errors="replace", **_SV)
    for l in (r.stdout or "").splitlines()[-14:]:
        print(f"     {l}")
    return r.returncode == 0


def _py_con_cv2():
    """Intérprete para los pasos: el actual si tiene cv2; si no, Python312 (05-10, R69 ad3/ad4: `python` de
    Git Bash = venv de video-use SIN cv2 → fx_pass fallaba y dejaba el FINAL a medias)."""
    try:
        import cv2  # noqa: F401
        return sys.executable
    except ImportError:
        alt = Path(r"C:/Program Files/Python312/python.exe")
        if alt.exists():
            print(f"   ⓘ {sys.executable} no tiene cv2 → los pasos corren con {alt}")
            return str(alt)
        return sys.executable


PY_PASOS = _py_con_cv2()
_xc.PY_PASOS = PY_PASOS


def py(script, *args):
    return [PY_PASOS, str(script), *args]


class Cfg:
    """Config de la tanda: `_edicion.json` manda, `_mapa.json` completa."""

    def __init__(self, tanda):
        self.ed = self._leer(tanda / "_edicion.json")
        self.mapa = self._leer(tanda / "_mapa.json")
        # renovada réplica: pieza → música de SU referencia sin voz (scripts/musica/musica_referencias.py)
        # 16-11 (Leandro, H77 ad1/ad5 «quitalo»): ref PARCIAL → "" = SIN música de fondo, nunca su pista entera de cama
        from comun import musica_ref_pendiente as _mrp
        self.musica_ref = _mrp.piezas_musica(self._leer(tanda / "_referencias" / "_musica.json"))
        # carpetas cN (R66/R67/R69 c2) = adN del mapa de música (IMPREVISTOS: «c2 sin la música de su ref»)
        self.musica_ref.update({re.sub(r"^ad", "c", k): v for k, v in list(self.musica_ref.items()) if k.startswith("ad")})
        # 28-10 (Leandro, PERMANENTE; H66: cuerpo + hooks ad1/ad3 salieron con «Corporate Inspirational» del armar_job):
        # CUERPO o HOOK FOUNDER suelto (`scripts/comun/tipo_pieza.py`) = SIN música; la canción va sólo en el completo.
        try:
            from comun import tipo_pieza as _tp
            self.tipo_founder = _tp.tipo_founder(tanda)
        except Exception as e:  # noqa: BLE001
            print(f"!! tipo de pieza FOUNDER no se pudo leer ({e}) — se sigue como pieza entera (la música NO se fuerza a «»)")
            self.tipo_founder = None

    @staticmethod
    def _leer(p):
        if not p.exists():
            return {}
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"!! {p.name} no se pudo leer ({e}) — se sigue sin él")
            return {}

    def get(self, pieza, clave, default=None):
        if clave == "music" and getattr(self, "tipo_founder", None):
            return ""                       # 28-10: cuerpo/hook suelto → gana a pieza, _default y referencia
        if clave == "music" and "music" not in self.ed.get(pieza, {}) and pieza in self.musica_ref:
            return self.musica_ref[pieza]   # la de su referencia le gana al _default (Leandro 30-09)
        for d in (self.ed.get(pieza, {}), self.ed.get("_default", {})):
            if clave in d:
                if clave == "fx" and d[clave]:      # 16-11: «--cuts 1,2,3» (comas, a mano) = «--cuts 1 2 3» (fx_default.fx_args)
                    return " ".join(_fxd.fx_args(d[clave]))
                # (07-10, Leandro) el estilo `palabra` también se pide `single` o `1palabra`
                return ALIAS_ESTILO.get(d[clave], d[clave]) if clave == "estilo" else d[clave]
        return default

    def pieza_nombre(self, folder):
        """El nombre del entregable: del _mapa.json si está, si no el folder."""
        v = self.get(folder, "pieza")
        if v:
            return v
        m = self.mapa.get(folder)
        return m[0] if isinstance(m, list) and m else folder

    def sin_voz(self, folder):
        """12-11 (H74 ad2): pieza SIN VOZ = `comun/tipo_pieza.sin_voz` (declarado → si no, la regla del guión de
        `prellenar_edicion.es_sin_voz`). UNA condición: la leen `_cmds_pieza` (gates de voz/sub) y `estado_reno`."""
        from comun import tipo_pieza as _tp
        return _tp.sin_voz(self.ed, folder)

    def karaoke(self, folder):
        v = self.get(folder, "karaoke")
        if v is not None:
            return bool(v)
        m = self.mapa.get(folder)
        return bool(isinstance(m, list) and len(m) > 3 and m[3])


def aviso_musica_referencias(tanda, cfg, piezas):
    """Renovada réplica: la música es la de SU referencia sin voz (Leandro 30-09).
    Avisa si hay referencias sin medir, o si la pieza / su job.json usan otra música."""
    # 14-11 (revisión real B.7): «referencias sin medir» SÓLO si la medición le cambia la música a una pieza de
    # ESTA corrida (sin "music" propia; la propia gana siempre). En H74 salía en cada corrida con las 6 piezas con
    # su "music": ruido que la corrida no podía resolver. Una sola regla: `comun/musica_ref_pendiente.py`.
    from comun import musica_ref_pendiente as _mrp
    if _mrp.sin_medir(tanda):
        af = [] if getattr(cfg, "tipo_founder", None) else _mrp.afectadas(cfg.ed, piezas)
        if af:
            print("!! " + _mrp.linea(tanda, af))
        return
    for p in piezas:
        quiere = cfg.musica_ref.get(p)
        # `"music_pedido": "<qué y quién>"` en la pieza = Leandro trajo OTRA música (R68-ad2 04-10, «Raw Vibrations»):
        # el aviso era un falso positivo que invitaba a deshacer su pedido.
        if quiere is None or cfg.ed.get(p, {}).get("music_pedido"):
            continue
        # 16-11: quiere "" = ref PARCIAL → SIN música de fondo; un job.json viejo con la pista parcial también avisa
        trae = repr(quiere) if quiere else "SIN música (ref parcial, Leandro 16-11)"
        propia = cfg.ed.get(p, {}).get("music")
        if propia and propia != quiere:
            print(f"!! MÚSICA {p}: _edicion.json dice {propia!r} pero su referencia trae {trae} — "
                  "sacar el \"music\" de la pieza salvo pedido de Leandro")
        job = tanda / p / "edit" / "job.json"
        try:
            en_job = json.loads(job.read_text(encoding="utf-8")).get("music") if job.exists() else None
        except Exception:
            en_job = None
        if en_job and en_job != quiere:
            print(f"!! MÚSICA {p}: el job.json tiene {en_job!r}, su referencia trae {trae} — "
                  "parchear \"music\" en el job (NO --rehacer-job) y rehacer desde la capa de música")


def sincronizar_musica(tanda, pieza, cfg, sel, dry):
    """26-10 (H49: ad1/ad3/ad4 salieron con la música de ad7): `_edicion.json[pieza].music` MANDA sobre `edit/job.json`
    (armado en el prep con otra). Si difieren, se parcha el job (sólo `music`) y se avisa; si el paso `build` no está en la
    corrida, el av_nosubs ya mezclado conserva la otra música → el gate `musica` del cierre lo marcará hasta re-mezclar."""
    if dry or not (tanda / pieza / "edit" / "job.json").exists():
        return
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "componer"))
        import musica_registro as _mr
        # 28-10: cuerpo/hook FOUNDER suelto → "" (saca la canción del job aunque _edicion.json no diga nada)
        r = _mr.sincronizar_job(tanda, pieza, cfg.ed, quiere=("" if getattr(cfg, "tipo_founder", None) else None))
    except Exception as e:
        print(f"   (música: no pude sincronizar el job con _edicion.json: {e})")
        return
    if r:
        quien = f"{cfg.tipo_founder} FOUNDER suelto = SIN música" if getattr(cfg, "tipo_founder", None) else "manda _edicion.json"
        print(f"   ♪ MÚSICA {pieza}: job.json tenía {r[0]!r} → ahora {r[1]!r} ({quien})")
        if "build" not in sel:
            print(f"   !! el av_nosubs ya mezclado conserva la anterior: " + (
                f"`python editar.py {tanda.name} {pieza} --desde build`" if not r[1] else
                f"`python scripts/componer/musica_cambiar.py {tanda.name} {pieza}` o `--desde build`"))


def registrar_musica_mezclada(tanda, pieza):
    """26-10: tras un `build` verde queda anotada la música con que se mezcló (`edit/_musica_mezclada.json`, la lee el cierre)."""
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "componer"))
        import musica_registro as _mr
        job = json.loads((tanda / pieza / "edit" / "job.json").read_text(encoding="utf-8"))
        _mr.escribir(tanda / pieza / "edit", job.get("music"), job.get("music_lufs"), "build")
    except Exception:
        pass


def piezas_de(tanda):
    """Carpetas de pieza: `ad*` o `c<N>`, sin `_FINAL` ni auxiliares.

    ⭐ `c1`, `c2`… entró el 2026-09-22 porque es como Leandro nombra las carpetas y como se llama
    la pieza en el doc de bloques (`## 1 · de tinn1`, `R64 · c1`). **Que coincidan mata el
    desfasaje de [[numeracion-doc-vs-carpetas]]**: con `adN` había que recordar que la carpeta N
    no era el creativo N. `num_de` saca el número igual de los dos.
    """
    return sorted(d.name for d in tanda.iterdir()
                  if d.is_dir() and not d.name.startswith("_")
                  and (d.name.startswith("ad") or re.fullmatch(r"c\d+[A-Za-z]*", d.name)))


def num_de(folder):
    """adNO3 -> 3 · ad7 -> 7 · ad1N -> 1. El número que pide armar_job."""
    m = re.search(r"(\d+)", folder)
    return int(m.group(1)) if m else None


def ruta(x, base):
    """Una relativa mal parada devuelve «0 clips» con exit 0: acá se absolutiza."""
    p = Path(x)
    return p if p.is_absolute() else (base / p).resolve()


def dir_entrega(cfg, folder):
    """Carpeta de entrega de la pieza (`_edicion.json[adN].entrega`, default FINAL CLAUDE).
    ⛔ 01-11: con `FINAL_CLAUDE` en el entorno (sombra_tanda / prueba sobre una COPIA de la tanda) una `entrega` ABSOLUTA que cae
    fuera de esa carpeta se RE-ENRAÍZA dentro de ella (misma subcarpeta): antes ganaba la absoluta y la prueba escribía el
    entregable REAL (H66-R4 ad2 V2 pisado 01-11 14:27; salió idéntico bit a bit)."""
    d = ruta(cfg.get(folder, "entrega", ENTREGA), EDIC)
    if os.environ.get("FINAL_CLAUDE"):
        base = ENTREGA.resolve()
        real = (Path.home() / "Downloads" / "FINAL CLAUDE").resolve()
        try:
            d.resolve().relative_to(base)
        except ValueError:
            try:
                d = base / d.resolve().relative_to(real)
            except ValueError:
                d = base / d.name
    return d


def entregable(tanda, folder, cfg):
    """⛔ RÉPLICA (03-10, RETRO 02-10 E3): con planos de la referencia SIN material el entregable es PROVISORIO y no
    va a FINAL CLAUDE. -> (Path, faltan[str], ref|None). La usan `fx`, `qa_final`, `cierre` y `cierre_pieza.py`."""
    pieza = cfg.pieza_nombre(folder)
    final_dir = dir_entrega(cfg, folder)
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
        import estructura_referencia as er
        faltan, ref = er.faltan_planos(str(tanda), folder), er.winner_de(str(tanda), folder)
    except Exception as ex:  # noqa: BLE001
        print(f"   ⚠ estructura_referencia no cargó ({ex}): sin chequeo PROVISORIO")
        faltan, ref = [], None
    if faltan:
        return tanda / folder / f"{tanda.name}-{pieza}-PROVISORIO.mp4", faltan, ref
    return final_dir / f"{tanda.name}-{pieza}.mp4", [], ref


# ─────────────────────────────────────────────────────────── pasos de tanda

def paso_listar(tanda, dry):
    """El listado recursivo, separando por duración. No shellea `find`: lo mide."""
    exts = {".mp4", ".jpg", ".jpeg", ".png"}
    files = [f for f in tanda.rglob("*")
             if f.is_file() and f.suffix.lower() in exts and "edit" not in f.parts]
    # El motor entrega 8,00 s (a-roll = un bloque) o 4,00 s (b-roll). Cualquier otra duración
    # NO es ninguno de los dos y hay que mirarla: un binario por umbral la esconde.
    grupos = {"a-roll": [], "b-roll": [], "imagen": [], "RARO": []}
    for f in sorted(files):
        if f.suffix.lower() != ".mp4":
            grupos["imagen"].append((f, None))
            continue
        d = duracion(f)
        if d is None:
            grupos["RARO"].append((f, d))
        elif abs(d - 8.0) <= 0.35:
            grupos["a-roll"].append((f, d))
        elif abs(d - 4.0) <= 0.35:
            grupos["b-roll"].append((f, d))
        else:
            grupos["RARO"].append((f, d))
    print(f"   {len(files)} archivos · " + " · ".join(f"{len(v)} {k}" for k, v in grupos.items()))
    for rot, lst in grupos.items():
        for f, d in lst:
            dd = f"{d:5.2f}s" if d else "     —"
            print(f"     {rot:7} {dd}  {f.relative_to(tanda)}")
    if grupos["b-roll"]:
        print("   ⚠ el b-roll NUNCA va al spine: 4 s de silencio en el medio de la pieza")
    if grupos["RARO"]:
        print("   ⚠ hay clips que no miden ni 8 s ni 4 s: mirarlos antes de armar el job")
        print("     (un clip ya recortado, un b-roll de banco, o un a-roll que el motor cortó)")
    return 0


def duracion(f):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                            "-of", "csv=p=0", str(f)], capture_output=True, text=True, **_SV)
        return float(r.stdout.strip())
    except Exception:
        return None


def grupos_qa_clips(tanda, cfg, piezas):
    """{guion: [piezas]} para `qa_clips_generados` (las declaradas `_cierre_clips` afuera, avisado en una línea)."""
    # ⛔ 12-10: el guión es el de CADA PIEZA (campo `guion` de su entrada en _edicion.json; cae al `_default`).
    por_guion = {}
    for p in piezas:
        g = cfg.get(p, "guion")
        if g and cierre_declarado(cfg, p, "clips"):
            print(f"   – qa_clips de {p} declarado en _edicion.json (_cierre_clips) — se saltea")
            continue
        if g:
            por_guion.setdefault(str(ruta(g, EDIC)), []).append(p)
    if not por_guion:
        print("   – sin `guion` en _edicion.json (ni por pieza ni en `_default`): qa_clips se saltea")
    return por_guion


def cmds_tanda(paso, tanda, cfg, piezas):
    if paso == "transcribir":
        return [py(EDIC / "transcribir.py", str(tanda), *piezas)]
    if paso == "qa_clips":
        return [py(EDIC / "qa_clips_generados.py", str(tanda), g, ",".join(ps))
                for g, ps in grupos_qa_clips(tanda, cfg, piezas).items()]
    return []


def qa_clips_una_vez(tanda, cfg, piezas, dry):
    """⛔ 14-11 (revisión real B.5, Ola 1 · ítem 3): `qa_clips` SALE DEL CAMINO DE LA PIEZA. Frenó 16 piezas («se para»)
    por cosas del CLIP o del DOC (FALTAN/BLOQUES SIN CLIP de la endcard reciclada, DRIFT, ACENTO, EDICIÓN MANUAL) y las
    16 siguieron con `--saltear qa_clips`/`--seguir`. Ahora: cada pieza se juzga UNA vez por set de clips (firma de lo que
    el control lee, `<T>/_logs/_qa_clips.json`), sus rojos van a `<T>/_CLIPS-A-DECIDIR.md` (regenerar o declarar
    `_cierre_clips`; `estado_reno.py` se los muestra al coordinador) y la pieza sigue. Sólo un control ROTO (rc ≠ 0/1,
    p. ej. Traceback) devuelve ≠ 0 y frena como antes. Módulo: `scripts/comun/qa_clips_tanda.py`."""
    from comun import qa_clips_tanda as _QT
    grupos = grupos_qa_clips(tanda, cfg, piezas)
    if dry:
        for g, ps in grupos.items():
            correr(py(EDIC / "qa_clips_generados.py", str(tanda), g, ",".join(ps)), dry)
        return 0
    cache, roto = _QT.leer(tanda), 0
    for g, ps in grupos.items():
        nuevas = [p for p in ps if (cache.get(p) or {}).get("firma") != _QT.firma(tanda, p, g)]
        if ps != nuevas:
            print(f"   – qa_clips: {', '.join(p for p in ps if p not in nuevas)} ya juzgada(s) con este set de clips "
                  f"(vuelve a correr sola si cambia un clip, el guión o el control)")
        if not nuevas:
            continue
        out = []
        rc = correr(py(EDIC / "qa_clips_generados.py", str(tanda), g, ",".join(nuevas)), dry, salida=out)
        if rc not in (0, 1):                     # el CONTROL se rompió: eso sí es rojo de la edición
            print(f"   !! qa_clips_generados rc={rc} · últimas líneas:")
            for ln in "".join(out).splitlines()[-20:]:
                print(f"     {ln}")
            roto = roto or rc
            continue
        _QT.anotar(cache, tanda, nuevas, g, "".join(out))
    _QT.guardar(tanda, cache)
    abiertas = _QT.escribir_lista(tanda, lambda p: bool(cierre_declarado(cfg, p, "clips")))
    mias = {p: r for p, r in abiertas.items() if p in piezas}
    if mias:
        n = sum(1 for r in mias.values() for x in r if x.startswith("!!"))
        print(f"   ~ qa_clips: {n} cosa(s) del CLIP o del DOC en {', '.join(mias)} → {tanda / _QT.LISTA} — la edición "
              f"SIGUE (no es de la edición); regenerar o declarar `_cierre_clips` lo decide el coordinador")
    return roto


# ─────────────────────────────────────────────────────────── pasos de pieza

def storyboard_de(d):
    """El `storyboard.json` de una pieza VO SOBRE B-ROLL (motor `build_av.py`), o None si es a-roll.
    Es la misma señal que usa `cierre_pieza.py` para correr `aire_bloques --vo`."""
    return next((p for p in (d / "storyboard.json", d / "edit" / "storyboard.json") if p.exists()), None)


def silueta_normal(v, folder=""):
    """`silueta_fuerza` va en escala 0,0-1,0 (`subs.py`: ≥ 1 = silueta COMPLETA, sin escalar). El gate
    `qa_contraste_render` la imprimía «60/100» y se escribía `60` (R68 ad3 80, ad4 60 → salieron al 100 %).
    ✅ 04-10: un valor > 1 se toma como PORCENTAJE (60 → 0.6), con aviso. 1.0 sigue siendo 1.0 (FOUNDER)."""
    if v is None or v == "":
        return None
    try:
        f = float(v)
    except (TypeError, ValueError):
        return v
    if 1.0 < f <= 2.0:   # 08-10 JOACO ad2/ad4: 1.2 se tomaba como 0.012 (sin sombra) → tope 1.0
        print(f"   ⚠ {folder}: \"silueta_fuerza\": {v} > 1 → se toma como 1.0 (sombra completa)")
        return 1.0
    if f > 2.0:
        print(f"   ⚠ {folder}: \"silueta_fuerza\": {v} está en escala 0-1 → se toma como {f / 100:g} ({v} %)")
        return round(f / 100, 3)
    return f


# ⛔ 11-11 (H29 diversif.: 4 de 6 correcciones necesitaron arreglar `job.json` A MANO — ad3 karaoke, ad5 estilo/karaoke_caja/
# sub_entrada, ad7 karaoke_caja/mayus — y ad1/ad7 salieron con 0 eventos `KCaja` por un `karaoke: false` en k-bold).
# SYNC GENÉRICO job ← `_edicion.json` antes de quemar los subs: TODA clave que `subs.py` lee del job y es del SUBTÍTULO
# (grep de `cfg("…")`/`J.get("…")` en ~/.claude/skills/edicion-aroll/subs.py). Manda `_edicion.json` (pieza > `_default`);
# si no trae la clave, el job queda como está. Reemplaza los parches sueltos de 07-10 (estilo), 21-10/28-10/11-11 (karaoke),
# 24-10/28-10 (sub/revela/maxw/mv…) y 04-10 (`propagar_silueta`). Backup: `_viejos/editar.antes-sync-sub-1111.py`.
CLAVES_SUB_JOB = (
    # tamaño y renglón
    "sub", "sub_tamano", "maxw", "subw", "subcap", "una_palabra", "palabra_min", "palabra_min_s", "palabra_pausa",
    # posición (las `mv_zonas` FIJAS van por `reaplicar_mv_zonas`: se MEZCLAN con las de split_aroll)
    "mv", "mv_hook", "mv_hookonly", "sub_x",
    # letra y contraste (`font`/`peso`, `tracking_pct` y `silueta_fuerza` tienen regla propia, abajo)
    "mayus", "keep_commas", "sub_bord", "sub_shadow", "shadow_style", "shadow_blur", "shadow_alpha", "silueta_crece",
    # karaoke y k-bold (k-bold: ver KBOLD abajo)
    "karaoke", "karaoke_color", "karaoke_caja", "karaoke_caja_pad", "kbold_anim", "kbold_pop_ms", "kbold_pop_accel",
    # animación de entrada / salida
    "revela", "revela_seco", "revela_ms", "revela_fantasma", "sub_dos_renglones", "sub_renglon_car", "sub_grande", "sub_reng_forma", "sub_arriba", "sub_interlinea", "ass_extra", "sub_entrada", "sub_entrada_zonas", "sub_salida", "sub_salida_zonas",
    # por palabra / renglón extra (editor de retoques)
    "colores", "palabras_estilo", "sub_renglones",
    # XC P2b (17-11, opt-in): color por tramo [[t0,t1,color]] · palabra activa del karaoke ×1,45 (true | 1,05-2)
    "colores_zonas", "karaoke_escala",
)
# NO se sincronizan (a propósito): `caja`/`caja_color`/`fondo_ok_pre1111` (sub con fondo, prohibido 11-11; subs.py los ignora) ·
# `fix`/`fix_seq`/`proper`/`concepts` (parches de texto que VIVEN en el job: armar_job + subs_vs_guion) · `rotulos` (en
# `_edicion.json` son los rótulos del CARTEL; en el job, las etiquetas «Mito:» del sub) · `presets` (ugc_dinamico.py) ·
# `mv_zonas` (reaplicar_mv_zonas) · `music` (sincronizar_musica) · cortes/takes/b-roll/crf. El cartel no pasa por el job.
KBOLD_ESTILOS = ("4", "5")
# estilos cuyo PRESET de subs.py prende el karaoke (sin la clave en el job): la caja k-bold necesita karaoke prendido
KARAOKE_PRESET = ("montserrat", "1", "2", "3", "4", "5")
SACADA = "(sacada)"       # `después` de una clave que el sync BORRA del job
# (22-11, Leandro) «Inter −74 LE GANA» a la regla 21-10/24-10 «sub sin espaciado negativo»: estos estilos llevan por default
# el `tracking_pct` DE SU PRESET en subs.py (inter = −7,4 % del em). El resto sigue en 0 como hasta hoy (montserrat2 y
# palabra traen −12 en el preset y se queman en 0 por la regla 21-10: NO cambian). Pieza ya editada/entregada
# (`edit/final.mp4`, misma vara que la letra A de `eventual_tipografia`): queda con el tracking con que se quemó.
TRACKING_DEL_ESTILO = ("inter",)
_TRK_PRESET = {}


def tracking_preset(estilo):
    """`tracking_pct` del PRESET `estilo` en `subs.ESTILOS` (leído con ast, como `exportar_editor.estilos_sub`); 0 si no está."""
    if not _TRK_PRESET:
        import ast
        try:
            tree = ast.parse((SKILL / "subs.py").read_text(encoding="utf-8"))
            lit = next(n.value for n in tree.body if isinstance(n, ast.Assign)
                       and any(isinstance(t, ast.Name) and t.id == "ESTILOS" for t in n.targets))
            _TRK_PRESET.update({str(k): float(v.get("tracking_pct", 0) or 0) for k, v in ast.literal_eval(lit).items()})
        except Exception as ex:  # noqa: BLE001
            print(f"   !! no pude leer ESTILOS de {SKILL / 'subs.py'} ({ex}): tracking por default 0")
            _TRK_PRESET["_"] = 0.0
    return _TRK_PRESET.get(str(estilo), 0.0)


def tracking_default(estilo, jj, editada=False):
    """`tracking_pct` que el sync escribe cuando `_edicion.json` no trae uno explícito (ver TRACKING_DEL_ESTILO)."""
    if str(estilo) not in TRACKING_DEL_ESTILO:
        return 0
    if editada:
        return jj.get("tracking_pct", 0)     # lo editado/entregado no se pisa (antes del 22-11 se quemaba en 0)
    return tracking_preset(estilo)


def es_kbold(jj):
    """k-bold = estilo «4»/«5»/«*bold*» o `karaoke_caja` en el job (misma vara que `karaoke_vs_kbold.py`)."""
    est = str(jj.get("estilo"))
    return est in KBOLD_ESTILOS or "bold" in est.lower() or bool(jj.get("karaoke_caja"))


def sync_sub_job(jj, cfg, folder, editada=False):
    """Función PURA (no lee ni escribe disco): devuelve `(nuevo, cambios, avisos)`. `editada` = la pieza tiene edit/final.mp4.
    `nuevo` = el job con las claves de sub de `_edicion.json`; `cambios` = [(clave, antes, después, motivo)], uno por clave
    (`después` = `SACADA` si la clave se borra); `avisos` = líneas sueltas (no cambian el job).
    · claves de `CLAVES_SUB_JOB`: `cfg.get` (pieza > `_default`; `karaoke` cae al `_mapa.json` como `cfg.karaoke`).
    · `estilo`: el de `_edicion.json` (con su alias); ugc-dinámico/robles no son estilos de subs.py → sólo silueta.
    · `tracking_pct`: 0 salvo uno explícito en `_edicion.json` (24-10: sin espaciado negativo por default) · (22-11) EXCEPCIÓN
      `inter`: el de su preset (−7,4), salvo pieza `editada` (queda el del job) → `tracking_default`.
    · `font`/`peso`: los de la PIEZA pisan; los del `_default` sólo si el job no trae (28-10). «Fjalla One» = «Fjalla_One».
    · `silueta_fuerza`: sólo la de la PIEZA, normalizada a 0-1 (`silueta_normal`, 04-10).
    · `ocultar_sub`: se SUMAN las ventanas de `_edicion.json` a las del job (24-10).
    · KBOLD (11-11): k-bold NUNCA lleva `karaoke` ni `karaoke_color` en el job — `karaoke: false` apaga la capa `KCaja`
      (0 eventos, H29 ad1/ad7) y `karaoke: true`/color dan ROJO en `karaoke_vs_kbold`; la caja la prende el preset 4/5.
      Sin `karaoke_caja` → aviso (sale el color del preset)."""
    nuevo = dict(jj)
    cambios, avisos = [], []
    pz = cfg.ed.get(folder, {}) or {}

    def poner(k, v):
        if k not in nuevo or nuevo[k] != v:
            nuevo[k] = v

    def valor(k):
        v = cfg.get(folder, k)
        if v is None and k == "karaoke":          # `_mapa.json` completa (columna 4), como `cfg.karaoke`
            m = cfg.mapa.get(folder)
            if isinstance(m, list) and len(m) > 3:
                v = bool(m[3])
        return v

    # silueta_fuerza (vale también para ugc-dinámico/robles, como el viejo `propagar_silueta`)
    v = pz.get("silueta_fuerza")
    if v is not None and nuevo.get("silueta_fuerza") != v:
        n = silueta_normal(v, folder)
        if nuevo.get("silueta_fuerza") != n:
            poner("silueta_fuerza", n)
    elif v is not None and isinstance(v, (int, float)) and v > 1:
        avisos.append(f"\"silueta_fuerza\": {v} en job y _edicion.json = silueta COMPLETA (subs.py va en 0-1); "
                      f"si se quería {v} %, poner {v / 100:g} en _edicion.json")

    est = cfg.get(folder, "estilo")
    if est and est not in (UGC_DINAMICO, ROBLES):
        if str(nuevo.get("estilo")) != str(est):
            poner("estilo", est)
        poner("tracking_pct", cfg.get(folder, "tracking_pct", tracking_default(est, jj, editada)))
        for k in CLAVES_SUB_JOB:
            v = valor(k)
            if v is not None:
                poner(k, v)
        _nf = lambda s: re.sub(r"[\s_-]", "", str(s or "")).lower()   # noqa: E731
        for k in ("font", "peso"):
            v = cfg.get(folder, k)
            if v is None:
                continue
            if k in pz:
                if _nf(nuevo.get(k)) != _nf(v):
                    poner(k, v)
            elif not nuevo.get(k):
                poner(k, v)
        ya = [[float(a_), float(b_)] for a_, b_ in (nuevo.get("ocultar_sub") or [])]
        faltan = [[float(a_), float(b_)] for a_, b_ in (cfg.get(folder, "ocultar_sub") or []) if [float(a_), float(b_)] not in ya]
        if faltan:
            poner("ocultar_sub", sorted(ya + faltan))
        if cfg.get(folder, "sub_tamano") and cfg.get(folder, "sub") is None and "sub" in nuevo:
            avisos.append(f"`sub_tamano` de _edicion.json NO actúa: el job trae \"sub\": {nuevo['sub']} y subs.py usa sub_tamano "
                          f"sólo sin `sub` → declarar `sub` en _edicion.json o sacarlo del job")
        # KBOLD
        if es_kbold(nuevo):
            for k in ("karaoke", "karaoke_color"):
                if k in nuevo:
                    del nuevo[k]
            e = str(nuevo.get("estilo"))
            if not nuevo.get("karaoke_caja"):
                avisos.append(f"k-bold (estilo {e}) SIN `karaoke_caja`: sale el color del preset — declararlo en _edicion.json")
            if e not in KBOLD_ESTILOS and "bold" not in e.lower():
                avisos.append(f"`karaoke_caja` con estilo {e}: la caja k-bold es de los estilos 4/5 — "
                              + ("sin karaoke en el preset NO sale la caja (0 KCaja)" if e not in KARAOKE_PRESET
                                 else "con el karaoke de este preset la palabra activa va en color") + " → estilo 4/5")
    for k in sorted(set(jj) | set(nuevo)):
        if k not in nuevo:
            cambios.append((k, jj[k], SACADA, "k-bold: la caja la prende el preset 4/5; false = 0 KCaja, true/color = "
                                                "rojo en karaoke_vs_kbold"))
        elif k not in jj or jj[k] != nuevo[k]:
            cambios.append((k, jj.get(k), nuevo[k], "_edicion.json"))
    return nuevo, cambios, avisos


def sincronizar_sub_job(job, cfg, folder, dry=False):
    """Antes de `subs`: aplica `sync_sub_job` al `edit/job.json` — 1 línea por clave cambiada, backup del job en
    `edit/_viejos/job.antes-sync-sub-<fecha>.json` antes de escribir. Con `-n` (dry) dice qué cambiaría y no escribe.
    Devuelve la lista de cambios."""
    if not job.exists():
        return []
    try:
        jj = json.loads(job.read_text(encoding="utf-8"))
    except Exception as ex:  # noqa: BLE001
        print(f"   !! {folder}: no pude leer {job} para sincronizar el sub ({ex})")
        return []
    nuevo, cambios, avisos = sync_sub_job(jj, cfg, folder, editada=(job.parent / "final.mp4").exists())
    for a in avisos:
        print(f"   ⚠ {folder}: {a}")
    if not cambios:
        return []
    for k, a, d, motivo in cambios:
        print(f"   sub del job: {k} {a!r} → {d if d is SACADA else repr(d)} ({motivo})" + ("   [DRY: no se escribe]" if dry else ""))
    if dry:
        return cambios
    bak = job.parent / "_viejos" / f"job.antes-sync-sub-{time.strftime('%Y%m%d-%H%M%S')}.json"
    try:
        bak.parent.mkdir(parents=True, exist_ok=True)
        bak.write_bytes(job.read_bytes())
    except OSError as ex:
        print(f"   !! {folder}: no pude hacer el backup del job ({ex}) — el job NO se toca")
        return []
    job.write_text(json.dumps(nuevo, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"   (backup del job: {bak})")
    return cambios


def cmds_pieza(paso, tanda, folder, cfg, o, rehacer_job, dry=False):
    """26-10 (H49): envoltorio que RE-APLICA solo lo declarado que se perdía a mano. Sin config → no agrega nada.
    · build → `reaplicar_tras_build.py` (caches viejos + cards_detras si hay cards/cards.json + inserts_detras si hay
      edit/inserts_detras.json (30-10) + zoom_tramos si hay edit/zooms.json)
    · cartel → `iconos_aplicar.py` (si hay edit/iconos_tachados.json; después del cartel, antes de fx)"""
    _ORDEN_CARTEL.pop(folder, None)        # 01-11: la decisión de orden vale sólo para ESTE armado del paso cartel
    cs = _cmds_pieza(paso, tanda, folder, cfg, o, rehacer_job, dry)
    if cs is None:
        return cs
    d = tanda / folder
    # 17-11 (XC consolidación): `zoom_palabra` escribe edit/zooms.json ANTES de reaplicar_tras_build (que lo aplica con zoom_tramos);
    # `letterbox` (1:1, sin degradé, variante que rota) va ÚLTIMO, sobre el build ya re-aplicado. Sin las claves: [] (golden igual).
    zp, lb = [], []
    if paso == "build":
        try:
            _p = _xc.pc(cfg, folder)
            zp, lb = _xc.zoom_palabra(d / "edit", _p), _xc.letterbox(d / "edit", _p, folder)
        except _xc.ErrorClave as ex:
            print(f"   !! {folder}: {ex}")
            return None
    if paso == "build" and ((d / "cards" / "cards.json").exists() or (d / "edit" / "zooms.json").exists()
                            or (d / "edit" / "inserts_detras.json").exists() or zp):
        cs = list(cs) + zp + [py(EDIC / "scripts" / "componer" / "reaplicar_tras_build.py", str(tanda), folder)]
    if lb:
        cs = list(cs) + lb
    if paso == "cartel" and (d / "edit" / "iconos_tachados.json").exists():
        cs = list(cs) + [py(EDIC / "scripts" / "componer" / "iconos_aplicar.py", str(tanda), folder)]
    # 01-11 15:1x (DEFAULT: «primero cartel, luego subs»): en el orden NUEVO el sub se quema AL FINAL del paso, encima de cartel +
    # rótulos + íconos (la cadena partió de la base sin subs: `_cmds_pieza`). Sólo si `_cmds_pieza` decidió el orden nuevo, que
    # exige cartel o rótulos: los íconos SOLOS parten de final.mp4 (ya con el sub) y re-quemarlo sería un sub doble.
    dec = _ORDEN_CARTEL.pop(folder, None) if paso == "cartel" else None
    if dec and dec["orden"] == "nuevo" and cs:
        cs = list(cs) + [py(EDIC / "scripts" / "componer" / "sub_encima_cartel.py", str(tanda), folder)]
    return cs


# 01-11 15:1x: la decisión del orden de capas que tomó `_cmds_pieza("cartel")`, para que `cmds_pieza` cierre el paso con ella
_ORDEN_CARTEL = {}


def sub_encima(cfg, folder, edit=None):
    """01-11 15:1x: ¿sub ENCIMA del cartel? = `sub_encima_cartel.activo` (DEFAULT encendido; sólo `false` explícito lo apaga). Con
    `edit`, el orden EFECTIVO (pieza entregada en el orden viejo, Remotion…)."""
    sys.path.insert(0, str(EDIC / "scripts" / "componer"))
    import sub_encima_cartel as _SEC
    return _SEC.activo(cfg_orden(cfg, folder), edit)


def cfg_orden(cfg, folder):
    """Lo que `sub_encima_cartel.decidir` lee de la config resuelta (pieza > `_default`)."""
    return {k: v for k in ("sub_encima_cartel", "estilo", "motor") if (v := cfg.get(folder, k)) is not None}


def base_cartel(cfg, folder, edit):
    """De qué parte la cadena de rótulos + carteles y en qué ORDEN de capas (`sub_encima_cartel.decidir`, única fuente):
    orden «nuevo» → la base SIN subtítulos que quema subs.py (el sub se re-quema encima al final del paso); «viejo» → `final.mp4`.
    Devuelve (Path, dec) — dec = {orden, motivo, rojo, explicito, entregada}."""
    sys.path.insert(0, str(EDIC / "scripts" / "componer"))
    import sub_encima_cartel as _SEC
    dec = _SEC.decidir(cfg_orden(cfg, folder), edit)
    if dec["orden"] == _SEC.NUEVO and not dec["rojo"]:
        return _SEC.base_sin_subs(edit), dec
    return edit / "final.mp4", dec


def _cmds_pieza(paso, tanda, folder, cfg, o, rehacer_job, dry=False):
    d = tanda / folder
    edit = d / "edit"
    job = edit / "job.json"
    pieza = cfg.pieza_nombre(folder)
    final_dir = dir_entrega(cfg, folder)
    sb = storyboard_de(d)

    # ⭐ VO SOBRE B-ROLL EN LA MISMA RUTA (01-10, OK de Leandro; R68-ad2 costó 6 corridas encadenadas a mano):
    # con `storyboard.json` en la pieza, `python editar.py <T> <p>` hace job mínimo → (transcribe la VO si
    # falta) → build_av → aire_bloques --vo → subs (+ `sub_zonas`) → rótulos + cartel → fx → cierre.
    if sb and paso == "job":
        if job.exists():
            print(f"   – {folder}: job.json ya existe (VO sobre b-roll) — no se pisa")
        elif not dry:
            edit.mkdir(parents=True, exist_ok=True)
            try:   # ✅ 04-10 (R68-ad4): sin `music` el job rompía `cortes_al_compas` (KeyError) en qa_final
                _mus = json.loads(sb.read_text(encoding="utf-8")).get("music")
            except Exception:  # noqa: BLE001
                _mus = None
            _sf = silueta_normal(cfg.get(folder, "silueta_fuerza"), folder)
            job.write_text(json.dumps({
                "_comentario": f"{tanda.name}-{folder} — VO sobre b-roll. Este job SÓLO alimenta subs.py; av_nosubs.mp4 "
                               "+ timeline.json los escribe build_av.py con el storyboard.json de la pieza. `music` "
                               "va sólo para cortes_al_compas (subs.py no la usa; la mezcla es de build_av).",
                "estilo": str(cfg.get(folder, "estilo", "montserrat2")),
                # 22-10 noche: `mv` sólo si _edicion.json lo declara (sin altura medida/declarada = ROJO en subs.py)
                **({"mv": cfg.get(folder, "mv")} if cfg.get(folder, "mv") is not None else {}),
                "proper": ["mentra"], "concepts": ["tinnitus"], "shadow_style": "silueta",
                # `"silueta_fuerza"` en _edicion.json: lo que pide `qa_contraste_render` en rojo (escala 0-1)
                **({"silueta_fuerza": _sf} if _sf else {}),
                **({"music": _mus} if _mus else {}),
                "fix": {}},
                ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"   + {folder}: job.json mínimo creado (VO sobre b-roll: estilo y mv de _edicion.json)")
        return []
    if sb and paso == "anclar":
        print(f"   – {folder}: VO sobre b-roll — no hay takes que anclar")
        return []
    if sb and paso == "build":
        cs = []
        try:
            audio = json.loads(sb.read_text(encoding="utf-8"))["audio"]
        except Exception as ex:  # noqa: BLE001
            print(f"   !! {folder}: no pude leer `audio` de {sb} ({ex})")
            return None
        if not (edit / "transcripts" / (Path(audio).stem + ".json")).exists():
            cs.append(py(EDIC / "scripts" / "audio" / "transcribir_vo.py", str(d), audio))
        return cs + [py(SKILL.parent / "ugc-broll-ad" / "build_av.py", str(sb)) + o.get("build", [])]
    if sb and paso == "qa_build":
        # qa_cortes y qa_orden_bloques miden TAKES (no hay): acá el control es la pausa de la voz, una por una.
        cs = [py(EDIC / "scripts" / "verificar" / "aire_bloques.py", str(tanda), folder, "--vo") + o.get("qa_build", []),
              # 04-10: ¿el motor recortó VOZ? (sílabas bajas tomadas por silencio; R68-ad3/ad4 con todo verde)
              py(EDIC / "scripts" / "verificar" / "voz_recortada.py", str(tanda), folder)]
        g = cfg.get(folder, "guion") or cfg.get("_default", "guion")
        n = cfg.get(folder, "n") or num_de(folder)
        if g and n is not None:
            cs.append(py(EDIC / "qa_subs_guion.py", str(tanda), str(ruta(g, EDIC)), str(n)))
        return cs

    if paso == "job":
        g = cfg.get(folder, "guion") or cfg.get("_default", "guion")
        if not g:
            print(f"   – {folder}: sin `guion` en _edicion.json — job se saltea")
            return []
        if job.exists() and not rehacer_job:
            # ⛔ Re-correr armar_job PISA el job y BORRA los tails, el fix dict,
            # keep_internal y el b-roll ([[armar-job-pisa-el-job-entero]]).
            print(f"   – {folder}: job.json ya existe — NO se pisa. `--rehacer-job` si es a propósito.")
            return []
        n = cfg.get(folder, "n") or num_de(folder)
        if n is None:
            print(f"   !! {folder}: no pude deducir el número de pieza — poné \"n\" en _edicion.json")
            return None
        c = py(EDIC / "armar_job.py", str(d), str(ruta(g, EDIC)), str(n))
        if cfg.karaoke(folder):
            c.append("--karaoke")
        for flag, clave in (("--mv", "mv"), ("--music", "music"), ("--estilo", "estilo")):
            v = cfg.get(folder, clave)
            if v is not None and not (clave == "estilo" and v in (UGC_DINAMICO, ROBLES)):   # no son estilos de subs.py
                c += [flag, str(v)]
        return [c + o.get("job", [])]

    if paso == "anclar":
        # Toma el directorio de la PIEZA (no el de la tanda) y necesita el job ya armado:
        # lee el `g` de cada take para corregir el transcript contra el guión.
        if not job.exists():
            print(f"   !! {folder}: falta {job} — `anclar` va DESPUÉS de `job`")
            return None
        return [py(SKILL / "scripts" / "anclar_bloques.py", str(d))]

    if paso == "build":
        if not job.exists():
            print(f"   !! {folder}: falta {job} — corré el paso `job` primero")
            return None
        cs = [py(SKILL / "build.py", str(job)) + o.get("build", [])]
        # ⛔ FV4 tras cada build (08-10, R4-ANG «single»: el build re-mezcla el spine CRUDO y `--desde build` dejaba la
        # voz sin aislar; los agentes re-corrían `voz_fv4_en_base.py` a mano). FOUNDER = siempre (regla del 30-09);
        # otra tanda, sólo con `"fv4": true`. Va ANTES del split: `split_aroll` conserva el audio de av_nosubs.
        _fv4 = cfg.get(folder, "fv4", None)
        if _fv4 is None:
            _fv4 = "FOUNDER" in str(tanda).upper()
        # ⭐ `"verdes_auto": true` (08-10, default APAGADO): el build re-compone SOLO pantallas verdes (marco_pip) + split
        # (`recomponer_verdes.py`, receta de R4-JOACO). marco_pip mezcla la voz de spine.wav (no la FV4) → FV4 va DESPUÉS.
        # ✅ 08-10 (probado JOACO ad5 centrado + ad6 esquina, cierre verde y duración igual): PRENDIDO por default en
        # FOUNDER cuando hay `compose.json` y NO hay `_broll_extra.json` (ese caso no lo cubre → sigue verdes_tras_build).
        _va = cfg.get(folder, "verdes_auto", None)
        if _va is None:
            _va = ("FOUNDER" in str(tanda).upper() and (edit / "compose.json").exists()
                   and not (edit / "_broll_extra.json").exists())
        if _va:
            cs.append(py(EDIC / "scripts" / "componer" / "recomponer_verdes.py", str(tanda), folder))
            if _fv4:
                cs.append(py(EDIC / "scripts" / "audio" / "voz_fv4_en_base.py", str(tanda), folder))
            return cs
        if _fv4:
            cs.append(py(EDIC / "scripts" / "audio" / "voz_fv4_en_base.py", str(tanda), folder))
        # ⭐ PANTALLA DIVIDIDA como paso del build (01-10, OK de Leandro): con `edit/split.json`, cada rebuild
        # vuelve a componer el split/full/placas y a parchear el job (`mv_zonas`, `cortes_forzados`); antes un
        # `--desde build` lo perdía y había que acordarse de re-correr `split_aroll.py` a mano.
        # ⛔ SÓLO el split.json de `split_aroll` (planos con `modo`): las piezas FOUNDER tienen OTRO `split.json`
        # (el de `split_founder.py`, sin `modo`) y ahí este paso NO corre (02-10: lo marcó el agente de quitar_tramo).
        if (edit / "split.json").exists():
            try:
                _pl = json.loads((edit / "split.json").read_text(encoding="utf-8")).get("planos") or []
            except Exception:  # noqa: BLE001
                _pl = []
            # Se decide por el FORMATO, no por el proyecto: R3-GOTAS ad1 (FOUNDER) usa split_aroll a propósito.
            if _pl and all("modo" in p for p in _pl):
                cs.append(py(EDIC / "scripts" / "componer" / "split_aroll.py", str(edit), "--job"))
        # ⛔ 07-10 (R4-MADRE ad5/ad6): un re-build BORRA las pantallas verdes compuestas aparte (compose.json /
        # _broll_extra fondo-esquina) y se entregó sin ellas. Este paso FRENA con la receta para re-aplicarlas.
        cs.append(py(EDIC / "scripts" / "verificar" / "verdes_tras_build.py", str(tanda), folder))
        return cs

    # 12-11 (H74 ad2 `!! no existe master.ass` en subs_vs_guion; R70/R71 con `_cierre_*` ACEPTADO a mano): pieza SIN VOZ
    # (slideshow / text-stack mudo, `cfg.sin_voz` = comun/tipo_pieza) → no hay takes, bloques hablados ni subtítulo: qa_build
    # (qa_cortes/orden/subs_guion/aire) y qa_subs (contraste del SUB + subs_vs_guion) NO APLICAN; el cierre los reusa de acá.
    if paso in ("qa_build", "qa_subs") and cfg.sin_voz(folder):
        print(f"   – {folder}: pieza SIN VOZ (`sin_voz`) — {paso} no aplica (sin takes, bloques hablados ni master.ass)")
        return []

    if paso == "qa_build":
        # ⛔ Los TRES no se saltean: los tres se arreglan con un re-build, y correrlos
        # después de entregar obliga a rehacer subs, cartel y fx (RUNBOOK, encabezado).
        cs = [py(EDIC / "qa_cortes.py", str(tanda), folder) + o.get("qa_build", [])]
        # 30-09 (FOUNDER R2-GON ad2/ad3/ad6 «…con gotas.», «la re—», «esta no—» con todo verde; ad7 con 4 de 6
        # takes): grabación real cortada en tomas → la última palabra de cada toma entera + N takes = N tomas.
        if (tanda / folder / "_tomas.json").exists():
            cs.append(py(EDIC / "scripts" / "verificar" / "fin_de_toma.py", str(tanda), folder))
            # 16-10 (LOTAPA ad1/03 «…s, afloja», H40 ad3/01 sin «Con»): el gemelo de `fin_de_toma` para el INICIO de cada toma
            # (Whisper sobre el clip cortado + volumen del arranque); rojo = frena igual que `fin_de_toma`.
            cs.append(py(EDIC / "scripts" / "verificar" / "inicio_de_toma.py", str(tanda), folder))
            # 01-10 (C1, OK de Leandro): frase repetida dentro de una toma → queda el ÚLTIMO intento. Rojo sólo por
            # lo que el `removed`/`start` del job todavía no saca (R2-GON ad5: se dejó el intento cortado).
            cs.append(py(EDIC / "scripts" / "verificar" / "intentos_repetidos.py", str(tanda), folder))
        # LA COSTURA (Leandro 27-09): cabeza justa en ≥80 % + hueco parejo 100-180 ms, sobre el
        # spine. Sólo a-roll (`build.py`): el VO sobre b-roll (`build_av`) no tiene costuras de clip.
        try:
            _tipo = json.loads(job.read_text(encoding="utf-8")).get("type") if job.exists() else None
        except Exception:
            _tipo = None
        if _tipo == "aroll":
            cs.append(py(EDIC / "scripts" / "verificar" / "aire_bloques.py", str(tanda), folder))
        g = cfg.get(folder, "guion") or cfg.get("_default", "guion")
        if g:
            gp = str(ruta(g, EDIC))
            n = cfg.get(folder, "n") or num_de(folder)
            dec_orden = cierre_declarado(cfg, folder, "orden")
            if dec_orden:
                # ⛔ 12-10: `_cierre_orden` (p. ej. clip partido en dos tomas) ya lo declara el cierre; el paso no corta antes
                print(f"   – qa_orden_bloques declarado en _edicion.json (_cierre_orden): «{dec_orden[:110]}» — se saltea")
            else:
                cs.append(py(EDIC / "qa_orden_bloques.py", str(tanda), gp, folder))
            if n is not None:
                cs.append(py(EDIC / "qa_subs_guion.py", str(tanda), gp, str(n)))
        else:
            print("   – sin `guion`: corre qa_cortes solo (faltan orden_bloques y subs_guion)")
        return cs

    if paso == "qa_subs":
        est = str(cfg.get(folder, "estilo", "montserrat2"))
        if est == UGC_DINAMICO:
            # (29-09) el gate ya recorta los presets a su ventana y, con presets, mide el estilo `presets`: la
            # escalera del HALO (sub + presets) desde abajo, el primero que pasa el umbral + uno (Leandro: «en
            # relación al umbral contraste texto-fondo»). Rojo = fijar "silueta_fuerza" en el job y --desde subs.
            cs = [py(EDIC / "qa_contraste_render.py", str(tanda), folder) + o.get("qa_subs", [])]
        elif est == ROBLES:
            # (03-10) el contraste de cada renglón ya lo midió el gate de la CAPA (render_ugc → verificar_render)
            cs = []
        else:
            cs = [py(EDIC / "qa_contraste_render.py", str(tanda), folder, "--estilo", est) + o.get("qa_subs", [])]
        # ⛔ EL SUB CONTRA LOS BLOQUES (Leandro 27-09: «debes verificar par a par transcripción-bloques
        # para los subtítulos»). Mide el `master.ass` QUEMADO contra el texto de cada bloque y CORTA:
        # R66-c5 salió con «Provémentra» y todo en verde porque `qa_subs_guion` (en qa_build) sólo
        # imprime y `qa_final_video` no compara contra el guión. Va antes de `cartel`/`fx`.
        g = cfg.get(folder, "guion") or cfg.get("_default", "guion")
        if g:
            cs.append(py(EDIC / "scripts" / "verificar" / "subs_vs_guion.py", str(tanda), folder,
                         "--guion", str(ruta(g, EDIC))))
        else:
            print("   ⚠ sin `guion` en _edicion.json: subs_vs_guion NO corre — el sub no se compara contra nada")
        return cs

    if paso == "subs":
        if not job.exists():
            print(f"   !! {folder}: falta {job}")
            return None
        # ⛔ 11-11 (H29 diversif.) TODAS las claves de sub de `_edicion.json` → job (`sync_sub_job`: estilo, tamaño, mv, letra,
        # mayus, karaoke/k-bold, revela, sub_entrada/salida, silueta, ocultar_sub…), 1 línea por clave, backup del job.
        # Historia que absorbe: 07-10 estilo (R4-ANG) · 21-10/28-10/11-11 karaoke (H36 ad2, H66/H67, H29 ad3) · 24-10/28-10
        # sub/revela/maxw/font (H61, H63, #71) · 24-10 ocultar_sub (H60 ad5) · 11-11 mv (H72 ad4) · 04-10 silueta (R68 ad4).
        # k-bold NUNCA lleva `karaoke`/`karaoke_color` en el job (false = 0 KCaja en H29 ad1/ad7). Con `-n` sólo dice qué cambiaría.
        sincronizar_sub_job(job, cfg, folder, dry=dry)
        if not dry:
            # (08-10, R4-ANG ad4 «tarea» volvió a pisar la cabeza) `split_aroll --job` REHACE `mv_zonas` en cada build y
            # se perdían las zonas puestas a mano. Las FIJAS van en `_edicion.json` de la pieza: `"mv_zonas":
            # [[t0, t1, mv], …]` y se copian acá; donde se superponen con las del job, mandan ellas.
            reaplicar_mv_zonas(job, cfg, folder, _xc.mv_letterbox(edit, _xc.pc(cfg, folder)))   # 17-11 XC: + sub del letterbox
            ocultar_sub_carteles(job, cfg, folder)     # 22-10 noche: cartel sin fondo / en split = sin sub mientras está
            if ocultar_sub_marcas(job, edit, _xc.pc(cfg, folder)) is None:   # 17-11 XC: tachado/subrayado/contador reemplazan al sub
                return None
        # 12-11 (H74 ad4/ad5, HERRAMIENTA ítem 10): sin altura del sub (ni `mv` ni `mv_zonas`) subs.py da ROJO «sin altura medida»
        # y `mv_cara` pedía un master.ass que sólo sale de subs (huevo-gallina; los editores: `mv` 470 provisorio → subs → mv_cara
        # --ass → sacar el `mv`). Ahora el paso MIDE primero: `mv_cara.py` (con su propia sonda si no hay master.ass) guarda
        # `mv_zonas` en `_edicion.json`, se RE-LEE y se copian al job — como `cartel_auto` en el paso cartel. Rojo/FRENAR → el ROJO
        # de subs.py, como antes. Test: scripts/verificar/test_mv_cara_sonda.py.
        if falta_altura_sub(job, cfg, folder):
            mc = EDIC / "scripts" / "componer" / "mv_cara.py"
            print(f"   {folder}: el sub no tiene altura (`mv`/`mv_zonas`) → se mide con mv_cara.py antes de subs.py")
            if correr(py(mc, str(tanda), folder), dry) != 0:
                print(f"   !! {folder}: mv_cara.py no guardó la altura (FRENAR = sin lugar para el sub, o rojo) — subs.py da su ROJO")
            elif not dry:
                cfg.ed = cfg._leer(tanda / "_edicion.json")
                reaplicar_mv_zonas(job, cfg, folder, _xc.mv_letterbox(edit, _xc.pc(cfg, folder)))
        cs = [py(SKILL / "subs.py", str(job)) + o.get("subs", [])]
        # 17-11 (XC consolidación): `dinamico_script` (textos_renglones --script --aplicar) y `keywords` (keywords_auto) van ANTES
        # del subs.py del paso (sólo motor ASS: Remotion no lee palabras_estilo ni ocultar_sub de textos). Sin las claves: nada.
        try:
            _pre = _xc.antes_de_subs(tanda, folder, edit, _xc.pc(cfg, folder), job, cs[0])
        except _xc.ErrorClave as ex:
            print(f"   !! {folder}: {ex}")
            return None
        if _pre and cfg.get(folder, "estilo") in (UGC_DINAMICO, ROBLES):
            print(f"   ⚠ {folder}: dinamico_script/keywords son del motor ASS (subs.py); con estilo {cfg.get(folder, 'estilo')} NO se corren")
            _pre = []
        cs = _pre + cs
        if cfg.get(folder, "estilo") == UGC_DINAMICO:
            # ⛔ UGC-DINÁMICO (Leandro 28-09): toda la pieza con presets. Antes de quemar, el gate: el job
            # tiene que traer "presets" que cubran y MUESTREN el 100 % de las palabras, sin repetidos
            # seguidos, al cuadro, en el safe zone y sin tocar cabeza/cuello. Rojo = no se quema.
            # ⭐ 02-10 (Leandro: «quisiera que ugc-dinámico sea con REMOTION»): el quemado lo hace Remotion
            # (scripts/remotion/render_ugc.py: mismos renglones + palabra por palabra + PLACAS con gate de
            # lectura); el motor ASS de subs.py queda sólo con `"motor": "ass"` en _edicion.json.
            if (cfg.get(folder, "motor") or "remotion") != "ass":
                cs = [py(EDIC / "scripts" / "remotion" / "render_ugc.py", str(tanda), folder) + o.get("subs", [])]
            cs.insert(0, py(EDIC / "scripts" / "presets" / "ugc_dinamico.py", str(tanda), folder, "--verificar"))
        elif cfg.get(folder, "estilo") == ROBLES:
            # ⭐ 03-10 (Leandro: «con Remotion, sin ugc-dinámico»): subtítulo de lo dicho armado chico/GRANDE/chico
            # como el ejemplo + placas, sin presets ni plan (scripts/remotion/render_ugc.py --robles)
            cs = [py(EDIC / "scripts" / "remotion" / "render_ugc.py", str(tanda), folder, "--robles") + o.get("subs", [])]
        # `"sub_zonas": [[desde, hasta, y], …]` en _edicion.json: el sub cambia de altura en esa ventana (el
        # endcard con textos, un tramo en split) — `subs_zona.py` re-quema; va SIEMPRE después de subs.py.
        for z in (cfg.get(folder, "sub_zonas") or []):
            cs.append(py(EDIC / "scripts" / "componer" / "subs_zona.py", str(edit), *[str(x) for x in z]))
        # 26-10: `"leyenda_legal": {desde, hasta, texto?, x?, y?, sombra?}` → se quema en av_nosubs ANTES de subs (idempotente).
        if cfg.get(folder, "leyenda_legal"):
            cs.insert(0, py(EDIC / "scripts" / "componer" / "leyenda_legal_aplicar.py", str(tanda), folder))
        # ⛔ 18-11 (HERRAMIENTA «sin rojo», H77 ad2: 3 rojos IGUALES de qa_subs «silueta 60 %» hasta escribirla a mano). El
        # contraste se MIDE justo antes del subs.py final, con el job ya tocado por keywords/dinamico_script/leyenda, por el
        # MISMO gate (`qa_contraste_render --aplicar`: sus escaleras, sin quemar final.mp4): lo que pide va a `_edicion.json`
        # + job y el sub sale bien de entrada; verde → sello `_contraste_verde.json` y el qa_subs de después no re-mide. No
        # alcanza / SIN MEDIR → rc 0 y aviso: el rojo lo da qa_subs. Test: scripts/verificar/test_sin_rojo_1811.py contraste.
        est_c = str(cfg.get(folder, "estilo", "montserrat2"))
        if est_c not in (UGC_DINAMICO, ROBLES):
            i_sub = max(i for i, c in enumerate(cs) if any(Path(str(x)).name == "subs.py" for x in c))
            cs.insert(i_sub, py(EDIC / "qa_contraste_render.py", str(tanda), folder, "--estilo", est_c, "--aplicar"))
        return cs

    if paso == "cartel":
        # (04-10) `"cartel_auto": true` en la pieza → ANTES del cartel, `scripts/componer/cartel_auto.py <T> <p>
        # --aplicar` (escribe el cartel de la pieza); después se RE-LEE `_edicion.json` para tomar lo que dejó.
        if cfg.ed.get(folder, {}).get("cartel_auto"):
            ca = EDIC / "scripts" / "componer" / "cartel_auto.py"
            if not ca.exists():
                print(f"   ⚠ {folder}: \"cartel_auto\": true pero no existe {ca} — sigue con el cartel declarado")
            elif dry:
                print(f"   $ {linea(py(ca, str(tanda), folder, '--aplicar'))}   [DRY]")
            else:
                if correr(py(ca, str(tanda), folder, "--aplicar"), dry) != 0:
                    print(f"   !! {folder}: cartel_auto.py en rojo — no se pone un cartel que no se armó")
                    return None
                cfg.ed = cfg._leer(tanda / "_edicion.json")
        # 17-11 (XC consolidación): `dinamico_script` reescribió `cartel` en el paso subs (textos_renglones --aplicar) → se RE-LEE.
        if _xc.pc(cfg, folder).get("dinamico_script"):
            cfg.ed = cfg._leer(tanda / "_edicion.json")
        txt = cfg.get(folder, "cartel")
        try:
            _ent = _xc.entrada_cartel(cfg, folder)                    # `cartel_entrada`: la entrada del cartel (rota entre piezas)
            _chat = _xc.items_chat(edit, _xc.pc(cfg, folder))         # `cartel_chat`: burbujas (INSERT de mensaje) al final
        except _xc.ErrorClave as ex:
            print(f"   !! {folder}: {ex}")
            return None
        # 18-11 (HERRAMIENTA «sin rojo», H77 ad1/ad4: 3 rc=2 de texto_pantalla «--hasta HOOK_FIN»): `<SECCIÓN>_INI|_FIN` en las
        # opts se resuelven con el armado (`scripts/comun/marcadores_tiempo.py`); lo que no se puede FRENA ACÁ, antes de texto_pantalla.
        from comun import marcadores_tiempo as _MT
        _ops = ([str(c.get("opts", "")) for c in txt] if isinstance(txt, list) else [str(cfg.get(folder, "cartel_opts", ""))]) if txt else []
        _falt = [f for s in _ops for f in _MT.resolver(s, edit)[1]]
        if _falt:
            print(f"   !! {folder}: marcador de tiempo sin resolver en el cartel → {'; '.join(_falt)}. "
                  f"Poné los segundos en `_edicion.json` o corré antes el build (`--desde build`)")
            return None
        _op = lambda s: _MT.resolver(str(s), edit)[0].split()   # noqa: E731
        # ⭐ 01-11 15:1x (Leandro: «primero cartel, luego subs» = DEFAULT; nació en H66-R4 ad2): orden NUEVO → la cadena parte de
        # la base SIN subtítulos y `cmds_pieza` cierra el paso con `sub_encima_cartel.py` (master.ass encima). Orden VIEJO (`false`
        # explícito, Remotion, pieza entregada así…) → `base` = final.mp4 como siempre. La decisión SE DICE en el log y queda en la
        # marca ANTES de la cadena (un corte a mitad no cambia el orden de la pieza).
        base = edit / "final.mp4"
        if txt or cfg.get(folder, "rotulos") or _chat:
            base, dec = base_cartel(cfg, folder, edit)
            if dec["rojo"]:
                print(f"   !! {folder}: `\"sub_encima_cartel\": true` NO SOPORTADO — {dec['motivo']}")
                return None
            sys.path.insert(0, str(EDIC / "scripts" / "componer"))
            import sub_encima_cartel as _SEC
            print(f"   {folder}: {_SEC.texto_orden(dec)}")
            if dec["orden"] == _SEC.NUEVO:
                print(f"   sub encima del cartel: el cartel se dibuja sobre {base.name}; el sub se quema encima al final del paso")
            if not dry:
                _SEC.fijar_orden(edit, dec["orden"])
            _ORDEN_CARTEL[folder] = dec
        # `"rotulos": [{"texto": "DÍA 0", "desde": 0, "hasta": 1.2, "y": 232, "fs": 72}, …]` (rótulo blanco sin
        # caja, `rotulo_dia.py`): se encadenan ANTES del cartel, partiendo de final.mp4 (o de `base`); el último eslabón
        # escribe final_txt.mp4, que es lo que toma fx. Así `final.mp4` queda sólo con subtítulos.
        rot = cfg.get(folder, "rotulos") or []
        if rot:
            cmds, cur = [], base
            for i, r in enumerate(rot):
                ultimo = (i == len(rot) - 1) and not txt
                dst = edit / ("final_txt.mp4" if ultimo else f"final_rot_{i + 1}.mp4")
                cmds.append(py(EDIC / "scripts" / "componer" / "rotulo_dia.py", r["texto"], "--fs", str(r.get("fs", 96)),
                               "--y", str(r["y"]), "--video", str(cur), "--desde", str(r["desde"]),
                               "--hasta", str(r["hasta"]), "--out-video", str(dst)))
                cur = dst
            if not txt:
                return _xc_chat(cmds, edit, _chat, dry, base)
            if isinstance(txt, list):
                print(f"   !! {folder}: `rotulos` + lista de carteles no está soportado — un solo cartel o ninguno")
                return None
            extra = _op(cfg.get(folder, "cartel_opts", "--banda arriba"))
            return _xc_chat(cmds + [_xc.con_entrada(py(EDIC / "texto_pantalla.py", txt, "--video", str(cur),
                                                       "--out-video", str(edit / "final_txt.mp4")) + extra + o.get("cartel", []), _ent)],
                            edit, _chat, dry, base)
        if not txt and _chat:
            # 17-11 (XC): sólo burbujas → final_txt.mp4 = la base + burbujas (los renders de texto viejos se apartan, con su sidecar)
            print(f"   {folder}: sin cartel; {len(_chat)} burbuja(s) de cartel_chat sobre {base.name}")
            for f in sorted(edit.glob("final_txt*.mp4")) + sorted(edit.glob("final_rot_*.mp4")) + sorted(edit.glob("final_txt*.json")):
                if dry:
                    print(f"   $ apartar {f.name} (render de texto viejo)   [DRY]")
                else:
                    f.replace(edit / f"_viejo_{f.name}")
            return _xc_chat([], edit, _chat, dry, base)
        if not txt:
            print(f"   – {folder}: sin cartel declarado")
            # ⛔ 15-11 (H77 ad4, Leandro «si la ref no tiene cartel, no le pones cartel»): un final_txt*.mp4 de una
            # corrida ANTERIOR con cartel quedaba vivo y `fx` (y los gates sobre final_txt) lo tomaban → se entregó
            # CON el cartel que se había sacado. Sin cartel ni rótulos, los renders de texto viejos se apartan.
            for f in sorted(edit.glob("final_txt*.mp4")) + sorted(edit.glob("final_rot_*.mp4")):
                if dry:
                    print(f"   $ apartar {f.name} (render de texto viejo)   [DRY]")
                else:
                    f.replace(edit / f"_viejo_{f.name}")
                    print(f"   – {folder}: {f.name} era de una corrida con cartel → apartado como _viejo_{f.name}")
            return []
        src, out = base, edit / "final_txt.mp4"
        if isinstance(txt, list):
            # VARIOS carteles (2026-09-23, R64-c5: hook + CTA como tinn2): lista de
            # {"texto", "opts"} que se encadenan — cada uno parte de la salida del anterior
            # y el último escribe final_txt.mp4, que es lo que toma fx.
            cmds, cur = [], src
            for i, c in enumerate(txt):
                dst = out if i == len(txt) - 1 else edit / f"final_txt_{i + 1}.mp4"
                cm = py(EDIC / "texto_pantalla.py", c["texto"], "--video", str(cur),
                        "--out-video", str(dst)) + _op(c.get("opts", "--banda arriba")) + o.get("cartel", [])
                # 17-11 XC: `cartel_entrada` a los carteles de la pieza; los de dinamico_script (`_por`) traen su apertura propia
                cmds.append(cm if c.get("_por") else _xc.con_entrada(cm, _ent))
                cur = dst
            return _xc_chat(cmds, edit, _chat, dry, base)
        extra = _op(cfg.get(folder, "cartel_opts", "--banda arriba"))
        return _xc_chat([_xc.con_entrada(py(EDIC / "texto_pantalla.py", txt, "--video", str(src),
                                             "--out-video", str(out)) + extra + o.get("cartel", []), _ent)], edit, _chat, dry, base)

    if paso == "fx":
        # ⚠ Si la pieza lleva cartel, el fx parte de final_txt.mp4: partir del archivo
        # equivocado entrega la pieza SIN el cartel y nada avisa (RUNBOOK PASO 6).
        txt_mp4 = edit / "final_txt.mp4"
        # 15-11 (H77 ad1/ad4): final_txt.mp4 sólo si la pieza DECLARA cartel o rótulos; uno viejo de una corrida
        # anterior (cartel ya sacado, `--desde fx` saltea el paso cartel) entregaba el cartel que se había sacado.
        lleva_texto = bool(cfg.get(folder, "cartel") or cfg.get(folder, "rotulos") or cfg.get(folder, "cartel_chat"))
        src = txt_mp4 if (lleva_texto and txt_mp4.exists()) else edit / "final.mp4"
        if txt_mp4.exists() and not lleva_texto:
            print(f"   – {folder}: final_txt.mp4 viejo (la pieza no declara cartel ni rótulos) → fx parte de final.mp4")
        out, faltan, _ = entregable(tanda, folder, cfg)
        if faltan:
            print(f"   ⛔ RÉPLICA SIN TODO EL MATERIAL → PROVISORIO, NO va a FINAL CLAUDE: {out}")
            for x in faltan:
                print(f"      - falta: {x}")
            if (final_dir / f"{tanda.name}-{pieza}.mp4").exists():
                print(f"      (hay una versión anterior en {final_dir}: queda como está; decidir con Leandro)")
        if pieza == folder:
            print(f"   ⚠ {folder} no tiene nombre de pieza en _mapa.json/_edicion.json:")
            print(f"     el entregable saldría «{out.name}». Declará \"pieza\" si va con otro nombre.")
        if cfg.get(folder, "cartel") and not txt_mp4.exists():
            print(f"   ⚠ {folder} declara cartel pero no existe final_txt.mp4 — saldría SIN el cartel")
        # ⛔ Sin los cortes, fx_pass no pone ninguna luz y sale en rojo: la luz es LA
        # transición de corte y el build ya no pone ninguna.
        tl = ["--cuts-from-timeline", str(edit / "timeline.json")] if (edit / "timeline.json").exists() else []
        # fx_pass no crea el directorio de salida: ffmpeg muere con «No such file or directory»
        # y el traceback tapa la causa. En la ruta normal `FINAL CLAUDE` ya existe y no se ve.
        if not dry:
            final_dir.mkdir(parents=True, exist_ok=True)
        # 20-10 (Leandro: «NUNCA luz en los videos»; reglas/TRANSICIONES-RITMO-SONIDO.md § Luz: dónde va): sin `fx` explícito, la
        # pieza NUEVA sale `--every 0 --solo-apertura` y la YA EDITADA antes del 20-10 18:50 conserva `--every 1 --solo-apertura`
        # (criterio y marcador en scripts/comun/fx_default.py). La luz del SALTO DE PLANO dentro de la voz la pone fx_pass igual.
        if not dry:
            _fxd.fijar_marcador(edit, out)
        extra = str(cfg.get(folder, "fx", None) or _fxd.fx_por_defecto(edit, out)).split()
        if tl and _fxd.saltos_activos(edit, out):
            extra.append("--saltos-luz")      # excepción (a): luz en cada salto de plano dentro de la voz, aunque el fx diga --every 0
        # 24-10 (§26): la APERTURA por pieza (`_edicion.json[<p>].apertura` / `arranque_formato`) -> flags; sin la clave, nada cambia.
        _ap, _ap_av = _apf.flags_apertura(cfg.get(folder, "apertura", None), cfg.get(folder, "arranque_formato", None))
        if _ap_av:
            print(f"   ⚠ {_ap_av}")
        extra = extra + _ap          # argparse: el último --apertura gana
        # 17-11 (Leandro, MUESTRA P5b «arreglá el defecto»): apertura «enfoque» → el TEXTO nítido desde el cuadro 0: fx_pass
        # desenfoca sólo la base SIN subs/cartel (av_nosubs.mp4) y pega el texto encima. Sin la base, avisa y desenfoca todo.
        if "enfoque" in (extra + o.get("fx", [])) and (edit / "av_nosubs.mp4").exists():
            extra = extra + ["--base-sin-texto", str(edit / "av_nosubs.mp4")]
        cs = [py(SKILL / "scripts" / "fx_pass.py", str(src), str(out)) + tl + extra + o.get("fx", [])]
        # 17-11 (XC consolidación): stickers/chips/collage/tachado/subrayado/contador → sus .mov ANTES de fx_pass (miden sobre `src`,
        # el video que entra a fx); `post_fx --sincronizar-overlays` los deja como overlay_card y `--aplicar` los pega al final.
        _p = _xc.pc(cfg, folder)
        try:
            cs = _xc.overlays(tanda, folder, edit, _p, src) + cs
        except _xc.ErrorClave as ex:
            print(f"   !! {folder}: {ex}")
            return None
        # 15-10 (H35 ad2: el re-render por fx borró la card del comentario REAL y ningún gate lo vio): si la pieza declara
        # `<pieza>/cards/cards.json`, las cards se aplican SIEMPRE acá, sobre el entregable recién hecho (antes del audio de
        # sonido_broll, que sólo toca audio). Gate: `cards_presentes` en el cierre.
        cards_js = edit.parent / "cards" / "cards.json"
        if cards_js.exists():
            cs.append(py(EDIC / "scripts" / "componer" / "cards_escalonadas.py", str(out), str(cards_js), "--directo"))
        # (Leandro 08-10) tinnitus 4000 Hz en el 1.er clip del pitido + ambiente sutilísimo (el audio propio de UN b-roll
        # entre 0:12 y 0:20). Va DENTRO de fx para que toda corrida que rehace el entregable (`--hasta fx`) lo vuelva a
        # poner. `"sonido_broll": false` lo apaga; un dict pasa parámetros ({"tinnitus_db": 12, "ambiente_db": 26,
        # "ventana": [12, 20], "tinnitus": true, "ambiente": true}).
        sb = cfg.get(folder, "sonido_broll", True)
        if sb is not False:
            sb = sb if isinstance(sb, dict) else {}
            arg = ["--tinnitus-db", str(sb.get("tinnitus_db", 12)), "--ambiente-db", str(sb.get("ambiente_db", 26)),
                   "--ventana", *[str(x) for x in sb.get("ventana", [12, 20])]]
            # (Leandro 12-10: «que ningún video tenga sonido de tinnitus») APAGADO por defecto; sólo con "tinnitus": true.
            arg += [] if sb.get("tinnitus") is True else ["--sin-tinnitus"]
            arg += ["--sin-ambiente"] if sb.get("ambiente") is False else []
            cs.append(py(EDIC / "scripts" / "componer" / "sonido_broll.py", str(edit.parent), str(out)) + arg)
        # 24-10 (§ G, MAPA-PASOS-FUERA-DE-RUTA): los pasos que los editores corrían a mano DESPUÉS de fx (insert_recuadro, insert_oido,
        # tono de tinnitus) se declaran en `_edicion.json[<pieza>].post_fx` (scripts/componer/post_fx.py --agregar …) y se repiten
        # acá, siempre al final: un `--desde subs|cartel|fx` ya no los borra. Sin la clave NO se agrega nada (neutro). Gate: `presencia_capas`.
        if _xc.hay_overlays(_p) or _xc.con_origen(cfg.get(folder, "post_fx")):
            cs.append(py(EDIC / "scripts" / "componer" / "post_fx.py", str(tanda), folder, "--sincronizar-overlays"))
        if cfg.get(folder, "post_fx") or _xc.hay_overlays(_p):
            cs.append(py(EDIC / "scripts" / "componer" / "post_fx.py", str(tanda), folder, "--aplicar", "--out", str(out)))
        # 01-11 (H66 R4 ad2): FOUNDER (hay edit/spine_fv4.wav) → `final_sinmusica` TAMBIÉN acá, último (remux de segundos,
        # idempotente; el `cierre` lo vuelve a correr y queda «al día»). Con `--hasta fx` el cierre no corre: el remux quedaba más
        # viejo que el entregable y `hook_mas_cuerpo.py` frenaba («final_sinmusica MÁS VIEJO»).
        if (edit / "spine_fv4.wav").exists():
            cs.append(py(EDIC / "scripts" / "componer" / "final_sinmusica.py", str(tanda), folder, "--out", str(out)))
        return cs

    if paso == "qa_final":
        out, _, _ = entregable(tanda, folder, cfg)
        if not out.exists():
            print(f"   !! no existe el entregable {out} — corré `fx` antes")
            return None
        cs = [py(WATCH / "qa_final_video.py", str(out))]
        if cfg.sin_voz(folder):   # 12-11: Whisper sobre la música sola alucina («amara.org», «suscríbete»: R70 ad3/ad6, R71 ad4)
            print(f"   – {folder}: pieza SIN VOZ — qa_final_video (Corte audible/relleno/duplicadas) no aplica")
            cs = []
        av = edit / "av_nosubs.mp4"
        if av.exists():
            cs.append(py(WATCH / "qa_caption_face.py", str(edit / "final.mp4"), str(av)))
        # 02-11 (F0, OK Leandro): cortes_al_compas SALIÓ de qa_final y del cierre; queda suelto:
        # python scripts/musica/cortes_al_compas.py <T> <pieza> [--ajustar]
        return cs

    if paso == "cierre":
        # ⛔ UN comando, no los controles uno por uno (auditoría 27-09: 29-38 pasos sueltos por
        # pieza ≈10 M tokens). `cierre_pieza.py` REUSA estas mismas invocaciones (qa_build/qa_subs/
        # qa_final de acá arriba) + freeze/cuadro_intruso/capa_vs_persona/sub_vs_cabeza_pip, y
        # muestra sólo lo rojo. Necesita el entregable ya puesto por `fx`.
        out, _, ref = entregable(tanda, folder, cfg)
        if not out.exists():
            print(f"   !! no existe el entregable {out} — corré `fx` antes de `cierre`")
            return None
        # 24-10 (G fase 2): final_sinmusica ANTES del cierre. `presencia_capas` (c) exige que esté al día; si corría DESPUÉS, el 1.er
        # cierre tras cada `fx` daba ROJO («final_sinmusica MÁS VIEJO») y la cadena se paraba antes de regenerarlo (círculo cerrado).
        cs = [py(EDIC / "scripts" / "componer" / "final_sinmusica.py", str(tanda), folder, "--out", str(out))]
        cs.append(py(EDIC / "scripts" / "verificar" / "cierre_pieza.py", str(tanda), folder) + o.get("cierre", []))
        # ⛔ RÉPLICA (03-10): la edición contra SU referencia — cortes/luces, tramos b-roll vs persona sola, largo de
        # b-roll, primer plano, carteles (OCR), altura del subtítulo. ~1-2 min CPU. Rojo = no se entrega; diferencias a
        # propósito → <pieza>/edit/diferencias_declaradas.json.
        if ref:
            cs.append(py(EDIC / "scripts" / "verificar" / "edicion_vs_referencia.py", str(out), str(tanda), ref,
                         "--pieza", folder))
        # 11-10: FOUNDER (hay edit/spine_fv4.wav) → final_sinmusica.mp4 solo (remux, idempotente): corre PRIMERO (arriba, 24-10)
        return cs
    return []


# ─────────────────────────────────────────────────────────── estado

def init_cfg(tanda, cfg, piezas, dry):
    """Escribe un `_edicion.json` esqueleto con las piezas que hay. No pisa uno existente."""
    dst = tanda / "_edicion.json"
    if dst.exists():
        print(f"!! {dst} ya existe — no se pisa. Editalo a mano.")
        return 1
    d = {"_default": {"guion": "guiones/R<NN>-<DIA>/mentra-r<nn>-<dia>-10.md",
                      "estilo": "montserrat2",      # 22-10 noche: sin `mv` (la altura sale de la cara medida)
                      "fx": _fxd.FX_NUEVO}}     # 20-10: sin luces (reglas/TRANSICIONES-RITMO-SONIDO.md § Luz: dónde va)
    for p in piezas:
        e = {"n": num_de(p)}
        nom = cfg.pieza_nombre(p)
        if nom != p:
            e["pieza"] = nom
        e["karaoke"] = cfg.karaoke(p)
        d[p] = e
    txt = json.dumps(d, ensure_ascii=False, indent=2)
    print(f"   -> {dst}\n{txt}")
    if not dry:
        dst.write_text(txt + "\n", encoding="utf-8")
        print("\n   escrito. Ajustá `guion` (y `cartel` donde la pieza lo lleve) antes de correr.")
    return 0


TOPE_COLA = 8000


def aviso_cola(tanda):
    """⛔ LA COLA SE LEE ENTERA EN CADA PASO DE LA SESIÓN (Leandro, 2026-09-25: bajar tokens). R64 había
    llegado a 44 k caracteres de Novedades apiladas. Por encima del tope se avisa: lo que no afecte a
    una tarea pendiente va al final de `_HISTORIAL.md`, y las decisiones se REESCRIBEN, no se apilan."""
    cola = tanda / "_SIGUIENTE-SESION.md"
    if cola.exists():
        n = len(cola.read_text(encoding="utf-8"))
        if n > TOPE_COLA:
            print(f"   ⚠ {cola.name} tiene {n} caracteres (tope {TOPE_COLA}): mover a `_HISTORIAL.md` lo que no "
                  f"afecte a una tarea pendiente y reescribir las decisiones en vez de apilarlas.")


def registro_costo(tanda):
    """REGISTRO del costo de edición (Leandro 04-10: «agenda un registro para la próxima renovada a editar»): la primera
    corrida real de `editar.py` sobre una tanda R<NN> anota el comienzo en `analisis/_costos/registro-edicion.json`;
    al entregar la última pieza, `scripts/analisis/costo_edicion_tanda.py <T> --cerrar` mide agentes + coordinador."""
    # 24-10 (auditoría): antes sólo R<NN> → las H<NN> y FOUNDER-H<NN>-… nunca se registraban. Clave = nombre completo.
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "comun"))
        from tanda_nombre import es_tanda as _es_tanda
    except Exception:  # noqa: BLE001
        _es_tanda = lambda x: bool(re.match(r"^(FOUNDER-)?([RH]\d{2}|R\d{2}-H\d{2})\b", Path(str(x)).name, re.I))  # noqa: E731
    if not _es_tanda(tanda.name):
        return
    reg_p = EDIC / "analisis/_costos/registro-edicion.json"
    clave = re.sub(r"-(CRUDOS|10S)$", "", tanda.name, flags=re.I).upper()  # la carpeta -CRUDOS es la misma tanda
    try:
        reg = json.loads(reg_p.read_text(encoding="utf-8")) if reg_p.exists() else {}
        if reg.get(clave, {}).get("inicio"):
            return
        import datetime
        ahora = datetime.datetime.now().replace(microsecond=0).isoformat(sep=" ")
        reg.setdefault(clave, {})["inicio"] = ahora
        reg_p.parent.mkdir(parents=True, exist_ok=True)
        reg_p.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"   ⏱ registro de costo: {tanda.name} edición desde {ahora} → al entregar la última pieza: "
              f"python scripts/analisis/costo_edicion_tanda.py {tanda.name} --cerrar")
    except Exception as e:  # noqa: BLE001 — el registro nunca frena una edición
        print(f"   ⚠ registro de costo no escrito: {e}")


def estado(tanda, cfg, piezas):
    aviso_cola(tanda)
    print(f"\n=== {tanda.name} · dónde quedó cada pieza\n")
    print(f"  {'folder':10}{'pieza':9}{'clips':>6}{'job':>5}{'av':>4}{'subs':>6}{'entrega':>9}   siguiente")
    for f in piezas:
        d, edit = tanda / f, tanda / f / "edit"
        pieza = cfg.pieza_nombre(f)
        clips = len([x for x in d.rglob("*.mp4") if "edit" not in x.parts])
        # ⛔ Cada capa cuenta sólo si es MÁS NUEVA que la anterior (27-09: R65 ad5-ad7 quedaron con
        # av_nosubs rehecho y final/entrega del día anterior —un agente murió a mitad de rebuild— y el
        # estado decía «listo»). Capa vieja = hay que rehacer desde ahí. El job NO entra en la cadena:
        # un parche de `fix` al job es legítimo sin rebuild (sólo rehace subs; R66-c6 11:09).
        capas = [edit / "job.json", edit / "av_nosubs.mp4", edit / "final.mp4",
                 dir_entrega(cfg, f) / f"{tanda.name}-{pieza}.mp4"]
        ok, prev = [], 0.0
        for i, c in enumerate(capas):
            vale = c.exists() and (not ok or ok[-1]) and c.stat().st_mtime >= prev
            ok.append(vale)
            if c.exists() and i > 0:
                prev = max(prev, c.stat().st_mtime)
        hay = dict(zip(("job", "av", "subs", "ent"), ok))
        sig = ("listo" if hay["ent"] else "fx" if hay["subs"] else "subs" if hay["av"]
               else "build" if hay["job"] else "job")
        t = lambda b: "  ok" if b else "   –"
        print(f"  {f:10}{pieza:9}{clips:>6}{t(hay['job']):>5}{t(hay['av']):>4}"
              f"{t(hay['subs']):>6}{t(hay['ent']):>9}   {sig}")
    print()
    return 0


# ─────────────────────────────────────────────────────────── main

def cierre_declarado(cfg, folder, clave):
    """El texto de `"_cierre_<clave>"` de `_edicion.json` (en la entrada de la pieza o en la raíz/_default) si dice
    «aceptad…» y nombra la pieza; si no, None. Es la MISMA declaración que lee `cierre_pieza.buscar_declarado`."""
    nombre = (cfg.pieza_nombre(folder) or "").lower()
    for d in (cfg.ed.get(folder) if isinstance(cfg.ed.get(folder), dict) else {}, cfg.ed, cfg.ed.get("_default") or {}):
        v = d.get(f"_cierre_{clave}") if isinstance(d, dict) else None
        if isinstance(v, (list, tuple)):
            v = v[0] if v else None
        if isinstance(v, str) and re.search(r"aceptad", v, re.I) and any(
                re.search(rf"\b{re.escape(o)}\b", v.lower()) for o in {folder.lower(), nombre} if o):
            return v
    return None


def _restar_zonas(zonas, fijas):
    """Las `zonas` [[t0, t1, …]] sin los tramos que tapan las `fijas` (pedazos > 0,05 s, redondeados a ms)."""
    quedan = []
    # zona = [t0, t1, mv] o [t0, t1, mv, x] (x = centro X del sub, subs.py; 17-11 XC P2b: antes la 4.ª rompía el desempaque)
    for z in zonas or []:
        a_, b_, resto = z[0], z[1], list(z[2:])
        trozos = [(a_, b_)]
        for f in fijas:
            fa, fb = f[0], f[1]
            trozos = [p for x0, x1 in trozos for p in ((x0, min(x1, fa)), (max(x0, fb), x1)) if p[1] - p[0] > 0.05]
        quedan += [[round(x0, 3), round(x1, 3), *resto] for x0, x1 in trozos]
    return quedan


def reaplicar_mv_zonas(job, cfg, folder, de_claves=()):
    """⛔ 12-10: las `mv_zonas` FIJAS de la pieza (`_edicion.json[<pieza>]["mv_zonas"] = [[t0, t1, mv], …]`) se re-aplican
    al job después de CADA build (que las rehace con split_aroll) y antes de subs. Donde se superponen con las del job
    mandan ellas; las que el job ya trae y no se superponen se CONSERVAN. Se guardan con `--guardar-mv`.
    17-11 (XC, prueba integral H77): `de_claves` = zonas que trae una clave (letterbox: `claves_xc.mv_letterbox`, el sub arriba
    del borde de abajo de la ventana); en SU tramo mandan sobre todo — también sobre las fijas, que mv_cara guarda medidas en cuadro
    completo y cubren la pieza entera (H77 ad1: el sub quedaba sobre la cara). Sin claves: lo de antes, byte-igual."""
    fijas = [[float(x[0]), float(x[1]), *x[2:]] for x in ((cfg.ed.get(folder) or {}).get("mv_zonas") or [])]
    if de_claves:
        fijas = _restar_zonas(fijas, de_claves) + [[float(z[0]), float(z[1]), *z[2:]] for z in de_claves]
    if not fijas or not Path(job).exists():
        return False
    jj = json.loads(Path(job).read_text(encoding="utf-8"))
    quedan = _restar_zonas(jj.get("mv_zonas"), fijas)
    nuevo = sorted(quedan + fijas)
    if nuevo == jj.get("mv_zonas"):
        return False
    print(f"   mv_zonas: {len(fijas)} fija(s) de _edicion.json copiadas al job (mandan sobre las de split_aroll)" if not de_claves else
          f"   mv_zonas: {len(fijas) - len(de_claves)} fija(s) de _edicion.json + {len(de_claves)} del letterbox (sub arriba del borde "
          "de la ventana; manda en su tramo) al job")
    jj["mv_zonas"] = nuevo
    Path(job).write_text(json.dumps(jj, ensure_ascii=False, indent=1), encoding="utf-8")
    return True


def falta_altura_sub(job, cfg, folder):
    """12-11 (H74 ad4/ad5, ítem 10): True = subs.py daría ROJO «sin altura medida»: ni `mv` ni `mv_zonas` en el job ni en
    `_edicion.json` (pieza o `_default`). Sólo el motor ASS (ugc-dinámico/robles queman con Remotion) y piezas con voz."""
    if cfg.sin_voz(folder) or cfg.get(folder, "estilo") in (UGC_DINAMICO, ROBLES):
        return False
    try:
        jj = json.loads(Path(job).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    if jj.get("mv") is not None or jj.get("mv_zonas"):
        return False
    return cfg.get(folder, "mv") is None and not cfg.get(folder, "mv_zonas")


def _margen_ocultar_sub():
    """24-10: (antes del `desde`, después del `hasta`) de la ventana de `ocultar_sub` que agrega un cartel. DECISIÓN de Leandro, no
    código: `scripts/comun/decisiones/post_fx.json` § ocultar_sub_margen (con fuente y fecha). Sin el archivo = ventana exacta (lo viejo)."""
    try:
        m = json.loads((EDIC / "scripts" / "comun" / "decisiones" / "post_fx.json").read_text(encoding="utf-8"))["ocultar_sub_margen"]
        return float(m["antes_s"]), float(m["despues_s"]), str(m.get("antes_modo") or "segundos")
    except Exception as ex:  # noqa: BLE001
        print(f"   ⚠ decisiones/post_fx.json no se pudo leer ({type(ex).__name__}): ocultar_sub con ventana exacta")
        return 0.0, 0.0, "segundos"


MARGEN_OCULTAR_SUB = _margen_ocultar_sub()


def _inicio_oculto(desde, fps=30):
    """28-10 (H66 cuerpo ad1 t=25,867, `cuadro_intruso` ROJO aceptado por Leandro con «el arreglo va al sistema»): dónde se APAGA
    el sub antes de un eventual. El eventual (`texto_pantalla`, `between(t,desde,…)`) aparece en el cuadro k0 = ⌈desde·fps⌉; el sub
    (libass: visible si inicio ≤ t < fin, fin en centésimas) tiene que verse hasta el cuadro k0−1 y no en k0. Fin = la 1.ª
    centésima DESPUÉS del cuadro k0−1 (siempre < k0/fps). Con `desde − 0,07` quedaban 2 cuadros sin ningún texto (parpadeo)."""
    import math
    desde = float(desde)
    # = sub_vs_texto.primer_cuadro: el overlay por fases usa `gte(t,{desde:.3f})` (puede entrar un cuadro antes) → el menor
    k0 = min(math.ceil(desde * fps - 1e-6), math.ceil(round(desde, 3) * fps - 1e-6))
    if k0 <= 0:
        return 0.0
    return math.ceil((k0 - 1) / fps * 100 + 1e-6) / 100
from comun import zonas as _zon  # noqa: E402  F1-b (03-11): UNA lectura por tramo = zonas.sub_oculto (la lista vive en zonas.py)
CARTEL_CON_FONDO = set(_zon.CON_FONDO)   # = sub_vs_texto.CON_FONDO


def ocultar_sub_carteles(job, cfg, folder):
    """22-10 noche: antes de subs, cada cartel de `_edicion.json` que NO va con subtítulo (sin fondo, o en PANTALLA DIVIDIDA `--split`
    con o sin fondo) suma su ventana [--desde, --hasta] a `job.ocultar_sub` (antes se escribía a mano y `sub_vs_texto` daba ROJO).
    Los carteles CON fondo fuera de split siguen yendo con el sub (18-10). No quita ventanas que el job ya trae."""
    cv = cfg.get(folder, "cartel")
    lista = cv if isinstance(cv, list) else ([{"texto": cv, "opts": cfg.get(folder, "cartel_opts") or ""}] if cv else [])
    vent, viejas = [], []
    for c in lista:
        o = str((c or {}).get("opts", "")) if isinstance(c, dict) else ""
        d, h = re.search(r"--desde\s+([\d.]+)", o), re.search(r"--hasta\s+([\d.]+)", o)
        es = re.search(r"--estilo\s+(\S+)", o)
        estilo = c.get("estilo") or (es.group(1) if es else "blanca")
        split = bool(re.search(r"--split\b", o)) or bool(c.get("split"))
        # 22-10 noche (Leandro: «puedes aprovechar a poner el subtítulo mientras está el cartel»): `"con_sub": true` = variante
        # cartel + sub A LA VEZ también sin fondo (el cartel diferenciado del sub por letra/tamaño); en split NO (regla dura)
        if c.get("con_sub") and not split:
            continue
        if d and h and _zon.sub_oculto(estilo, eventual=bool(c.get("eventual")), split=split):
            # 24-10 (Leandro «(2) a = MARGEN», H63-V2 ad1): ventana [desde − 0,07, hasta + 0,05], no la exacta. Con la exacta un sub que
            # arranca JUSTO en `hasta` contaba como sub del tramo y `texto_pantalla` subía el eventual a la cara (texto_vs_cara_final ROJO).
            # 28-10: el INICIO va al cuadro (`_inicio_oculto`, decisiones antes_modo «cuadro»); la ventana vieja de esta misma fórmula
            # se reemplaza (si no, «ya cubre» la dejaba y el parpadeo de 2 cuadros seguía en toda pieza re-editada).
            desde_, hasta_ = float(d.group(1)), float(h.group(1))
            ini = _inicio_oculto(desde_) if MARGEN_OCULTAR_SUB[2] == "cuadro" else round(max(0.0, desde_ - MARGEN_OCULTAR_SUB[0]), 3)
            vent.append([ini, round(hasta_ + MARGEN_OCULTAR_SUB[1], 3)])
            if MARGEN_OCULTAR_SUB[2] == "cuadro":
                viejas.append([round(max(0.0, desde_ - MARGEN_OCULTAR_SUB[0]), 3), round(hasta_ + MARGEN_OCULTAR_SUB[1], 3)])
    if not vent or not Path(job).exists():
        return False
    jj = json.loads(Path(job).read_text(encoding="utf-8"))
    ya0 = [[float(a_), float(b_)] for a_, b_ in (jj.get("ocultar_sub") or [])]
    ya = [w for w in ya0 if not any(abs(w[0] - v[0]) <= 0.002 and abs(w[1] - v[1]) <= 0.002 for v in viejas)]
    faltan = [v for v in vent if not any(a_ <= v[0] + 0.01 and b_ >= v[1] - 0.01 for a_, b_ in ya)]
    if not faltan and ya == ya0:
        return False
    jj["ocultar_sub"] = sorted(ya + faltan)
    print(f"   ocultar_sub: {len(faltan)} cartel(es) sin fondo / en split sin subtítulo mientras están: "
          + ", ".join(f"{a_:g}-{b_:g} s" for a_, b_ in faltan))
    Path(job).write_text(json.dumps(jj, ensure_ascii=False, indent=1), encoding="utf-8")
    return True


def ocultar_sub_marcas(job, edit, p):
    """17-11 (XC consolidación): tachado/subrayado/contador = TEXTO DINÁMICO que REEMPLAZA al sub (una lectura por tramo; el contador
    desde el 17-11, coordinador) → su ventana va a `job.ocultar_sub` con la
    MISMA fórmula de `ocultar_sub_carteles` (`_inicio_oculto` + margen; = marca_texto.ventana_sub). No quita ventanas que el job ya
    trae. → True (escribió) · False (nada) · None (clave inválida: el paso no sigue)."""
    try:
        vent = _xc.ventanas_marca(edit, p, _inicio_oculto, MARGEN_OCULTAR_SUB)
    except _xc.ErrorClave as ex:
        print(f"   !! {Path(edit).parent.name}: {ex}")
        return None
    if not vent or not Path(job).exists():
        return False
    jj = json.loads(Path(job).read_text(encoding="utf-8"))
    ya = [[float(a_), float(b_)] for a_, b_ in (jj.get("ocultar_sub") or [])]
    faltan = [v for v in vent if not any(a_ <= v[0] + 0.01 and b_ >= v[1] - 0.01 for a_, b_ in ya)]
    if not faltan:
        return False
    jj["ocultar_sub"] = sorted(ya + faltan)
    print(f"   ocultar_sub: {len(faltan)} tachado/subrayado/contador (texto dinámico: reemplaza al sub mientras está): "
          + ", ".join(f"{a_:g}-{b_:g} s" for a_, b_ in faltan))
    Path(job).write_text(json.dumps(jj, ensure_ascii=False, indent=1), encoding="utf-8")
    return True


def _xc_chat(cmds, edit, chat, dry, base=None):
    """17-11 (XC consolidación): `cartel_chat` = último eslabón del texto. Con carteles/rótulos, EN SITIO sobre final_txt.mp4 (el
    sidecar final_txt.json del cartel sigue siendo el de ese archivo: lo leen texto_vs_cara_final, cartel_contraste, insert_cerca);
    sin ellos, de la base a final_txt.mp4. La burbuja se coloca con la regla de INSERT (cartel_chat.y_de_burbuja). Sin la clave: cmds."""
    if not chat:
        return cmds
    items = edit / "_cartel_chat.json"
    if not dry:
        items.write_text(json.dumps(chat, ensure_ascii=False, indent=1), encoding="utf-8")
    ft = edit / "final_txt.mp4"
    return list(cmds) + [_xc.cmd_chat(ft if cmds else (base or edit / "final.mp4"), ft, items)]


def guardar_mv_zonas(tanda, folder):
    """`--guardar-mv`: copia las `mv_zonas` del job de la pieza a su entrada de `_edicion.json` (campo `mv_zonas`)."""
    job = tanda / folder / "edit" / "job.json"
    ed = tanda / "_edicion.json"
    if not job.exists() or not ed.exists():
        print(f"!! {folder}: falta job.json o _edicion.json")
        return 2
    zonas = json.loads(job.read_text(encoding="utf-8")).get("mv_zonas") or []
    # 24-10 (B5): escritura atómica y con candado de SÓLO esta entrada (varios editores escriben el mismo _edicion.json)
    from comun import edicion_json as _ej
    _ej.poner(tanda, folder, "mv_zonas", zonas)
    print(f"   {folder}: {len(zonas)} mv_zonas guardadas en _edicion.json (se re-aplican en cada build/subs)")
    return 0


def tomar_candados(tanda, piezas, forzar=False):
    """Candado por PIEZA (07-10): dos sesiones corriendo `editar.py` sobre la misma pieza se pisan los json y los videos
    (R4-MADRE: a las 11:20 otra sesión re-armaba ad3 mientras se lanzaban correcciones). `<pieza>/edit/_EN_USO.lock`
    = «pid hora pasos»; si su dueño sigue vivo y no somos nosotros, NO se corre esa pieza (salida 4). Un candado de un
    proceso muerto se pisa solo. `--forzar-candado` lo ignora (sólo si Leandro lo pide). → [rutas de candados tomados]"""
    from scripts.comun.gpu_lock import _pid_vivo
    tomados, ocupadas = [], []
    padre = os.environ.get("EDITAR_CANDADO_PID", "")   # un editar.py lanzado por un paso de OTRO editar.py hereda
    os.environ.setdefault("EDITAR_CANDADO_PID", str(os.getpid()))
    for p in piezas:
        lk = tanda / p / "edit" / "_EN_USO.lock"
        try:
            dueno = lk.read_text(encoding="utf-8").split()
        except OSError:
            dueno = []
        if dueno and dueno[0] not in (str(os.getpid()), padre) and _pid_vivo(dueno[0]) and not forzar:
            ocupadas.append(f"{p} (pid {dueno[0]}, desde {' '.join(dueno[1:3])})")
            continue
        try:
            lk.parent.mkdir(parents=True, exist_ok=True)
            lk.write_text(f"{os.getpid()} {time.strftime('%d-%m %H:%M:%S')} editar.py", encoding="utf-8")
            tomados.append(lk)
        except OSError:
            pass
    return tomados, ocupadas


def soltar_candados(tomados):
    for lk in tomados:
        try:
            if lk.read_text(encoding="utf-8").split()[0] == str(os.getpid()):
                lk.unlink()
        except (OSError, IndexError):
            pass


DISCO_MIN_GB = 15.0                       # 28-10 (H67 ad1/ad5 cortadas a la mitad por disco lleno, #73)
PASOS_QUE_RENDERIZAN = {"build", "subs", "cartel", "fx"}


def libre_gb(p):
    import shutil
    return shutil.disk_usage(str(p)).free / 1e9


def frenar_por_disco(tanda, sel):
    """28-10 (#73): con < DISCO_MIN_GB libres en el disco del proyecto NO se arranca un paso que renderiza (un render cortado
    a la mitad deja la pieza a medias). -> 2 (y la línea `!!` con el comando para liberar) o 0. `EDITAR_DISCO_MIN_GB` cambia
    el piso; sólo-gates (`--solo cierre`, qa_*) no frenan."""
    if not PASOS_QUE_RENDERIZAN & set(sel):
        return 0
    try:
        piso = float(os.environ.get("EDITAR_DISCO_MIN_GB") or DISCO_MIN_GB)
        libre = libre_gb(tanda)
    except (OSError, ValueError) as e:
        print(f"   ⚠ no pude medir el disco libre ({e}) — se sigue")
        return 0
    if libre < piso:
        print(f"!! DISCO: {libre:.1f} GB libres en {Path(tanda).anchor or tanda} (< {piso:g} GB) — no se renderiza "
              f"({', '.join(p for p in sel if p in PASOS_QUE_RENDERIZAN)}): un render cortado deja la pieza a medias.\n"
              f"   Liberar (en seco, dice qué y cuántos GB): python scripts/sistema/liberar_disco.py --intermedios {Path(tanda).name}")
        return 2
    return 0


# ⛔⛔ 02-11 noche (Leandro, choque D): ningún video llega a editarse sin su letra A del TEXTO DINÁMICO. Antes, una pieza que
# no pasaba por prellenar_edicion.py / ficha_pieza.py salía en silencio con la letra vieja (Poppins ExtraBold; sólo un «~»).
PASOS_CON_TEXTO = {"job", "build", "subs", "cartel", "fx"}     # los que arman/queman lo que lleva texto dinámico


def asignar_letra_a(tanda, piezas, sel, dry=False):
    """Antes de editar: a cada pieza SIN `eventual_a` y SIN `edit/final.mp4` le da su A (misma función que prellenar/ficha:
    `eventual_tipografia.asignar_y_escribir`, sin repetir en TODA la H, determinista) y lo dice en UNA línea. Pieza con
    final.mp4 (editada/entregada) no se toca. Sólo-gates (`--solo cierre`, qa_*) y sin `_edicion.json` → nada.
    Nunca frena la edición: un error es una línea `⚠`. -> {pieza: archivo A asignado}."""
    if not PASOS_CON_TEXTO & set(sel) or not (tanda / "_edicion.json").exists():
        return {}
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "comun"))
        import eventual_tipografia as _ET
        agrega, avisos, _dst = _ET.asignar_y_escribir(tanda, piezas, seco=dry)
    except Exception as e:  # noqa: BLE001
        print(f"   ⚠ letra A del texto dinámico: no se pudo asignar ({type(e).__name__}: {e}) — "
              f"a mano: python scripts/comun/eventual_tipografia.py {tanda.name} --asignar")
        return {}
    for p, (arch, por) in agrega.items():
        print(f"   + {p}: letra A del texto dinámico = {por}"
              + ("  (DRY: no se escribe)" if dry else f" → `eventual_a` en {tanda.name}/_edicion.json"))
    for x in avisos:
        if "ya editada" not in x:          # lo editado/entregado sigue con su letra: no es aviso en cada corrección
            print(f"   ⚠ letra A: {x}")
    return {p: arch for p, (arch, _) in agrega.items()}


def resolver_tanda(tanda_arg):
    """Carpeta de la tanda para `editar.py <T>`: ruta absoluta · cwd/EDIC/Downloads (como siempre) · y, si no, el
    resolvedor único (16-10): `H29` (nueva), `R76` (alias → H29), `R75` (→ R75-H19), `FOUNDER-H35` (→ Downloads/FOUNDER/)."""
    tanda = Path(tanda_arg)
    if not tanda.is_absolute():
        for base in (Path.cwd(), EDIC, Path.home() / "Downloads"):
            if (base / tanda_arg).is_dir():
                return (base / tanda_arg).resolve()
        try:
            sys.path.insert(0, str(EDIC / "scripts" / "comun"))
            import tanda_nombre as _TN
            d = _TN.dl_dir(tanda_arg)
            if _TN.resolver(tanda_arg) and d.is_dir():
                return d.resolve()
        except Exception:
            pass
    return tanda


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0

    tanda_arg, rest = argv[0], argv[1:]
    tanda = resolver_tanda(tanda_arg)
    if not tanda.is_dir():
        print(f"!! no encuentro la tanda «{tanda_arg}»")
        return 2

    # Los flags con valor se comen el token siguiente: si no, «--solo pepe» deja «pepe»
    # como nombre de pieza y el error que sale es el equivocado.
    CON_VALOR = {"--solo", "--desde", "--hasta", "--saltear", "--vueltas", "-o", "--opts"}
    piezas_pedidas, flags, saltar = [], [], False
    for a in rest:
        if saltar:
            saltar = False
            continue
        if a.startswith("-"):
            flags.append(a)
            saltar = a in CON_VALOR
        else:
            piezas_pedidas.append(a)

    def val(f, d=None):
        return rest[rest.index(f) + 1] if f in rest and rest.index(f) + 1 < len(rest) else d

    dry = "-n" in flags or "--dry" in flags
    plan = "--plan" in flags
    solo_estado = "--estado" in flags
    rehacer_job = "--rehacer-job" in flags
    seguir = "--seguir" in flags
    # 11-10: `--sin-etapas` / EDITAR_SIN_ETAPAS=1 apagan los controles del cierre ANTES de cada render (emergencia)
    sin_etapas = "--sin-etapas" in flags or os.environ.get("EDITAR_SIN_ETAPAS") == "1"
    vueltas = int(val("--vueltas", 2))
    global VERBOSE, LOGDIR
    VERBOSE = "--verbose" in flags or "-v" in flags
    LOGDIR = tanda / "_logs"
    if not (dry or plan or solo_estado):
        registro_costo(tanda)

    o = {}
    i = 0
    while i < len(rest):
        if rest[i] in ("-o", "--opts") and i + 1 < len(rest):
            paso, _, extra = rest[i + 1].partition(":")
            o.setdefault(paso, []).extend(extra.replace("=", " ").split())
            i += 2
            continue
        i += 1

    cfg = Cfg(tanda)
    piezas = [p for p in piezas_pedidas if not p.startswith("-")] or piezas_de(tanda)
    # ⛔ 12-10: con pieza(s) pedida(s) se corre SÓLO esa/s (`--seguir` no salta a otras); una pedida que no existe
    # se avisa y corta, nunca se ignora en silencio.
    if piezas_pedidas:
        faltan = [p for p in piezas if not (tanda / p).is_dir()]
        if faltan:
            print(f"!! no existe(n) la(s) pieza(s) pedida(s): {', '.join(faltan)} (en {tanda})")
            return 2
    piezas = [p for p in piezas if (tanda / p).is_dir()]
    if not piezas:
        print(f"!! sin carpetas de pieza en {tanda}")
        return 2

    if "--guardar-mv" in flags:
        return max([guardar_mv_zonas(tanda, p) for p in piezas] or [0])
    if solo_estado:
        return estado(tanda, cfg, piezas)
    if "--init" in flags:
        return init_cfg(tanda, cfg, piezas, dry)

    # qué pasos corren
    norm = lambda s: [ALIAS.get(x, x) for x in s.split(",") if x]
    pedidos = norm(val("--solo", "")) + norm(val("--desde", "")) + norm(val("--hasta", "")) \
        + norm(val("--saltear", ""))
    malos = [p for p in pedidos if p not in PASOS]
    if malos:
        print(f"!! paso desconocido: {', '.join(malos)}\n   válidos: {', '.join(PASOS)}")
        return 2

    sel = PASOS[:]
    if val("--solo"):
        sel = [p for p in PASOS if p in norm(val("--solo"))]
    if val("--desde"):
        d = norm(val("--desde"))[0]
        sel = sel[sel.index(d):] if d in sel else sel
    if val("--hasta"):
        h = norm(val("--hasta"))[0]
        sel = sel[:sel.index(h) + 1] if h in sel else sel
    if val("--saltear"):
        fuera = set(norm(val("--saltear")))
        sel = [p for p in sel if p not in fuera]
    if not sel:
        print("!! la selección de pasos quedó vacía")
        return 2

    print(f"\n=== {tanda.name} · {len(piezas)} pieza(s) · pasos: {' → '.join(sel)}"
          + ("   [DRY: no corre nada]" if dry else ""))
    if not (tanda / "_edicion.json").exists():
        print("    (sin _edicion.json: `job` y `cartel` se saltean — ver el encabezado del script)")
    aviso_musica_referencias(tanda, cfg, piezas)

    if plan:
        for p in sel:
            amb = "tanda" if p in TANDA else "pieza"
            print(f"  {p:12} ({amb})  {DESC[p]}")
        print()
        return 0

    if not dry:
        rc_d = frenar_por_disco(tanda, sel)
        if rc_d:
            return rc_d

    fallos = []
    if not dry:
        tomados, ocupadas = tomar_candados(tanda, piezas, "--forzar-candado" in flags)
        _TOMADOS.extend(tomados)
        atexit.register(soltar_candados, tomados)
        if ocupadas:
            print("!! PIEZA EN USO por otro proceso (otra sesión o agente): " + " · ".join(ocupadas)
                  + "\n   No se corre (se pisarían json y videos). Esperar a que termine, o pasarle a esa sesión lo que"
                  " haya que corregir. Ver `scripts/estado/actividad_proyecto.py`. Forzar: --forzar-candado.")
            return 4

    # ⛔⛔ 02-11 noche (choque D): la letra A del texto dinámico ANTES de editar (pieza nueva sin A; lo editado no se toca)
    if asignar_letra_a(tanda, piezas, sel, dry) and not dry:
        cfg.ed = cfg._leer(tanda / "_edicion.json")

    # ── pasos de tanda
    for p in [x for x in sel if x in TANDA]:
        if piezas and all(storyboard_de(tanda / x) for x in piezas):
            # VO sobre b-roll: los clips son MUDOS (no hay diálogo que transcribir ni contar contra bloques)
            print(f"\n-- {p} · se saltea: pieza(s) VO sobre b-roll (storyboard.json)")
            continue
        print(f"\n-- {p} · {DESC[p]}")
        if p == "listar":
            paso_listar(tanda, dry)
            continue
        if p == "qa_clips":                       # 14-11: una vez por set de clips, rojos → lista de la tanda, no frena
            if qa_clips_una_vez(tanda, cfg, piezas, dry):
                fallos.append(f"{p} (tanda)")
                if not seguir:
                    print(f"!! {p}: el CONTROL se rompió (no es un rojo de clip) — se para. `--seguir` para no parar.")
                    return 1
            continue
        for c in cmds_tanda(p, tanda, cfg, piezas):
            if correr(c, dry) != 0:
                fallos.append(f"{p} (tanda)")
                if not seguir:
                    print(f"!! {p} salió en rojo — se para. `--seguir` para no parar.")
                    return 1

    # ⛔ LA BATERÍA DE CORTES ANTES DEL PRIMER BUILD (2026-09-23, Leandro: *«haz muchos testeos de
    # cortes para que tengas control SIEMPRE»*). Corre `test_cortes.py` si `build.py` o
    # `qa_cortes.py` cambiaron desde la última corrida en verde (sello `.test_cortes_ok`): sin
    # cambios el resultado sería el mismo y no se paga de nuevo; con cambios son ~25 s, y en rojo
    # NO se edita — el motor roto corta mal en silencio. `--sin-test-cortes` lo saltea.
    if "build" in sel and not dry and "--sin-test-cortes" not in flags:
        t_tc = time.time()
        ok_tc = test_cortes_al_dia()
        tiempo_paso(tanda, "-", "test_cortes", t_tc, 0 if ok_tc else 1, dry)
        if not ok_tc:
            print("!! test_cortes en ROJO — el motor de corte está roto; no se edita. "
                  "`python scripts/verificar/test_cortes.py --verbose`")
            return 1

    # ── pasos de pieza
    for pieza in piezas:
        pasos_pieza = [p for p in sel if p not in TANDA]
        if not pasos_pieza:
            break
        print(f"\n===== {pieza}")
        sincronizar_musica(tanda, pieza, cfg, sel, dry)
        for p in pasos_pieza:
            # ⭐ 11-10 (Leandro: «en el mientras haces cada tarea, lo identifiques y lo hagas bien al tiro»; 86/93 piezas
            # con rojo en el 1.er cierre): ANTES de cada render que consume lo anterior, los controles del cierre que ya
            # se pueden medir (`etapa_pieza.py`: av antes de subs · texto antes de fx). Rojo = esa pieza NO renderiza
            # (con `--seguir` pasa a la pieza siguiente). Sin cambios desde la última etapa verde → no se repite.
            et = ETAPA_ANTES.get(p)
            if et and not sin_etapas:
                print(f"\n-- {pieza} · etapa {et} · controles del cierre sobre lo que `{p}` va a usar")
                t_et = time.time()
                rc_et = correr(py(EDIC / "scripts" / "verificar" / "etapa_pieza.py", str(tanda), pieza, et), dry)
                tiempo_paso(tanda, pieza, f"etapa_{et}", t_et, rc_et, dry)     # 24-10: también en rojo
                volcar_gates(tanda, pieza, et, rc_et, dry)
                if rc_et != 0:
                    fallos.append(f"{pieza}/etapa_{et}")
                    diagnostico_rojo(tanda, pieza, "etapa")
                    print(f"   !! {pieza}: etapa {et} en ROJO — `{p}` NO se renderiza: arreglá ahí y re-corré "
                          f"`python editar.py {tanda.name} {pieza} --desde {p}` (detalle: {tanda / pieza / 'edit' / '_ROJO.md'})")
                    if not seguir:
                        return 1
                    break
            print(f"\n-- {pieza} · {p} · {DESC[p]}")
            cs = cmds_pieza(p, tanda, pieza, cfg, o, rehacer_job, dry)
            if cs is None:
                # En DRY el paso previo no corrió, así que su salida falta por diseño:
                # es un aviso, no un fallo.
                if dry:
                    continue
                fallos.append(f"{pieza}/{p}")
                if not seguir:
                    return 1
                continue
            rc = 0
            t_paso = time.time()
            for c in cs:
                rc = correr_gate(c, dry) or rc
                if rc and p == "subs":   # (28-09) el gate ugc-dinámico va ANTES de subs.py: en rojo no se quema
                    break
            if rc == 0:
                rc = verificar_mp4_paso(p, tanda, pieza, cfg, cs, t_paso, dry)   # 11-10: mp4 sano o rojo claro
            if rc == 0 and p in ("job", "anclar") and not dry:
                sincronizar_musica(tanda, pieza, cfg, sel, dry)     # el job recién armado/rehecho trae la música del prep
            if rc == 0 and p == "build" and not dry:
                registrar_musica_mezclada(tanda, pieza)
                reaplicar_mv_zonas(tanda / pieza / "edit" / "job.json", cfg, pieza)   # 12-10: no se pierden en --desde build
                sellar_build(tanda, pieza, dry)        # 18-11: huella de las entradas (el rebuild idéntico no se repite)

            # ⛔ El bucle build→qa_build: el gate que las sesiones se saltean.
            if p == "qa_build" and rc != 0 and not dry:
                for v in range(vueltas):
                    # ⛔ 18-11 (H77: 21 rebuilds idénticos, 19,9 min): con las MISMAS entradas el build da el MISMO
                    # av_nosubs y qa_build el mismo rojo — no se repite. Se rehace sólo si algo cambió (job parchado,
                    # clip rehecho, autocorregir, código del motor). `firma_build`.
                    igual, fb = build_igual(tanda, pieza)
                    if igual:
                        print(f"   ↻ qa_build en rojo · rebuild NO: mismas entradas que el último build (huella {fb}) "
                              f"= mismo resultado. Cambiá el JOB (tail/start/head_pad por take) o el clip y re-corré "
                              f"`python editar.py {tanda.name} {pieza} --desde build`")
                        tiempo_paso(tanda, pieza, "build", time.time(), 0, dry, {"repetido": True, "firma": fb})
                        break
                    print(f"   ↻ qa_build en rojo · rebuild {v + 1}/{vueltas}")
                    b = cmds_pieza("build", tanda, pieza, cfg, o, rehacer_job, dry)
                    # ✅ 04-10 (R68-ad6): corría sólo b[0] (build.py) y pisaba el compuesto de `edit/split.json`
                    # (av_nosubs SIN split). El rebuild es el paso `build` ENTERO: build.py + split_aroll si toca.
                    if not b or any(correr(x, dry) != 0 for x in b):
                        break
                    sellar_build(tanda, pieza, dry)
                    rc = 0
                    for c in cs:
                        rc = correr(c, dry) or rc
                    if rc == 0:
                        break

            # ⭐ 08-10 (Leandro aprobó): `"autocorregir": true` en `_edicion.json` → ante un ROJO del cierre (o de qa_subs/qa_final,
            # que el cierre también corre) se prueban los arreglos deterministas conocidos, cada uno con la condición de su
            # PORQUÉ (scripts/verificar/autocorregir.py, máx. 2 vueltas) y recién ahí se frena. Apagado por default.
            if rc != 0 and not dry and p in ("qa_subs", "qa_final", "cierre") and _autocorregir_activo(cfg, pieza):
                if _autocorregir(tanda, pieza):
                    tiempo_paso(tanda, pieza, p + "+autocorregir", t_paso, 0, dry)
                    print(f"   ✓ {pieza}: autocorregir dejó el cierre en VERDE (ver {tanda / pieza / 'edit' / '_AUTOCORRECCION.md'})")
                    break                      # fx + cierre ya corrieron dentro de autocorregir: no se repiten
                print(f"   !! {pieza}: autocorregir no alcanzó — queda para criterio (ver {tanda / pieza / 'edit' / '_AUTOCORRECCION.md'})")

            tiempo_paso(tanda, pieza, p, t_paso, rc, dry)
            if rc != 0:
                fallos.append(f"{pieza}/{p}")
                if not dry:
                    diagnostico_rojo(tanda, pieza, p)
                if p == "qa_build":
                    print("   !! 0 muerde · 0 chasquido NO se alcanzó.")
                    print("      El fix va en el JOB (tail por take), no en el timeline")
                    print("      [[parches-viven-en-el-job]] — y NO re-corras armar_job: pisa el job.")
                    print(f"      Parcheá {tanda / pieza / 'edit' / 'job.json'} y:")
                    print(f"      python editar.py {tanda.name} {pieza} --desde build")
                if not seguir:
                    print(f"!! {pieza}/{p} en rojo — se para. `--seguir` para no parar.")
                    return 1

    print("\n" + "=" * 60)
    if fallos:
        print(f"!! {len(fallos)} en rojo: {', '.join(fallos)}")
        print("   Nada se entrega con un gate en rojo.")
        return 1
    print("OK — todos los pasos en verde." + ("  (DRY: no se corrió nada)" if dry else ""))
    aviso_cola(tanda)

    # ⛔ AL CERRAR UNA PIEZA SE GUARDA EL ESTADO DE LA RENOVACIÓN Y SE AVISA LA FRONTERA.
    # Una sesión larga es cara —contexto medio 526k tokens, 89 % historia acumulada— y cortar en
    # la frontera de una pieza la abarata 3,5×. Pero cortar pierde lo que sólo vivía en la
    # conversación: los parches a mano, qué está bloqueado y **qué ya se descartó**.
    # Por eso el corte se avisa SÓLO después de dejar el estado escrito.
    # ⚠ `/clear` NO lo puede ejecutar un script: es un comando del usuario. Lo automatizable es
    # el handoff y el aviso; apretar la tecla es de Leandro — y debe serlo, porque cortar a mitad
    # de un diagnóstico es justo lo que no hay que hacer.
    if not dry and sel and sel[-1] in ("fx", "qa_final") and len(piezas) == 1:
        est = EDIC / "scripts" / "verificar" / "estado_tanda.py"
        if est.exists():
            print()
            # 01-11: la RUTA, no el nombre: `_ruta.tanda(nombre)` arma Downloads/<T> y una FOUNDER vive en Downloads/FOUNDER/<T>
            # → «!! no existe C:\Users\user\Downloads\FOUNDER-H68-R3-GINKGO» al final de cada corrida y el _ESTADO.md no se escribía
            subprocess.run(py(est, str(tanda), "--cerro", piezas[0]), check=False, **_SV)
    return 0


_TOMADOS = []


def main_seguro(argv):
    """12-10: el candado `_EN_USO.lock` se suelta SIEMPRE al terminar (también con error o excepción), no sólo por atexit."""
    try:
        return main(argv)
    finally:
        soltar_candados(_TOMADOS)


if __name__ == "__main__":
    sys.exit(main_seguro(sys.argv[1:]))
