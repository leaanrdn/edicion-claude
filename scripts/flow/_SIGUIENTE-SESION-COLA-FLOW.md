# Cola Flow · qué hacer la próxima sesión (13-11 03:3x)

> ⛔⛔ **VIEJO (13-11). Manda `scripts/flow/FLOW-RAPIDO.md` (29-11)**: «actividad inusual» en una tarjeta = reintentar y
> seguir (freno sólo desafío/captcha/costo ≠ 0) · Lite LP gratis: b-roll 4 s ×2, a-roll ×3; modelo que cobra ×1 ·
> imagen Nano Banana 2.1 «Medio» · 4 videos + 3 imágenes por minuto, la tanda siguiente apenas la anterior terminó de
> GENERARSE · bajada 1080p en paralelo (nunca 4K).

Plan aprobado: `C:\Users\user\.claude\plans\drifting-exploring-seal.md` · memoria `cola-flow-vuelve`.
Paso 0 ✅ (imágenes + video LP a 0 créditos, 0 avisos) · **Paso 1 A ✅ en el árbol vivo** · Paso 1 B+C+D ⏳ · Paso 2 ⏳.
Hasta que el piloto ande, Flow se genera con **Claude in Chrome** (Brave «Browser 1», leaaroldan, «Mentra Labs»).
✅ 2026-11-22 17:46 0.7.2.25 (Leandro «interfaz cambió + bajar 1080p») video baja **1080p** (reescala ~42 s, 0 puntos Veo LP; Omni = 2 créditos → pausa), `opcionDe` descarta VIDEOS del picker, `bajada_flow` acepta `_1080p`; FLOW-MAPA § 22-11 · ✅ 22-11 18:2x 0.7.2.26 (Leandro «1-si 2-si»): Omni 1080p a 2 créditos AUTORIZADO (`ext.descarga_1080_omni_costo_autorizado`), PROCEDIMIENTO §4 a 1080p, regla en reglas/BLOQUES-Y-GENERACION.md § 22-11 · **falta: Leandro recarga en brave://extensions + F5 en Flow y probar en vivo**.
✅ 20-11 0.7.2.24 (Leandro) **ventana PROPIA de Flow fija arriba de todo, derecha 1/3 + 100 px** (1920×1032 → 1180,0 740×1032): `abrir` SIEMPRE crea su ventana (1 pestaña, sin foco), Empezar/Seguir muda la pestaña a una propia (sólo sin nada en vuelo), la de Leandro no se toca; `ajustes --ventana-fija si|no`; vivo 20-11 15:09: vuelve sola en ~1,5 s (sin topmost / corrida / minimizada), foco intacto · `ventana_flow.py`, test `scripts/verificar/test_ventana_fija_0723.py`. ✅ 20-11 15:43 **FRANJA RESERVADA** (Leandro «que las demás ventanas ocupen el resto»): AppBar ABE_RIGHT 1180–1920 → área de trabajo 0–1180, las MAXIMIZADAS se reacomodan solas (y Brave acomoda las suyas aunque no estén maximizadas); proceso `ventana_flow.py franja --guarda HWND` (pythonw, ventana oculta, atado a la ventana de Flow, candado único; lo lanza/para el puente; `--ventana-fija no` la suelta); vivo: área 0–1180 ↔ 1920 con no/si, maximizada de prueba 0–1180, Flow 1180,0 740×1032 TOPMOST, foco intacto, sobrevive al reinicio del puente · test `scripts/verificar/test_franja_derecha.py`. Sólo puente (manifest sigue 0.7.2.24; reiniciar el puente). Sin probar en vivo: cerrar la ventana de Flow, 2 monitores / otra escala.
✅ 20-11 16:29 (Leandro «que sea SOLO cuando debas generar en google flow con colaflow») **ventana fija + franja SÓLO con corrida viva** (corriendo · espera · pausa automática · freno de cuenta · la mano); sin corrida (nada corrido · terminada · frenada · pausa PEDIDA · extensión callada > 90 s · puente apagado) se SUELTAN las dos (NOTOPMOST sin mover + ABM_REMOVE). `ventana_flow.corrida`, `Fijador.soltar_todo`, `franja --puente PID` (puente muerto → suelta), pid del puente en el título de la franja (un puente de prueba no para la del de verdad). Vivo 16:29 tras reiniciar el puente: área 0–1920, sin franja, Flow 919820 sin TOPMOST, `estado` «ventana: suelta (sin corrida)». «Con corrida» SÓLO por test + maqueta (`scripts/verificar/test_ventana_solo_corrida.py`, `v2l-corrida-ventana`): en la próxima corrida real mirar que `estado` diga «fija + franja (corrida viva)» y que al terminar vuelva a «suelta». Borde conocido: F5 durante una pausa PEDIDA la vuelve pausa «recarga» (con cartel) → cuenta como viva y la vuelve a fijar.

## 15-11 noche · H77 VELIA (renovada en curso; ESPACIOS-C y H76 de lado por Leandro)
- Cola = `Downloads/H77/_MEDICION/armar_cola_h77.py [--prueba] [--ref6]` (no `brief_tanda_flow`: réplica Omni de 5 refs ajenas).
  A-roll Omni = `modelo:"omni"`, `dur:"N s"` (4–12, sale de la CADENCIA medida de cada ref, `cadencia_ref` → `_referencias/_cadencia.json`)
  + relleno a la vez · Lite LP = `modelo:"lp"`, `dur:"8 s"`, `copias:2`. Ambos `modo:"Ingredientes"`, ingredientes `[madre, paquete]`.
- Ref 6 animada (juicio Pixar, Lite LP): rango a la cadencia de la ref (k≈0,80 → 8 s = 90–96 fon); cada «…» del diálogo
  cortado cuenta 4 fonemas (`PAUSA_FON`). Cuadros de la ref → `_flow/refs/VL ref6-{A..D} CUADRO.jpg` (hay que `subir`los).
- Resolución mínima 720p (Leandro 15-11, nunca menos) → `estado` debe decirlo antes de cada corrida.
- Imprevisto: tras recargar la extensión, `recargar`, `f5` y `mirar` se NIEGAN mientras el content script esté huérfano
  (aunque `captura` se vea limpia): sólo el F5 de Leandro lo destraba. Pedírselo con sonido y vigilar con un loop de `mirar`.
- Imprevisto: la página del producto (myshopify) pide desafío de Cloudflare / 429 → `_producto.json` sale vacío; el texto
  quedó a mano en `H77/_ref/_producto_texto.txt`.
- Madres con STICK/sobrecito de la ref → `MANO` (qué sostiene en lugar del stick) + `SIN_SOBRE_MADRE` en el prompt; la madre
  rehecha toma id nuevo (`ID_MADRE`, ref3-T1 → **T1b**) y el a-roll depende de ésa; `YA_ELEGIDA` guarda el prompt viejo de
  la que ya estaba bien (ref3-T2) para que la recarga la conserve.
- A-roll Ingredientes: `adjuntos` = **sólo el paquete**; la madre la pone la extensión por `depende_de` («la imagen de la
  pieza»). Con la madre también en `adjuntos` se frenaba en «No encuentro «VL ref6 A MADRE»» (19:13, arreglado 19:20).
- Orden de la cola: imágenes → las 5 tomas Omni de prueba → el animado ref6 (Leandro ve las pruebas antes del resto).
- Elegidas: ref6 A·B·C(3)·D(2) · ref3-T2(1) · ref3-T1b(2) · ref1-T4(3) · ref2-T1(1) · ref5-T3(3).
- **Omni 1.2 Flash en Flow = máx. 12 s** (menú 0–12 s; 14 s → PAUSA «Ninguna opción de video cumple 14 s», 19:29). `duracion()`
  topea L en 12; habla > 11 s → la toma se PARTE en `SIGUE` (mismo madre, ids T3/T3b/T3c). `alternar` de un ítem «preparando»
  lo vuelve a pendiente y el loop lo retoma: no saltea; el arreglo es corregir la cola y recargar SIN --reemplazar (prog por id).
- 19:45 tanda COMPLETA cargada (Leandro: «TODAS LAS GENERACIONES», «todo de una, sin parar»): 30 imágenes + 51 a-roll
  (40 Omni ×1 + 11 ref6 LP ×2). Relleno: `completar_relleno()` suma frases cortas del pool hasta caer en el rango de L.
  21 cuadros nuevos `VL ref{r}-T{n} LIMPIO.jpg` subidos (ref1-T7: placa «Code: MAYRAW» inpintada aparte).
  `subir` se niega con algo «en vuelo» (aun en pausa): esperar a que termine lo que genera.

## 15-11 · 0.7.2.20 acceso completo de Claude (MCP + puente sin trabas)
- **Leandro 15-11: «quiero que tengas acceso completo a cola flow, like mcp».** Disparador: la corrida ESPACIOS-C quedó
  colgada en una mano (esp11-CASA) y TODA orden del puente quedaba `en_cola`: `tickPuente` esperaba las tareas en fila, `aTab`
  sin tope, y el `alternar` del content caía en `enCola` (PEDIDOS), que sólo se aplica arriba del loop, parado en `pedirMano`.
- **MCP `cola-flow`** (user scope, `~/.claude.json`) → `scripts/flow/mcp/server.mjs` (Node, JSON-RPC stdio, sin SDK; corre
  `python -P puente_flow.py …` tal cual, mismas trabas y mismo ✓/✗). Herramientas: estado · mirar · captura (devuelve la
  IMAGEN) · mando (empezar/pausa/seguir/frenar) · cola · pegar · elegir · ver · alternar · claude_elige · reintentar · ajustes ·
  tiempos · tarea · recargar · subir · pestanas · puente · cli (crudo; «servidor» prohibido). Carga sólo en SESIÓN NUEVA.
- **0.7.2.20** (agente HERRAMIENTA en copia del scratchpad + `merge_0720.py --aplicar`, 3 vías «vivo = base → el del agente»;
  respaldo `_viejos/antes-0.7.2.20-1511/vivo-antes/` con el merge): freno y lecturas corren EN PARALELO a la tarea en curso ·
  tope por tarea + tope de `aTab` · la foto trae `puente_vuelo` · `alternar` del ítem bajo la mano lo resuelve al toque; si no,
  a los 8 s contesta «aceptada, se aplica cuando el loop vuelva» · `estado` marca «⚠ tarea trabada» a los 20 s
  (`COLA_FLOW_TRABADA_S`) · el renombre busca la tarjeta por su clave (`data-media-id`) · `elegir P01 1` acepta id corto
  (ambiguo → ✗ con la lista) · flags nuevos SÓLO si Leandro lo pidió en el chat: `vaciar --lo-pidio-leandro`,
  `seguir/empezar --lo-pidio-leandro` (PAUSA SÓLO PANEL), `alternar ID --lo-pidio-leandro` (RECHAZADO),
  `ajustes --bajar-videos/--a-la-vez/--pausa-* --lo-pidio-leandro` con corrida viva. **FRENO DE CUENTA: sin llave, sólo Leandro.**
- Probado: maqueta 30/30 · `scripts/verificar/test_puente_acceso_0720.py` · `test_reintento_rechazado_pedido.py` · EN VIVO:
  «⚠ tarea trabada» ✓ · `frenar` por el puente ✓ (tras el F5 de Leandro).
- **Deploy:** Brave ya corre la **0.7.2.20** (la foto dice `version 0.7.2.20`, 15-11 ~17:05). La pestaña de Flow abierta quedó
  con el content script HUÉRFANO (de la instancia anterior): `mirar` no contesta y `f5` / `enfocar` / `recargar` se niegan
  («no actúo a ciegas», control.js F3 R1) → **F5 de Leandro ✅** (15-11 ~17:2x; después `mirar` contesta: 40 tarjetas,
  desafío no, avisos ninguno). **DEPLOY 0.7.2.20 CERRADO.** Lección: después de una recarga de la
  extensión, la pestaña abierta SIEMPRE necesita el F5 de Leandro; mirarla con `captura` no destraba nada.
- **SIN VERIFICAR en Flow real:** el renombre en la grilla real · los topes con el SW de MV3 dormido.
- Quedó cargada la cola **ESPACIOS-C** (28 ítems, frenado; esp08/09/10 esperan `elegir`; el pedido ESPACIOS está TERMINADO,
  69 imágenes en `Downloads/ESPACIOS`) y 2 variantes de esp22 sin renombrar en Flow. **No vaciar sin que Leandro lo pida.**

## 15-11 · 0.7.2.19 a-roll SIEMPRE Ingredientes
- **Leandro 15-11: «los a-roll SIEMPRE PERO SIEMPRE, con INGREDIENTS; NUNCA FOTOGRAMA CON A-ROLL».** a-roll → Vídeo ·
  «Ingredientes» (la madre de `iniciar` = chip en la caja, «Inicio» vacío; + el producto si el prompt nombra Mentra/gotero,
  `producto_en_aroll`) · b-roll → «Fotogramas» con su imagen en «Inicio» · pizarra omni sigue en «Fotogramas» (⏳ Leandro).
- Código: `CF.modoVideo` (comun.js) · `enviarVideo` usa `const modo = CF.modoVideo(item)` (content.js) · panel: select «Modo»
  = sólo Ingredientes (deshabilitado) · manifest 0.7.2.19. ENGANCHE de Leandro sin tocar.
- Maqueta (`_pruebas/maqueta_flow_v2.js`): chequeo nuevo **R1** en los 7 modos cola-v2* (a-roll = Ingredientes + chip + «Inicio»
  vacío; b-roll/omni = Fotogramas + «Inicio»; tocar «Inicio» fuera de Vídeo·Fotogramas = nota roja) · C5 (b1 = madre + producto
  en la caja, ×2 LP 8 s) · cola-v2-inicio: el a-roll b5 busca el INGREDIENTE por nombre exacto (b5, no b50) + pizarra omni b6
  que cubre la puerta «Inicio» por nombre exacto · cola-v2-caja v1..v6 en Ingredientes, aperturas de la caja iguales.
  DEMOSTRADO: con el modo de la 0.7.2.18 inyectado en memoria, cola-v2 / -inicio / -caja salen FALLA (R1+C5/C1/v1..v6).
- **Probado (`COLA_FLOW_GANCHO=base`, puerto 8890):** flow 28/28 · rev 8/8 · panel · puente · control · instancias 1/1 ·
  rev2c `cuentas,bloqueo` 62/67 · test_aroll_ingredientes · test_cola_desde_doc · test_quitar_ingrediente_fotograma ·
  test_memoria_caja OK. Los 5 rojos de cuentas (cu-ignora-hl, cu-ignora-hl-f5, cu-cambio, cu-sin-creditos,
  cu-u1b-lp-tarda-elegido) salen IGUAL con el modo viejo → no son de la 0.7.2.19 (13-11 18:40 = 49/49): 4 tocan la TRAMPA
  «Configuración» buscando el ⚙ del sin sonido (sustitutos `[aria-label='Configuración']` del 14-11 en `selectores-v2.json`
  `sin_sonido.abrir_css_sustitutos`; sin ellos, en memoria, cu-ignora-hl y cu-sin-creditos pasan) → la Flow falsa es-419 de
  `arnes_v2c.js` y el ⚙ real «Configuración» chocan: decidir cuál se ajusta. El u1b manda el 2.º b-roll en Fast 20 en vez de
  LP (sin diagnosticar). Pendientes aparte.
- **DEPLOY a Brave = lo hace el coordinador** (`puente_flow.py ajustes/recargar`). **Falta la prueba REAL en Flow:** un a-roll
  de la cola del doc (madre como ingrediente, «Inicio» vacío, producto en la caja, ×2 LP 8 s).
- Riesgo sin demostrar: el producto del a-roll entra por `ponerImagen({titulo: producto_nombre})` SIN `sinSubir` → si no lo
  encuentra en grilla/lista, lo SUBE del disco (los adjuntos de la cola del doc nunca suben nada). Ahora todo a-roll del doc pasa por ahí.

## Estado al apagar
- **Vivo = 0.7.2.17** (`extension-v2/manifest.json`). Mergeado 3 vías desde la copia del agente; nada commiteado.
  - A1 lista blanca de cuentas (`CF.CUENTAS_DEF` = leaaroldan, nunca rota) · A2 «Mentra Labs» con espacio, `crear_proyecto: false`
    (no lo encuentra → PAUSA) · A3 `run.cuenta` en limpio al Empezar · A4 cierra el panel de la cuenta antes de `clicReal` ·
    A5 b-roll 8 s (`selectores.json`; `scripts/flow/selectores.json` = copia sincronizada, lo exige `puente_flow.avisar_selectores`).
- **NO desplegado en Brave**: falta `python -P puente_flow.py ajustes --cuentas leaaroldan@gmail.com` + `recargar`.
- **ENGANCHE de Leandro** (`ponerPromptEnCaja`) ahora arranca en **content.js:2367** (mismo contenido; su caída en la maqueta
  ≈ 2378). Es SU zona: no se lee, no se toca, no se aconseja. Sin interruptor, las suites salen rojas ahí.
- **Probado en la 0.7.2.17** (con `COLA_FLOW_GANCHO=base`): flow 21/21 · rev · panel · puente · control · instancias ·
  rev2c `cuentas,bloqueo` 67/67 · cortes 27/28 (el `sw` cayó por choque de puerto con una corrida mía vieja; solo, verde ×2).
  **Sin correr:** rev2c entero (~36 maquetas, >1 h) · pasada es-419 `--dom 0311` · línea base del `.bat` (`EdicionClaude\_suites` vacío).
- Respaldo de los archivos vivos de antes del merge + salidas del agente: `_viejos/antes-0.7.2.17-1311/`.

## 13-11 15:4x · EN CURSO
- Agente HERRAMIENTA B+C+D lanzado → 0.7.2.18 en la copia `scratchpad\paso1bcd\EdicionClaude\` (base del merge:
  `scratchpad\paso1bcd-base\EdicionClaude\` = vivo a las 15:4x). Scratchpad = `C:\Users\user\AppData\Local\Temp\claude\ec29f026d20d029c\2d6bdebc-34ac-48ae-bdae-e3881c22f09e\scratchpad`.
  Si la sesión se corta: reanudarlo por SendMessage (memoria `reanudar-agente-de-otro-chat`) o relanzar con la misma copia.
- Gasto Paso 0 + 1 A ≈ 1,5–2 % (ESTIMADO: agentes Cola Flow 11,6 M eq + coordinación).
- **16:25 prueba real 0.7.2.17 (1 imagen, `Downloads/PRUEBA-CF-1311`)**: cuenta leaaroldan OK, PAUSÓ sin envíos: leía «Abrir
  proyecto» como título de las 21 tarjetas (en Flow real el `<a>` es un overlay sin texto y el nombre va en un hermano).
  **Arreglado EN VIVO 16:3x** (`content.js` `tituloDeTarjeta` + la pausa nombra los títulos leídos) con escenarios
  `cu-pr14-tarjeta-real` / `cu-pr15-tarjeta-real-sin-marca` (maqueta `ct.tarjetaReal` en `arnes_v2c.js`). ⚠ En el merge del
  agente: ese cambio vivo NO está en `paso1bcd-base` → el 3 vías lo conserva; revisar que no choque.
- **16:39 reintento real**: volvió a pausar, pero ahora la pausa nombra lo leído: «Mentra Labs edit», «MentraLabs edit»… (el
  contenedor del título trae el texto del ícono lápiz). **2.º arreglo EN VIVO** (`textoSinControles`/`enControl`: se saltea
  texto dentro de botones, `aria-hidden`, svg, `<i>`, clases icon/symbol); reproducido antes en la maqueta («Recetasedit»),
  pr14/pr15 + pr12/pr13 verdes. Desplegado (`recargar`) y 3.er intento lanzado. Grupo pr1b–pr11 13/13 verde.
- **16:42 3.er intento real: ✅ entra solo a «Mentra Labs» (…b3ee45161f45)**, lee 25000 puntos, arranca. **✗ P01-IMG «El prompt
  no quedó bien escrito»** a las 16:43:20: el sistema encontró la caja (`div.ProseMirror[contenteditable=true]`, la misma
  que anduvo en el Paso 0), llamó al ENGANCHE de Leandro y esperó 60 s el contrato (caja = prompt completo); la caja quedó
  VACÍA (captura `Downloads/COLA-FLOW/_capturas/flow-164344.jpg`). Es la zona de Leandro: no se diagnostica ni se toca.
  **Toda prueba real que mande algo queda frenada ahí** hasta que (a) Leandro ande su parte o (b) Leandro pida un interruptor
  de pruebas (pegado original ↔ su tipeo). Pregunta hecha a Leandro 13-11 16:5x; sin respuesta → seguir con merge + batería.
- **17:04 4.º intento real ✅ (Leandro arregló SU tipeo, «creo que ya está»; no lo miré):** entra a «Mentra Labs», prompt
  completo (15 s de tipeo), enviada 17:04:49, 3 de 3 listas 17:05:09, elegí la 1 por el puente → favorita en Flow (las
  imágenes NO se bajan, por diseño), LISTA TERMINADA BIEN en 1,8 min, 0 avisos. ⚠ El ENGANCHE de Leandro cambió en vivo:
  el merge 3 vías tiene que conservar SU versión de hoy 17:0x.
- **~18:3x agente B+C+D TERMINADO → 0.7.2.18 MERGEADA al vivo** con `_viejos/antes-0.7.2.18-1311/merge_0718.py` (3 vías,
  todo o nada, respaldo en `vivo-antes/`; ENGANCHE de Leandro idéntico; mis títulos conservados; 0 choques; `node --check`
  y `py_compile` OK). Informe del agente (qué hace B/C/D, SIN VERIFICAR, pendientes) = su transcript aa83bb0181d57eeb6.
  Pendientes que dejó: `registrar_bajadas` no lee `directos_a_destino` · derivada = mecanismo viejo, no el ⋮›Copiar›pegar
  del procedimiento · SIN VERIFICAR: caja de renombrar + Enter, atributo del interruptor de sonido, barra «Longitud» de Omni.
  `puente_flow.py` cambió → `apagar` + `prender` al desplegar.
- **Batería completa lanzada** (`COLA_FLOW_GANCHO=base`, 8 suites + `--dom 0311`) escribiendo directo la línea base del
  .bat en `EdicionClaude\_suites` y `_suites-0311`. Tarda horas.
- **18:13–18:21 PRUEBA REAL CHICA 0.7.2.18 ✅** (`Downloads/PRUEBA-CF-1311B`, subconjunto de la cola H75 desde el doc con
  nombres «PRUEBA1311 …»; puente `apagar`+`prender`+`recargar`): madre c1 con adjuntos «h DANIEL(36).png» +
  «productoMentra.png» por la lista ✓ · elegida por el puente y RENOMBRADA en Flow real ✓ (⋮ › «Cambiar nombre», antes SIN
  VERIFICAR) · derivada con la madre adjunta ✓ renombrada · a-roll ×2 con «Inicio» por nombre ✓ LP 8 s 0 puntos · b-roll
  imagen → elegida → renombrada → video ×1 LP 0 puntos ✓ · 3 mp4 720×1280 7,93 s con audio en `bajadas-1311/aroll/ad1-b1-{1,2}`
  y `broll/ad2-B1` ✓ · 4 ítems, 5 clips, 8,7 min, 0 avisos. Tipeo de Leandro OK aun con texto viejo en la caja.
- **Hallado en real:** con Brave ANGOSTO (captura 518 px) Flow esconde el ⚙ en el ⋮ de arriba → «No veo el ⚙ «Ajustes»»:
  no se pudo asegurar «Proporcionar vídeos silenciosos» APAGADO (estaba apagado igual). Arreglo: si no hay ⚙, buscar «Ajustes»
  dentro del ⋮ de la barra — falta ver ese DOM real (Claude in Chrome con Cola Flow parada, o Brave ancho). Escenario que
  falle primero. NO tocar el vivo mientras corre la batería.
- **Sigue SIN VERIFICAR en real:** barra «Longitud» de Omni (pizarra 10 s) · Omni 720p costo.
- **Arreglo chico pendiente (puente):** `estado` dice «Esperan tu elección: P01» pero `elegir P01 1` → «no espera
  elección»; sólo anda `elegir P01-IMG 1`. Que `elegir` acepte el id corto (prueba que falla primero).
- **DOM real de Flow capturado** (compositor, modelos, Omni 4–15 s, «Proporcionar vídeos silenciosos», ⋮, «Buscar recursos»,
  Inicio) y mandado al agente por SendMessage (el texto está en su transcript).

## Próximos pasos, en orden
1. **B+C+D en UN agente HERRAMIENTA** (Opus, effort xhigh), en copia (o .py en vivo y content.js en copia). Puertos 8850+,
   uno por corrida. Pruebas: sólo los escenarios nuevos + suite `flow` (la batería entera va al final, una vez).
   Copia autocontenida = `scripts/` + `guiones/H74`, `guiones/H75` (y `scripts/sistema/sin_ventana.py`, que importan puente/control/instancias).
   - **B · la cola:** `cola.py` toma nombres, adjuntos, fotograma «Iniciar», a-roll ×2, b-roll ×1, pizarra ×1 de
     `brief_tanda_flow.datos()` (parser de asistido_flow; `--x1`), no una 2.ª forma. Test: `scripts/verificar/test_brief_tanda_flow.py`.
   - **C · Flow de hoy:** adjuntos por nombre exacto vía «+» → «Buscar activos» en «Mentra Labs» (no está → PAUSA, nunca subir) ·
     renombrar la elegida `<T>c<N> <Nombre> MADRE`; derivadas y videos la toman por nombre · «Generar videos sin sonido» OFF antes
     del 1.er a-roll · Iniciar por nombre. DOM real sin ver → marcar «SIN VERIFICAR en Flow real». Fuente:
     `PROCEDIMIENTO-FLOW-CHROME.md` + `BRIEF-FLOW-COMUN.md`.
   - **D · bajadas y ritmo:** `Downloads/<T>/_flow/bajadas-<ddmm>/aroll/ad<N>-b<K>-<j>.mp4` y `broll/ad<N>-B<K>.mp4` · el puente
     toca `sonar.py` ante aviso/necesita_mano · cupos = `cupos_flow.py` (8 en curso ×2 / 6 ×1, pausa 35–50 s cada ~15 videos).
     Quedan AFUERA de la extensión: `ordenar_ads.py`, bitácora, watcher de edición.
2. **Merge** al vivo como `_viejos/antes-0.7.2.17-1311/_pruebas-agente/merge_0717.py` (3 vías, respaldo, guarda de la zona
   ENGANCHE y de fin de línea), con base nueva = copia del vivo al lanzar el agente.
3. **UNA batería completa** con `COLA_FLOW_GANCHO=base`: las 8 suites + `--dom 0311`. Copiar los `firma.json` a
   `EdicionClaude\_suites` y `_suites-0311` (línea base del `PROBAR-COLA-FLOW.bat`). Avisar a Leandro que el .bat va a salir
   rojo en su ENGANCHE hasta que su parte ande.
4. **Desplegar:** `ajustes --cuentas leaaroldan@gmail.com` → `recargar` (si cambió `puente_flow.py`: `apagar` + `prender`).
   Prueba real chica en «Mentra Labs»: 1 madre + 1 derivada + 1 a-roll ×2 + 1 b-roll. Ojo: con el tipeo actual de Leandro el
   prompt puede no entrar → ítem en error y PAUSA (eso es de él, no se arregla).
5. **Paso 2:** renovada piloto con Cola Flow (Claude in Chrome de respaldo), `costo_total_renovada.py <T> --guardar`; meta FLOW ≤ 0,3 %.
6. **(14-11, ESPACIOS) arreglo pendiente, agente HERRAMIENTA:** la tarjeta de ERROR de Flow (sin key, se re-dibuja arriba) entra en
   el conteo de `evaluarLlegada` → cada envío siguiente frena «4 tarjetas nuevas y pedí 3». Excluir del conteo las tarjetas de error
   ya vistas (test que falla antes). Salida a mano mientras: saltear dudosos → `recargar` → `seguir` (IMPREVISTOS 14-11 18:10).
   Ritmo 14-11 (Leandro «×1,3, no del tipeo»): `ajustes --pausa-envio 6-19 --pausa-accion 0.9-2.7` (antes 8-25 / 1.2-3.5 de fábrica).

## Decidido
- **Pizarra faceless = SIEMPRE Omni 10 s ×1** (Leandro 13-11, asentado). Entra en el chunk B/C: la cola marca esos ítems
  (`--x1` de brief_tanda_flow) con modelo Omni 10 s; `video_solo_lp` NO los pausa; el resto de los videos, sólo LP.
  Escenario nuevo en la maqueta: pizarra → Omni 10 s ×1, a-roll común → LP ×2.

## Piloto H76 (13-11 20:46 →)
- Imágenes 32/32 elegidas por Claude (fijas c2 B3/B4/B5/B15 bajadas y registradas). Videos: 18/32 bajados, 0 errores.
- **21:45:55 «actividad inusual»** en c1-broll-B19 (texto: «…las extensiones del navegador que modifican la página pueden
  causar problemas…»): FRENO TOTAL, avisado + sonido. Esperan video: c1 B19-B21 · c2 B1, B2, B6-B14.
- 🐞 ad1-B1/B6 cruzados (2 videos en curso; B6 «listo» a los 17 s) → intercambiados a mano. Arreglo pendiente: rechazar
  «listo» < 40 s del envío + cotejar tarjeta↔prompt + escenario en maqueta (IMPREVISTOS 13-11).
- 22:02 Leandro destrabó («listo», pestaña nueva en el inicio de Flow) → `seguir --avisado`; entró sola a «Mentra Labs».
- 🐞 **2.ª vez el cruce** (22:03): B19 envío 22:03:18 y B20 22:03:52 a la vez; B20 «listo» a los 12 s y bajó el video de
  B19 como `ad1-B20.mp4` (renombrado a mano a `ad1-B19.mp4`, mirado); el ítem B19 quedó en error «La tarjeta no tiene «Más
  opciones»». ⇒ el arreglo del cruce pasa a URGENTE. «a la vez» con la corrida viva lo cambia sólo Leandro (traba
  `background.js:500`, no se saltea).
- 🐞 **Producto sin adjuntar** (Leandro 22:0x: «no toma la imagen del producto cuando el prompt lo pide»): b-roll «copia de»
  con frasco → `adjuntos: []` (causa: `avatar_a_adjuntar.adjuntos_flow` → `broll()`, el `frasco()` dentro de `elif not
  copia`); la extensión 0.7.2.18 con lista de adjuntos ya no suma el producto por `producto_regex`. Afecta c1 B12-B18,
  B20, B21. Arreglo: agente HERRAMIENTA (generador + alarma en cola.py). c1-B21 en «saltear»; B20 a rehacer.
- c2 B1, B2, B6-B11: de a uno (envío tras el «listo» del anterior), sin cruces. 22:22 c2-B12: Flow «Error No se ha podido
  generar el audio…» → «desconocida» → PAUSA (la lista pasajero y `sin_sonido.audio_error_regex` sólo conocían «no se pudo
  generar»). Arreglado en `selectores-v2.json` (+ «no se ha podido generar»; regex «no se (pudo|ha podido) generar el
  audio|…») con `scripts/verificar/test_avisos_flow_audio.py` (falló antes, pasa) · recargada 22:24. Falta: la variante en
  la maqueta (C4 usa sólo «No se pudo…»). c2-B12 quedó «RECHAZÓ Flow» → lo reintenta Leandro desde el panel.
- 🐞 **3.ª vez el cruce** (22:26): c2 B13 envío 22:25 y B14 22:26 a la vez; B14 «listo» a los 5 s → `ad2-B13`/`ad2-B14`
  intercambiados (mirados contra el prompt: espejo = B13, mesa familiar = B14) y renombrados a mano.
- 22:3x Leandro: el error de audio sale cuando el clip «tiene predisposición a generarse sin sonido» → ⚙ Ajustes →
  «Proporcionar vídeos silenciosos». Ya lo hacía `sinSonidoQuiero`, pero sólo con `prog.reintento.motivo`: el reintento
  del PANEL (`CF.reintentar`) borraba el error y salía CON sonido. Arreglo: decisión en `CF.sinSonidoQuiero` (comun.js) +
  `fallo_previo` en `CF.reintentar`; test `scripts/verificar/test_reintento_sin_sonido.py` (falló antes, pasa) · recargada.
- Rehacer con producto: doc vivo con las 9 líneas (copia `Downloads/H76/_flow/_viejos/MENTRA-H76-PRODUCCION.antes-producto-1311.md`),
  cola.json rearmada (sólo cambian `adjuntos` de las 9; copia `_viejos/cola.antes-producto-1311.json`), a la vez 1,
  ad1-B12..B18 viejos → `bajadas-1311/broll/_sin-producto/`. Tanda 1: B12 B16 B17 B18 B21 (`--todo --de-nuevo`);
  tanda 2 cuando B12 tenga elegida nueva: B13 B14 B15 B20 (si no, `refDe` toma la `ref_aprendida` VIEJA de B12).
- 22:42 c1-B18/B21 «No encuentro la cruz para sacar el ingrediente» ×2 → PAUSA: Flow no borra la caja al enviar; al pasar a
  Vídeo el producto de la imagen cayó en el fotograma final, sin cruz. Leandro: «si apretás en el ingrediente se quita» y «con
  únicamente cambiar a imagen nanobanana 2.1 ya está». Arreglo: `prepararVideo` saca los ingredientes con el motor en Imagen
  antes de Vídeo (nada se vuelve a poner) + respaldo `CF.quitarDeChip` (tocarlo). Maqueta cola-v2 C7 (la Flow falsa ahora
  quita la cruz al pasar a Vídeo: falló igual que la real, pasa) + `scripts/verificar/test_quitar_ingrediente_fotograma.py`.
  Copias `_viejos/*antes-chip-1311*` · recargada 22:57 · reintentados B18 B21.
- Batería bjot2cv1c: 1/2 RC1=1 (las 5 fallas de maqueta conocidas); 2/2 (`--dom 0311 --j 1 --puerto 8840`) colgada sin
  escribir nada desde 20:41 → cortada 22:2x. Revisar por qué cuelga `--dom 0311`.

- 23:0x tanda 2 (B13 B14 B15 B20 tras la elegida nueva de B12): elegidas por Claude con `puente_flow.py ver <id> [n]`
  (nuevo: centra las candidatas sin clic) + `captura` (recorte 10,20,502,600). Etiqueta de la cola del doc «c1-broll-B12» →
  «c1B12» (`CF.etiqueta`). Traba de `ver` mientras la extensión prepara un envío: EN DISCO, entra con la próxima recarga.
  Acción nueva en el puente ⇒ `apagar` + `prender` (404 si no). Recarga con elecciones pendientes: `pausa` → `recargar` →
  `seguir` (claves `m:` sobreviven).
- **23:35 LISTA TERMINADA**: 34 bien · c2-B12 RECHAZÓ Flow (audio; lo reintenta Leandro desde el panel) · c1-B19 «error»
  pero su archivo está bien (renombrado a mano 22:04) · 168,7 min · 0 avisos desde 22:02. Cuadros mirados: B12-B18, B20, B21
  con etiqueta legible. `vigilar_bajadas --estado`: ad1 21/21 · ad2 14/15 (falta B12). `ordenar_ads --aplicar`: 35 copiados.
  Falta para editar: el audio del VO de las 2 piezas (ElevenLabs, Leandro).
- ad2-P08 (pronóstico): rótulos en inglés pese a «no text.» → pregunta a Leandro (rehacer 0 créditos o taparlo en edición).
- 23:0x Leandro: «que la extensión tenga conciencia de la configuración de la caja… no cambia a menos que vos lo cambies» →
  regla asentada (BLOQUES-Y-GENERACION, skill, hook) + agente HERRAMIENTA «caja-memoria» (copias `_viejos/*antes-caja-1311*`,
  `scripts/verificar/test_memoria_caja.py`). Al volver: revisar diff, tests + maquetas, recargar con nada en vuelo y mirar
  que los envíos siguientes con la misma configuración no abran el menú.
- Las 5 fallas de maqueta conocidas (`correr_suites.py --solo flow,cortes --j 2`, `COLA_FLOW_GANCHO=base`): sw · falla2 ·
  reintentar-pausa · error-desconocido · orden-a1.

- **14-11 c2-B12** (Leandro «solo reintenta c2-B12 tu.» → `reintentar --lo-pidio-leandro`): Brave angosto sin ⚙ → mano;
  Leandro agrandó («ahi si se ve los ajustes») + Seguir; la extensión lo dio por hecho y salió CON sonido (01:36, falló).
  `pausa` → `recargar` → `seguir`: lo prendió por el ⚙, 0 puntos, bajado 01:40:43, cuadros OK. `ordenar_ads`: ad1 21/21 ·
  ad2 15/15. **H76 Flow completo**; para editar falta el VO de las 2 piezas (ElevenLabs, Leandro).
- Arreglo 14-11 (maqueta `cola-v2-angosto` primero en rojo, después 7 escenarios cola-v2* + 5 tests python en verde): tras la
  mano SE VUELVE A MIRAR; lo último que se dejó queda en storage `sin_sonido_flow`; puerta del ⋮ sacada (MEDIDO: no trae
  «Ajustes»). Recargada 01:56 con nada en vuelo, sin «archivos distintos».
- Queda en Flow (leaaroldan): «Proporcionar vídeos silenciosos» PRENDIDO. El próximo a-roll lo APAGA solo con Brave ancho;
  angosto → pide la mano y después lo vuelve a mirar. es-419 MEDIDO: ⚙ «Configuración», «Botón de activación de Generar videos
  sin sonido».

## Costo medido (13-11 18:27, vara nueva 1 % = 11,7 M, aplicada)
- Barra 36 % (12-11 18:24) → 43 % (13-11 18:25). Sesión 2d6bdebc: plan + Paso 0 ≈ 0,9 % · **Paso 1 ≈ 4,7 % (tope 5 %)**.
- Dicho a Leandro: los arreglos chicos que quedan se hacen sólo si traban el piloto y van a la cuenta del piloto.

## Preguntas abiertas a Leandro
- ✅ c2-B12: 14-11 01:40 (Leandro «solo reintenta c2-B12 tu.»). ad2-P08: NO se rehace → se tapa o se acepta en edición.
- Captura de la barra apenas resetee (sáb 14-11 16:00) y otra al cerrar el piloto → recalibrar.
- ✅ (17-11 HERRAMIENTA I) `abrir` sin la extensión: Leandro eligió la **opción A** (17-11). El lanzador (`navegador_flow.py`) arma el comando SÓLO con lo fijado a mano en `navegador_flow.json` (Brave «Google Chrome Lea», cuenta leaaroldan Ultra; hoy no hay perfiles de Chrome); nunca lee ni lista perfiles; config que falta o vacía → ✗, no lanza. Regla 03-11 e: punto (1) = Brave «Google Chrome Lea» (antes decía «leo») y punto (7) nuevo.
- ⏳ (17-11 HERRAMIENTA I) **Suite completa JS sin correr tras 0.7.2.22** (cortes, flow, rev2c): lanzada 13:13 y cortada 13:33 por RAM 93 % (> 90 %; Brave 8,3 GB) y porque rev2c tarda ~2,9 h (base 10312 s). Correrla con RAM holgada: ANTES copiar `EdicionClaude\_suites` (base 16-11) a `_suites-base-1611` (la corrida escribe ahí), después `timeout 12600 python -I -X utf8 scripts/flow/_pruebas/correr_suites.py --solo cortes,flow,rev2c --base _suites-base-1611` y comparar: rev2c 428/446, flow 29/30 (+ las 19 conocidas). Verde ya: abrir 46 · instancias 39 · control 90 · puente 229 · panel 106.

## Reglas que no cambian
- 1.er «actividad inusual» → freno; primero lo que tiene que hacer Leandro, después `python -P C:/Users/user/.claude/sonidos/sonar.py`.
  Sobre el aviso se cita a Leandro textual; el ritmo NO lo evita.
- Nada de tipeo/mouse simulado de mi lado, CDP escondido, rotar cuentas/IP, API Gemini/Vertex, Playwright/camoufox.
- Cero contacto con extensiones de proveedores ni el perfil «a»; «Flow v1.3.0» no se toca.
- Mirar Cola Flow con `puente_flow.py captura`/`estado`, no con Claude in Chrome. Agentes: sin puente/Flow/Brave vivos, sin commits,
  sin borrar, RAM < 90 %, nunca dos corridas con el mismo puerto (una rev2c vieja colgada 3 h tapó el 8850).

## Pendientes anotados 16-11 (Leandro: «si es un arreglo de más de 2 min lo anotás para hacer luego»)
- 2 PESTAÑAS de Flow a la vez cuando hay generaciones pendientes (Leandro 16-11). Hoy la v0.7.2.20 corre en una sola pestaña: bloquea la 2.ª («Ya corre en otra pestaña», content.js ~6689) y una pestaña oculta no manda nada (content.js ~71). Paliativo actual: a_la_vez 2.
- `cola --reemplazar` con dudosos dice «los resuelve Leandro desde el panel»: lo resuelve Claude (alternar dudoso → saltear → pendiente). Cambiar el texto o dejar que `cola --reemplazar` pase el dudoso a pendiente.
- Tras el inusual, el ítem enviado quedó DUDOSO con 6 tarjetas de error («aparecieron 6 tarjetas y pedí 3»): las tarjetas con error de actividad inusual tendrían que contar como «no salió» → pendiente, no dudoso.
- T5r: «No encuentro la cruz para sacar el ingrediente» (error al cambiar ingredientes; al reintentar salió).
- ✅ 0.7.2.21 (atribución) DESPLEGADA 16-11 01:20 (content.js e52aeff68aff); suite atribución 116/117 (m14-oculta-vuelve falla también en 0.7.2.20).
- (16-11 01:2x) costo_clips_tropiezos.py H77 cuenta 0 clips (necesarios/pegados/LISTO/DESCARGA/mp4 = 0) aunque H77 se generó con Cola Flow: lee la bitácora de Claude in Chrome (PEGAR/LISTO) y no el registro de Cola Flow ni _flow/bajadas/. Sumar Cola Flow como fuente (bitácora de la extensión + mp4 en <T>/_flow/bajadas) para que la fila CLIPS Y TROPIEZOS no salga en cero.
- (16-11 HERRAMIENTA A2, pendiente) texto_pantalla.py debería frenar al ARMAR el cartel si el contraste letra/caja no llega (hoy dan rojo: estilo «amarillo» en cartel chico 3,8:1 y acento #E53935 sobre caja blanca 4,2:1). H77 ad3: sub 76 px vs ref 94 (rojo real, entregado; no re-editado porque no lo pidió Leandro).
- (16-11 HERRAMIENTA B, pendiente) armar_job elige/cruza mal tomas (rojos viejos de coherencia: H70-LEAN ad2, H72-LEAN ad2, H74 ad3/ad4) · ancla H29 ad7 «desconsar» · palabras fantasma de duración 0 en transcripts · acotación ENDCARD sin forma definida · .gitignore excluye fixtures .npz/.wav/.png (tests fallan en clon nuevo) · tests de gates no corren solos (editar.py sólo corre test_cortes al cambiar build.py). H77 ad3: coherencia rojo real (clip dice «les respondo», faltan palabras), entregado, sin re-editar.
