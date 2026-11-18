# -*- coding: utf-8 -*-
"""estado_reno.py — «¿estado de ediciones?» en UN comando, leído del DISCO (sin tokens de lectura a mano).

    python scripts/estado/estado_reno.py R68            tabla ≤ 25 líneas
    python scripts/estado/estado_reno.py R68 ad3        sólo esa pieza
    python scripts/estado/estado_reno.py R68 --json     lo mismo en JSON (para otro script)
    python scripts/estado/estado_reno.py --produccion   Downloads/PRODUCCIÓN: docs por tanda vs. entregables (19-10)
    El nombre puede ser H39, FOUNDER-H39-FIN-DE-ANIO, R76 (=H29), R75-H19, «H29 REF»: se elige la carpeta CON piezas.

⛔ POR QUÉ (04-10, medido): el coordinador gastó ~47 M tokens en R68 respondiendo «¿estado de
ediciones?» leyendo a mano `_SIGUIENTE-SESION.md`, `_edicion.json`, `_FICHA.md`, `_HISTORIAL.md` y
los logs, y ~44 M en turnos por «agente terminado» + leer su `.output`. La cola MIENTE (queda vieja);
el disco no. Esto junta, por pieza:

  · ENTREGABLE   `FINAL CLAUDE/<TANDA>-<pieza>.mp4` (nombre = `editar.entregable`; `-PROVISORIO.mp4` en la
                 pieza si la réplica no tiene todo el material) → fecha + duración (ffprobe, sólo finales)
  · CIERRE       el ÚLTIMO bloque de `cierre_pieza.py` en `<T>/_logs/cierre_pieza.log` (lo escribe
                 `editar.py --solo cierre`) + los logs por control de `<T>/_logs/<pieza>_cierre/` (más
                 nuevos si un agente corrió `cierre_pieza.py` directo): un ROJO cuyo log de control ya dice
                 verde pasa a OK; un ROJO que HOY está declarado (`buscar_declarado` de cierre_pieza, la
                 misma regla) pasa a ACEPTADO.
  · DECLARADO    `_edicion.json` de la pieza: `_cierre_*`, `_aceptado*`, `music_pedido`, `sin_voz`, `_cartel*`.
  · LOGS         sin cierre: el último paso de `editar.py` con log (`<T>/_logs/<script>.log`, por pieza).
  · VO           pieza con `storyboard.json` sin .mp3/.m4a/.wav en su carpeta → «falta VO».
  · INFORME      `<pieza>/_INFORME.json` (lo escribe el agente `editor` al terminar): veredicto, rojos
                 aceptados, pendiente de Leandro.
  · BANCO        `<T>/_publicar_banco.json` → ¿los destinos ya están en «BANCO CLIPS MENTRA LABS»?

Fases: sin material · editando · entregada · entregada con rojos aceptados · entregada CON ROJO.
⛔ No mira frames ni corre gates: lee lo que ya quedó escrito. Para re-medir, el «próximo» comando.
"""
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

try:
    import editar  # noqa: E402  Cfg / piezas_de / storyboard_de / ENTREGA: los nombres del orquestador
except Exception as ex:  # noqa: BLE001
    print(f"!! no pude importar editar.py ({ex})")
    sys.exit(2)
try:
    import cierre_pieza  # noqa: E402  buscar_declarado / VERDE / PROBLEMA: la MISMA regla de «declarado»
except Exception:  # noqa: BLE001
    cierre_pieza = None

MEDIA = {".mp4", ".mov", ".jpg", ".jpeg", ".png", ".mp3", ".wav", ".m4a"}
AUDIO_VO = {".mp3", ".m4a", ".wav"}
BANCO = DL / "BANCO CLIPS MENTRA LABS"
DECL = re.compile(r"^(_cierre|_aceptado|music_pedido$|sin_voz$|_cartel)")
FILA = re.compile(r"^\s{2}(✓|!!|~~|··)\s+(\S+)\s+(OK|ROJO|ACEPTADO|SIN DATOS)\s+(.*)$")
RUIDO = re.compile(r"UserWarning|warnings\.warn")
# script del log → paso de editar.py (para decir hasta dónde llegó una pieza sin cierre)
PASO_DE = {"transcribir": "transcribir", "armar_job": "job", "anclar_bloques": "anclar", "normalizar_ancla": "anclar",
           "build": "build", "build_av": "build", "split_aroll": "build",
           "qa_cortes": "qa_build", "aire_bloques": "qa_build", "qa_orden_bloques": "qa_build", "qa_subs_guion": "qa_build",
           "subs": "subs", "render_ugc": "subs", "qa_contraste_render": "qa_subs", "subs_vs_guion": "qa_subs",
           "texto_pantalla": "cartel", "fx_pass": "fx", "qa_final_video": "qa_final", "qa_caption_face": "qa_final",
           "cierre_pieza": "cierre"}   # 02-11: cortes_al_compas fuera (salió del cierre; nunca frenó desde el 27-09)
ORDEN = {p: i for i, p in enumerate(editar.PASOS)}


def hora(ts):
    return datetime.fromtimestamp(ts).strftime("%d-%m %H:%M")


def dur(v):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)],
                           capture_output=True, text=True, timeout=20)
        return round(float(r.stdout.strip()), 1)
    except Exception:  # noqa: BLE001
        return None


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def bloques_log(log):
    """[(línea de comando, texto)] de un log de editar.py (cada corrida empieza con «$ » en columna 0)."""
    try:
        txt = log.read_text(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        return []
    out, cmd, buf = [], None, []
    for l in txt.splitlines():
        if l.startswith("$ "):
            if cmd is not None:
                out.append((cmd, "\n".join(buf)))
            cmd, buf = l, []
        elif cmd is not None:
            buf.append(l)
    if cmd is not None:
        out.append((cmd, "\n".join(buf)))
    return out


def pieza_del_cmd(cmd, tanda, nombres):
    """El folder de pieza que nombra una línea de comando (token suelto o `<T>-<pieza>.mp4`), o None."""
    toks = re.findall(r"[^\s\\/\"']+", cmd)
    for t in toks:
        if t in nombres:
            return nombres[t]
        m = re.match(rf"{re.escape(tanda)}-(.+?)(-PROVISORIO)?\.mp4$", t)
        if m and m.group(1) in nombres:
            return nombres[m.group(1)]
    return None


def es_rojo(texto):
    lineas = [l for l in texto.splitlines() if l.strip() and not RUIDO.search(l)]
    return any(re.search(r"Traceback|\bROJO\b|^\s*!!|FAIL", l) for l in lineas)


def control_ok_en_su_log(dirc, label):
    """¿El log por control (más nuevo si cierre_pieza corrió directo) ya dice verde?"""
    if not dirc.is_dir() or cierre_pieza is None:
        return False
    f = next((x for x in dirc.glob("*.log") if norm(x.stem) == norm(label)), None)
    if not f:
        return False
    lineas = [l for l in f.read_text(encoding="utf-8", errors="replace").splitlines()[1:]
              if l.strip() and not RUIDO.search(l)]
    if any("Traceback" in l or cierre_pieza.PROBLEMA.search(l) for l in lineas):
        return False
    return any(cierre_pieza.VERDE.search(l) for l in lineas)


def ultimo_cierre(tanda_dir, folder, nombre, bloques):
    """Del último bloque de cierre_pieza de esta pieza → dict con controles y veredicto (o None)."""
    ult = None
    for cmd, txt in bloques:
        if pieza_del_cmd(cmd, tanda_dir.name, {folder: folder}) == folder:
            ult = txt
    if ult is None:
        return None
    dirc = tanda_dir / "_logs" / f"{folder}_cierre"
    filas, rojos, aceptados, ok_despues, decl_despues = [], [], [], [], []
    for l in ult.splitlines():
        m = FILA.match(l)
        if not m:
            continue
        _, label, est, res = m.groups()
        if est == "ROJO":
            if control_ok_en_su_log(dirc, label):
                est = "OK"
                ok_despues.append(label)
            elif cierre_pieza is not None:
                try:
                    dec = cierre_pieza.buscar_declarado(tanda_dir, folder, nombre, label)
                except Exception:  # noqa: BLE001
                    dec = None
                if dec:
                    est = "ACEPTADO"
                    res = "declarado en " + dec[0]
                    decl_despues.append(label)
        if est == "ROJO":
            rojos.append(label)
        if est == "ACEPTADO" and "decisión 27-09" not in res:   # cortes_al_compas (cierres viejos, hasta 02-11): no cuenta
            aceptados.append(label)
        filas.append({"control": label, "estado": est, "resumen": res[:160]})
    ts = max((f.stat().st_mtime for f in dirc.glob("*.log")), default=None) if dirc.is_dir() else None
    return {"controles": filas, "rojos": rojos, "aceptados": aceptados, "ok_en_log_de_control": ok_despues,
            "declarados_despues": decl_despues, "veredicto": "ROJO" if rojos else "OK", "ts": ts}


def estado_pieza(tanda_dir, folder, cfg, logs):
    T = tanda_dir.name
    d = tanda_dir / folder
    nombre = cfg.pieza_nombre(folder)
    r = {"pieza": folder, "nombre": nombre, "falta": [], "declarado": [], "proximo": ""}
    # material
    media = [f for f in d.rglob("*") if f.is_file() and f.suffix.lower() in MEDIA and "edit" not in f.relative_to(d).parts]
    r["material"] = len(media)
    sb = editar.storyboard_de(d)
    r["vo_sobre_broll"] = bool(sb)
    pcfg = cfg.ed.get(folder, {}) if isinstance(cfg.ed.get(folder), dict) else {}
    if sb and not cfg.sin_voz(folder) and not any(f.suffix.lower() in AUDIO_VO for f in d.iterdir() if f.is_file()):
        r["falta"].append("falta VO (.mp3/.m4a/.wav)")
    # declaraciones
    r["declarado"] = sorted(k for k in pcfg if DECL.match(k))
    # entregable — mismo nombre que `editar.entregable` (no se la llama: imprime y carga estructura_referencia)
    final =editar.ruta(cfg.get(folder, "entrega", editar.ENTREGA), editar.EDIC) / f"{T}-{nombre}.mp4"
    prov = d / f"{T}-{nombre}-PROVISORIO.mp4"
    r["entregable"] = str(final) if final.exists() else None
    if final.exists():
        st = final.stat().st_mtime
        r["fecha"], r["duracion_s"] = hora(st), dur(final)
    if prov.exists():
        r["provisorio"] = str(prov)
        r["falta"].append("PROVISORIO (réplica sin todo el material)")
    # informe del agente
    inf = d / "_INFORME.json"
    if inf.exists():
        try:
            r["informe"] = json.loads(inf.read_text(encoding="utf-8"))
        except Exception as ex:  # noqa: BLE001
            r["falta"].append(f"_INFORME.json ilegible ({type(ex).__name__})")
    # cierre
    c = ultimo_cierre(tanda_dir, folder, nombre, logs.get("cierre_pieza", []))
    r["cierre"] = c
    # último paso con log (útil sin cierre)
    ult = None
    for stem, bl in logs.items():
        paso = PASO_DE.get(stem)
        if not paso:
            continue
        for cmd, txt in bl:
            if pieza_del_cmd(cmd, T, {folder: folder, nombre: folder}) == folder:
                if ult is None or ORDEN[paso] >= ORDEN[ult[0]]:
                    ult = (paso, es_rojo(txt) if paso != "cierre" else None)
    r["ultimo_paso_log"] = {"paso": ult[0], "rojo": ult[1]} if ult else None
    # fase + próximo
    edit = d / "edit"
    py = f"python editar.py {T} {folder}"
    if final.exists():
        rojos = c["rojos"] if c else []
        acept = (c["aceptados"] if c else []) + list((r.get("informe") or {}).get("rojos_aceptados") or [])
        ver = str((r.get("informe") or {}).get("veredicto_cierre") or "")
        # ⛔ 12-10: «entregada» SÓLO si el último cierre es verde (o con rojos aceptados) y POSTERIOR al último render
        # (el fx escribe el mp4 en FINAL CLAUDE antes del cierre). Si no: «FINAL EN ROJO» / «SIN CIERRE».
        try:
            ref_ts = (inf.stat().st_mtime if c is None and inf.exists() else (c or {}).get("ts"))
        except OSError:
            ref_ts = None
        viejo = bool(ref_ts) and final.stat().st_mtime > ref_ts + 60
        if c is None and ver.upper().startswith(("OK", "ROJO")) and not viejo:   # cierre corrido fuera de editar.py: manda el informe
            rojo = ver.upper().startswith("ROJO")
            r["fase"] = "FINAL EN ROJO" if rojo else ("entregada con rojos aceptados" if acept else "entregada")
            if rojo:
                r["falta"].append(f"informe: {ver}")
                r["proximo"] = f"arreglar o declarar → {py} --solo cierre"
            if acept:
                r["aceptados"] = sorted(set(acept))
        elif c is None:
            r["fase"] = "SIN CIERRE"
            r["falta"].append("sin cierre en el log")
            r["proximo"] = f"{py} --solo cierre"
        elif rojos:
            r["fase"] = "FINAL EN ROJO"
            r["falta"].append("rojo: " + ", ".join(rojos))
            r["proximo"] = f"arreglar o declarar → {py} --solo cierre"
        else:
            r["fase"] = "entregada con rojos aceptados" if acept else "entregada"
            if acept:
                r["aceptados"] = sorted(set(acept))
        if viejo:
            r["falta"].append("cierre más viejo que el entregable")
            if r["fase"].startswith("entregada"):
                r["fase"] = "SIN CIERRE"
            r["proximo"] = r["proximo"] or f"{py} --solo cierre"
        r["proximo"] = r["proximo"] or "—"
    elif r["material"] == 0 and not edit.exists():
        r["fase"] = "sin material"
        r["proximo"] = f"bajar material → python scripts/guion/ficha_pieza.py {T} {folder}"
    else:
        r["fase"] = "editando"
        sig = ("fx" if (edit / "final.mp4").exists() else "subs" if (edit / "av_nosubs.mp4").exists()
               else "build" if (edit / "job.json").exists() else None)
        r["proximo"] = f"{py}" + (f" --desde {sig}" if sig else "")
        if r["ultimo_paso_log"] and r["ultimo_paso_log"]["rojo"]:
            r["falta"].append(f"último log en rojo: {r['ultimo_paso_log']['paso']}")
    for p in ((r.get("informe") or {}).get("pendiente_leandro") or []):
        r["falta"].append(f"Leandro: {p}")
    return r


def banco(tanda_dir):
    p = tanda_dir / "_publicar_banco.json"
    if not p.exists():
        return {"armado": False, "publicado": False, "copiados": 0, "total": 0}
    try:
        cfg = json.loads(p.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {"armado": True, "publicado": False, "copiados": 0, "total": 0, "error": "json ilegible"}
    dst = list((cfg.get("copiar") or {}).values())
    ok = sum(1 for x in dst if (BANCO / x).exists())
    return {"armado": True, "publicado": bool(dst) and ok == len(dst), "copiados": ok, "total": len(dst)}


def _tiene_piezas(d):
    try:
        return d.is_dir() and bool(editar.piezas_de(d))
    except Exception:  # noqa: BLE001
        return False


def hallar_tanda(arg):
    """19-10: la carpeta de la tanda que TIENE piezas (ad*/c*), por nombre H/R, FOUNDER, renombrada o con TIPO.
    `H39` -> Downloads/FOUNDER/FOUNDER-H39-FIN-DE-ANIO (Downloads/H39 es la carpeta de clips sueltos, sin piezas).
    Devuelve (Path, nota|None). Orden: ruta/literal con piezas → resolvedor → cualquier carpeta de Downloads o
    Downloads/FOUNDER con el mismo H/R (sin -CRUDOS; la no-FOUNDER primero salvo que se pidió FOUNDER) → lo mejor que haya."""
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    import tanda_nombre as TN
    p = Path(arg)
    lit = p if p.is_absolute() else DL / arg
    if _tiene_piezas(lit):
        return lit, None
    t = TN.resolver(arg)
    cands = []
    if t:
        cands.append(TN.dl_dir(arg))
        for base in ((DL / "FOUNDER", DL) if t.founder else (DL, DL / "FOUNDER")):
            if base.is_dir():
                for d in sorted(base.iterdir()):
                    r = TN.resolver(d.name) if d.is_dir() and not re.search(r"-(CRUDOS|10S)$", d.name, re.I) else None
                    if r and r.tipo == t.tipo and r.num == t.num:
                        cands.append(d)
    for c in cands:
        if _tiene_piezas(c):
            return c, (f"«{arg}» → {c.relative_to(DL)}" if c != lit else None)
    return (cands[0] if cands else lit), None


def produccion():
    """`--produccion`: Downloads/PRODUCCIÓN (docs de producción por tanda) vs. el estado de edición en disco. ≤ 1 línea por tanda."""
    prod = next((d for d in DL.iterdir() if d.is_dir() and d.name.lower() in ("producción", "produccion", "producción")), None)
    if not prod:
        print("!! no existe Downloads/PRODUCCIÓN")
        return 2
    L = [f"PRODUCCIÓN · {prod} · leído del disco {datetime.now():%d-%m %H:%M}"]
    for d in sorted(x for x in prod.iterdir() if x.is_dir()):
        docs = [f for f in d.iterdir() if f.is_file() and f.suffix.lower() == ".pdf"]
        ult = max(docs, key=lambda f: f.stat().st_mtime) if docs else None
        doc = f"{len(docs)} pdf, último {hora(ult.stat().st_mtime)} {ult.name[:34]}" if ult else "sin pdf"
        td, _ = hallar_tanda(d.name.split(" ")[0])      # «H29 REF» → H29
        if _tiene_piezas(td):
            try:
                cfg = editar.Cfg(td)
                piezas = editar.piezas_de(td)
                ent = sum(1 for pz in piezas if (editar.ruta(cfg.get(pz, "entrega", editar.ENTREGA), editar.EDIC)
                                                / f"{td.name}-{cfg.pieza_nombre(pz)}.mp4").exists())
                ed = f"{ent}/{len(piezas)} piezas con entregable en FINAL CLAUDE ({td.name})"
            except Exception as ex:  # noqa: BLE001
                ed = f"tanda {td.name} ilegible ({type(ex).__name__})"
        else:
            ed = "sin carpeta de piezas en Downloads (no bajada o ya borrada)"
        L.append(f"  {d.name[:30]:30} {doc} · {ed}")
    print("\n".join(L))
    return 0


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if "--produccion" in argv:
        return produccion()
    como_json = "--json" in argv
    args = [a for a in argv if not a.startswith("-")]
    tanda_dir, nota = hallar_tanda(args[0])
    if not tanda_dir.is_dir():
        print(f"!! no encuentro la tanda «{args[0]}» ({tanda_dir})")
        return 2
    if nota and not como_json:
        print("ⓘ " + nota)
    cfg = editar.Cfg(tanda_dir)
    piezas = args[1:] or editar.piezas_de(tanda_dir)
    piezas = [p for p in piezas if (tanda_dir / p).is_dir()]
    logdir = tanda_dir / "_logs"
    logs = {f.stem: bloques_log(f) for f in logdir.glob("*.log")} if logdir.is_dir() else {}
    filas = [estado_pieza(tanda_dir, p, cfg, logs) for p in piezas]
    b = banco(tanda_dir)
    if como_json:
        print(json.dumps({"tanda": tanda_dir.name, "piezas": filas, "banco": b}, ensure_ascii=False, indent=1))
        return 0
    L = [f"{tanda_dir.name} · {len(filas)} pieza(s) · leído del disco {datetime.now():%d-%m %H:%M}"]
    if not filas:
        L.append("  (sin carpetas de pieza ad*/c* en la tanda)")
    for r in filas:
        ent = f"{r['fecha']} {r['duracion_s']}s" if r.get("entregable") else "—"
        L.append(f"  {r['pieza']:6} {r['fase']:30} {ent:19} → {r['proximo']}")
        extra = list(r["falta"])
        if r.get("aceptados"):
            extra.append("aceptado: " + ", ".join(r["aceptados"]))
        if r["declarado"]:
            extra.append("decl: " + ",".join(k.lstrip("_") for k in r["declarado"]))
        if extra:
            L.append("         " + " · ".join(extra)[:150])
    if len(L) > 24:
        L = L[:23] + [f"  … {len(L) - 23} línea(s) más: `--json` o pedir una pieza"]
    est = ("sí" if b["publicado"] else f"armado, NO publicado ({b['copiados']}/{b['total']})" if b["armado"]
           else "no armado")
    L.append(f"Banco publicado: {est}" + (f" ({b['copiados']}/{b['total']} en el banco)" if b["publicado"] else ""))
    # 14-11 (Ola 1 · ítem 3): `qa_clips` ya no frena la pieza; sus rojos (del clip/doc) quedan en la lista de la tanda
    # y el coordinador los ve ACÁ (regenerar o declarar `_cierre_clips`). Misma declaración que lee editar.py.
    try:
        sys.path.insert(0, str(EDIC / "scripts"))
        from comun import qa_clips_tanda as QT
        ab = QT.pendientes(tanda_dir, lambda p: bool(editar.cierre_declarado(cfg, p, "clips")))
        if ab:
            L.append(f"Clips a decidir (qa_clips): {', '.join(ab)} → {tanda_dir / QT.LISTA}")
    except Exception:  # noqa: BLE001 — el estado nunca se cae por esto
        pass
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
