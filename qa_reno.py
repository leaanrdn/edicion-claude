# -*- coding: utf-8 -*-
"""TODOS los gates de una renovación en un comando, imprimiendo SOLO lo rojo.

    python qa_reno.py guiones/R36-MIERCOLES            # o el .md del guión, da igual
    python qa_reno.py guiones/R36-MIERCOLES --fijar    # pasa --fijar a qa_tanda al cerrar

Corre, en orden: qa_tanda (6 gates: ritmo · variedad · léxico · CONTEXTO del hook ·
repetición · estructura) · qa_cruzado (contra tandas entregadas) · sync_bloques
(guión ↔ bloques) · qa_prompts_imagen (pose/mirada/encuadre/manos + lámina sin texto) ·
pdf_config (el papel contra la Matriz) · **qa_coherencia** (guión ↔ producción) · **qa_calco**
(contra el winner base, solo si la tanda declara `BASE vNN` en cada sección).
Sale 1 si CUALQUIERA está en rojo. Si todo está verde imprime una sola línea por gate.

POR QUÉ EXISTE (2026-08-06): eran cuatro comandos por iteración, cada uno con 20-50 líneas
de salida aunque estuviera verde, y era posible olvidarse uno. Acá el verde cuesta cuatro
líneas y el olvido no existe.

⚠ Verde ciego: si qa_prompts_imagen reporta «0 de 0» o sync reporta «coinciden: 0», acá
se marca ROJO — un gate que no encontró nada que medir no está aprobando nada
[[gates-ciegos-y-gates-que-mienten]].
"""
import json, re, subprocess, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EC = Path(__file__).resolve().parent
PY = sys.executable
sys.path.insert(0, str(EC / "scripts"))
sys.path.insert(0, str(EC / "scripts" / "comun"))
import tanda_nombre as TN  # noqa: E402  (16-10) H29 nuevo / R76 viejo
import off_screen as _OS  # noqa: E402  (12-11) lo que queda FUERA DE CUADRO
try:
    from sistema.sin_ventana import kwargs_sin_ventana
except Exception:  # fallback sin dependencias: sólo CREATE_NO_WINDOW
    def kwargs_sin_ventana(detach=False):
        return {"creationflags": 0x08000000} if sys.platform == "win32" else {}


def correr(script, *args):
    r = subprocess.run([PY, str(EC / script), *map(str, args)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace",
                       **kwargs_sin_ventana())
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def main(arg, fijar):
    p = Path(arg)
    carpeta = p if p.is_dir() else p.parent
    guiones = [f for f in carpeta.glob("mentra-[rh]*-*.md")
               if not re.search(r"(avatar-bloques|PRODUCCION|-VO|brolls?)\b", f.name)]
    if not guiones:
        sys.exit(f"no encuentro el guión de la tanda en {carpeta}")
    guion = guiones[0]
    bloques = next(iter(carpeta.glob("*avatar-bloques.md")), None)

    rojos = []

    # 1 · qa_tanda — 6 gates internos
    rc, out = correr("qa_tanda.py", guion, *(["--fijar"] if fijar else []))
    if rc:
        rojos.append("qa_tanda")
        det = [l for l in out.splitlines() if "!!" in l or "NO CUMPLE" in l]
        print("ROJO  qa_tanda\n" + "\n".join("   " + l.strip() for l in det[:20]))
    else:
        m = re.search(r"dispersión >20%: \d+.*", out)
        # el denominador sale de la salida, no de una constante: si qa_tanda suma un gate
        # y acá quedaba «5/5», el resumen mentiría sobre cuántos controles corrieron.
        n = max((int(x) for x in re.findall(r"\[\d/(\d)\]", out)), default=5)
        print(f"ok    qa_tanda — {n}/{n}" + (f"  ({m.group(0).strip()})" if m else ""))
        # Los AMARILLOS del hook sí se muestran (2026-08-09). Este resumen imprime solo lo rojo,
        # y por eso pasó desapercibido que el c2 de R39 no nombraba el pitido: el gate lo había
        # marcado en amarillo y nadie lo vio nunca. Un amarillo que no se imprime no existe —
        # y esta lista es justamente la de «mirá estos hooks a mano antes de cerrar».
        tramo = re.search(r"\[4/\d\] CONTEXTO.*?(?=\n\[\d/)", out, re.S)
        amar = [l.strip()[2:].strip() for l in (tramo.group(0).splitlines() if tramo else [])
                if l.strip().startswith("~")]
        for a in amar:
            print(f"      ~ hook: {a}")
        # Y la EXCEPCIÓN DECLARADA de bases, por el mismo motivo: es un gate que NO cortó porque
        # el .md pidió permiso por escrito. Si no se imprime, la excepción se vuelve invisible y
        # la tanda siguiente la hereda sin que nadie la haya vuelto a decidir.
        for e in (l.strip() for l in out.splitlines() if l.strip().startswith("(!)")):
            print(f"      {e}")

    # 2 · qa_cruzado — solo el veredicto de GUIÓN; el ledger histórico no es de esta tanda
    rc, out = correr("qa_cruzado.py", guion)
    if rc:
        rojos.append("qa_cruzado")
        det = [l for l in out.splitlines()
               if l.startswith("!!") or l.strip().startswith("«") or l.startswith("   ")]
        # el bloque de clips históricos no corta: se resume en una línea
        det = [l for l in det if "usados en MÁS" not in l and not re.match(r"\s{6}\S+\.mp4", l)]
        print("ROJO  qa_cruzado\n" + "\n".join("   " + l.strip() for l in det[:24]))
    else:
        print("ok    qa_cruzado — cero frases repetidas contra tandas entregadas")

    # 3 · sync guión ↔ bloques
    if bloques is None:
        rojos.append("sync_bloques")
        print("ROJO  sync_bloques — no existe el doc de bloques (generalo: armar_bloques.py)")
    else:
        rc, out = correr("sync_bloques.py", guion)
        m = re.search(r"coinciden: (\d+) · difieren: (\d+) · huérfanos: (\d+)", out)
        coin, dif, hue = map(int, m.groups()) if m else (0, 0, 0)
        # 13-11 (H76, primera tanda con TODAS las piezas VO sobre b-roll): no hay bloques de Veo que comparar — el doc
        # sólo trae «EL VO», que armar_bloques copia verbatim del guión. «coinciden 0» ahí no es un parser ciego, es que
        # no hay sujeto. Sólo si el spec declara `vo_sobre_broll` en TODOS los creativos y sync no vio nada raro.
        try:
            _cre = {}
            for _sp in carpeta.glob("_bloques-*.json"):
                _cre.update(json.loads(_sp.read_text(encoding="utf-8")).get("creativos") or {})
            todo_vo = bool(_cre) and all(c.get("vo_sobre_broll") for c in _cre.values())
        except Exception:  # noqa: BLE001
            todo_vo = False
        if todo_vo and not rc and coin == dif == hue == 0:
            print(f"n/a   sync_bloques — las {len(_cre)} piezas son VO sobre b-roll: sin bloques de Veo "
                  f"(«EL VO» del doc sale verbatim del guión)")
        elif rc or coin == 0:
            rojos.append("sync_bloques")
            eti = "coinciden: 0 = el parser no ve los bloques (verde ciego)" if coin == 0 else ""
            det = [l for l in out.splitlines() if l.strip().startswith("[")][:10]
            print(f"ROJO  sync_bloques — coinciden {coin} · difieren {dif} · huérfanos {hue}  {eti}")
            for l in det:
                print("   " + l.strip())
        else:
            print(f"ok    sync_bloques — {coin}/{coin}")

    # 4 · prompts de imagen
    if bloques is not None:
        rc, out = correr("qa_prompts_imagen.py", bloques, guion)
        m = re.search(r"(\d+) de (\d+) prompts madre", out)
        mal, tot = map(int, m.groups()) if m else (0, 0)
        if rc or tot == 0:
            rojos.append("qa_prompts_imagen")
            eti = "0 de 0 = no encontró prompts (verde ciego)" if tot == 0 else ""
            det = [l for l in out.splitlines() if "NO" in l][:10]
            print(f"ROJO  qa_prompts_imagen — {mal} de {tot} incumplen  {eti}")
            for l in det:
                print("   " + l.strip())
        else:
            print(f"ok    qa_prompts_imagen — {tot}/{tot}")

    # 4.bis · ¿el hook, la skill, CLAUDE.md y reglas/ dicen la regla VIGENTE? (30-09: el hook
    # empujaba «la dosis no va» sobre un TEXTO DEL CLIENTE). Aviso, no corta la tanda: es drift
    # de documentación, pero se arregla antes de seguir (scripts/verificar/consistencia_reglas.py).
    rc, out = correr("scripts/verificar/consistencia_reglas.py")
    if rc:
        print("~     consistencia_reglas — hay frases VIEJAS en lo que el modelo lee primero:")
        for l in [l for l in out.splitlines() if l.startswith("VIEJO")][:8]:
            print("   " + l.strip())
    else:
        print("ok    consistencia_reglas — hook · skill · CLAUDE.md · reglas/ al día")

    # 4.ter · TEXTO DEL CLIENTE = VERBATIM (01-10, Leandro: «¿en los PDF estás usando los guiones exactos del
    # docx?»): cada oración del guión de trabajo (y del PDF) se busca palabra por palabra en el `.docx.md` del
    # cliente. Sólo corre si la tanda declara TEXTO DEL CLIENTE y el docx está en `Downloads/<TANDA>/_referencias/`.
    tanda_dl = TN.dl_dir(Path(carpeta).name)   # (16-10) H29 · R76 (→ H29) · R75-H19 …
    if "TEXTO DEL CLIENTE:" in Path(guion).read_text(encoding="utf-8") and list((tanda_dl / "_referencias").glob("*.docx.md")):
        rc, out = correr("scripts/verificar/guion_vs_cliente.py", Path(carpeta).name)   # 10-10: `R74-10S` = su variante
        if rc:
            rojos.append("guion_vs_cliente")
            print("ROJO  guion_vs_cliente — el guión o el PDF NO dicen lo que escribió el cliente (corregir o `CAMBIO DECLARADO:`)")
            for l in [l for l in out.splitlines() if "difiere en" in l or "no aparece igual" in l][:10]:
                print("   " + l.strip())
        else:
            for l in [l for l in out.splitlines() if "CAMBIO DECLARADO" in l]:
                print("      " + l.strip())
            print("ok    guion_vs_cliente — texto del cliente verbatim en el guión y en el PDF")

    # 4.quater · PLANOS de la referencia ↔ PROMPTS (01-10, OK de Leandro; R68-c1 llegó a edición sin los 4
    # planos del hook): cada plano que pide material tiene su entrada o va `PLANO FUERA:`. Corta desde R70
    # (lo anterior ya está generado: ahí avisa). Corre si hay planos medidos: preflight, análisis o auditoría
    # (03-10: R70/R71 no tienen preflight y el gate NO corría). Desde 03-10 también mide si una pieza VO tiene
    # el guión más largo que su referencia y menos clips de los que lo cubren (Leandro: «más planos»).
    R_ = tanda_dl / "_referencias"
    # 12-11 (H74 c4): también si el spec declara `off_screen` — ese control (spec ↔ doc) no necesita la referencia
    _sp = next(iter(sorted(Path(carpeta).glob("_bloques-*.json"))), None)
    _off = bool(_sp) and _OS.declarados(json.loads(_sp.read_text(encoding="utf-8")), carpeta)
    if (list((R_ / "_preflight").glob("*.planos.txt")) or list((R_ / "_analisis").glob("*.json"))
            or list((R_ / "_auditoria").glob("*.md")) or _off):
        rc, out = correr("scripts/verificar/planos_vs_prompts.py", TN.canon(carpeta.name))
        nro = int(re.sub(r"\D", "", tanda_dl.name.split("-")[0]) or 0)
        if tanda_dl.name.upper().startswith("H"):   # (16-10) las H son todas posteriores a R70: el gate corta
            nro = 999
        # 07-11: el «⚠» ya no es sólo «plano sin prompt»: también habla/espacio (avisos) y «⛔ espacio» (rojo) → se cuentan aparte
        lin = out.splitlines()
        faltan_ = [l.strip() for l in lin if "falta: plano" in l]
        esp_rojo = [l.strip() for l in lin if "⛔ espacio" in l]
        off_rojo = [l.strip() for l in lin if "⛔ off-screen" in l]
        avisos_ = [l.strip() for l in lin if "⚠" in l]
        det = faltan_ + esp_rojo + off_rojo + avisos_
        resumen = " · ".join(x for x in (
            f"{len(faltan_)} plano(s) de la referencia sin prompt ni `PLANO FUERA:`" if faltan_ else "",
            f"{len(esp_rojo)} espacio(s) con lugares distintos en sus prompts" if esp_rojo else "",
            f"{len(off_rojo)} prompt(s) que nombran lo que su `off_screen` deja fuera de cuadro" if off_rojo else "",
            f"{len(avisos_)} aviso(s) (habla a cámara / mismo espacio / guión largo; no cortan)" if avisos_ else "") if x)
        if rc and nro >= 70:
            rojos.append("planos_vs_prompts")
            print(f"ROJO  planos_vs_prompts — {resumen or 'rc != 0'}")
        elif rc or det:
            print(f"~     planos_vs_prompts — {resumen or 'rc != 0'}" + (" (avisa; corta desde R70)" if rc else ""))
        else:
            print("ok    planos_vs_prompts — cada plano de las referencias tiene su prompt")
        for l in det[:8]:
            print("   " + l[:170])

    # 5 · el config del PDF contra la Matriz — el papel que ve Leandro
    cfg = next(iter(carpeta.glob("_pdf-*.json")), None)
    if cfg is not None:
        viejos = pdf_desfasado(cfg, guion)
        if viejos:
            rojos.append("pdf_config")
            print(f"ROJO  pdf_config — {len(viejos)} creativo(s) con el hook o el formato viejos "
                  f"({cfg.name}); regenerá el PDF después de corregir")
            for l in viejos[:10]:
                print("   " + l)
        else:
            print("ok    pdf_config — hooks y formatos al día contra la Matriz")

    # 6 · COHERENCIA guión ↔ producción. Va después de sync_bloques porque necesita el doc de
    # bloques generado, y antes del calco porque es lo que se arregla ANTES de promptear.
    if bloques is not None:
        rc, out = correr("qa_coherencia.py", guion)
        vistos = re.search(r"— (\d+) creativos con imagen", out)
        n = int(vistos.group(1)) if vistos else 0
        if rc or n == 0:
            rojos.append("qa_coherencia")
            eti = "0 creativos = el parser no ve las imágenes (verde ciego)" if n == 0 else ""
            print(f"ROJO  qa_coherencia — guión ↔ producción  {eti}")
            for l in (l.strip() for l in out.splitlines() if re.match(r"^\s{3}c\d+", l)):
                print("   " + l[:150])
        else:
            print(f"ok    qa_coherencia — {n}/{n} creativos, guión y producción cierran")

    # 7 · el CALCO contra el winner base — solo si la tanda declara de qué video sale cada pieza.
    # Los otros gates empujan a ALEJARSE del original (qa_tanda para adentro, qa_cruzado para
    # atrás) y ninguno tira para el otro lado: sin esto, una tanda «calco de winners» se despega
    # del modelo sola, sin que nadie lo decida.
    calco = bool(re.search(r"^## \d+ [·\-].*\bv\d\d\b", guion.read_text(encoding="utf-8"), re.M))
    if calco:
        rc, out = correr("qa_calco.py", guion)
        if rc:
            rojos.append("qa_calco")
            det = [l.strip() for l in out.splitlines()
                   if re.match(r"^\s{3}c\d+:", l) or l.strip().startswith("(!)")]
            print(f"ROJO  qa_calco — {len(det)} desvío(s) del winner base")
            for l in det[:12]:
                print("   " + l)
        else:
            n = len(re.findall(r"^c\d+\s", out, re.M))
            print(f"ok    qa_calco — {n}/{n} siguen a su winner")
            for e in (l.strip() for l in out.splitlines() if l.strip().startswith("(!)")):
                print(f"      {e}")

    print()
    if rojos:
        print(f"NO CUMPLE — en rojo: {', '.join(rojos)}")
        return 1
    print(f"TANDA OK — los {4 + (cfg is not None) + calco + (bloques is not None)} controles en "
          f"verde ({guion.name})")
    return 0


def pdf_desfasado(cfg_path, guion):
    """El config del PDF copia a mano el hook y el formato de cada pieza, y NINGÚN gate lo miraba.

    En R39 el PDF entregado mostraba cuatro hooks viejos —los previos a la corrección de «el
    síntoma va en la primera oración»— porque la corrección se aplicó al guión y el config quedó
    donde estaba. El PDF es lo único que Leandro lee entero: si miente, da igual que el guión esté
    bien. Compara contra la columna Hook de la Matriz del día, normalizando.
    """
    import json, unicodedata

    def norm(s):
        # el hook de un dualcast vive en la matriz como `VO: "…"`; el PDF lo escribe sin la
        # marca de quién habla. La marca no es el hook.
        # ⚠ 2026-08-19: las comillas angulares van PRIMERO. En la Matriz el hook está entre «…»,
        # así que el regex de abajo —anclado en ^— no matcheaba y la marca `VO:` sobrevivía sólo
        # de ese lado: **todo hook de dualcast salía en rojo falso**. Se veía sólo en las tandas
        # con dualcast, que es lo que lo mantuvo escondido.
        s = str(s).strip().strip('«»"')
        s = re.sub(r"^\s*(VO|A)\s*:\s*", "", s)
        s = unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()
        return re.sub(r"[^a-z0-9 ]", " ", s).split()

    try:
        cfg = json.loads(Path(cfg_path).read_text(encoding="utf-8"))
    except Exception as e:
        return [f"no puedo leer el config: {e}"]
    # Las columnas se ubican POR SU ENCABEZADO, no por posición. Antes el hook se leía como
    # `celdas[-4]`, que sólo acierta si la Matriz tiene exactamente el ancho de R39: en R40, con
    # cinco columnas, ese índice cae en el ángulo y el gate habría comparado cualquier cosa
    # ([[gates-ciegos-y-gates-que-mienten]] — el eje que mide la columna equivocada).
    matriz, i_hook, i_base, n_col, prev = {}, None, None, 0, []
    for l in Path(guion).read_text(encoding="utf-8").splitlines():
        celdas = [c.strip() for c in l.split("|")]
        # UN ENCABEZADO ES LA LÍNEA ANTERIOR AL SEPARADOR `|---|`. Buscar «hook» en cualquier
        # línea con pipes enganchaba una FILA de la tabla de correcciones —«"tinnitus" en el hook
        # o el dolor»— y a partir de ahí el gate leía la columna equivocada.
        if set("".join(celdas)) <= set("-: ") and len(celdas) > 4 and i_hook is None:
            bajo = [c.lower() for c in prev]
            if any(c.strip() == "hook" or c.strip().endswith(" hook") for c in bajo):
                i_hook = next(i for i, c in enumerate(bajo) if "hook" in c)
                i_base = next((i for i, c in enumerate(bajo) if "base" in c), 3)
                n_col = len(prev)
            prev = celdas; continue
        if i_hook is not None and len(celdas) == n_col and celdas[1].isdigit():
            matriz[int(celdas[1])] = (celdas[i_hook].strip('"'), celdas[i_base])
        prev = celdas
    if i_hook is None:
        return ["la Matriz del día no tiene columna **Hook**: sin ella este gate no puede "
                "comparar nada. Agregala al guión (es lo que evita entregar el PDF con hooks viejos)."]
    malos = []
    for c in cfg.get("creativos", []):
        n = c.get("n")
        if n not in matriz:
            continue
        hook_md, fmt_md = matriz[n]
        # SANIDAD DEL VALOR, no sólo coincidencia: `armar_pdf_config.py` lee la misma tabla, así
        # que si los dos parsean mal **coinciden en la basura y el gate se pone verde**. Pasó:
        # ambos devolvieron «✅» y esto dijo «hooks al día». Un hook tiene oraciones, no un tilde.
        if len(norm(hook_md)) < 5:
            malos.append(f"c{n}: la Matriz devuelve «{hook_md[:30]}» como hook — el gate está "
                         f"leyendo la columna equivocada, no lo tomes por bueno")
            continue
        # el hook del PDF puede venir recortado: alcanza con que sea PREFIJO del de la matriz
        h_pdf, h_md = norm(c.get("hook", "")), norm(hook_md)
        if h_pdf and h_md[:len(h_pdf)] != h_pdf:
            malos.append(f"c{n} hook: PDF «{c['hook'][:52]}» ≠ matriz «{hook_md[:52]}»")
        base_md = next((b for b in ("dualcast", "vox-pop", "faceless", "pizarr", "animado",
                                    "talking-head") if b in fmt_md.lower()), None)
        if base_md and base_md not in c.get("formato", "").lower():
            malos.append(f"c{n} formato: PDF «{c.get('formato','')[:40]}» no dice {base_md.upper()}")
    return malos


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__); sys.exit(2)
    sys.exit(main(args[0], "--fijar" in sys.argv))
