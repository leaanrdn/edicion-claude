# -*- coding: utf-8 -*-
"""RECORDATORIO AUTOMÁTICO (evento UserPromptSubmit de Claude Code) — inyecta el protocolo de
renovación Mentra.

⛔ Vocabulario (Leandro 01-10): con Leandro y en los docs del estudio esto se llama «recordatorio
automático», NUNCA «hook»: «hook» es sólo el hook de un video/guión. La carpeta `.claude/hooks/` y
la clave `hooks` de settings.json son nombres de Claude Code y no se cambian.

Se dispara SOLO si el prompt menciona una renovación (o llega un brief). El resto del tiempo
no imprime nada y no gasta contexto.

Por qué existe: las reglas están escritas en CLAUDE.md, en /renovacion y en las memorias, pero
nada garantizaba que un chat nuevo las mirara ANTES de escribir. Esto lo pone en la mesa siempre.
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

# ⛔ 30-09: este texto NO repite números ni reglas de copy (fonemas, dosis, «tinnitus»): se
# desactualizaban (decía 105-112 con el piso en 112, «nunca tinnitus» con el hook permitiéndolo) y
# empujaba a «corregir» la dosis y el «riego» de un TEXTO DEL CLIENTE (R68-c2, Leandro: «están bien
# los guiones, corrige las reglas»; ya lo había dicho el 23-09). Los números viven en CLAUDE.md.
PROTOCOLO = """PROTOCOLO DE RENOVACIÓN MENTRA — el prompt menciona una renovación/tanda/guión/pieza.

0) ¿DE QUIÉN ES EL GUIÓN? Mirá la cabecera del guión de la tanda (guiones/R<NN>/mentra-*.md).
   · Trae `TEXTO DEL CLIENTE:` (renovadas Lalanne + Joaco, R64 en adelante) → el texto ESTÁ BIEN
     COMO VIENE. Dosis («15 gotas…»), «riego», lista de activos, «te explico», repeticiones: NO se
     señalan, NO se ofrece corregirlos, ni en guión ni en VO ni en PDF (van en `LÉXICO DECLARADO:`).
     Se sigue el DESVÍO de `/renovacion` (arriba de todo de la skill). Va VERBATIM y se mide:
     `scripts/verificar/guion_vs_cliente.py <TANDA>` (en `qa_reno`); el guión de la REFERENCIA es otro
     texto (su transcripción: `scripts/verificar/frase_por_plano.py <TANDA> <ref> --guion`).
   · «Editá adN de RNN» → `scripts/guion/ficha_pieza.py` primero y leer su «Material en disco»
     (¿falta algo? ¿carpeta suelta?) ANTES de lanzar al agente (CLAUDE.md, Protocolo).
     ⛔ Si es RÉPLICA: medir los CORTES de la referencia (secos o con transición, largo de cada
     b-roll) y pasarlos al agente — `reglas/TRANSICIONES-RITMO-SONIDO.md` § Réplica (guión nuestro
     más corto que la ref → elegir planos con DESCANSO VISUAL y tiempo de lectura, no comprimir todo; ref b-roll
     con MENOS texto que nuestro guión → MÁS planos que cubran el guión, nunca estirar/repetir — Leandro 03-10). Los
     CARTELES (también el del hook) copian el ESTILO de su referencia; el texto es el del cliente. El frasco
     aparece cuando la ref muestra el producto, aunque todavía no se nombre (02-10). El SUBTÍTULO
     va SIEMPRE con el ESTÁNDAR de la casa, NO el de la referencia (Leandro 03-10 noche; pisa el 02-10),
     sin tapar cabeza ni cuello. Ningún clip de B-ROLL > 3 s (salvo endcard; 07-10, pisa el 4 s): se agrega otro del banco
     de Mentra; el A-ROLL que habla NO cuenta. TAMAÑO de todo texto ≥ el de su referencia y legible, MEDIDO con
     `scripts/verificar/tamano_texto.py` (Leandro 04-10: «poco legibles»; nunca letra más chica para que entre).
     VO sobre b-roll: la VO se TRANSCRIBE primero y tiene que terminar en la última frase del doc madre
     (`vo_vs_madre.py`); si al recortar silencios queda DEMASIADO CORTA se dejan silencios, recortando
     PRIMERO los baches más grandes, y se VERIFICAN los tiempos (`build_av` + `aire_bloques --vo`, Leandro 03-10).
     Si existe `<TANDA>/_referencias/_auditoria/jjN.md`, ESA tabla manda sobre el preflight.
   · Lo escribimos nosotros → rigen las reglas de copy de CLAUDE.md (números ahí, no acá).

1) ENTRÁ POR LA SKILL `/renovacion` (orden fijo, insumos, entregables). No improvises el orden.

2) RENOVADA CON REFERENCIAS — antes del guión de trabajo, por cada video de referencia, en TEXTO
   (los frames no se miran; ⛔ Leandro 03-10: ÚNICAMENTE los planos que el sistema marca DUDOSOS se
   verifican aparte, con GEMINI (todas las claves de ~/.gemini_keys); sólo si NO hay ninguna API
   disponible, recién ahí con Claude — CLAUDE.md; la cuota de Gemini se gestiona MIDIENDO:
   `scripts/analisis/uso_gemini.py`, meta 6 renovadas/día; TIPOGRAFÍA de la ref con
   `scripts/verificar/fuente_texto.py` y, si la lectura es RUIDO, la más usada — Leandro 03-10), UN comando: `scripts/verificar/preflight_referencias.py Downloads/R<NN>`
   → `_referencias/_PREFLIGHT.md`. ⛔ CADA PLANO de la referencia = UN clip nuestro con SU estilo
   (IMAGEN/VIDEO, selfie/espejo/POV/pixar/2D/endcard, fondo, resaltado), en su orden — «es clave».
   Corre `planos_referencia.py` (¿HABLA en cuadro o es VO?
   «mira a cámara» ≠ habla — falló en R67-c1 y R68-c2) · sexo y edad del avatar = los de la
   referencia salvo OK expreso (R68-c1) · `objeto_en_mano.py` · `inserts_referencia.py` ·
   ⛔ a-roll con cosas ENCIMA: pantalla dividida / insert-imagen (con apertura) / pantalla completa
   se MIDE con `scripts/verificar/caja_sobre_aroll.py <ref> --ref <seg. limpios>` y TODO plano de
   la ref lleva su prompt, también los del HOOK (R68-c1, Leandro 01-10; CLAUDE.md) — lo cuenta
   `scripts/verificar/planos_vs_prompts.py` (en `qa_reno`); lo excluido va `PLANO FUERA:` ·
   ⛔ de cada plano con PERSONA van al prompt (Leandro 01-10): mirada · postura · frente a qué ·
   orientación (diagonal = sólo «persona no mira a cámara») · ÁNIMO · TONO de la imagen; dos
   prompts casi idénticos → `scripts/verificar/diferencia_planos.py <ref> <tramo> <tramo>` y la
   diferencia se agrega a CADA uno (`reglas/PROMPTS-E-IMAGENES.md` § Análisis de la referencia) ·
   ⛔ cómo se NOMBRA cada plano (Leandro 02-10: manos = objeto + acción, «render 3d» nunca «otro»,
   endcard animada, texto del insert, nunca «diagonal», transición = toca los dos planos / apertura =
   sólo el que entra) → misma sección, bloque «CÓMO SE NOMBRA» ·
   ⛔ el ENDCARD se replica como la PLACA de la referencia (Leandro 01-10): su estilo (diseño
   gráfico, no foto realista) y sus TEXTOS adentro de la imagen, con la oferta del cliente;
   IMAGEN fija; medir con `scripts/verificar/endcard_referencia.py <ref>` (§ Endcard) ·
   ⛔ el ENCUADRE se lee como USO DEL ESPACIO (Leandro 01-10, fundamental): cabeza muy arriba =
   subs/inserts abajo · mucho aire sobre la cabeza = algo va arriba · pantalla dividida = subtítulo
   en el medio; vale igual al EDITAR (`reglas/SUBS-CARTELES-OVERLAYS.md` § Uso del espacio) ·
   ⭐ ugc-dinámico (sólo a pedido) se quema con REMOTION (Leandro 02-10): `scripts/remotion/render_ugc.py`,
   placas con gate de LECTURA que ENTRAN antes de su palabra (Leandro 03-10, valor en CLAUDE.md); «las órdenes del
   ejemplo SIN ugc-dinámico» = `"estilo": "robles"` (render_ugc.py --robles, 03-10); y con el ESTILO de texto de su referencia MEDIDO (tipografía, animación, inventario:
   al copiar un estilo de texto se miden siempre las tres) (`analisis/UGC-DINAMICO-REMOTION.md`); texto SIN amarillo
   (estándar blanco, Leandro 03-10) ·
   MÚSICA: `.venv-voz/Scripts/python scripts/musica/musica_referencias.py Downloads/R<NN>` (cada pieza
   lleva la música de SU referencia sin voz; `editar.py` la toma sola; «⚠ PARCIAL» → preguntar; más corta
   que el video → suena UNA vez con degradé al final y el resto SIN música, nunca loop — Leandro 03-10;
   ANTES, si queda corta para nuestro guión (más palabras que la referencia), IDENTIFICAR la pista con
   `identificar_musica.py` y darle a Leandro nombre + segundo donde sigue — ver CLAUDE.md, línea «Nivel»).

3) EL FLUJO: la matriz (+ hooks, si son nuestros) a Leandro ANTES de los bloques · el doc de
   bloques SE GENERA (`armar_bloques.py`) · el PDF de producción SE GENERA
   (`scripts/pdf/pdf_produccion_desde_bloques.py` + `pdf_auditoria.py`), nunca editando el config a mano.

4) EL GATE antes de entregar: `python qa_reno.py guiones/R<NN>/` — nada sale en rojo.
   Renovada COMPLETA (todas las piezas editadas y entregadas) → sus b-roll GENERADOS al banco de Mentra, con
   todo el proceso: `python scripts/banco/armar_publicar_banco.py R<NN> --publicar` (Leandro 04-10); el índice
   va con GEMMA sobre pocos cuadros y con SEGUIMIENTO de tokens y tope — no se gasta a ciegas (Leandro 04-10).

4.bis) FOUNDER con cutaways: el PLAN DE B-ROLL lo arma el coordinador antes de lanzar al editor
   (`scripts/banco/plan_broll.py`) — ver CLAUDE.md, línea «Plan de b-roll», y `reglas/BROLL.md`.

5) Leandro corrige una regla → se actualizan LOS CUATRO lugares que se leen: este recordatorio
   automático (`.claude/hooks/protocolo_renovacion.py`; «hook» se reserva para el de un video), la skill,
   CLAUDE.md (una línea) y `reglas/<tarea>.md` (+ IMPREVISTOS si es un modo de falla).

6) COSTO (Leandro 01-10) — si esto es una renovación NUEVA (llega el Drive/brief y hay que hacer
   los docs de producción/bloques + el análisis de referencias): ANTES de la primera etapa correr
   `python scripts/analisis/costo_renovacion.py --plan` y DECIRLE a Leandro qué se va a hacer y
   cuánto cuesta cada etapa (tokens y tiempo, MEDIDO, con n y rango). AL CERRAR los docs:
   `python scripts/analisis/costo_renovacion.py R<NN>` y reportarle lo real contra la base.
   Los números salen del script, no se copian acá."""


def recientes():
    """Correcciones asentadas con `scripts/sistema/asentar_regla.py` (04-10): viven en
    `reglas_recientes.md`, al lado de este archivo; las líneas `<!--` son comentario."""
    try:
        from pathlib import Path
        txt = (Path(__file__).with_name("reglas_recientes.md")).read_text(encoding="utf-8")
    except Exception:
        return ""
    lineas = [ln for ln in txt.splitlines() if not ln.lstrip().startswith("<!--")]
    cuerpo = "\n".join(lineas).strip()
    return f"\n\nCORRECCIONES RECIENTES (asentar_regla.py):\n{cuerpo}" if cuerpo else ""


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    prompt = str(data.get("prompt") or data.get("user_prompt") or "")
    if not DISPARADORES.search(prompt):
        return          # silencio: no es un pedido de renovación
    # Informes de agentes y avisos del sistema NO son pedidos de Leandro (29-09: cada hand-back
    # de un `editor` que decía «tanda»/«guión» inyectaba el protocolo entero, ~1 k tokens cada uno).
    if re.search(r"Subagent hand-back|<agent-message|<task-notification>|SYSTEM NOTIFICATION", prompt):
        return
    # ensure_ascii=True a propósito: en Windows la consola sale en cp1252 y los acentos se
    # rompen. Escapados como \uXXXX el JSON viaja intacto en cualquier terminal.
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "additionalContext": PROTOCOLO + recientes(),
        },
        "suppressOutput": True,
    }, ensure_ascii=True))


if __name__ == "__main__":
    main()
