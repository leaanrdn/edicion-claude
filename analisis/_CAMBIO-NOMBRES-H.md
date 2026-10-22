# Cambio de nombres: renovadas por H<NN> (16-10) — archivo de progreso

Decisión de Leandro 16-10: «prefiero que empieces a nombrar las renovadas como H*» · «también carpetas y archivos». Directo al sistema vigente.
Los scripts aceptan LOS DOS (H29 y R76; las viejas R≤75 no se tocan). Resolvedor único: `scripts/comun/tanda_nombre.py`.

## API del resolvedor (publicada, no cambia sin avisar)
`from tanda_nombre import resolver, canon, prefijo, dl_dir, guiones_dir, es_tanda, nombre_en_texto, final_nombre, mismos`
(agregar `scripts/comun` al sys.path; `EDIC/scripts/comun`). Acepta «R76», «H29», «R76-H29», rutas, «FOUNDER-H35».
- `resolver(x)` -> `Tanda` (.canon, .alias, .tipo, .num, .prefijo 'h29', .PREFIJO, .nombres [canon, alias]) o None
- `canon(x)` 'H29' (R76->H29 por ALIAS_R_A_H; R75 queda 'R75') · `prefijo(x)` 'h29'/'r75'
- `dl_dir(x)` Path Downloads existente (canon, alias o `<nombre>-*`; FOUNDER-* en Downloads/FOUNDER/) — si no existe, la del canon
- `guiones_dir(x)` Path en guiones/ (igual)
- `nombre_en_texto(s)` lista de canon dentro de un texto · `final_nombre(x, pieza)` 'H29-ad1' · `mismos(a,b)` R76==H29
- Alias: `ALIAS_R_A_H = {"R76":"H29","R77":"H30"}`. Para filas viejas escritas con R76 usar `.nombres`.

## Grupo A (resolvedor, editar, costos, qa, config, estado, planos, partir_10s, consultas, entregar, ref_cache, renombres, docs)
- [x] resolvedor creado y probado en seco (R76, H29, R76-H29, R75, R74-H16, FOUNDER-H35)
- [x] Adaptados (copia previa en `_backup-motor/2026-10-16-nombres-H/`): editar.py (`resolver_tanda`), costo_renovacion (regex R|H, canon, base R76->H29 en memoria; la fila se migra a H29 al fijar), costo_edicion_tanda (canon + alias en registro), qa_reno (tanda_dl por resolvedor; H = gate planos corta), config_base, armar_pdf_config (`[rh]`), estado_tanda, planos_vs_prompts (`--dl` ya no hace falta), consultas_tanda (FOUNDER-H39 OK), entregar, ref_cache (canon al comparar, `--sembrar` incluye H*), gemini._tanda, guion_vs_cliente (R75 -> R75-H19 antes daba rojo falso oculto), globs `mentra-[rh]*` en qa_calco, qa_cruzado, qa_coherencia, fichas_winners, reclip. partir_10s: sin cambio (recibe ruta). estado_reno: sin cambio (usa editar).
- [x] Renombrado: Downloads/R76-H29->H29, R77-H30->H30, guiones/R76->H29 (+ mentra-h29-viernes-7.md, -avatar-bloques.md, _bloques-h29.json), analisis/_pdf-h29-produccion.json, _img-h29/, MENTRA-H29-PRODUCCION.pdf/.md (+copia PRODUCCIÓN, regenerado), _PENDIENTES-H29.md. Textos internos corregidos (203 reemplazos). NO tocado: MUSIC/referencias/R76-H29-bNN.wav y `_referencias/_musica.json` (apuntan a esos wav), _CONSULTAS.*, filas viejas de IMPREVISTOS.
- [x] Pruebas: qa_reno H29 TANDA OK · qa_reno R75 TANDA OK · planos_vs_prompts H29 y R76 OK real · config_base H29 (a scratch) · estado_reno H29 · consultas H29 y FOUNDER-H39 · ref_cache H29 · costo_renovacion H29 = R76 (misma fila; remedido 22,5 M por la actividad de hoy, base guardada 20,1 M) · R75 igual · PDF regenerado + pdf_auditoria OK · editar.resolver_tanda R75/H29/R76/FOUNDER-H35/R74.
- [x] Docs: CLAUDE.md (5 líneas), _RECETAS.md (nota en el flujo de doc de producción), regla en reglas/SISTEMA-Y-PROTOCOLO.md + skill renovacion + recordatorio + fila IMPREVISTOS (asentar_regla).
- [ ] Pendiente: la fila R76 del JSON de costos pasa a H29 recién al correr `costo_renovacion.py H29` sin `--no-fijar` (al cerrar); hooks/skills que dicen R<NN> en prosa quedan; MUSIC/referencias wav con prefijo R76-H29.

## Grupo B (12 scripts del otro agente)
Copias previas en `_backup-motor/2026-10-16-nombres-H/` (misma ruta relativa). Todos compilan (py_compile).
- [x] banco_para_doc.py: `tn.guiones_dir/dl_dir`, `_gdirs(T)` (H29, R75*, alias), globs `Downloads/[RH]*/*/edit`, regex de clips `[rh]NN-(c|ad)N`. Probado: `--help`, `_gdirs('H29'/'R75')` (R75 -> R75, R75-10S, R75-H19), `guiones_dir('R71')`. Sin GPU/SigLIP.
- [x] vo_vs_madre.py: `## [RH]NN · cN`, madre por `tn.dl_dir`. Probado: R66 -> 6 guiones; H29 resuelve (0 porque aún no tiene `_referencias/*.docx.md`).
- [x] piloto_tokens.py: canon + costo por `.nombres` (R76/H29) + `dl_dir` + `es_piloto` con `mismos`. Probado `R71 --seco` (BASE ok), `H29`/`R76` -> «sin H29-costo-edicion.md» (esperado, todavía no hay).
- [x] uso_gemini.py: tandas del registro Gemini se suman por canon (R76+H29), línea de costo_renovacion incluye H. Probado: tabla muestra H29.
- [x] texto_vs_cara_final.py: `<PROYECTO> adN` cae a `tn.dl_dir` si `Downloads/<arg>` no existe. Probado import con .venv-voz (dl_dir('R75') = R75-H19); no se corrió el gate (render/OCR).
- [x] salud_sistema.py: regex de pieza `[RH]\d+`. Probado corrida completa (OK).
- [x] ordenar_renovaciones.py: el índice lista también `guiones/H<NN>/` (H primero). Probado sin `--aplicar` (nada que mover). FICHA/carpeta_de (heurística de días) intactos: sólo sirven a tandas viejas con día.
- [x] etiquetar_edicion.py: `tanda_de` reconoce H<NN>/R<NN> (solo sintaxis; escribe `_QUE-ES.md`, no se corrió).
- [ ] SIN CAMBIO (no resuelven tanda): banco_a_02_sonda.py, banco_a_02_texto.py (refs históricas fijas R68-jj*), eventos_video.py, texto_en_video.py (reciben ruta de video).
- Al resolvedor no le faltó nada. Nota: `scripts/comun/gemini.py::_tanda()` (registro que alimenta uso_gemini) es de otro grupo; si extrae sólo `R\d+` del comando, las H nuevas quedarían «(sin tanda)».
- _RECETAS.md: 3 líneas de uso actualizadas (banco_para_doc, piloto_tokens).
