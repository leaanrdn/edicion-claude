# -*- coding: utf-8 -*-
"""consultas_tanda.py — anota TODAS las consultas de Leandro a lo largo de una renovada (15-10, Leandro: «anota las
consultas que te doy a lo largo de una renovada para próximamente hacer un artifact guapo interesante»).

    python scripts/estado/consultas_tanda.py <TANDA> [--desde 2026-10-01] [--umbral 0.15]

0 tokens: lee los transcripts de Claude Code (`~/.claude/projects/<proyecto>/*.jsonl`, sólo lectura) y saca lo que
escribió Leandro — prompts (`type: user` con `promptId`) y mensajes a mitad de turno (`attachment.queued_command`
con `origin.kind == human`) — de las sesiones que trabajaron la tanda: la sesión entra si ≥ `--umbral` de sus
llamadas a herramientas nombran la tanda (`R75`, `R75-H19`…) o si el propio mensaje la nombra. Sin subagentes
(`isSidechain`), sin system-reminders / browser_instruction / selección del IDE.
Sale `Downloads/<TANDA>/_CONSULTAS.json` (lista {ts, hora_local, sesion, texto, nombra_tanda, a_mitad_de_turno}) +
`_CONSULTAS.md` legible. ACUMULA: lo ya anotado no se pierde aunque Claude Code borre transcripts viejos
(`cleanupPeriodDays`), así que correrlo al cerrar cada sesión de la tanda y al cerrar la tanda.
"""
import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import tanda_nombre as TN  # noqa: E402  (16-10)
PROY = Path.home() / ".claude" / "projects" / "c--Users-user-Downloads-EdicionClaude"
TAGS_FUERA = ("system-reminder", "browser_instruction", "ide_selection", "ide_opened_file", "local-command-stdout",
              "local-command-stderr", "local-command-caveat", "task-notification")


def limpiar(t):
    for tag in TAGS_FUERA:
        t = re.sub(rf"<{tag}>.*?</{tag}>", " ", t, flags=re.S)
    cmd = re.search(r"<command-name>(.*?)</command-name>", t, flags=re.S)
    if cmd:
        args = re.search(r"<command-args>(.*?)</command-args>", t, flags=re.S)
        t = (cmd.group(1).strip() + " " + (args.group(1).strip() if args else "")).strip()
    if t.lstrip().startswith(("Caveat:", "[Request interrupted")):
        return ""
    return re.sub(r"[ \t]+\n", "\n", t).strip()


def textos(content):
    if isinstance(content, str):
        return [content]
    return [b.get("text", "") for b in content or [] if isinstance(b, dict) and b.get("type") == "text"]


def leer_sesion(f, pat, pat_viejo=None, corte=None):
    msgs, tools, con_tanda = [], 0, 0
    for line in f.open(encoding="utf-8", errors="replace"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("isSidechain"):
            continue
        if e.get("type") == "assistant":
            p = pat
            if corte and pat_viejo is not None and e.get("timestamp"):   # antes del renombrado del 22-10 la H era otra
                p = pat_viejo if datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")) < corte else pat
            for b in (e.get("message") or {}).get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    tools += 1
                    con_tanda += bool(p.search(json.dumps(b.get("input"), ensure_ascii=False)))
        elif e.get("type") == "user" and e.get("promptId") and not e.get("isMeta") and not e.get("isCompactSummary"):
            t = limpiar("\n".join(textos((e.get("message") or {}).get("content"))))
            if t:
                msgs.append({"ts": e.get("timestamp"), "texto": t, "a_mitad_de_turno": False})
        elif e.get("type") == "attachment":
            a = e.get("attachment") or {}
            if a.get("type") == "queued_command" and (a.get("origin") or {}).get("kind") == "human":
                t = limpiar("\n".join(textos(a.get("prompt"))))
                if t:
                    msgs.append({"ts": a.get("timestamp") or e.get("timestamp"), "texto": t, "a_mitad_de_turno": True})
    return msgs, (con_tanda / tools if tools else 0.0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("--desde", default="")
    ap.add_argument("--umbral", type=float, default=0.15)
    ap.add_argument("--rehacer", action="store_true", help="re-deriva lo anotado de sesiones que siguen en disco")
    a = ap.parse_args()
    T = a.tanda
    tn = TN.resolver(T)
    if tn and not tn.founder:                      # (16-10) H29 y su viejo R76 son la misma tanda: se buscan los dos nombres
        base = "|".join(re.escape(n) for n in tn.nombres)
    elif tn:                                       # FOUNDER-H39
        base = re.escape(tn.canon)
    else:
        base = re.escape(re.match(r"(R\d+|H\d+|[A-Z]+-?[A-Z0-9]*)", T).group(1))
    pat = re.compile(rf"(?<![A-Za-z0-9])(?:{base})(?![0-9])", re.I)
    pat_viejo = pat
    tdir = TN.dl_dir(T)                            # Downloads/H29 · Downloads/R75-H19 · Downloads/FOUNDER/FOUNDER-H39
    # 24-10 (auditoría): canon() recorta «-RENOVADA-N» → FOUNDER-H60-RENOVADA-4 (=H59) y -7 juntaban las MISMAS sesiones.
    # Con carpeta exacta: rótulo/ruta literal + alias + la H que usaba Leandro ANTES del renombrado del 22-10.
    corte = None
    if tn and tn.founder and TN.clave_exacta(T):
        try:
            sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analisis"))
            import costo_edicion as CE  # noqa: E402
            info = CE.info_tanda(T)
            if info.get("clave"):
                pat_tools, pat, pat_viejo, corte = info["rx_agente"], info["rx_mencion"], info["rx_mencion_viejo"], \
                    CE.CORTE_RENOMBRE.astimezone()
                tdir = TN.DL / "FOUNDER" / info["clave"]
        except Exception as e:  # noqa: BLE001
            print(f"   (aviso: sin nombre exacto, uso el prefijo: {e})", file=sys.stderr)
    excluidas = set()                              # sesiones que no son de la tanda (p. ej. la auditoría que la nombra)
    ex_p = Path(__file__).resolve().parents[2] / "analisis" / "_costos" / "sesiones_excluidas.txt"
    if ex_p.exists():
        excluidas = {l.split()[0] for l in ex_p.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")}
    if not tdir.exists():
        sys.exit(f"!! no existe {tdir}")
    out_j = tdir / "_CONSULTAS.json"
    viejas = json.loads(out_j.read_text(encoding="utf-8")) if out_j.exists() else []
    viejas = [c for c in viejas if limpiar(c["texto"])]          # un filtro nuevo también limpia lo ya anotado
    if a.rehacer:   # 24-10: re-deriva lo que todavía tiene transcript; conserva sólo lo de sesiones ya borradas por Claude Code
        vivas = {f.stem[:8] for f in PROY.glob("*.jsonl")}
        viejas = [c for c in viejas if c["sesion"] not in vivas]
    vistas = {hashlib.md5((c["ts"] + c["texto"]).encode("utf-8")).hexdigest() for c in viejas}
    nuevas, ses_ok = [], 0
    def la_nombra(m):
        p = pat
        if corte and m["ts"]:
            p = pat_viejo if datetime.fromisoformat(m["ts"].replace("Z", "+00:00")) < corte else pat
        return bool(p.search(m["texto"]))

    for f in sorted(PROY.glob("*.jsonl")):
        if f.stem in excluidas:
            continue
        msgs, frac = leer_sesion(f, pat_tools, pat_viejo, corte) if corte else leer_sesion(f, pat)
        nombra = [m for m in msgs if la_nombra(m)]
        if frac < a.umbral and not nombra:
            continue
        ses_ok += 1
        for m in (msgs if frac >= a.umbral else nombra):
            if a.desde and (m["ts"] or "") < a.desde:
                continue
            h = hashlib.md5((m["ts"] + m["texto"]).encode("utf-8")).hexdigest()
            if h in vistas:
                continue
            vistas.add(h)
            loc = datetime.fromisoformat(m["ts"].replace("Z", "+00:00")).astimezone()
            nuevas.append({"ts": m["ts"], "hora_local": loc.strftime("%d-%m %H:%M"), "sesion": f.stem[:8],
                           "texto": m["texto"], "nombra_tanda": la_nombra(m),
                           "a_mitad_de_turno": m["a_mitad_de_turno"]})
    todas = sorted(viejas + nuevas, key=lambda c: c["ts"])
    out_j.write_text(json.dumps(todas, ensure_ascii=False, indent=1), encoding="utf-8")
    md = [f"# Consultas de Leandro · {T}", "",
          f"{len(todas)} consultas · {len({c['sesion'] for c in todas})} sesiones · las genera `scripts/estado/consultas_tanda.py` (acumula; no editar a mano)", ""]
    ses = None
    for c in todas:
        if c["sesion"] != ses:
            ses = c["sesion"]
            md += ["", f"## sesión {ses} · {c['hora_local']}", ""]
        marca = " ⏩" if c["a_mitad_de_turno"] else ""
        md.append(f"- **{c['hora_local']}**{marca} — " + c["texto"].replace("\n", " ⏎ ")[:1500])
    (tdir / "_CONSULTAS.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{T}: +{len(nuevas)} consultas nuevas ({len(todas)} en total, {ses_ok} sesiones con la tanda) → {out_j}")


if __name__ == "__main__":
    main()
