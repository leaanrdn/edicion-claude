"""(0.7.2.35, Leandro 23-11 «Cola Flow AUTÓNOMA») lo que el PUENTE hace solo, sin Claude ni Leandro:

  I · PIEZA COMPLETA: cuando TODOS los clips de video de una pieza están bajados (lado corto ≥ 1080, en su destino) se anota UNA vez
      en `<tanda>/_flow/piezas_completas.jsonl` {pieza, carpeta, tanda, hora, archivos} y en el log del puente
      («PIEZA COMPLETA pNN · <carpeta>»). La vigía de Claude lo escucha y lanza el editor. Cola Flow NO edita: sólo avisa.
      `regenerar pNN` la reabre (renglón {pieza, reabierta}) y se vuelve a avisar cuando esté completa de nuevo.
  D · GPU DE BRAVE COLGADA: con la sonda (captura liviana, sólo Page.getLayoutMetrics) cada SONDA_S mientras la corrida corre;
      2+ sin respuesta seguidas (foto.control.no_dibuja) → mata SÓLO el brave.exe con `--type=gpu…` (Brave lo vuelve a crear),
      espera y hace F5 forzado de la pestaña de la corrida. Con un desafío o costo ≠ 0 a la vista no toca nada (es de Leandro).
      Nunca una ventana de consola (sin_ventana.kwargs_sin_ventana; matar = TerminateProcess por os.kill, sin proceso).
  E · RESOLUCIÓN DE BAJADA: `bajo_1080(base)` mide con ffprobe (sin ventana) los clips de los manifiestos y lista los < 1080.

Sólo stdlib. Lo usa puente_flow.py (hilo «autonomia» del servidor, `estado`, `rebajar-1080`, `regenerar`). Pruebas:
_pruebas/prueba_autonomia.py.
"""
from __future__ import annotations

import json
import os
import re
import signal
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
TANDA_RX = re.compile(r"^[^\W_][\w\- ]{0,60}$")   # sin barras ni puntos (igual criterio que puente_flow.TANDA_RX)

DEF = {   # se pisan con el bloque «autonomia» de selectores.json (igual en las dos copias)
    "piezas_cada_s": 20,        # I: cada cuánto mira los manifiestos
    "lado_min": 1080,           # I/E: lado corto mínimo de un clip bajado
    "sonda_s": 120,             # D: cada cuánto la sonda (sólo con la corrida corriendo)
    "gpu_umbral": 2,            # D: sondas/capturas seguidas sin respuesta
    "gpu_enfriar_s": 600,       # D: entre dos reinicios de la GPU
    "gpu_f5_tras_s": 8,         # D: espera entre matar la GPU y el F5
    "gpu_auto": True,           # D: False = sólo el aviso (como 0.7.2.34)
    "inusual_retoma": True,     # C: (Leandro 23-11 «RETOMA SIEMPRE TÚ») el FRENO TOTAL del inusual se levanta solo tras la espera
    "inusual_retoma_s": 600,    # C: espera prudente desde el aviso de Flow
}


def hora() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def config(selectores: Path | None = None) -> dict:
    c = dict(DEF)
    try:
        d = json.loads((selectores or AQUI / "selectores.json").read_text(encoding="utf-8")).get("autonomia") or {}
        c.update({k: v for k, v in d.items() if k in DEF})
    except Exception:
        pass
    return c


def _sin_ventana() -> dict:
    try:
        sys.path.insert(0, str(RAIZ / "scripts" / "sistema"))
        from sin_ventana import kwargs_sin_ventana   # noqa: E402
        return kwargs_sin_ventana(detach=False)
    except Exception:
        return {"creationflags": 0x08000000} if os.name == "nt" else {}


# ------------------------------------------------------------------ medir (E · I)
_CACHE: dict = {}


def medir_ffprobe(p: Path) -> tuple[int, int] | None:
    try:
        st = p.stat()
    except OSError:
        return None
    k = (str(p), st.st_mtime_ns, st.st_size)
    if k in _CACHE:
        return _CACHE[k]
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "json", str(p)],
                           capture_output=True, text=True, timeout=30, **_sin_ventana())
        s = (json.loads(r.stdout or "{}").get("streams") or [{}])[0]
        wh = (int(s["width"]), int(s["height"])) if s.get("width") else None
    except Exception:
        wh = None
    _CACHE[k] = wh
    return wh


def ruta_de(v: str, downloads: Path) -> Path:
    """Las variantes del manifiesto vienen «Downloads/<tanda>/…» (relativas a la carpeta del usuario)."""
    v = str(v).replace("\\", "/")
    return downloads.parent / v if v.startswith("Downloads/") else downloads / v


def manifiesto(base: Path, item_id: str) -> dict | None:
    p = base / "_flow" / "extension" / f"{item_id}.json"
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def en_disco(m: dict, downloads: Path) -> tuple[list[str], list[str]]:
    """(las del manifiesto que están, las que no). Una variante «x (1).mp4» que `elegir.py` ya renombró a su `destino` cuenta
    por el destino (en vivo FORMATOS-13 p01-a1: el manifiesto dice «p01-a1 (1).mp4» y en el disco está «p01-a1.mp4»)."""
    vs = [str(v) for v in m.get("variantes") or [] if v]
    hay = [v for v in vs if ruta_de(v, downloads).exists()]
    faltan = [v for v in vs if v not in hay]
    dest = str(m.get("destino") or "")
    if faltan and dest and dest not in hay and ruta_de(dest, downloads).exists():
        hay.append(dest)
        faltan = faltan[1:]
    return hay, faltan


def bajo_1080(base: Path, downloads: Path, medir=medir_ffprobe, lado_min: int = DEF["lado_min"]) -> list[dict]:
    """E: los clips de video bajados con lado corto < lado_min (o sin medir): [{id, archivo, ancho, alto}]."""
    out = []
    for x in sorted((base / "_flow" / "extension").glob("*.json")):
        if x.name.startswith("_"):
            continue
        try:
            m = json.loads(x.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not str(m.get("tipo") or "").startswith("video"):
            continue
        hay, faltan = en_disco(m, downloads)
        for v in hay + faltan:
            p = ruta_de(v, downloads)
            wh = medir(p) if p.exists() else None
            if not wh or min(wh) < lado_min:
                out.append({"id": m.get("id"), "archivo": str(v), "ancho": wh[0] if wh else None, "alto": wh[1] if wh else None})
    return out


# ------------------------------------------------------------------ I · PIEZA COMPLETA
def base_de_foto(foto: dict | None, downloads: Path) -> Path | None:
    li = (foto or {}).get("lista") or {}
    t = str(li.get("tanda") or "")
    if li.get("origen") not in (None, "cola") or not TANDA_RX.match(t):
        return None
    b = downloads / t
    return b if (b / "_flow" / "cola.json").is_file() else None


def leer_registro(base: Path) -> list[dict]:
    p = base / "_flow" / "piezas_completas.jsonl"
    out = []
    try:
        for l in p.read_text(encoding="utf-8").splitlines():
            try:
                d = json.loads(l)
                if isinstance(d, dict) and d.get("pieza"):
                    out.append(d)
            except ValueError:
                continue
    except OSError:
        pass
    return out


def completas_vigentes(reg: list[dict]) -> dict[str, dict]:
    """La última palabra por pieza: un {reabierta} (regenerar) la saca."""
    v: dict[str, dict] = {}
    for d in reg:
        if d.get("reabierta"):
            v.pop(d["pieza"], None)
        else:
            v[d["pieza"]] = d
    return v


def anotar(base: Path, d: dict) -> None:
    p = base / "_flow" / "piezas_completas.jsonl"
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")


def piezas_de_cola(base: Path) -> dict[str, dict]:
    cola = json.loads((base / "_flow" / "cola.json").read_text(encoding="utf-8"))
    out: dict[str, dict] = {}
    for it in cola.get("items") or []:
        if not isinstance(it, dict) or not it.get("pieza"):
            continue
        p = out.setdefault(it["pieza"], {"carpeta": it.get("carpeta"), "videos": [], "items": []})
        p["items"].append(it)
        if str(it.get("tipo") or "").startswith("video"):
            p["videos"].append(it["id"])
    return out


def falta_de_pieza(base: Path, downloads: Path, ids: list[str], medir=medir_ffprobe, lado_min: int = DEF["lado_min"]) -> tuple[str | None, list[str]]:
    """(qué falta | None, archivos). Completa = cada video con manifiesto, ≥1 variante, todas en disco y ≥ lado_min."""
    archivos: list[str] = []
    for i in ids:
        m = manifiesto(base, i)
        if not m:
            return f"{i}: sin manifiesto", archivos
        hay, faltan = en_disco(m, downloads)
        if not hay and not faltan:
            return f"{i}: sin bajar", archivos
        if faltan:
            return f"{i}: {faltan[0]} no está en el disco", archivos
        for v in hay:
            p = ruta_de(v, downloads)
            wh = medir(p)
            if not wh or min(wh) < lado_min:
                return f"{i}: {Path(v).name} en {('x'.join(map(str, wh)) if wh else 'sin medir')} (< {lado_min})", archivos
            archivos.append(str(v))
    return None, archivos


def revisar_piezas(base: Path, downloads: Path, medir=medir_ffprobe, log=None, lado_min: int = DEF["lado_min"]) -> list[dict]:
    """Anota UNA vez cada pieza que se completó. Devuelve las nuevas."""
    ya = completas_vigentes(leer_registro(base))
    nuevas = []
    for pieza, info in piezas_de_cola(base).items():
        if pieza in ya or not info["videos"]:
            continue
        falta, archivos = falta_de_pieza(base, downloads, info["videos"], medir, lado_min)
        if falta:
            continue
        d = {"pieza": pieza, "carpeta": info["carpeta"], "tanda": base.name, "hora": hora(), "archivos": archivos}
        anotar(base, d)
        nuevas.append(d)
        if log:
            log(f"PIEZA COMPLETA {pieza} · {info['carpeta']} ({len(archivos)} clips)")
    return nuevas


def ids_regenerar(cola: dict, pieza: str) -> list[str]:
    """F: los ítems de la pieza, imágenes primero (madres antes que derivadas) y después los videos."""
    its = [i for i in cola.get("items") or [] if isinstance(i, dict) and i.get("pieza") == pieza and i.get("id")]
    img = [i for i in its if i.get("tipo") == "imagen"]
    img = [i for i in img if not i.get("derivada_de")] + [i for i in img if i.get("derivada_de")]
    return [i["id"] for i in img] + [i["id"] for i in its if i.get("tipo") != "imagen"]


def reabrir(base: Path, pieza: str, motivo: str = "regenerar") -> None:
    anotar(base, {"pieza": pieza, "reabierta": hora(), "motivo": motivo})


# ------------------------------------------------------------------ REELEGIR (0.7.2.36, Leandro 23-11 «Monje = la 1, rehacé»)
def _norm(s: str) -> str:
    """Gemela de CF.norm (comun.js): sin tildes, guiones/comillas tipográficas parejas, minúscula, espacios colapsados."""
    import unicodedata
    s = "".join(c for c in unicodedata.normalize("NFD", str(s or "")) if unicodedata.category(c) != "Mn")
    s = re.sub("[‐-―−]", "-", s)
    s = re.sub("[‘’‛ʼ´`]", "'", s)
    s = re.sub("[“”]", '"', s)
    return re.sub(r"\s+", " ", s.lower()).strip()


def dependientes(cola: dict, item_id: str) -> list[str]:
    """Gemela de CF.dependientesDe (comun.js): los ítems que USAN a item_id, directo o en cadena (depende_de · derivada_de · su
    `ren` en «Iniciar», adjuntos o ingredientes), en el orden de la cola. reelegir los manda de nuevo a pendiente."""
    its = [i for i in cola.get("items") or [] if isinstance(i, dict) and i.get("id")]
    nom = lambda s: _norm(re.sub(r"\.(png|jpe?g|webp)$", "", str(s or ""), flags=re.I))
    ya, frente = {item_id}, [item_id]
    while frente:
        sig = []
        for f in frente:
            fi = next((i for i in its if i["id"] == f), None)
            ren = nom(fi["ren"]) if fi and fi.get("ren") else ""
            for i in its:
                if i["id"] in ya:
                    continue
                nombres = [i.get("iniciar"), *(i.get("adjuntos") or []), *(i.get("ingredientes") or [])]
                usa = (f in (i.get("depende_de") or []) or i.get("derivada_de") == f
                       or (bool(ren) and any(isinstance(n, str) and nom(n) == ren for n in nombres)))
                if usa:
                    ya.add(i["id"])
                    sig.append(i["id"])
        frente = sig
    return [i["id"] for i in its if i["id"] != item_id and i["id"] in ya]


def mover_a_old(p: Path) -> Path | None:
    """Mueve p a <su carpeta>/_old/ (nunca pisa: «nombre__HHMMSS» si ya hay uno). Devuelve el destino, o None si p no está."""
    if not p.is_file():
        return None
    d = p.parent / "_old"
    d.mkdir(exist_ok=True)
    q = d / p.name
    if q.exists():
        q = d / f"{p.stem}__{datetime.now().strftime('%H%M%S')}{p.suffix}"
    n = 1
    while q.exists():
        q = d / f"{p.stem}__{datetime.now().strftime('%H%M%S')}-{n}{p.suffix}"
        n += 1
    p.replace(q)
    return q


def copias_elegida(base: Path, item_id: str) -> list[Path]:
    """La copia de la elegida que deja elegidaADisco (`_flow/elegidas/<id>.png|.jpg`: la extensión la baja con el tipo de Flow)."""
    d = base / "_flow" / "elegidas"
    return sorted(x for x in d.glob(f"{item_id}.*") if x.is_file()) if d.is_dir() else []


def bajadas_del_destino(destino: Path) -> list[Path]:
    """El destino y sus copias de Chrome (`uniquify`: «x (1).mp4», «x (2).mp4»; la numeración __vK): todo lo bajado de ESE ítem
    aunque el manifiesto ya no lo nombre (en vivo 23-11 p13-a3: el manifiesto dice «p13-a3 (1).mp4» y «p13-a3.mp4» también es
    del monje viejo). «p13-a10» no es de «p13-a1»."""
    if not destino.parent.is_dir():
        return []
    rx = re.compile(r"^" + re.escape(destino.stem) + r"(__v\d+)?( \(\d+\))?" + re.escape(destino.suffix) + r"$", re.I)
    return sorted(x for x in destino.parent.iterdir() if x.is_file() and rx.match(x.name))


def viejos_de_reelegir(base: Path, downloads: Path, cola: dict, item_id: str) -> dict[str, list[Path]]:
    """Lo que pasa a `_old/` cuando la elegida de item_id cambia: su copia en _flow/elegidas/ y su `destino` si está (bajo la
    clave item_id) · de cada dependiente: lo bajado (en_disco del manifiesto), su copia de elegida y su manifiesto (si no, `cola
    --estado` lo repondría «listo» con lo de antes). Sólo lo que existe."""
    out: dict[str, list[Path]] = {}
    it = next((i for i in cola.get("items") or [] if isinstance(i, dict) and i.get("id") == item_id), {}) or {}
    propio = copias_elegida(base, item_id)
    if it.get("destino") and ruta_de(it["destino"], downloads).is_file():
        propio.append(ruta_de(it["destino"], downloads))
    out[item_id] = propio
    for d in dependientes(cola, item_id):
        m = manifiesto(base, d)
        ps = [ruta_de(v, downloads) for v in (en_disco(m, downloads)[0] if m else [])]
        di = next((i for i in cola.get("items") or [] if isinstance(i, dict) and i.get("id") == d), {}) or {}
        dest = (m or {}).get("destino") or di.get("destino")
        if dest:
            ps += bajadas_del_destino(ruta_de(dest, downloads))
        ps += copias_elegida(base, d)
        mp = base / "_flow" / "extension" / f"{d}.json"
        if mp.is_file():
            ps.append(mp)
        out[d] = [p for p in dict.fromkeys(ps) if p.is_file()]
    return out


def lineas_piezas(base: Path | None) -> list[str]:
    if not base:
        return []
    return [f"PIEZA COMPLETA {p} · {d.get('carpeta')} ({str(d.get('hora') or '')[11:16]}, {len(d.get('archivos') or [])} clips)"
            for p, d in completas_vigentes(leer_registro(base)).items()]


# ------------------------------------------------------------------ D · GPU de Brave
GPU_RX = re.compile(r"--type=gpu(?:-process)?\b")


def pids_gpu(filas: list[dict]) -> list[int]:
    """De [{ProcessId, Name, CommandLine}] los brave.exe del proceso de GPU, y SÓLO ésos."""
    out = []
    for f in filas or []:
        if str(f.get("Name") or "brave.exe").lower() != "brave.exe":
            continue
        if GPU_RX.search(str(f.get("CommandLine") or "")):
            try:
                out.append(int(f["ProcessId"]))
            except (KeyError, TypeError, ValueError):
                continue
    return out


def listar_brave() -> list[dict]:
    if os.name != "nt":
        return []
    ps = ("Get-CimInstance Win32_Process -Filter \"Name='brave.exe'\" | "
          "Select-Object ProcessId,Name,CommandLine | ConvertTo-Json -Compress")
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps], capture_output=True, text=True,
                           timeout=30, **_sin_ventana())
        d = json.loads(r.stdout or "[]")
        return d if isinstance(d, list) else [d]
    except Exception:
        return []


def matar_pid(pid: int) -> bool:
    try:
        os.kill(pid, signal.SIGTERM)   # en Windows = TerminateProcess: sin proceso nuevo, sin ventana
        return True
    except OSError:
        return False


class Vigia:
    """Un tic por vuelta del hilo del servidor (o de la prueba). `encolar(accion, datos)` deja una tarea para la extensión."""

    def __init__(self, downloads: Path, log, encolar, cfg: dict | None = None, medir=medir_ffprobe, listar=listar_brave,
                 matar=matar_pid, ahora=time.time):
        self.dl, self.log, self.encolar, self.cfg = downloads, log, encolar, {**DEF, **(cfg or {})}
        self.medir, self.listar, self.matar, self.ahora = medir, listar, matar, ahora
        self.t_piezas = self.t_sonda = 0.0
        self.t_gpu = -1e12
        self.nd_visto = None      # el no_dibuja.t que ya se atendió
        self.f5_en = None         # cuándo toca el F5 tras matar la GPU
        self.f5_tab = None
        self.inu_hecho = None     # el inusual (su hora) que ya se retomó

    def retomar_inusual(self, f: dict, now: float, cuenta: bool) -> bool:
        """C: FRENO TOTAL del inusual (foto.inusual.espera == 'freno') sin desafío ni costo ≠ 0 (freno_cuenta) ni pausa sólo-panel →
        pasada la espera, el mismo Seguir que Claude mandaba a mano (`seguir --avisado`). La pausa «no cambio de cuenta sola»
        ('cuenta') NO: cambiar de cuenta tras un inusual sigue con un Seguir de alguien."""
        inu = f.get("inusual") or {}
        if not self.cfg["inusual_retoma"] or inu.get("espera") != "freno" or cuenta or f.get("solo_panel"):
            return False
        try:
            t0 = datetime.strptime(str(inu.get("t") or ""), "%Y-%m-%d %H:%M:%S").timestamp()
        except ValueError:
            return False
        if inu.get("t") == self.inu_hecho or now - t0 < self.cfg["inusual_retoma_s"]:
            return False
        self.inu_hecho = inu.get("t")
        self.encolar("seguir", {"avisado": True, "retoma_sola": True})
        self.log(f"Actividad inusual de las {str(inu.get('t'))[11:16]} en {inu.get('cuenta') or '?'}: sin desafío ni costo y pasaron "
                 f"{round((now - t0) / 60)} min → sigo sola (Leandro 23-11 «RETOMA SIEMPRE TÚ»)")
        return True

    def tic(self, foto: dict | None) -> None:
        now = self.ahora()
        f = foto or {}
        run = f.get("run") or {}
        # I
        if now - self.t_piezas >= self.cfg["piezas_cada_s"]:
            self.t_piezas = now
            b = base_de_foto(f, self.dl)
            if b:
                try:
                    revisar_piezas(b, self.dl, self.medir, self.log, self.cfg["lado_min"])
                except Exception as e:
                    self.log(f"piezas completas: no pude revisar ({e!r})"[:200])
        # D · el F5 pendiente tras matar la GPU
        if self.f5_en is not None and now >= self.f5_en:
            self.f5_en = None
            self.encolar("f5", {"forzar": True, **({"pestana": self.f5_tab} if self.f5_tab else {})})
            self.log("GPU de Brave: F5 forzado de la pestaña de la corrida (lo que no se vio llegar queda DUDOSO y lo resuelve la corrida)")
            return
        cuenta = bool(f.get("freno_cuenta")) or bool((f.get("inusual") or {}).get("desafio"))
        if self.retomar_inusual(f, now, cuenta):
            return
        if not self.cfg["gpu_auto"]:
            return
        nd = (f.get("control") or {}).get("no_dibuja") if isinstance(f.get("control"), dict) else None
        if isinstance(nd, dict) and (nd.get("n") or 0) >= self.cfg["gpu_umbral"] and nd.get("t") != self.nd_visto:
            if cuenta:
                return   # un desafío o costo: es de Leandro, no se toca nada
            if now - self.t_gpu < self.cfg["gpu_enfriar_s"]:
                return
            self.nd_visto = nd.get("t")
            pids = pids_gpu(self.listar())
            if not pids:
                self.log("GPU de Brave: no dibuja, pero no encontré el proceso de GPU (brave.exe --type=gpu)")
                return
            ok = [p for p in pids if self.matar(p)]
            self.t_gpu = now
            self.f5_en = now + self.cfg["gpu_f5_tras_s"]
            self.f5_tab = run.get("tabId")
            self.log(f"GPU de Brave colgada ({nd.get('n')} sin respuesta): maté el proceso de GPU (pid {', '.join(map(str, ok)) or '—'}); "
                     f"F5 en {self.cfg['gpu_f5_tras_s']} s")
            return
        # D · la sonda: sólo con la corrida corriendo y sin nada de Leandro a la vista
        if run.get("estado") == "corriendo" and not cuenta and now - self.t_sonda >= self.cfg["sonda_s"]:
            self.t_sonda = now
            self.encolar("captura", {"sonda": True, **({"pestana": run.get("tabId")} if run.get("tabId") else {})})
