# -*- coding: utf-8 -*-
"""RECORDATORIO AUTOMÁTICO (evento UserPromptSubmit de Claude Code) — inyecta el protocolo de
renovación Mentra.

⛔ Vocabulario (Leandro 01-10): con Leandro y en los docs del estudio esto se llama «recordatorio
automático», NUNCA «hook»: «hook» es sólo el hook de un video/guión. La carpeta `.claude/hooks/` y
la clave `hooks` de settings.json son nombres de Claude Code y no se cambian.

Se dispara SOLO si el prompt menciona una renovación (o llega un brief). El resto del tiempo
no imprime nada y no gasta contexto.

⛔ 09-10 (plan de tokens): el texto es de PUNTEROS y ≤ ~2,5 KB. Con 21 KB el arnés lo TRUNCABA a un
preview de 2 KB («Output too large… saved to file»): el modelo no veía el 90 % y además quedaba en el
historial en cada mensaje. Las reglas viven en `reglas/<TAREA>.md`; acá sólo qué abrir y lo que más se
olvida. Copia del texto largo anterior: `analisis/_respaldo-tokens-2026-10-09/protocolo_renovacion.py`.
⛔ 30-09: NO repite números ni reglas de copy (se desactualizaban).
"""
import json
import re
import sys

DISPARADORES = re.compile(
    r"renovaci[oó]n|renovada|renovad|\btanda\b|\breno\b|"
    r"gui[oó]n|guiones|creativo|avatar|"
    r"\bR\d{2}\b|\bR\d{2}-c\d|MENTRA_INFO_EDITOR|brief",
    re.I,
)

N_RECIENTES = 4        # correcciones más nuevas que se muestran (el resto: grep en reglas_recientes.md)
MAX_RECIENTE = 260     # caracteres por corrección mostrada

PROTOCOLO = """RECORDATORIO — renovación/tanda/guión/pieza. Abrí SÓLO el `reglas/<TAREA>.md` de lo que vas a hacer (tabla de CLAUDE.md).
0) Cabecera del guión: ¿`TEXTO DEL CLIENTE:`? → está bien como viene, verbatim, NO se señala ni corrige (`reglas/GUION-Y-COPY.md`).
1) Renovación nueva → `/renovacion` + `costo_renovacion.py --plan` ANTES (decírselo a Leandro); réplica = PLANO A PLANO (`reglas/PROMPTS-E-IMAGENES.md`).
2) Editar → ficha (`ficha_pieza.py <T> <p> --decisiones-auto`, mirar «Material en disco») → agente `editor` Sonnet con `[TAREA: …]`, máximo 2 a la vez (31-10; commit de RAM < 90 % antes de lanzar otro, 10-11). Réplica: cortes, b-roll y música MEDIDOS de su referencia antes de lanzar. Antes del 1.er editor: `variedad_tanda.py <T> --aviso` (piezas DIFERENTES; réplica no aplica).
3) Coordinador = criterio: agente terminado → `estado_reno.py <T>` en una línea; `_INFORME.json` sólo si rojo; NO re-medir a mano lo que midió el cierre.
4) Gates en local (`qa_reno.py`, `editar.py --solo cierre`); nada se entrega en rojo; rojo → `edit/_ROJO.md`.
5) Corrección de Leandro → `scripts/sistema/asentar_regla.py` (recordatorio + skill + reglas/ + IMPREVISTOS; CLAUDE.md sólo con "indice": true).
6) Imprevisto, hasta el más mínimo → `IMPREVISTOS.md` (grep del síntoma antes)."""


def recientes():
    """Las N correcciones más nuevas de `reglas_recientes.md` (las escribe `asentar_regla.py` al final)."""
    try:
        from pathlib import Path
        txt = (Path(__file__).with_name("reglas_recientes.md")).read_text(encoding="utf-8")
    except Exception:
        return ""
    vinetas, cur = [], None
    for ln in txt.splitlines():
        if ln.lstrip().startswith("<!--"):
            continue
        if ln.startswith("- "):
            if cur:
                vinetas.append(cur)
            cur = ln
        elif cur is not None and ln.strip():
            cur += " " + ln.strip()
    if cur:
        vinetas.append(cur)
    if not vinetas:
        return ""
    ult = [v if len(v) <= MAX_RECIENTE else v[:MAX_RECIENTE - 1] + "…" for v in vinetas[-N_RECIENTES:]]
    return ("\n\nCORRECCIONES MÁS NUEVAS (todas: `.claude/hooks/reglas_recientes.md`; detalle en reglas/):\n"
            + "\n".join(ult))


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    prompt = str(data.get("prompt") or data.get("user_prompt") or "")
    if not DISPARADORES.search(prompt):
        return          # silencio: no es un pedido de renovación
    # Informes de agentes y avisos del sistema NO son pedidos de Leandro (29-09).
    if re.search(r"Subagent hand-back|<agent-message|<task-notification>|SYSTEM NOTIFICATION", prompt):
        return
    # ensure_ascii=True a propósito: en Windows la consola sale en cp1252 y los acentos se rompen.
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "additionalContext": PROTOCOLO + recientes(),
        },
        "suppressOutput": True,
    }, ensure_ascii=True))


if __name__ == "__main__":
    main()
