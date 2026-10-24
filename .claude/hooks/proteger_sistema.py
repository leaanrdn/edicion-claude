# -*- coding: utf-8 -*-
"""PreToolUse (Edit|Write|MultiEdit|NotebookEdit|Bash|PowerShell): un agente de EDICION o CORRECCION NO modifica el sistema (§28, Leandro 24-10).

REGLA (reglas/SISTEMA-Y-PROTOCOLO.md 747; .claude/agents/editor.md § Qué NO hacés): un `editor` no edita `.py` EXISTENTES de
  · gates  : scripts/verificar/**
  · cierre : cierre_pieza · etapa_pieza · coherencia · _ruta · qa_*.py
  · motor  : editar.py · build*.py · subs.py · fx_pass.py · skills/*/scripts/**
  · y nada (ningún tipo de archivo) bajo .claude/hooks/** ni .claude/agents/**
PERMITE: archivos NUEVOS (no existen todavía), docs que no son .py (_RECETAS*.md, TOOLING.md, IMPREVISTOS.md…), scripts/componer/**.
Si hace falta cambiar un gate: se asienta el IMPREVISTO y se pide en `pide_cambio_de_sistema` (lo hace un agente HERRAMIENTA).
ESCAPE: el 1.er mensaje (brief) del agente trae `PERMISO-SCRIPT: <archivo>` (varios separados por coma).

CÓMO SABE QUIÉN ES: `agent_id` (el coordinador no lo trae -> pasa) -> su transcript `<sesión>/subagents/agent-<id>.jsonl`
(helper `transcript_de_agente` de control_contexto.py) -> 1.er mensaje del agente empieza con `[TAREA: EDICION` o `[TAREA: CORRECCION`.
NUNCA `transcript_path` solo (es el de la sesión madre) ni `agent_type` solo (un editor puede recibir otra tarea). Sin poder leer
el transcript = no bloquea (falla abierto).
BASH/PowerShell (sólo editores): se BLOQUEA lo inequívoco (redirección/tee/Set-Content/sed -i/cp/mv/rm/git checkout|restore|apply
contra un archivo protegido que YA existe); lo ambiguo (open(...,'w') / write_text en comandos que nombran un protegido) = AVISO.
AUTORÍA = AVISO: todo cambio a un protegido existente (permitido o no) queda en analisis/_tiempos/autoria_sistema.jsonl y el agente
no-editor recibe una línea; `scripts/sistema/autoria_sistema.py` lo junta con `git diff --stat` al cerrar la tanda.
Env de prueba: PROTEGER_LOG=<archivo> redirige el log.
"""
import importlib.util
import json
import os
import re
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
LOG = os.environ.get("PROTEGER_LOG") or os.path.join(RAIZ, "analisis", "_tiempos", "autoria_sistema.jsonl")

def _cargar_reglas():
    """Listas desde scripts/comun/decisiones/proteccion_sistema.json (decisión de Leandro 24-10; fuente al lado). Si el json falta,
    queda el respaldo de acá (nunca fallar abierto por un archivo que falta)."""
    d = {"tareas_bloqueadas": ["EDICION", "CORRECCION"],
         "nombres_py": ["cierre_pieza.py", "etapa_pieza.py", "coherencia.py", "_ruta.py", "editar.py", "subs.py", "fx_pass.py"],
         "prefijos_py": ["qa_", "build"], "carpetas_py": ["scripts/verificar/", "skills/*/scripts/"],
         "carpetas_cualquier_archivo": [".claude/hooks/", ".claude/agents/", "scripts/comun/decisiones/"],
         "exentas": ["scripts/componer/"]}
    try:
        with open(os.path.join(RAIZ, "scripts", "comun", "decisiones", "proteccion_sistema.json"), encoding="utf-8") as f:
            d.update({k: v for k, v in json.load(f).items() if not k.startswith("_")})
    except Exception:
        pass
    return d


def _re_carpetas(lst):
    return re.compile(r"(^|/)(" + "|".join(re.escape(x.lower()).replace(r"\*", "[^/]+") for x in lst) + ")") if lst else re.compile(r"(?!)")


_R = _cargar_reglas()
NOMBRES_PROT = {x.lower() for x in _R["nombres_py"]}
PREFIJOS_PROT = tuple(x.lower() for x in _R["prefijos_py"])
RE_EXENTO = _re_carpetas(_R["exentas"])
RE_CARPETA_PY = _re_carpetas(_R["carpetas_py"])
RE_CLAUDE = _re_carpetas(_R["carpetas_cualquier_archivo"])
RE_TAREA = re.compile(r"^\s*\[TAREA:\s*(" + "|".join(_R["tareas_bloqueadas"]).replace("O", "[OÓ]") + r")\b", re.I)
RE_PERMISO = re.compile(r"PERMISO-SCRIPT:\s*([^\n]+)", re.I)


def norm(p):
    return str(p or "").replace("\\", "/").lower()


def es_protegido(path):
    """True si `path` es de los que un editor no toca (aunque exista o no: la existencia se mira aparte)."""
    p = norm(path)
    if not p or RE_EXENTO.search(p):
        return False
    if RE_CLAUDE.search(p):
        return True
    if not p.endswith(".py"):
        return False
    base = p.rsplit("/", 1)[-1]
    return bool(RE_CARPETA_PY.search(p) or base in NOMBRES_PROT or base.startswith(PREFIJOS_PROT))


def _transcript_helper():
    try:
        sp = importlib.util.spec_from_file_location("control_contexto", os.path.join(AQUI, "control_contexto.py"))
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        return m.transcript_de_agente
    except Exception:
        def _local(transcript, agent_id):
            base = transcript[:-6] if transcript.lower().endswith(".jsonl") else transcript
            return os.path.join(base, "subagents", f"agent-{agent_id}.jsonl")
        return _local


def primer_mensaje(transcript, agent_id):
    """-> texto del 1.er mensaje del agente (su brief) o None si no se puede leer."""
    try:
        f = _transcript_helper()(transcript, agent_id)
        with open(f, encoding="utf-8", errors="replace") as fh:
            for linea in fh:
                try:
                    x = json.loads(linea)
                except ValueError:
                    continue
                if x.get("type") != "user":
                    continue
                c = (x.get("message") or {}).get("content")
                if isinstance(c, list):
                    c = " ".join(b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text")
                if isinstance(c, str) and c.strip():
                    return c
    except Exception:
        return None
    return None


def permisos(brief):
    out = []
    for m in RE_PERMISO.findall(brief or ""):
        out += [norm(t).strip("`'\" ") for t in re.split(r"[,\s]+", m) if t.strip()]
    return out


def permitido_por_brief(path, brief):
    p = norm(path)
    for t in permisos(brief):
        if t and (p == t or p.endswith("/" + t.lstrip("./")) or p.rsplit("/", 1)[-1] == t):
            return True
    return False


def _deny(razon):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                              "permissionDecisionReason": razon}}))


def _aviso(texto):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "additionalContext": texto}}))


def _log(quien, agent_id, path, tool, resultado):
    try:
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps({"ts": time.strftime("%Y-%m-%d %H:%M:%S"), "quien": quien, "agent_id": agent_id or "",
                                "archivo": norm(path), "tool": tool, "resultado": resultado}, ensure_ascii=False) + "\n")
    except Exception:
        pass


def MSG(path):
    return ("⛔ Un agente de EDICION/CORRECCION no modifica el sistema: «%s» es un .py EXISTENTE de gates/cierre/motor (o está bajo "
            ".claude/hooks|agents). Asentá el IMPREVISTO y pedilo en `pide_cambio_de_sistema` del informe (lo hace un agente HERRAMIENTA); "
            "una herramienta NUEVA en scripts/<área>/ o un doc (_RECETAS/TOOLING/IMPREVISTOS) sí podés. Excepción: el brief trae "
            "`PERMISO-SCRIPT: <archivo>`." % os.path.basename(norm(path)))


# ── Bash / PowerShell ────────────────────────────────────────────────────────────────────────────────────
def _tokens_protegidos(cmd):
    """Rutas (tokens) del comando que son protegidas."""
    out = []
    for t in re.findall(r"""[^\s'"<>|;&()=]+""", cmd.replace("\\", "/")):
        if es_protegido(t):
            out.append(t)
    return out


def analizar_shell(cmd):
    """-> ("deny", archivo) | ("aviso", archivo) | None. Sólo para editores."""
    prot = _tokens_protegidos(cmd)
    if not prot:
        return None
    c = cmd.replace("\\", "/")
    for t in prot:
        et = re.escape(t)
        existe = os.path.exists(t) or os.path.exists(os.path.join(RAIZ, t))
        # destinos de escritura inequívocos
        if re.search(r"(?<![0-9&])>>?\s*['\"]?" + et, c) or re.search(r"\btee\b(\s+-a)?\s+['\"]?" + et, c, re.I) \
                or re.search(r"\b(Set-Content|Add-Content|Out-File)\b[^|;&]*" + et, c, re.I):
            if existe:
                return "deny", t
        if re.search(r"\b(sed|perl)\s+(-\w+\s+)*-i\w*\b[^|;&]*" + et, c) and existe:
            return "deny", t
        if re.search(r"\b(rm|del|Remove-Item)\b[^|;&]*" + et, c, re.I) and existe:
            return "deny", t
        if re.search(r"\bgit\s+(checkout|restore|apply|stash|reset)\b[^|;&]*" + et, c) and existe:
            return "deny", t
        # cp/mv/Copy-Item/Move-Item: sólo si el protegido es el ÚLTIMO argumento (destino)
        m = re.search(r"\b(cp|mv|Copy-Item|Move-Item)\b([^|;&]*)", c, re.I)
        if m:
            args = [a for a in re.findall(r"""[^\s'"]+""", m.group(2)) if not a.startswith("-")]
            if args and args[-1] == t and existe:
                return "deny", t
        if re.search(r"\bopen\([^()]*,\s*(mode\s*=\s*)?['\"][wax]", c) or re.search(r"\.write_text\(|\.write_bytes\(", c):
            return "aviso", t
    return None


def main():
    try:
        d = json.load(sys.stdin)
    except Exception:
        return 0
    agent_id = d.get("agent_id")
    tool = d.get("tool_name") or ""
    ti = d.get("tool_input") or {}
    if tool in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
        path = ti.get("file_path") or ti.get("notebook_path") or ""
        if not es_protegido(path):
            return 0
        existe = os.path.exists(path) or os.path.exists(os.path.join(RAIZ, path))
        if not existe:
            return 0                      # archivo NUEVO: permitido
        brief = primer_mensaje(d.get("transcript_path") or "", agent_id) if agent_id else None
        es_editor = bool(brief and RE_TAREA.search(brief))
        if es_editor and not permitido_por_brief(path, brief):
            _log("editor", agent_id, path, tool, "bloqueado")
            _deny(MSG(path))
            return 0
        quien = ("editor+permiso" if es_editor else ("agente" if agent_id else "coordinador"))
        _log(quien, agent_id, path, tool, "permitido")
        if agent_id:
            _aviso("AVISO autoría (§28): estás modificando «%s» (gate/cierre/motor existente). Queda registrado y en el cierre de la tanda "
                   "aparece con `git diff --stat`." % os.path.basename(norm(path)))
        return 0
    if tool in ("Bash", "PowerShell") and agent_id:
        cmd = ti.get("command") or ""
        if not cmd or not _tokens_protegidos(cmd):
            return 0
        brief = primer_mensaje(d.get("transcript_path") or "", agent_id)
        if not (brief and RE_TAREA.search(brief)):
            return 0
        r = analizar_shell(cmd)
        if not r:
            return 0
        veredicto, t = r
        if permitido_por_brief(t, brief):
            _log("editor+permiso", agent_id, t, tool, "permitido")
            return 0
        if veredicto == "deny":
            _log("editor", agent_id, t, tool, "bloqueado")
            _deny(MSG(t))
        else:
            _log("editor", agent_id, t, tool, "aviso")
            _aviso("AVISO (§28): este comando parece escribir «%s» (gate/cierre/motor existente). Un editor no lo modifica: pedilo en "
                   "`pide_cambio_de_sistema`." % os.path.basename(norm(t)))
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    sys.exit(main())
