# Cola Flow v2 — B-ROLL + UGC IA en Google Flow (Veo 3.1 Lite [Lower Priority], 0 puntos)

Hace lo mismo que la v1 (clic real, frenos, nombres con id) y suma tres cosas: dos apartados donde **pegás bloques**,
**varios envíos a la vez** (de 1 a 3, por defecto 3) y un **puente local** para que Claude la maneje desde la terminal.
⚠ Al 26-10 sólo se probó contra una maqueta. Lo que falta probar está en `scripts/flow/FLOW-MAPA.md` § Extensión v2.
(27-10, v0.4.0) Lo nuevo —`recargar`, `subir` y la subida automática del producto— también se probó sólo contra la maqueta.
(03-11, **v0.7.0**) Anda con las DOS Flow que conviven en las 4 cuentas: Flow muestra los nombres según el IDIOMA de la cuenta
(«es» = los del 26-10; «es-419» = los del 03-11: «Botón de configuración», «Video», «Agregar a Favoritos», «Volver a usar la
instrucción», «La generación usará N créditos»…). Los nombres de siempre se buscan PRIMERO, tal cual; los del 03-11 son
`<campo>_sustitutos` en `selectores*.json` y se prueban en la misma vuelta sólo si el original no aparece (el registro dice,
por clave, «sustituto n.º k»; al arrancar anota una vez por pestaña el `lang` de Flow). Lo de es-419 se probó sólo contra la
maqueta (`COLA_FLOW_DOM=0311`): SIN VER en Flow el submenú «Descargar ▸», el «NN %», la tarjeta terminada y las listas de
Iniciar/ingrediente (ver `v2rev/_informes-070/PARTE-A.md`).
(03-11, **v0.7.1 parte B**) Las **4 cuentas** con sesión en este perfil (Avanzado › Cuentas, en orden; `ajustes --cuentas`): lee la
cuenta de la pestaña y su **saldo** del panel de la cuenta (sólo abre, lee y cierra con «Cerrar el panel de la cuenta»), elige el
**modelo más barato** que cumple duración, resolución mínima (360p hoy) y proporción leyendo los costos de Flow, manda sólo si el
costo en pantalla es ése, y **rota** a la cuenta siguiente que pueda pagar en un punto limpio (`/u/N/` + `?hl=es`, confirmando el
email). Sin saldo en ninguna: pausa con la primera renovación. Un desafío frena todo (nunca rota). Recarga UNA vez con `?hl=es` si
Flow no está en «es». El video sale ×1 y la extensión lo baja (en una cola de tanda, directo a `destino`). El puente acepta UNA
Cola Flow: otra (otro perfil de Chrome) recibe «Hay otra Cola Flow conectada (otro perfil de Chrome): apagá una». Probado sólo
contra la maqueta (`COLA_FLOW_DOM=0311`, 4 cuentas); lo SIN VERIFICAR está en `v2rev/_informes-070/PARTE-B.md`.
(13-11, **v0.7.2.17**, Paso 1 A) **Una cuenta, un proyecto, b-roll de 8 s.** (A1) Sin lista en Avanzado › Cuentas, la única
cuenta es **leaaroldan** (`CF.CUENTAS_DEF`); la pestaña en una cuenta que NO está en la lista = PAUSA «La pestaña está en …, que no
está en tu lista de cuentas…» con 0 envíos y nunca cambia de cuenta sola (`fueraDeLista`: antes de cada envío y antes de rotar).
Con una sola cuenta, un límite de uso que sigue termina en la pausa del bloqueo, sin rotar. La rotación entre varias sigue igual
para quien las ponga en la lista. (A2) El proyecto es **«Mentra Labs»** (`proyecto_marca`; «MentraLabs» sin el espacio es OTRO
proyecto). Si no está en la lista de proyectos: PAUSA «No encuentro el proyecto «Mentra Labs»…» y no sale nada; **nunca lo crea**
(`crear_proyecto: false` en selectores-v2.json; `true` = el «Nuevo proyecto» de la 0.7.2 T7). (A3) Empezar borra la cuenta de la
corrida anterior (`run.cuenta`, `cuentaPendiente`) y la relee de la pestaña. (A4) Antes de un clic real FUERA del panel de la
cuenta, si el panel está abierto se cierra con «Cerrar el panel de la cuenta» y se espera a que se vaya (los clics dentro del
panel no lo cierran). (A5) El b-roll sale de **8 s** (`duracion_broll`, como PROCEDIMIENTO-FLOW-CHROME y BRIEF-FLOW-COMUN; antes 4 s).
Pruebas nuevas: flow `cuenta-fuera`, `panel-abierto` (y `sin-4s` ahora TERMINA con el b-roll a 8 s) · rev2c `cu-pr12-marca-espacio`,
`cu-pr13-sin-marca`, `cu-a3-empezar-limpio`, `bl-limite-unica`. Los grupos viejos de rev2c reciben explícitas las 4 cuentas de
antes, el b-roll de 4 s y (cuentas) «MentraLabs» con `crear_proyecto: true`. Probado sólo contra la maqueta.
(13-11, **v0.7.2.18**, Paso 1 B+C+D) **La cola sale del doc de producción.**
- (B) `cola.py --doc <doc> [--x1 adN,…]`: arma la cola desde `brief_tanda_flow.datos`. Cada ítem trae `ren`, `adjuntos`, `iniciar`, `copias` (a-roll 2 · b-roll 1 · pizarra faceless 1), `modelo` (`lp` · `omni`) y `dur`. Prueba: `scripts/verificar/test_cola_desde_doc.py` (H74 y H75).
- (C) **Adjuntos por nombre**, en su orden. Si es otra imagen de la cola, se toma su elegida, buscada por su tarjeta; si no, se busca en el proyecto como cualquier recurso. Con la captura del 13-11, la búsqueda de recursos va por pedazo y preselecciona la 1.ª fila: por eso se elige la fila cuyo nombre es **IGUAL** al pedido, extensión incluida («productoMentra.png», «H75c4 B5»). Si no hay una sola, PAUSA «No encuentro «…» en el proyecto «Mentra Labs»…» y **nunca se sube nada**, ni el producto.
- (C) Con `iniciar` el video va por Fotogramas e «Inicio» es esa imagen, buscada por su nombre exacto. Un a-roll con `iniciar` y sin `depende_de` ya no se frena. Se piden las copias del ítem (×2/×1).
- (C) **Pizarra** = «Omni 1.2 Flash» · 360p · «Longitud» 10 s · ×1 = 10 puntos. Se elige por nombre (`modelo_pizarra_regex`); el aviso «Dejará de estar disponible…» de Omni 1.1 se quita del nombre (`modelo_nota_regex`). La «Longitud» es una barra, no radios. Se enfoca con un clic real y se mueve con ←/→ reales: el background ahora acepta Enter, ArrowLeft y ArrowRight, nada más. Si no llega, PAUSA ⏸ AJUSTE. `video_solo_lp` no la frena.
- (C) **Renombrar la elegida** a su `ren`: ⋮ › «Cambiar nombre» › caja › nombre › Enter real. Antes del Enter se miran de nuevo el foco y el valor, como en el nombre del proyecto. Si falla, no frena: anota «⚠ … no la renombré» y se sigue por la tarjeta.
- (C) **⚙ «Ajustes» › «Proporcionar vídeos silenciosos»** (= «Generar videos sin sonido»). Se deja APAGADO antes del 1.er a-roll. Se PRENDE al reintentar un b-roll que volvió con el error de audio («No se pudo generar el audio» / «No se ha generado audio»). Clics reales; los otros 3 interruptores no se tocan nunca. Si no puede leer el estado o no cambia, pide la mano. Si la página no tiene el ⚙, avisa «⚠ No veo el ⚙…» una vez por corrida y sigue sin tocarlo, como antes.
- (C) **SIN VERIFICAR en Flow real**:
  - la caja del nombre al renombrar y que el Enter la cierre;
  - qué atributo lleva el estado del interruptor (se lee aria-checked y, si no está, data-state);
  - que el clic en la barra «Longitud» y las flechas por CDP la muevan;
  - el costo de Omni a 720p.
- (D) **Nombres finales.** Con un `destino` que trae `{j}`, cada copia baja directo a su nombre final: `…/bajadas-<ddmm>/aroll/adN-bK-1.mp4` y `-2.mp4`, y `broll/adN-BK.mp4`. Con ×N el manifiesto los lista en `directos_a_destino`; registrar_bajadas todavía no lo lee.
- (D) **Ritmo de una pestaña** (`ritmo_video`, igual a `cupos_flow.UNA_PESTANA`): hasta 8 videos en curso con un envío ×2 y 6 con uno ×1. Cada ~15 videos, una pausa de 35–50 s («⏸ ritmo: …»); las imágenes no esperan.
- (D) **Aviso del puente:** dice primero qué tiene que hacer Leandro y después suena.
- Pruebas: flow `cola-v2`, `cola-v2-inicio` y `cola-v2-falta`; puente (aviso + sonido). Probado sólo contra la maqueta, armada con la captura de Flow del 13-11.

## Cargarla (una vez)
1. Andá a `chrome://extensions` y **apagá «Cola Flow» (la v1)** con su interruptor. Si quedan las dos prendidas, se pisan las descargas.
2. Prendé el Modo desarrollador → «Cargar descomprimida» → elegí `scripts/flow/extension-v2/`. El id queda fijo: `jpmmkaogfmegeifahdeihbokinndjcjl`.
   **Sólo en el perfil de Chrome «leo»** (y en «Vame» hasta que se apague): las 4 cuentas tienen sesión ahí y se cambia entre
   ellas por `/u/N/`. En ningún otro perfil. Si quedó en dos a la vez, el puente acepta una sola y la otra avisa.
3. En la configuración de descargas de Chrome, dejá **apagado** «Preguntar dónde guardar».
4. Prendé el puente: `python scripts/flow/puente_flow.py prender` (ver abajo).
5. Abrí el proyecto de Flow y tocá el ícono de la extensión: el panel se abre al costado.

## B-ROLL
1. Pegá un bloque por párrafo: `Nanobanana Pro: <imagen>` y abajo `Veo 3.1: <video>`.
   - Opcional: `[6s]` o `[8s]` al final del renglón de Veo.
   - Opcional: un renglón suelto arriba del bloque funciona como título.
2. Elegí:
   - **Producto**: Auto pone el frasco cuando el prompt dice Mentra, frasco o gotero.
   - **Imagen**: el modelo de imagen (por defecto Nano Banana 2.1 con «Nivel de pensamiento: Medio», 29-11; el «Nanobanana Pro:» del texto es sólo la etiqueta).
   - **Carpeta** (opcional), por ejemplo `H29/ad2`.

   Después tocá **Cargar**.
3. Tocá **Empezar**. Manda hasta 3 a la vez: **primero las imágenes de todos los bloques, después los videos** (nunca espera tu elección para seguir).
4. Cuando salen las 3 imágenes, elegí una: con ❤ en Flow o con el número en el panel (`B01 · 1 2 3`). Si elegís tarde, su video entra a la cola sin frenar a los demás. Nunca sale un video de una imagen sin elegir.
   - **Claude elige** (botón, apagado por defecto): prendido, Claude también puede elegir desde la terminal. Se prende acá y (0.7.2.16, Leandro 12-11 «claude hace todo») también desde la terminal: `puente_flow.py claude-elige si|no` (queda en el registro).
5. Baja los 3 videos de cada bloque como `<carpeta>/bf-01-<palabras>__v1..3.mp4`.

## UGC IA
1. Pegá los BLOQUES ya armados, nunca el guion crudo. Cada párrafo es un prompt de 8 s. Si traen `Veo 3.1:` adelante, se quita solo.
2. Imagen del sujeto: escribí el nombre que tiene en Flow o tocá **Subir** para una foto (se sube a Flow al arrancar).
   - Para que un bloque use otra imagen: agregale una línea `Imagen: <nombre>`.
   - Un párrafo que dice sólo `Imagen: X` cambia la imagen de todos los bloques que vienen después.
3. Elegí Modo (Ingredientes, o Fotogramas), Producto y Carpeta, y tocá **Cargar**. Si antes cargaste B-ROLL, esto **se suma** y corren juntos.
4. Tocá **Empezar**.
5. Baja los 3 videos de cada bloque como `<carpeta>/ugc-01-<palabras>__v1..3.mp4`.

Si no ponés carpeta, todo va a `Downloads/COLA-FLOW/<AAAA-MM-DD_HHMM>/`. En la carpeta también queda
`_cola-flow-<fecha>.json`, que tiene para cada archivo su prompt COMPLETO, las horas (envío, listo, bajada) y los puntos.

## Mientras corre
- **Modelo y ajustes (03-11, v0.7.0)**: primero el MODELO, después resolución y duración (en la Flow nueva cambiar el modelo
  redibuja la duración), y la cantidad x1-x4 antes de cada envío. Si el modelo pedido no está (p. ej. «Veo 3.1 - Lite [Lower
  Priority]» en una cuenta gratis) o no ofrece un ajuste (4 s en Veo), **pausa sin mandar nada**, con el nombre que falta y lo
  que sí ofrece Flow. Nunca otro modelo ni otro ajuste.
- **Bajada (03-11, v0.7.0)**: «Más opciones» de la tarjeta → «Descargar ▸» → el submenú: «Tamaño original» o la resolución más
  alta. Si no hay ninguna que sirva, para y lista lo que vio. Nunca el «Descargar» de `flow-batch-info` (baja el lote).
  - **22-11 (v0.7.2.25, Leandro: «que se descargue el 1080p y no en 720»)**: el VIDEO baja en **1080p** («1080p Resolución
    mejorada» / es-419 «1080p Reescalado»). Flow la reescala al pedirla (aviso «Mejorando la resolución…», ~42 s por clip de 8 s,
    0 puntos en Veo Lite LP) y baja `…_1080p.mp4`; la extensión espera hasta `ext.timeout_descarga_mejorada_s` (270 s). Si la 1080p
    **cobra** (Omni 1.2 Flash: «· 2 créditos»), está gris o no está → **pausa** diciendo lo que vio (nunca la 720p en silencio).
    `ext.descarga_video_sin_preferida: "original"` en `selectores.json` baja el original con un ⚠ en el registro. Imágenes: igual.
  - **22-11 18:15 (v0.7.2.26, Leandro «sí»)**: la 1080p de un video **Omni** que cobra **exactamente 2 créditos** se baja
    (`ext.descarga_1080_omni_costo_autorizado`, 2 por defecto; null/0 = apagado); el registro dice «1080p · 2 créditos (Omni,
    autorizado 22-11)». Otro costo, un Veo que cobre o el 4K → pausa como siempre.
- **Bajar videos (0.7.1 parte B, regla 03-11: «los videos los baja la extensión»): PRENDIDO por defecto**; el video sale ×1 y, en una cola de tanda con `destino`, baja directo ahí con su nombre final (`registrar_bajadas.py` lo da por elegido; si Chrome le sumó « (1)», avisa). Lo que sigue es el modo apagado de la v0.6.1.
- **Bajar videos (27-10, v0.6.1; Leandro: «no tiene que descargar los videos, YO los descargo» · «por default»)**: interruptor del panel, entonces apagado por defecto. Apagado: cuando aparecen las tarjetas de video, el ítem queda HECHO «listo en Flow», sin bajar nada (el registro dice «✓ Listo · <id> · 3 videos en Flow — los bajás vos»; la fila y `estado`, «en Flow»); los bajás vos y se reconocen como en la edición (a-roll por la transcripción, b-roll por el título contra el prompt), con las huellas de sus tarjetas que anota la extensión (sin URLs). Nunca se reenvía ni lo toma «Reintentar fallados». Las IMÁGENES elegidas se siguen bajando con el nombre de su bloque. Prendido = como antes: baja los 3 a `<carpeta>/_variantes/<id>__vK.mp4`. Con la corrida en marcha lo cambiás sólo vos, acá; quieta, también Claude (`ajustes --bajar-videos si|no`).
- **Pausa**: no manda nada nuevo; lo que ya genera termina y se baja. **Seguir**: retoma (nunca reenvía algo que pudo haber salido). Si recargaste Flow, reiniciaste Chrome o Flow cambió de página, la corrida queda en pausa y **Seguir lo tocás vos, en el panel** (mirá Flow antes; Claude no puede). **Frenar**: corta; con una descarga en curso usá **Pausa**, no Frenar.
- Clic en una fila:
  - si está pendiente, la saltea (y otro clic la devuelve);
  - si está lista, parada o con error, la vuelve a pendiente (antes te pide OK);
  - si está **dudosa**, la saltea (te pide OK; un 2.º clic la reenvía).
- Carteles arriba:
  - **ROJO** (sólo vos): Flow avisó algo de la CUENTA (desafío de Google: actividad inusual, verificación, reCAPTCHA · créditos, cuenta suspendida, un iframe de Google a la vista, la pestaña que vuelve de una página de Google, costo distinto de 0 o sin texto de costo). No toca nada más: ni clics, ni teclas (tampoco Escape), ni texto, ni descargas. Mirá Flow y tocá **Seguir** en el cartel. Claude nunca resuelve ni esquiva un desafío.
  - **ÁMBAR «3 rechazos de 5»** (sólo vos): Flow rechazó 3 de los últimos 5 envíos. Mirá Flow y tocá **Seguir**.
  - **ÁMBAR «Dudoso»**: un envío pudo salir y no se vio llegar. Mirá Flow; si no salió nada, tocá su fila (1 toque = saltear, 2 = reenviar). Desde 0.5.0 también lo resuelve Claude por el puente (ver abajo). Hasta entonces, un dudoso (de imagen o de video) frena todo envío nuevo: imágenes y videos.
- **«Límite de uso» de Flow (27-10, v0.5.0) = una ESPERA, no un freno.** «Has alcanzado tu límite», cuota, demasiadas solicitudes: no manda NADA nuevo, ni imágenes ni videos (0.6.1: un límite de cualquier tipo frena los dos), espera y reintenta con esperas crecientes (al vencer, UN envío de prueba y nada más hasta que termine; sin aviso nuevo, sigue), y lo dice en el registro y en `estado` («⏳ LÍMITE DE FLOW · IMÁGENES …»). Lo que salió con el límite y no apareció en 1 min vuelve a la cola (nunca se manda dos veces lo que apareció). Las tarjetas «Error · límite… · No se te ha cobrado» no son rechazos: el ítem se reenvía y las tarjetas quedan. Si en ~50 min no se va y no queda otra cosa, pausa normal: Claude la retoma.
- Un clip que Flow rechaza queda «rechazado» y la cola sigue. Reintentarlo o saltearlo (clic en su fila, **Reintentar fallados**) lo hacés vos en el panel; Claude no puede.
- Se pausa sola si 2 envíos fallan igual, si aparece un error que no conoce o una ventana de Flow (Claude puede seguir, 0.5.0: antes lo mira con `estado`), o si aparece un aviso que suena a cuenta pero ninguna lista conoce (**sólo vos, desde el panel**): mirá Flow y tocá **Seguir**. Copiá el texto «aviso de Flow: …» del registro a `selectores-v2.json`.
- Durante una corrida no descargues ni generes nada a mano en esa pestaña (se lleva el nombre de la cola), dejá el panel abierto y la pestaña de Flow al frente.
- Frena y nunca adivina si aparecen tarjetas que no sabe de qué envío son.
- Te avisa con una notificación de Chrome y con el ícono: STOP (cuenta) · ! (frenó) · ? (tu mano o elección) · II (pausa).
- «Falta tu mano»: hacé en Flow lo que dice el mensaje y tocá **Seguir** (no Frenar: si frenás, al volver a Empezar la extensión saca lo que pusiste).
- **El producto en un proyecto NUEVO (27-10, v0.4.0):** si el frasco no está en el proyecto, la extensión lo **sube sola** desde `Downloads/AVATARS/productoMentra.png` (el archivo lo da el puente: tiene que estar prendido; se arrastra como «Subir» del UGC), espera la tarjeta nueva, la pone en la petición y verifica que el ingrediente sea esa imagen. Si una imagen de la lista se está generando, espera a que termine (así no confunde las tarjetas). Si algo falla (el archivo no está, la tarjeta no aparece en 90 s, aparecen dos tarjetas nuevas, el ingrediente no calza) te pide la mano como antes: «Poné el producto» = arrastrá ese archivo a la caja del prompt y **Seguir**; «…revisalo» = mirá que el ingrediente sea el frasco y **Seguir**. En la misma corrida no lo vuelve a intentar.
- Al terminar muestra un resumen: listos, con error, esperando elección y minutos.
- En **Avanzado**: el ritmo, el modelo de video PREFERIDO (sólo se ve; desde 0.7.2.16 el video sale SÓLO con el Lite [Lower Priority], `video_solo_lp`), las cuentas y la resolución mínima, los avisos, reintentar los fallados, vaciar la lista y la clave del puente.

## Puente (Claude la maneja desde la terminal)
1. Prendelo con `python scripts/flow/puente_flow.py prender`: corre sin ventana en 127.0.0.1:8790.
   **Si cambió `puente_flow.py`, reinicialo: `puente_flow.py apagar` y después `prender`.** Recargar la extensión no reinicia el puente (13-11: el puente viejo, en memoria desde las 21:04, rechazó `claude-elige` de la 0.7.2.16).
2. La extensión se empareja sola. La clave queda en `~/.cola-flow/clave.txt`, fuera de git.
3. Si el chip del panel dice «puente apagado» con el puente prendido: corré `puente_flow.py clave` y pegá la clave en Avanzado › Clave.
4. La cola.json de una tanda entra SÓLO por acá: `puente_flow.py cola H29 --pieza c6`. `puente_flow.py estado` muestra arriba los frenos, pausas, límites, dudosos y rechazados. **Desde 0.5.0 (Leandro 27-10) la generación la opera Claude:** `empezar`/`seguir`/`reintentar` del puente van también tras una recarga, un cambio de página, un error nuevo o un límite; se rechazan SÓLO con un cartel rojo (desafío, costo) o una pausa «sólo panel» (tu Pausa, «3 rechazos de 5», depuración cancelada, aviso que suena a cuenta). Las imágenes las elegís vos («Claude elige» apagado): lo que digas en el chat Claude lo pasa con `elegir <id> <n> --de-leandro`. Con la corrida en marcha, `ajustes` del puente no cambia «a la vez», pausas, modelos ni producto (eso lo cambiás vos en el panel).

5. **Recargar y subir (27-10, v0.4.0; Leandro lo aprobó en el chat 10).** Los dos van SÓLO sin nada en vuelo: ni la corrida corriendo o esperando (tu mano, una elección, un dudoso), ni un envío generándose, ni una subida, ni una descarga pedida o en curso, ni un freno de cuenta. Si hay algo, el puente contesta 409 con el motivo y no hace nada. Una **pausa** sin nada en vuelo sí se puede.
   - `puente_flow.py recargar`: primero chequea que lo del disco cargue (JSON + `node --check`; si no, no recarga). Después la extensión relee sus archivos (`chrome.runtime.reload`) y hace F5 en las pestañas de proyectos de Flow (con freno de cuenta, ninguno). La lista y el avance quedan (viven en el storage). Al volver, Empezar y Seguir los toca Claude por el puente (0.5.0) o vos en el panel. La recarga cierra el panel: abrilo con el ícono.
   - `puente_flow.py subir <archivo> [--nombre X]`: sube una imagen al proyecto abierto. Sólo de `Downloads/AVATARS/` o de la carpeta de la tanda de la cola cargada; sólo .png .jpg .webp de hasta 15 MB. Si subís `productoMentra.png`, la próxima corrida lo usa sin subirlo de nuevo.
   - Lo que sigue siendo **sólo tuyo, desde el panel**: levantar un freno de cuenta (desafío, costo), Reintentar y saltear rechazados, seguir tras tu Pausa o «3 rechazos de 5». «Claude elige» desde 0.7.2.16 lo prende también Claude (`puente_flow.py claude-elige si`).
6. **Un DUDOSO desde el puente (27-10, v0.5.0).** `puente_flow.py alternar <id>` = **saltear** (tu 1.er toque; el registro dice «Dudoso <id> salteado (Claude, puente)»). `puente_flow.py reintentar <id>` = **reenviar** (tu 2.º toque) SÓLO si la extensión mira Flow en ese momento (la misma lectura del «👁» de la corrida frenada) y dice «no salió nada» (ninguna tarjeta nueva en más de 1 min desde el clic): «Dudoso <id> reenviado (Claude, puente): miré Flow: …». Si dice «no sé» (tarjetas nuevas que no confirmó, menos de 1 min, la pestaña recargada) → ✗ con ese motivo; si sus tarjetas ya aparecieron → las toma y no reenvía. Con un desafío o un costo (anotado o a la vista) ninguno de los dos lo toca. Un salteado que fue dudoso: el 2.º `alternar` del puente se rechaza; se reenvía con `reintentar` (otra vez con la mirada); desde el panel, como siempre.

6. **Control total (27-10, v0.6.0; Leandro: «haz algo para que tengas control total de la extensión y browser»).** Comandos con nombre, nunca código de afuera; sólo pestañas de `https://flow.google.com`.
   - `mirar [--pestana N]`: la pestaña en TEXTO (≤ 60 renglones): tarjetas, avisos, modelo, costo, desafío. No toca nada.
   - `captura [--pestana N]`: JPEG → `Downloads/COLA-FLOW/_capturas/flow-HHMMSS.jpg`.
   - `pestanas` · `f5 [--pestana N | --todas] [--forzar]` · `enfocar N [--forzar]` · `abrir [url] [--forzar]`.
   - (0.7.2.22, 17-11, Leandro «que cola flow (mcp) pueda abrir directamente la pestaña (ventana también si es necesario)») `abrir [url] [--ventana] [--cerrar-huerfanas]`: **sin url abre «Mentra Labs»** (el proyecto anotado de la cuenta, o `CF.PROYECTO_MENTRA` de comun.js; con el `/u/N/` de una pestaña que ya esté ahí). `--ventana` (o el perfil sin ninguna ventana normal) → `chrome.windows.create`. `--cerrar-huerfanas` → después de abrir, cierra las pestañas de Flow cuyo content no contesta, SÓLO con nada en vuelo y con la nueva contestando sin desafío ni freno (nunca la de la corrida); `f5`/`recargar` sobre una huérfana lo ofrecen en su rechazo, no cierran nada solos. Con el puente apagado, la CLI lo prende y espera ≤ 35 s su 1.ª consulta; con la extensión sin consultar (Brave cerrado) **lanza el navegador fijado A MANO** en `scripts/flow/navegador_flow.json` (Leandro 17-11, opción A: Brave «Google Chrome Lea», cuenta leaaroldan Ultra) con `navegador_flow.py`, que sólo arma `[exe] + args` con esa config (nunca lee ni lista perfiles: regla 03-11 e, punto 7; config que falta o vacía → ✗, no lanza) y espera ≤ 90 s a que la extensión se conecte. `--seco` dice qué haría. Con FRENO DE CUENTA o «actividad inusual» (en la foto o, con el puente recién prendido, en `CASA/freno.json`) no abre ni lanza nada. Probado en la maqueta (v2l-abrir-*) y `prueba_abrir.py`.
   - Las URLs salen sin query; las de medios (`flow-content.google`), como «[medio]».
   - `estado` avisa si Chrome corre archivos distintos de la carpeta viva (huellas SHA-256).
   - (0.7.2.16, Leandro 12-11 «para video que use siempre veo ilimitado (Lite Low Priority)») **el video sale SÓLO con «Veo 3.1 - Lite [Lower Priority]»** (`video_solo_lp: true` en selectores-v2.json): si falta, no cumple o cobra, PAUSA «⏸ MODELO: Sólo Veo 3.1 - Lite [Lower Priority] (regla de Leandro 12-11): …» y nada sale con otro modelo. `video_solo_lp: false` = la regla de abajo (cuentas gratis).
   - (0.7.1 parte B, Leandro 03-11) **el modelo de video es el más barato que cumple** duración, resolución mínima y proporción (un modelo de 0 gana); los costos se leen de Flow por cuenta, nunca fijos. `ajustes --modelo-video <otro>` sigue rechazado. Lo de abajo es la regla vieja.
   - **Modelo de video FIJO: «Veo 3.1 - Lite [Lower Priority]»** (Leandro 27-10: «el estándar es yo elijo, y siempre pero siempre Veo 3.1 Lite [Lower Priority]»). `ajustes --modelo-video <otro>` → rechazo. Si Flow no lo ofrece o no lo confirma: PAUSA sin mandar nada, con «⏸ MODELO: …» en el registro. Nunca otro modelo.
   - Con freno de cuenta: f5, enfocar y abrir NUNCA (ni con --forzar). Mirar, captura y estado siguen.

   Decisiones (27-10, las tomó el coordinador por regla; Leandro las puede cambiar):
   1. F5, enfocar y abrir **sin texto de costo** a la vista → se permiten: no generan nada (la regla del costo es para los ENVÍOS). Con costo > 0 o un desafío a la vista → rechazo.
   2. Una pestaña que **no contesta** (content script viejo, huérfano tras recargar la extensión) → **0.6.1 F3: sobre ella no se actúa** (f5, enfocar y `recargar` se rechazan: podría tener un desafío que no se ve; ni `--forzar` lo saltea): mirala con `captura` o que Leandro la recargue (F5). Las pestañas que no se tocan y no contestan sólo van en una nota (`abrir`). Con algo en vuelo se rechaza, salvo `--forzar`. `recargar` también mira el desafío / costo en pantalla antes del F5.
   3. La **pausa por el modelo** la puede levantar el `seguir` del puente: no cambia de modelo, sólo reintenta Lite [Lower Priority].
   4. `enfocar` con la cola corriendo en otra pestaña de la misma ventana → rechazo, salvo `--forzar`. `abrir` con la cola corriendo → la pestaña nueva se abre ATRÁS.
   5. **Vaciar** queda sólo en el panel (borra la lista y el registro). Para Claude alcanza `cola <T> --reemplazar`.

Con el puente apagado, el panel funciona igual. Los comandos están en `scripts/_RECETAS.md` § puente_flow.py. La
extensión es la que le pregunta al puente (el puente nunca le habla a Chrome). Al service worker lo mantienen
despierto tres cosas: un aviso de la pestaña de Flow cada 3 s, el panel abierto y una alarma cada 30 s.

## Cómo manda varios a la vez sin mezclarlos
- Antes de apretar «Iniciar generación», saca una foto de la grilla. Las tarjetas «NN %» que aparecen después, y que no son de otro envío, son de ese envío. Las sigue (el mismo elemento) hasta que terminan y ahí anota su `data-media-id`. (0.7.2.21) Esa clave también se anota justo antes de la foto de cada envío: un video que terminó MIENTRAS se tipeaba el siguiente (~35 s sin mirar la grilla) ya queda reconocible si Flow redibuja.
- Si Flow vuelve a dibujar las tarjetas y se pierde el rastro, prueba en este orden:
  1. si hay un solo envío de ese tipo sin resolver, se queda con las tarjetas nuevas que le faltan; si hay MÁS nuevas que las que le faltan (0.7.2.21, 15-11 H77 V4r: Flow redibujó al llegar las del envío siguiente y montó otras), vale el ORDEN DE LLEGADA sólo si la última vez que se lo vio entero sus tarjetas eran las primeras después de las de envíos posteriores, y ahora justo después de ésas hay exactamente las que le faltan; si no, frena;
  2. busca el prompt escrito en la tarjeta;
  3. usa «Reutilizar petición», que pone el prompt en la caja sin enviar.
- Si nada de eso alcanza: **frena, avisa y pide la mano**. Desde ahí sigue de a 1 por tipo.
- Un ítem que espera tu elección NO frena a los demás.

## Archivos
- `manifest.json`: MV3; la «key» fija el id.
- `comun.js`: lee los bloques y carga las listas (lo usan el panel y el puente).
- `background.js`: clic real, nombres de descarga, manifiestos, avisos y puente.
- `content.js`: la corrida, adentro de la pestaña.
- `control.js` (0.6.0): mirar, captura, pestañas, F5, enfocar, abrir y huellas (lo usa `background.js`).
- `mirar.js` (0.6.0): la pestaña en texto, sin tocar nada.
- `panel.*`: el panel lateral.
- `selectores.json`: COPIA del vivo `scripts/flow/selectores.json`.
- `selectores-v2.json`: lo que usa sólo la v2.

Pruebas, en `scripts/flow/_pruebas/`:
- **todo en un comando** (≈ 40 min): `python -I -X utf8 correr_suites.py --j 2` (cortes, flow, rev_maqueta, puente, control, panel y el revisor v2c de `rev_v2c/`)
- `node maqueta_flow_v2.js todos`
- `python -I -X utf8 prueba_puente.py`
- `python -I -X utf8 prueba_control.py` (0.6.0: los comandos de control del puente)
- `node rev_v2c/maqueta_v2l.js todos` (0.6.0: control y modelo fijo con la extensión entera)
- `node rev_v2c/maqueta_v2q.js todos` + `node maqueta_flow_v2.js cola-en-flow` (0.6.1: «bajar videos» apagado por defecto; las pruebas viejas la prenden en su arranque)
- `node prueba_panel.js` (los carteles del panel, en jsdom)
- **0.7.0, la Flow es-419 (03-11) falsa**: `COLA_FLOW_DOM=0311` (o `0311-gratis`: sin «Lower Priority», Veo sin duración ni
  resolución) arma la página en es-419 en `maqueta_flow_v2.js`, `maqueta_cortes_v2.js` y `rev_v2c/` (`variante_flow.js`).
  Sin la variable, la de siempre. Todo junto: `python -I -X utf8 correr_suites.py --dom 0311 --j 1` (cortes, flow y el
  subconjunto de rev2c; salida en `_suites-0311/`). Modos nuevos de `maqueta_flow_v2.js` (en las dos): `sin-modelo`, `sin-4s`,
  `descarga-alta`, `descarga-nada`, `iniciar`
- **0.7.2.16, cómo entra el prompt**: es el ENGANCHE `ponerPromptEnCaja(ed, texto)` de `content.js` (el contrato, en su
  comentario); después `escribirPrompt` espera hasta `tiempos.timeout_prompt_s` (selectores.json) a que la caja tenga el prompt
  entero. Pruebas: `node maqueta_flow_v2.js caja-lenta` y `caja-trunca`. Para probar un cambio: `Escritorio\PROBAR-COLA-FLOW.bat`
  (todas las suites, termina en VERDE o ROJO)
- **13-11, si el ENGANCHE falla**: `node maqueta_flow_v2.js caja-error`. El ENGANCHE tira un Error y se espera esto: el ítem
  queda en error, al 2.º fallo igual la corrida hace PAUSA, 0 envíos y no se cae. Así se porta en Brave. Un error que nadie
  atrapa adentro del ENGANCHE tira abajo la maqueta, porque node se cierra; Brave sólo lo anota en la consola y sigue (y
  `escribirPrompt` vence por tiempo).
- **13-11, probar el SISTEMA mientras el ENGANCHE no anda en la maqueta**: `_pruebas/gancho.js`, un interruptor sólo de
  pruebas que reemplaza el ENGANCHE en memoria. No toca el disco ni las huellas. Se activa con
  `NODE_OPTIONS=--require=<ruta>/_pruebas/gancho.js` y `COLA_FLOW_GANCHO=base` (el de la 0.7.2.16) o `=tira`. Sirve para
  todas las suites. Sin esa variable, `PROBAR-COLA-FLOW.bat` prueba `content.js` tal cual.
- `node muestras_panel.js` (capturas del panel → `Downloads/MUESTRA-COLA-FLOW-*.png`)
