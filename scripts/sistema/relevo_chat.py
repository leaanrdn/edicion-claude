# -*- coding: utf-8 -*-
"""RELEVO DE CHAT (28-10, Leandro aprobó «2 b» y el cierre de chats inactivos). Dos usos:

1. CHAT INACTIVO (`.claude/hooks/chat_inactivo.py`): abre una pestaña nueva de la extensión con el prompt PRECARGADO
   (`vscode://anthropic.claude-code/open?prompt=…`, sin enviarlo) con `os.startfile` — sin ventana de consola.
2. NON-STOP SIN NADIE MIRANDO (`control_contexto.py`, al CORTE de contexto en un PUNTO SEGURO, con
   `nonstop.py on --relevo probar|on`): checkpoint + línea en la cola + `claude -p "<prompt>" --output-format json
   --session-id <uuid> -n "<H> · chat <N>"` en segundo plano SIN ventana (sin_ventana.kwargs_sin_ventana(detach=True);
   nunca DETACHED_PROCESS). El chat viejo queda marcado (`~/.claude/control_contexto/relevo-<sid>.json`): los
   candados le niegan Agent/Workflow/SendMessage y `chat_inactivo.py` le contesta «seguí en <id>».
   Tope: 6 relevos reales por noche (16 h). Probado 28-10: `claude -p` ESPERA a sus agentes y Bash en segundo plano
   (sigue el diálogo con sus avisos y recién ahí sale), así que el chat nuevo puede lanzar editores como siempre.
   El modo de permisos es el del proyecto (`permissions.defaultMode` de los settings, hoy «auto»); no se fuerza nada.

Uso a mano:
  python scripts/sistema/relevo_chat.py --probar <session_id>     qué lanzaría (no lanza ni escribe nada)
  python scripts/sistema/relevo_chat.py --lanzar <session_id>     relevo REAL ya (piloto con Leandro mirando)
  python scripts/sistema/relevo_chat.py --log                     últimos relevos
"""
import datetime as _dt
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import uuid
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DL = Path(os.environ.get("RELEVO_DOWNLOADS") or "C:/Users/user/Downloads")
DIR_ESTADO = Path(os.environ.get("RELEVO_DIR") or os.path.expanduser("~/.claude/control_contexto"))
PROYECTO_CC = Path(os.path.expanduser("~/.claude/projects/c--Users-user-Downloads-EdicionClaude"))
TOPE_NOCHE = 6
VENTANA_NOCHE_H = 16
URI_VSCODE = "vscode://anthropic.claude-code/open?prompt="

RE_COLA = re.compile(r"((?:[A-Za-z]:[\\/]+|Downloads[\\/]+)[^\s\"'`«»<>|*?]*?_SIGUIENTE-SESION\.md)")
RE_PROXIMO = re.compile(r"pr[oó]ximo (?:es|chat:?)\s*«([^»]{3,60})»")


# ── cola de la tanda ────────────────────────────────────────────────────────────────────────────
def _resolver(rel):
    rel = re.sub(r"[\\/]+", "/", rel)
    cands = [Path(rel)]
    if rel.lower().startswith("downloads/"):
        cands.append(DL / rel[len("downloads/"):])
    for c in cands:
        try:
            if c.is_file():
                return c
        except OSError:
            continue
    return None


def ultima_cola(transcript, tope_mb=48):
    """La última `_SIGUIENTE-SESION.md` nombrada en la transcripción que existe en disco (se lee de atrás para adelante,
    de a 4 MB, hasta `tope_mb`)."""
    try:
        tam = os.path.getsize(transcript)
    except OSError:
        return None
    paso, fin = 4 << 20, tam
    with open(transcript, "rb") as f:
        while fin > 0 and tam - fin < tope_mb << 20:
            ini = max(0, fin - paso)
            f.seek(ini)
            txt = f.read(fin - ini + 400).decode("utf-8", "replace").replace("\\\\", "\\")
            for m in reversed(list(RE_COLA.finditer(txt))):
                c = _resolver(m.group(1))
                if c:
                    return c
            fin = ini
    return None


def leer_cola(cola):
    try:
        return Path(cola).read_text(encoding="utf-8", errors="replace")
    except (OSError, TypeError):
        return ""


def primera_linea(texto):
    for l in (texto or "").splitlines():
        if l.strip():
            return l.strip()
    return ""


def proximo_nombre(texto):
    m = RE_PROXIMO.search(texto or "")
    return m.group(1).strip() if m else ""


# ── checkpoint (el de control_contexto.py) ──────────────────────────────────────────────────────
def _control_contexto():
    p = REPO / ".claude" / "hooks" / "control_contexto.py"
    sp = importlib.util.spec_from_file_location("control_contexto_relevo", p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def checkpoint(transcript, sid, trigger):
    return _control_contexto().escribir_checkpoint(transcript, sid, trigger, con_estado=False)


# ── pestaña nueva de la extensión (chat inactivo) ──────────────────────────────────────────────
def uri_pestana(prompt):
    return URI_VSCODE + urllib.parse.quote(prompt, safe="")


def abrir_pestana(prompt):
    """Abre la pestaña con el prompt precargado (no lo envía). os.startfile = ShellExecute: sin consola."""
    if os.environ.get("RELEVO_NO_ABRIR"):
        return False
    try:
        os.startfile(uri_pestana(prompt))      # noqa: S606 — URI propia de la extensión
        return True
    except (OSError, AttributeError):
        return False


# ── relevo NON-STOP ─────────────────────────────────────────────────────────────────────────────
def _settings_merge():
    out = {}
    for p in (Path(os.path.expanduser("~/.claude/settings.json")), REPO / ".claude" / "settings.json",
              REPO / ".claude" / "settings.local.json"):
        try:
            with open(p, encoding="utf-8") as f:
                d = json.load(f)
            out.update({k: v for k, v in d.items() if k != "permissions"})
            if isinstance(d.get("permissions"), dict) and d["permissions"].get("defaultMode"):
                out["_defaultMode"] = d["permissions"]["defaultMode"]
        except (OSError, ValueError):
            continue
    return out


def _claude_exe():
    return shutil.which("claude") or os.path.expanduser(r"~/.local/bin/claude.exe")


def _log(fila):
    DIR_ESTADO.mkdir(parents=True, exist_ok=True)
    with open(DIR_ESTADO / "relevos.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(fila, ensure_ascii=False) + "\n")


def relevos_recientes(horas=VENTANA_NOCHE_H):
    lim = _dt.datetime.now() - _dt.timedelta(hours=horas)
    n = 0
    try:
        with open(DIR_ESTADO / "relevos.jsonl", encoding="utf-8") as f:
            for l in f:
                try:
                    r = json.loads(l)
                    if r.get("modo") == "on" and _dt.datetime.fromisoformat(r["t"]) >= lim:
                        n += 1
                except (ValueError, KeyError):
                    continue
    except OSError:
        pass
    return n


def marca(sid):
    try:
        with open(DIR_ESTADO / f"relevo-{sid}.json", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def plan_relevo(transcript, sid, ruta_checkpoint=""):
    """Qué se lanzaría: {prompt, nombre, cola, cmd, uid}. Sin efectos."""
    cola = ultima_cola(transcript)
    texto = leer_cola(cola)
    base = primera_linea(texto) if cola else ""
    if not base:
        base = f"Leé {ruta_checkpoint or '<checkpoint>'} y seguí."
    prompt = (f"{base} — NON-STOP sigue prendido y NADIE MIRA: relevo automático desde la sesión {sid[:8]} "
              f"(checkpoint {ruta_checkpoint or '—'}). Seguí la cola sin preguntar; lanzá los agentes como siempre y "
              f"esperá sus avisos antes de terminar. Lo que necesite a Leandro → a la cola y a otra tarea.")
    nombre = proximo_nombre(texto) or (f"{Path(cola).parent.name} · relevo" if cola else "relevo NON-STOP")
    uid = str(uuid.uuid4())
    cmd = [_claude_exe(), "-p", prompt, "--output-format", "json", "--session-id", uid, "-n", nombre]
    modo = _settings_merge().get("_defaultMode")
    if modo:
        cmd += ["--permission-mode", modo]
    return {"prompt": prompt, "nombre": nombre, "cola": str(cola or ""), "cmd": cmd, "uid": uid}


def _anotar_en_cola(cola, linea):
    texto = leer_cola(cola)
    if not texto:
        return False
    partes = texto.split("\n", 1)
    nuevo = partes[0] + "\n" + linea + "\n" + (partes[1] if len(partes) > 1 else "")
    tmp = Path(str(cola) + ".relevo.tmp")
    tmp.write_text(nuevo, encoding="utf-8")
    os.replace(tmp, cola)
    return True


def lanzar_relevo(transcript, sid, modo):
    """modo 'probar': arma y anota la simulación (no lanza, no toca cola ni checkpoint).
    modo 'on': checkpoint + cola + `claude -p` sin ventana + marca del chat viejo. Devuelve (ok, texto para el modelo)."""
    ahora = _dt.datetime.now()
    if modo == "on" and relevos_recientes() >= TOPE_NOCHE:
        _log({"t": ahora.isoformat(timespec="seconds"), "modo": "tope", "de": sid})
        return False, (f"⛔ RELEVO: ya van {TOPE_NOCHE} relevos automáticos en {VENTANA_NOCHE_H} h (tope). No se lanzó "
                       f"otro: cortá en el próximo punto seguro con checkpoint y dejá la cola lista para Leandro.")
    ruta_cp = checkpoint(transcript, sid, "relevo") if modo == "on" else ""
    p = plan_relevo(transcript, sid, ruta_cp)
    fila = {"t": ahora.isoformat(timespec="seconds"), "modo": modo, "de": sid, "a": p["uid"], "nombre": p["nombre"],
            "cola": p["cola"], "checkpoint": ruta_cp, "cmd": [c if i != 2 else c[:200] for i, c in enumerate(p["cmd"])]}
    if modo != "on":
        _log(fila)
        return True, (f"🧪 RELEVO (probar, no se lanzó nada): acá se habría abierto la sesión «{p['nombre']}» con "
                      f"`claude -p` (cola {p['cola'] or '— (sin cola: usaría el checkpoint)'}). Seguí normal.")
    sys.path.insert(0, str(REPO / "scripts"))
    from sistema.sin_ventana import kwargs_sin_ventana
    dsal = DIR_ESTADO / "relevos"
    dsal.mkdir(parents=True, exist_ok=True)
    out = open(dsal / f"{p['uid']}.json", "wb")
    err = open(dsal / f"{p['uid']}.err.txt", "wb")
    kw = kwargs_sin_ventana(detach=True)
    try:
        try:
            proc = subprocess.Popen(p["cmd"], cwd=str(REPO), stdin=subprocess.DEVNULL, stdout=out, stderr=err,
                                    **dict(kw, creationflags=kw.get("creationflags", 0) | 0x01000000))  # +BREAKAWAY_FROM_JOB
        except OSError:
            proc = subprocess.Popen(p["cmd"], cwd=str(REPO), stdin=subprocess.DEVNULL, stdout=out, stderr=err, **kw)
    finally:
        out.close()
        err.close()
    fila["pid"] = proc.pid
    _log(fila)
    (DIR_ESTADO / f"relevo-{sid}.json").write_text(json.dumps(
        {"nuevo": p["uid"], "nombre": p["nombre"], "t": ahora.strftime("%d-%m %H:%M"), "cola": p["cola"],
         "checkpoint": ruta_cp}, ensure_ascii=False), encoding="utf-8")
    if p["cola"]:
        _anotar_en_cola(p["cola"], f"> ▶ continúa en sesión {p['uid']}, chat «{p['nombre']}» (relevo NON-STOP "
                                   f"automático {ahora:%d-%m %H:%M} desde {sid[:8]}; checkpoint {ruta_cp})")
    return True, (f"⛔ RELEVO NON-STOP: este chat quedó relevado. La tanda sigue en la sesión {p['uid']} («{p['nombre']}», "
                  f"lanzada sola con `claude -p`, log {dsal / (p['uid'] + '.json')}). No lances nada más (los candados lo "
                  f"frenan): respondé UNA línea «relevado → {p['uid']}» y terminá.")


def _transcript(sid):
    p = PROYECTO_CC / f"{sid}.jsonl"
    if not p.exists():
        sys.exit(f"no existe {p}")
    return str(p)


def main(a):
    if len(a) >= 2 and a[0] == "--probar":
        tr = _transcript(a[1])
        p = plan_relevo(tr, a[1], "<checkpoint>")
        print(f"cola: {p['cola'] or '(no se detectó)'}\nnombre: {p['nombre']}\nrelevos reales en {VENTANA_NOCHE_H} h: "
              f"{relevos_recientes()} de {TOPE_NOCHE}\nprompt:\n{p['prompt']}\ncomando:\n  "
              + " ".join(f'"{c}"' if " " in c else c for c in p["cmd"]))
        return 0
    if len(a) >= 2 and a[0] == "--lanzar":
        ok, txt = lanzar_relevo(_transcript(a[1]), a[1], "on")
        print(txt)
        return 0 if ok else 1
    if a and a[0] == "--log":
        try:
            print("\n".join((DIR_ESTADO / "relevos.jsonl").read_text(encoding="utf-8").splitlines()[-10:]))
        except OSError:
            print("(sin relevos)")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
