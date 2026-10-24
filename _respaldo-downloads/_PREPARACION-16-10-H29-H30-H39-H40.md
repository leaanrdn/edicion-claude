# Preparación 16-10 · H40 · H39 (FOUNDER) · H29 (réplica fiel) · H30 (rehooks) — checkpoint del coordinador

Pedido de Leandro (16-10 ~06:00): «prepara todas las renovadas; organización de archivos, análisis de docs madre y looms,
transcripciones y recortes, análisis de videos de referencia, docs producción. Preparativos previos a la planeación concreta de
edición final de founder teniendo muy en claro lo que dicen los loom … Cuando termines, apagá la compu».
⛔ Al terminar TODO: `shutdown /s /t 120` (pedido explícito). Antes: ningún proceso de la sesión corriendo.

## Hecho
1. ✅ Organización (script `organizar_zips.py` del scratchpad): ningún crudo FOUNDER repetido (md5).
   - H40 → `FOUNDER/FOUNDER-H40-CRUDOS/F1-F10` (= HOOK 01-10, `_NOMBRES.md`) · cuerpo `FOUNDER/FOUNDER-CUERPO-LOTAPA-CRUDOS/F1.mp4` (64,7 s)
   - H39 → `FOUNDER/FOUNDER-H39-CRUDOS/F1-F10` + `_NO-USAR/DUPLICADO DE HOOK 06` · cuerpo `FOUNDER/FOUNDER-CUERPO-FINDEANO-CRUDOS/F1.mp4` (76,9 s)
   - H29 → `H29/_referencias/` (ex R76-H29, renombrada 16-10) b23 b24 b29 b36 b37 b40 b41 + docx + `.docx.md` (ref_cache: nada para reusar)
   - H30 → `H30/_referencias/` (ex R77-H30) h1 h2 h3 h4 h6 + docx — ⚠ IDÉNTICO a R72 (5 hN byte a byte, mismo texto del docx;
     ya volvió como R74 según `R72/_SIGUIENTE-SESION.md`). NO se rehace: pregunta a Leandro.
2. ✅ Looms (yt-dlp en scratchpad → `Downloads/LOOMS/2026-10-16/`) + análisis → `EdicionClaude/feedback/2026-10-16-loom-gonza-diversificacion-creativa.md`.
3. ✅ Transcripción por pedacitos (`tomas_founder.py --transcribir`): H40 F1-F10, H39 F1-F10, CUERPO-LOTAPA. (FINDEANO en curso 06:35.)

4. ✅ `_DECISIONES.md` BORRADOR de H40 y H39 (ARRANQUE + QUÉ COMUNICA + choques ❓) · ✅ `H30/_SIGUIENTE-SESION.md` (pregunta con 3 opciones).
5. ✅ IMPREVISTO asentado: `aislar_voz.py` no toma `gpu_lock` → chocó con Whisper (fila 16-10 COORDINADOR).
6. 🔄 06:40 agente Sonnet «FOUNDER H40/H39 guiones y tomas» (guiones de los 4 proyectos + --plan + corte + transcribir + fin_de_toma
   + intentos_repetidos). Cadena en background: análisis H29 (T) → transcribir FINDEANO (`bjpnngfvu`) → re-escucha large-v3 de los 22
   crudos (`bzltbmc8p`, salida en `tasks/bzltbmc8p.output`). Checkpoint auto: `Downloads/_CHECKPOINTS/_CHECKPOINT-AUTO-16-10-0640.md`.

7. ✅ 06:50 análisis H29 terminado (28 min; 4 refs con Gemini 503 → el agente del doc las re-corre, Gemma si sigue) · FINDEANO
   transcripto · re-escucha large-v3 de los 22 crudos (`tasks/bzltbmc8p.output`).
8. 🔄 06:41 agente Sonnet «Doc de producción R76-H29» · 🔄 06:55 agente Sonnet «stock b-roll» → `FOUNDER-H39/_stock/_CANDIDATOS.md`,
   `FOUNDER-H40/_stock/_CANDIDATOS.md` (sólo candidatos, nada adoptado).

9. ✅ ~07:10 agente FOUNDER: 4 proyectos con tomas cortadas + transcriptas, controles verdes, guiones en `guiones/FOUNDER-*/`
   (dudas de grabación en cada `_SIGUIENTE-SESION.md`) · colas `FOUNDER-H40/_SIGUIENTE-SESION.md` y `FOUNDER-H39/_SIGUIENTE-SESION.md` ✅.
10. ✅ ~07:20 agente stock: `_stock/_CANDIDATOS.md` (H39 7/9 temas ✅, H40 5/10) · 🔄 descripción Gemma local (`_stock/_DESCRIPCIONES-GEMMA.md`,
   workaround del bug `--describir` → IMPREVISTOS).

11. ✅ ~07:15 R76 doc de producción: `Downloads/MENTRA-H29-PRODUCCION.pdf` + `.md` (ex R76) (copia en `PRODUCCIÓN/`), `pdf_auditoria` OK,
   `qa_reno` TANDA OK · 7 piezas, 67 bloques, 91 b-rolls (+ endcard reciclada = 92 en `H29/_PENDIENTES-H29.md`) · cola
   `H29/_SIGUIENTE-SESION.md` (5 ❓) · costo docs 20,1 M (base 73,4 M). ⚠ el agente tocó `partir_10s.py`, `planos_vs_prompts.py`,
   `config_base.py` del vigente sin copia previa (IMPREVISTOS + ❓ 5 de la cola).
12. ✅ consultas anotadas: R76-H29, R77-H30 (FOUNDER no lo ve el script → IMPREVISTOS).

13. ✅ ~07:40 descripción Gemma de los 168 candidatos de stock (`_stock/_DESCRIPCIONES-GEMMA.md`) · ningún proceso corriendo · 🔌 apagado pedido.

## ✅ RESPUESTAS de Leandro 16-10 ~16:15 (asentadas con `asentar_regla.py`)
2 b-roll FOUNDER = GENERADO por Leandro (ni stock ni banco) · 3 sin personas ni cabezas, 1 clip con persona por video (❓ ¿cuenta el
cuerpo?) · 4 a-roll + 1 formato vale, el formato visual PRIMERO · 7 los 3D de H30 los genera Leandro (prompts nuestros) · 8 stock
BORRADO (3,5 GB) · 9 sí: guión y hook = doc madre de Gonza · 10 scripts ya adaptados a H (27). NUEVO: nombre con TIPO («H29 REF»,
«H30 REHOOK», «H39 FOUNDER - FIN DE AÑO», «H40 FOUNDER - TAPA VS BAJA») · `PRODUCCIÓN/` ordenada por carpeta de renovada ✅.
✅ después (16-10 tarde): 1 = regla (todo hook FOUNDER arranca con b-roll; no se pregunta) · 5 cartel ROTA aunque el docx diga
rojo · 6 H30: el cartel quemado del winner se TAPA y rota · cuerpo FOUNDER sin personas · carpetas con tipo y guiones
(`H29-REF`, `H30-REHOOK`, `FOUNDER-H39-FIN-DE-ANIO`, `FOUNDER-H40-TAPA-VS-BAJA`; `renombrar_tanda.py`) · ✅ ~60 scripts
migrados a `tanda_nombre.dl_o()` (corto/completo/viejo llegan; batería igual). Sin choques abiertos.
⏭ Siguiente: prompts de b-roll GENERADO de H39 → H40 → H30 (estimado ~15-20 M c/FOUNDER, ~8-10 M H30) — espera el «dale».

## (historial) CHOQUES del 16-10 ~13:30
1 arranque b-roll vs hooks del docx con a-roll solo (H39 02/03/08 · H40 06/07/10) · 2 origen del b-roll FOUNDER (banco / generado)
· 3 personas sí/no en FOUNDER · 4 «2 formatos» = a-roll + 1 · 5 titular rojo del docx H39 vs cartel rotativo · 6 cartel rotativo
¿sólo FOUNDER? · 7 origen de los 3D de H30 · 8 borrar el stock bajado · 9 ¿nunca escribimos guión ni hook (todo de Gonza)?
10 (16-10, Leandro: «también carpetas y archivos») las renovadas se NOMBRAN por su H*: chat, colas, PDFs Y carpetas/archivos
(`R76-H29` → `H29`, `R77-H30` → `H30`, `guiones/R76` → `guiones/H29`). ⚠ 18 scripts asumen `R\d` → adaptarlos y probar ANTES de
renombrar · ✅ 11 respondido: DIRECTO en el vigente (agentes A/B en curso 16-10 ~14:00).
✅ 14 HECHO 16-10 (vigente): control `scripts/verificar/inicio_de_toma.py` (palabra + volumen), enganchado en `editar.py` tras
`fin_de_toma`; calibrado: 2 malas → ROJO, 38 OK, 2 DUDOSO (H39 ad9 «Si» — muestra `MUESTRA-16-10-DUDAS/7-…`; H35 ad7), 0 rojos falsos.
✅ H39 ad9 «Si» escuchado por Leandro 16-10: sale bien (el DUDOSO de `inicio_de_toma` se acepta; crudo que arranca con voz).
✅ 15 HECHO 16-10 (copia `_backup-motor/2026-10-16-matcher-cortas/`): 38/40 tomas iguales, cambian sólo las 2 del error; controles verdes · matcher de `tomas_founder.py`: bajar el umbral 0,6 → ~0,4 SÓLO para palabras de ≤ 3 letras (al/el, con) — propuesta, no urgente.
✅ DUDAS DE MATERIAL respondidas 16-10 (muestras `Downloads/MUESTRA-16-10-DUDAS/`): H39 F5 = «zumbido» · FINDEANO = «distinto» (los 2) ·
LOTAPA garantía = «Tenés» · el «y el» fallido de LOTAPA NO va (último intento = «Y el tratamiento…») · ⚠ ERROR: LOTAPA 03 arranca tarde
(«…s, afloja») → agente de corrección lanzado ~14:30 · H29: b37 y b40 = mujeres distintas, cuerpo propio ✅ · ❓ los planos de b37 y b40
COMPARTEN al menos un b-roll (Leandro, muestras 6-4/6-5) → Leandro 16-10: la réplica NO se juzga con las reglas FOUNDER/rehook
(asentado en `reglas/PROMPTS-E-IMAGENES.md`) → se copia la ref: ❓ confirmar «uno solo generado y en las dos piezas».
✅ 12 y 13 RESPONDIDOS 16-10 (asentado en `reglas/FOUNDER-GRABACION-REAL.md` § Arranque con B-ROLL): cuenta lo ENCUADRADO; el mundo
fiestas vale si lo que se ve es distinto; cada arranque ABIERTO (mesa, cielo con fuegos) o CERRADO (regalo, tupper que sobró, algo roto,
el asador), alternados → columna ENCUADRE en la tabla ARRANQUE · onda roja en ≤2 arranques por tanda.
(texto original de la pregunta) 12 (agente candidatos, 16-10) H39 es una tanda temática: 01/02/03 comunican «pasa el tiempo» y 04/05/07/09 viven en «fiestas»
→ ¿vale el mismo MUNDO si la idea concreta cambia (fuegos ≠ decoración ≠ mesa ≠ copas), o hay que sacar algunos del mundo fiestas?
13 la «onda roja» del pitido aparece en 5 de las 10 ideas a generar de H39 → ¿cuenta como lo mismo (misma firma visual) o vale?
(H40: 03 y 05 no pueden ser los dos «hombre mayor en el sillón» → uno distinto, sin preguntar; titulares parecidos 02/03/05/07 =
TEXTO DEL CLIENTE, quedan; el cartel rotativo los diferencia.)
Respondido 16-10: H30 = rehook · forma de los rehooks, NO stock real · «me dijo» = Joaco · guiones = Gonza, foco = hook visual.

## ⏭ Al volver: responder los ❓ de `FOUNDER-H40/_SIGUIENTE-SESION.md`, `FOUNDER-H39/_SIGUIENTE-SESION.md`, `H29/_SIGUIENTE-SESION.md`,
`H30/_SIGUIENTE-SESION.md` → elegir cuál se edita primero (UNA a la vez).

## Falta (en orden) — lo de abajo es el plan original, ya cumplido salvo lo que espera a Leandro
- Cuando termine `analizar_referencias` R76 (`bywzoel7k`): lanzar agente Sonnet del DOC DE PRODUCCIÓN R76 (día «viernes»).
- Re-escucha large-v3 (`scratchpad/whisper_grande.py --sin-contexto <crudos>`) → guiones `guiones/FOUNDER-H40/`, `FOUNDER-H39/`,
  `FOUNDER-CUERPO-LOTAPA/`, `FOUNDER-CUERPO-FINDEANO/` (formato de `guiones/FOUNDER-H35/`) → `--plan` → cortar tomas →
  `transcribir.py <PROY>` → `fin_de_toma.py` → `intentos_repetidos.py`.
- `_DECISIONES.md` BORRADOR (tabla ARRANQUE + QUÉ COMUNICA + FORMATO por pieza, del docx + Loom) para H40 y H39.
- H29 (ex R76): `analizar_referencias.py` (hecho) → doc de producción (manual `_RECETAS-MANUAL.md` § Flujo de un DOC DE PRODUCCIÓN).
- Cola `_SIGUIENTE-SESION.md` de cada una · memoria · `consultas_tanda.py` · costo.
