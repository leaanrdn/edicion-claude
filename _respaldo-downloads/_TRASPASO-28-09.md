# TRASPASO — 28-09 (reemplaza a `_TRASPASO-27-09-NOCHE.md`)

> Cómo se arranca una sesión nueva: Leandro dice qué video — «editá R67 c6», «corregí R66 c5: …».
> Ruta fija (CLAUDE.md, Protocolo): cola `Downloads/<TANDA>/_SIGUIENTE-SESION.md` → ficha
> `python scripts/guion/ficha_pieza.py <T> <p>` → completar «DECISIONES DEL COORDINADOR» → agente `editor`
> con la ficha. Lo decidido para ESA pieza vive en su cola y su ficha, no en este archivo.
> Prioridad de Leandro: NO FALLO > tokens > tiempo. Informar ⏱ de cada video al cerrarlo.

## Cambios del 28-09 que tocan la edición (ya en disco, no hay que hacer nada)
- **kbold** (estilo «5» + `karaoke_caja`): caja RECTANGULAR con esquinas redondeadas (`\bord` 30 = radio) + letra
  con contorno y sombra negra. ✅ APROBADO por Leandro («así debe ser kbold»). Lo quemado antes del 28-09 conserva
  la caja vieja: re-quemar sólo si Leandro lo pide (`--desde subs`, ~40 s).
- **Video en GPU (NVENC)** vía `edicion-aroll/venc.py` en build · subs · transitions · fx_pass · texto_pantalla ·
  whip. Calidad ≥ (VMAF 98,32 vs 98,07), mismos cuadros y audio. Si un ffmpeg falla por NVENC:
  `EDICION_NO_NVENC=1`.
- **Whisper en GPU** (torch CUDA): 92 s de audio en 11 s en vez de 71, transcripción idéntica.
- **Agente `editor`**: tras un rojo, correr con `--seguir` (todos los rojos juntos), arreglar todos, re-correr
  `--desde` el paso afectado; 3 corridas sin converger → parar y reportar. Reporta «Llamadas: ~N».
- **IMPREVISTOS podado**: si el síntoma no está, buscarlo en `IMPREVISTOS-ARCHIVO.md`.
- Descargados plugins/skills sin uso (memoria `llamadas-solo-las-necesarias`).

## ⛔ Optimizar = `EdicionClaude/analisis/OPTIMIZAR-FRAMEWORK.md` (base medida, guarda de calidad, antes/después)
Base 28-09 (`costo_edicion.py`): editor mediana 93 pasos · 16,9 M tokens · 29 min · 7 corridas por pieza.
Tras la PRÓXIMA tanda: `python scripts/analisis/costo_edicion.py --corte "2026-09-28 12:00"` y completar las filas
PENDIENTE de `analisis/OPTIMIZACIONES-LEDGER.md` (`--seguir` y plugins descargados).

## Esperando OK de Leandro (propuestas de tokens, NO aplicadas — re-derivar con el framework antes de proponer)
1. «Piloto automático»: correr `editar.py --seguir` directo; agente `editor` sólo si hay rojos.
2. Que cada rojo de `editar.py` imprima la causa probable y el comando de arreglo.
3. Nadie llama a `build.py`/`subs.py` sueltos: todo por `editar.py`. 4. `CLAUDE.md` más chico (con su revisión).

## Presets de texto/inserts desde la referencia videomm (28-09) — HECHOS, esperando que Leandro vea las muestras
- 12 de texto (vía `subs.py`, campo `"presets"` del job; sin él el `master.ass` sale byte a byte igual) + 4 de inserts
  (`scripts/presets/presets_inserts.py --fase antes_subs|despues_subs`). Muestras: `Downloads/MUESTRA PRESETS/`.
  Docs: `analisis/PRESETS-VIDEOMM.md` y `PRESETS-VIDEOMM-INSERTS.md`. Decisiones: memoria `presets-texto-videomm`.
- Reel con todas las muestras: `Downloads/MUESTRA PRESETS/_TODOS-los-presets.mp4` (19 tramos).
- Resuelto por Leandro: enumeración y 75 % OK · pop OPCIONAL (`"sfx": true`, se mezcla con `sfx_presets.py`
  DESPUÉS de subs: ⚠ `--desde subs` lo borra) · inserts a `editar.py` SÓLO cuando él avise · `texto_detras_sujeto`
  hace los textos de la referencia (mín. 5,6 % de alto).
- PENDIENTE de Leandro: opacidad de la fantasma (muestra 20/35/55 %) · letra chica del CTA · frases largas detrás
  de la persona: al 88 % del ancho (hoy) o `"tamano": "referencia"` (5,6 %/63,6 %).

## Pendiente (del traspaso del 27-09, sigue vigente)
- `rearmar_hook_founder.py`: deja 1 cuadro rojo en adh4/adh7 → NO usar `--entregar` (cola FOUNDER).
- Script de composición croma-PIP desde config (como R67-c4): no empezado.
- R66-c5 costura 2→3: bloqueada por permisos (ver cola R66).
- R67 c6 (VO sobre b-roll): esperando clips · R67 c7 (placas): faltan imágenes.
- R64/R65/R66 `qa_reno` rojo retroactivo: preguntar a Leandro si se declara `YA GENERADO`.
- CERRADO, no tocar: R65 c1-c7 · R66 c1-c6 (salvo la costura de c5) · R67 c1-c5 · FOUNDER lejo1-7.
