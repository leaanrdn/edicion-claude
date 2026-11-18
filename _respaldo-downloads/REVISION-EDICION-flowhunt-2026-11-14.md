<!-- pdf -->
# Revisión del proceso de edición: restar · alinear · demostrar

14-11-2026. Revisé todo el proceso de edición, desde que un clip baja de Flow hasta que se entrega y se costea, con las tres consignas del artículo de flowhunt (`reglas/SISTEMA-Y-PROTOCOLO.md` § HERRAMIENTA, 12-11). Dejé solo lo que se pudo reproducir: si un hallazgo no tiene una prueba que se haya corrido, va al final como sospecha.

**Cómo se hizo**
- 4 revisores en paralelo, uno por área: motor, composición, gates y entrada/salida.
- Además, una pasada propia sobre todo el código (620 archivos de producción).
- No se modificó nada del repo ni de las tandas. Todas las pruebas corrieron sobre copias temporales.
- Las pruebas quedaron en `AppData\Local\Temp\claude\…\scratchpad\audit-*\` y se corren con `python -P -X utf8 <script>`.

---

## Lo que importa, ordenado por lo que le hace a un anuncio

### 1. Los tests prueban una copia vieja del motor, no el que renderiza
- **Qué pasa.** `editar.py` renderiza con el motor de la skill (`~/.claude/skills/edicion-aroll`). Cuatro tests, en cambio, prueban la copia que hay dentro del repo (`_skill_copia/edicion-aroll`), y las dos versiones ya no son iguales:
  - `subs.py`: copia del 03-11 contra motor del 11-11.
  - `fx_pass.py`: 636 líneas la copia, 467 el motor.
- **El arreglo que nunca llegó.** El arreglo del 24-10 del «zoom-in que cierra en la esquina» (IMPREVISTOS) quedó solo en la copia.
- **Qué le hace al anuncio.** 5 de las 11 aperturas que `scripts/comun/decisiones/aperturas.json` da por válidas rompen el paso fx con `invalid choice: 'zoom_kf'`. Son `zoom_in_v03`, `zoom_in_h62hook3`, `zoom_out_v01`, `zoom_out_v11` y `punch_v03`. Hoy está latente, porque de 73 aperturas declaradas ninguna es de esas 5. Se rompe la primera vez que alguien quiera copiar la apertura de una referencia.
- **Prueba.** `audit-coord/repro_apertura.py`: el motor real rechaza los 5 tipos y la copia los acepta.
- **Arreglo.**
  - Portar `zoom_kf`/`zoom_punch` de la copia al motor de la skill.
  - Apuntar los 4 tests (`test_apertura_fx`, `test_zoom_kf`, `test_x2_subs_mvzonas`, `test_venc_reintento`) al motor real.
  - Mover `_skill_copia/` a `_viejos/`.

### 2. Regresión: un b-roll que empieza justo al final queda de 0 s y da un rojo falso
- **Qué pasa.** `comun/anclar_broll.py:150` baja el fin del plano al fin del video *antes* de que `componer/split_aroll.py:273-276` decida recortarlo o saltearlo. Esas dos ramas ya no se ejecutan nunca.
- **Qué le hace al anuncio.** Un plano que empieza en el fin queda de 1,00 a 1,00 s y dispara «mismo clip repetido».
- **Prueba.** `python -P -X utf8 scripts/verificar/test_split_aroll_fin.py` da **2 FALLA**, re-corrido hoy por el coordinador.
- **Arreglo.** Unas 3 líneas en la función compartida `anclar_broll`, que no debe tocar un plano con inicio ≥ fin. Consumidores: `plan_broll`, `marco_pip`, `split_aroll`, `cierre_pieza`, `tramos_minipausa`.

### 3. `_edicion.json` se puede pisar cuando trabajan 2 editores a la vez
- **Qué pasa.** Existe `comun/edicion_json.py` con candado justamente para esto, pero `musica_cambiar.py:118`, `cartel_auto.py:749` y `textos_renglones.py:204/398` leen y reescriben el archivo entero sin candado.
- **Qué le hace al anuncio.** El archivo es uno por tanda y trabajan 2 editores en paralelo. Si escriben a la vez, la decisión del otro (música, post_fx, cartel) se pierde en silencio.
- **Prueba.** `audit-componer/repro_edicion_race.py`: `post_fx presente: False` tras la escritura simultánea.
- **Arreglo.** Esos 3 llaman a `EJ.poner(...)`. Son unas −25 líneas.

### 4. Lo que decide el editor del artifact no es lo que se quema en el sub
- **Qué pasa.** `scripts/artifact/aplicar_editor.py:498-555` escribe el estilo del sub en `job.json`, y en el paso `subs` `sync_sub_job` lo pisa con `_edicion.json`. Pasan tres cosas:
  - el cambio de estilo hecho en el editor se pierde sin aviso;
  - en k-bold sigue escribiendo `karaoke: True` con color blanco (el candidato pendiente del 12-11, confirmado);
  - todavía ofrece la **caja** prohibida el 11-11, y deja `sub_bord 14` y la sombra apagada en el job.
- **También.** `sub_tamano: chico` en `_edicion.json` no tiene efecto, porque `armar_job` siempre escribe `sub: 134`.
- **Prueba de que ya llegó a lo entregado** (renders del 10-11 y 11-11, anteriores al `sync_sub_job`):
  - `H70-LEAN-ad4` se entregó con 1 línea de KCaja y no con la caja amarilla del k-bold que pedía su `_edicion.json`. Las piezas comparables tienen 165 a 185.
  - `H71-LEAN-ad5` se entregó con el sub en `mv 600`; su `_edicion.json` dice 654.
  - Ya están en FINAL CLAUDE, así que **no las re-renderizo salvo que vos quieras**.
- **Pruebas.** `audit-motor/repro_kbold.py`, `repro_caja.py`, `repro_sub_tamano.py` y `repro_sync_real.py`.
- **Arreglo.**
  - Una sola regla de k-bold junto a `es_kbold`, que `aplicar_editor` importa.
  - El editor escribe su elección en `_edicion.json` (como ya hace con el cartel).
  - Sacar la opción caja.
  - `sync_sub_job` borra `sub` si se declaró `sub_tamano`.
  - Todo eso con un `test_aplicar_editor_sub_look.py` nuevo.

### 5. El costo de edición sale distinto según qué script lo calcule
- **Qué pasa.** `costo_edicion_tanda.py` y `costo_total_renovada.py` miden la misma etapa con atribuciones distintas:

  | Tanda | costo_edicion_tanda | costo_total_renovada |
  |---|---|---|
  | H74 | 30,2 M (coordinador 25,3) | 16,0 M (coordinador 11,4) |
  | H75 | 3,9 M (coordinador **0** sesiones) | 6,7 M (coordinador 2,9) |

- **Otras fallas del costeo.**
  - La fórmula de tokens equivalentes está escrita 3 veces.
  - Los docstrings dicen «1 % ≈ 14 M» cuando la vara vigente es 11,7 M (13-11).
  - `costo_edicion_tanda --cerrar H72-LEAN` no dispara el costo total, porque la regex exige `H72` sin sufijo. Por eso hay `H72-LEAN-costo-edicion.md` y `H70-costo-edicion.md`: dos nombres para lo mismo.
- **Prueba.** Los informes guardados en `analisis/_costos/` y `audit-entrada/r4_costeo.py`.
- **Arreglo.**
  - El número oficial de EDICIÓN es el de `costo_total_renovada.atribuir`, y `costo_edicion_tanda --cerrar` lo imprime.
  - La fórmula queda en un solo lugar (`transcripts_claude.unidades`).
  - `TN.canon()` antes de la regex.

### 6. Flow da por buena una toma que después la edición marca con frase cortada
- **Qué pasa.** «FINAL CORTADO» está escrito dos veces. `scripts/flow/elegir.py:178` tolera variantes y `scripts/verificar/mapear_pieza.py:363` exige la palabra exacta.
- **Qué le hace al anuncio.** El elegido en Flow después sale rojo en `mapear_pieza`, y eso cuesta un clip más.
- **Prueba.** `audit-entrada/r2_cortado.py`. Con la voz «mejorías notable» y el guion «mejoras notables», `elegir` da OK y `mapear_pieza` da CORTADO. Re-corrido hoy.
- **Arreglo.** Una sola `final_cortado` en `qa_clips_generados.py`, que ya importan los dos. Hay que decidir una vez si es la estricta o la tolerante. Lo mismo vale para `cadencia`, que está copiada 3 veces.

### 7. El mismo texto da ROJO en un gate de contraste y OK en otro
- **Qué pasa.** La vara de contraste está copiada en 6 lugares. `qa_contraste_render` mide en gris (luma) y `cartel_contraste` por canal RGB.
- **Prueba.** `audit-gates/repro_contraste.py`: verde `#43A047` sobre anillo 20 da `luma 4,29 ROJO` y `rgb 5,58 OK`.
- **Umbral decorativo.** La clave `"minimo": 4.5` de `decisiones/cartel_contraste.json` no la lee nadie: el 4,5 está fijo en 4 lugares del código. Cambiar el json no cambia nada.
- **Arreglo.** Un solo `comun/wcag.py`, con el mínimo leído del json.

### 8. Cinco scripts de entrada arman la ruta de la tanda a mano
- **Qué pasa.** `bitacora_flow.carpeta` (y por lo tanto el watcher `vigilar_bajadas`), `registrar_bajadas`, `brief_tanda_flow`, `costo_clips_tropiezos` y `desempacar_aroll` no usan `tanda_nombre.dl_o`.
- **Qué le hace al anuncio.** Con un alias (`R78`) o una tanda FOUNDER responden «no existe», sin pista. Con los nombres H de hoy andan.
- **Prueba.** `audit-entrada/r1_tanda.py` y `r3_vigilar.py`.
- **Arreglo.** Todos llaman a `dl_o`. Son unas −25 líneas.

### 9. El watcher puede dejar una pieza completa sin editar para siempre
- **Qué pasa.** `vigilar_bajadas.py` anota la pieza en `_avisadas.txt` *antes* de avisar. Si la sesión muere en el medio, nunca se vuelve a avisar.
- **Prueba.** `audit-entrada/r3_vigilar.py`, sobre una carpeta copia: la corrida 2 dice «todas avisadas».
- **Arreglo.** «Avisada» se deduce del disco (existe `_FICHA.md` o `edit/`). Se borra `_avisadas.txt`.

### 10. `entregar.py` elige la música con la prioridad al revés que el motor
- **Qué pasa.** El motor dice que `_edicion.json` manda sobre `job.json`; `entregar.musica_de` lee primero `job.json`.
- **Estado.** Latente: 0 de 42 piezas reales divergen hoy.
- **Prueba.** `audit-entrada/r2_musica_sint.py`.
- **Arreglo.** Una sola `musica_vigente()` en `musica_registro`.

---

## RESTAR en números: lo que está escrito más de una vez

| Qué | Copias | Si ya divergieron |
|---|---|---|
| Duración de un video por ffprobe | **96** funciones locales, ninguna compartida | Sí. Ante un archivo que falta, unas dan `None`, otras `0.0` y otras explotan. `pegar_hook_solovoz` lee el stream y da 300 cuadros donde las demás dan 301. |
| `_dlx` (ubicar la tanda) | **45** idénticas | No, pero cada copia arrastra el mismo truco de `sys.path`. |
| Forma de importar lo común | **3** (`import` suelto, `from comun`, `from scripts.comun`) | Sí: son 3 módulos distintos en memoria, con estado separado (`repro_import.py`). |
| Tope de la cabeza | 3 (`zonas`, `inserts_detras`, `texto_detras`) | Sí. `texto_detras` usa otra regla y difiere en 20 px con ruido. |
| `hexrgb` | 12 | Sí, 4 comportamientos: con alfa, 8 lo tiran en silencio y una explota. |
| `probe` de video | 10 | Sí, 3 formas de salida (cuadros como `int`, como `str` o ausentes). |
| Tiempo a cuadro | `round()` en ~55 scripts contra la grilla de `anclar_broll` | Sí: 302 de 6001 tiempos caen en otro cuadro. Hoy casi no pega, porque los tiempos llegan ya anclados. |
| `sha1`, `ease_pop` | 21 y 10 | Sin divergencia hoy. |
| Regla de k-bold | 3 lugares | Sí (ver punto 4). |

---

## DEMOSTRAR: estado del trinquete (los `test_*.py`)

De 117 tests, **107 pasan, 7 fallan, 0 timeout y 3 no se corrieron** por pesados (rembg, Whisper y un render de 3 motores).

| Falla | Causa |
|---|---|
| `test_split_aroll_fin` | **Código: regresión real** (punto 2) |
| `test_apertura_fx` | Test viejo: no pasa `--punch-en` al tipo nuevo `punch_v03` |
| `test_post_fx` | Test viejo: el json sumó `overlay_card` al orden |
| `test_control_gasto` | Test viejo: espera 8 % y con la vara 11,7 M da 10 % |
| `test_variedad_tanda` | Fixtures viejos contra la regla nueva `arranque_aroll` (9 fallos) |
| `test_x2_subs_mvzonas` | Test viejo y apuntado a la copia del motor (punto 1) |
| `test_bajadas_a_pieza` | Depende de datos vivos de H74 ad4, que cambiaron |

**Gates que deciden rojo en el cierre y no tienen test propio:** `ocultar_sub_huerfano`, `texto_min_vs_sub`, `interlineado_cartel`, `sub_un_renglon`, `preset_abajo_mayus`, `ver_freeze`, `inicio_de_toma`, `fin_de_toma`, `intentos_repetidos`, `voz_recortada`, `edicion_vs_referencia`, `verdes_tras_build`, `cache_etapa_verificar`. `subs_vs_guion` y `cuadro_intruso` solo están cubiertos de pasada.

**Documentación desfasada:** CLAUDE.md lista unos 14 gates no declarables y `cierre_pieza.py` tiene 31.

**Umbrales sueltos en el código, que deberían estar en `decisiones/*.json`:**
- `cartel_caracteres` (140 / 45)
- `interlineado_cartel` (1,1 / 0,8)
- `cuadro_intruso` (2)
- `subs_vs_guion` (0,08 s / 0,70)
- `qa_contraste_render` (`MINIMO_DE`)

---

## Lo que nadie llama: candidatos a `_viejos/`

Comprobado con grep en el repo, las skills, las reglas, `_RECETAS.md` y `TOOLING.md`.
- **Composición:** `cielo_timelapse.py`, `generar_ruidos_blancos.py`, `buscador_tipeado.py`, `medir_sub_px.py`, `mov_clip_tramos.py`, `cards_replicas_lean.py`, `cards_detras.py.bak-1510`. Aparte, `layout_tarjeta.py`, `muestra_paletas.py` y `particulas_detras.py` se tocaron el 02-11 y pueden ser trabajo nuevo sin documentar: los dejo hasta confirmar.
- **Gates:** `cabeza_en_panel.py`, `overlays_chicos.py`, `_dbg_ocr.py`, `subs_vs_guion.bak-kbold-1111.py`.
- **Entrada y salida:**
  - `watch_r61.py`, `estado_r61.py`, `estado_pdf.py`, `reporte_estado.py`, `prediccion_ui.bak-0522.py` y `bajar_con_docs.py`.
  - El hook `session_start_watcher.py` corre Python en cada sesión con la lista de tandas vacía, o sea para nada. Él y los dos scripts que lanza (`watch_tanda.py`, `estado_tanda.py`) son candidatos.
- **Raíz:** `editar.bak-kbold-caja-1111.py`.
- **Disco:** `.claude/worktrees` ocupa **6,5 GB** de copias de agentes viejos. Además ensucian cualquier búsqueda: hay 10 copias de `aplicar_editor.py`.

---

## Plan de arreglo propuesto (no se ejecutó nada)

Cada arreglo sigue las tres consignas:
- primero el test que falla;
- el arreglo va en la función compartida, nombrando a todos los que la usan;
- lo reemplazado va a `_viejos/`;
- al final, una pasada sobre el propio diff.

**Ola 1, lo que puede romper un anuncio (puntos 1, 2, 3 y 4).**
- Portar el motor y apuntar los tests al motor real.
- La guarda en `anclar_broll`.
- Los 3 escritores de `_edicion.json` pasan por el candado.
- Una sola regla de sub entre el editor del artifact y `_edicion.json`.
- Actualizar los 6 tests viejos, que de lo contrario esconden fallas nuevas.

**Ola 2, números y decisiones únicas (puntos 5 a 10).**
- Un solo costo de edición.
- Una sola `final_cortado`.
- Un solo `wcag` con el umbral en el json.
- Ruta de tanda por `dl_o`.
- Watcher sin `_avisadas.txt`.
- Música única en la entrega.

**Ola 3, restar.**
- `duracion`/`probe`/`hexrgb`/`sha1`/`cuadro` en `scripts/comun/`, una sola forma de importar, y las 45 copias de `_dlx` reemplazadas por `verificar/_ruta.py`.
- Mover los muertos a `_viejos/` y borrar `.claude/worktrees`.
- Umbrales sueltos al json y tests para los gates del cierre.

**Costo de referencia (medido):** esta revisión gastó unos 0,65 M tokens en los 4 revisores, más el coordinador.

**Estimado:**
- Ola 1: 2 o 3 agentes HERRAMIENTA de ese tamaño.
- Ola 2: otros 2 o 3.
- Ola 3: es la más larga, porque toca muchos archivos, pero es mecánica.

Conviene hacerla sin editores corriendo.

---

## Sospechas sin prueba (no cuentan como hallazgo)

- `parche_ventana.py` y `rearmar_hook_founder.py` corren `subs.py` sin pasar por `sync_sub_job`.
- `textos_renglones`/`autocorregir` asumen `sub 134` / `mv 470` por defecto.
- `plan_broll --aplicar` antes de `ficha_pieza` puede perder la sección del plan.
- `cola_actualizar.py` escribe `_SIGUIENTE-SESION.md` sin candado.
- La regla `arranque_aroll` de variedad puede ser demasiado estricta.
- `cartel_caracteres` es el rojo más aceptado en H70-H75 (5 piezas): conviene revisar su umbral.
- No se auditaron a fondo `qa_orden_bloques`, `qa_calco`, `qa_final_video` ni `qa_caption_face`.
