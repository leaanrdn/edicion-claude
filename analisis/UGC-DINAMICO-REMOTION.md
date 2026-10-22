# ugc-dinámico con REMOTION (02-10)

> Leandro 02-10: *«quisiera que ugc-dinámico sea con REMOTION. aquí un ejemplo hecho con Remotion
> (`Downloads/ssstik.io_@robles.ia_1790956391128.mp4`). lo único para criticarle es que los tiempos de lectura no son
> apropiados. las cosas suceden sin tiempo de lectura apropiada.»* Alcance elegido: **ejemplo + reglas GDR**; placas:
> *«todo. no cerremos remotion a lo que ya ugc-dinamico es. sino expandirlo»*.
> Código: `remotion/` (Node) · `scripts/remotion/render_ugc.py` · `scripts/remotion/verificar_render.py`.
> Lo de ugc-dinámico que sigue valiendo (plan, criterio, GDR, espacio, gate): `analisis/PRESETS-VIDEOMM.md`.

## 1 · Qué hace el ejemplo (medido, sin mirar cuadros)
Copia y mediciones en `analisis/ref-remotion-robles/` (OCR `texto_en_video.py --fps 10` → `ocr.json`; Gemini
`estilo_texto_referencia.py` → `gemini_estilo.json`). 58,5 s, 576×1024, 30 fps.
- **Con la persona en cuadro:** subtítulo **palabra por palabra**, centrado **arriba de la cabeza** (Gemini; OCR: y ≈ 0,17).
- **Placas a pantalla completa** cada ~1,5-2,5 s: tarjetas blancas redondeadas con sombra, contadores que suben,
  barras, línea de tiempo, logos, tablas, «VS»; tipografía sans geométrica; azul de acento; el subtítulo sigue abajo.
- **La lectura (la crítica de Leandro), en números** — lo que está junto en pantalla contra lo que pide leerlo sin voz
  (17 letras/s, piso 0,8 s):

| placa | en pantalla | letras | pide | % del tiempo de lectura |
|---|---|---|---|---|
| 8,7 s «7 meses / 4 modelos Flash / …» | 2,1 s | 88 | 5,2 s | 41 % |
| 15,2 s índice de Artificial Analysis | 3,3 s | 127 | 7,5 s | 44 % |
| 19,6 s barras «mismo nivel» | 2,2 s | 62 | 3,6 s | 60 % |
| 22,6 s precios «$ por millón…» | 0,9 s | 76 | 4,5 s | 20 % |
| 25,1 s tabla de benchmarks | 2,2 s | 241 | 14,2 s | **16 %** |
| 31,8 s barras vs Claude | 2,4 s | 74 | 4,4 s | 55 % |
| las otras 10 | 0,9-2,7 s | 5-36 | 0,8-2,1 s | ≥ 90 % |

  **7 de 16 placas no se pueden leer.** Las que sí: **≤ 29 letras** — el mismo orden que el tope de Leandro del 28-09
  (*«máximo 34 letras por preset»*). Y en las malas la placa además cambia mientras la voz dice OTRA cosa.

### Animaciones de los textos (02-10, 2ª pasada — Leandro: «los textos y subtítulos del video también tienen sus
### animaciones. ¿las viste?»: la 1ª pasada no las había medido)
Medidas con OCR a 30 fps (`robles_tramos/*_crudo.json`: alto, ancho, y del centro y confianza por cuadro, px a
1080×1920) + Gemini a 24 fps por tramo (`robles_animacion.json`, 11 tramos):

| qué | el ejemplo | lo que hace Remotion (`Renglon.tsx` · `Placas.tsx`) |
|---|---|---|
| subtítulo: composición | chico arriba (regular, minúsculas) · GRANDE abajo (bold, ~2× alto) · a veces otro chico abajo; arriba de la cabeza | la de los presets (el espacio lo decide `ugc_dinamico`) |
| palabra chica | en su lugar final (el renglón ya centrado), fundido ~80 ms + **sube 3-6 px (~10 % de su alto)** con frenado largo | igual: fundido 80 ms + sube 10 % del alto de mayúscula en 0,3 s (ease-out cúbica) |
| GRANDE | **desenfocada → nítida** + fundido ~100 ms + **pop 105-115 % → 100 %** + sube 6-14 px; 1er cuadro tenue | desenfoque 6 px→0 en 120 ms + fundido 100 ms + 106 %→100 % en 250 ms + sube 10 % en 0,45 s |
| salida | corte seco cuando sigue otro bloque; si no, fundido rápido + desenfoque + ~97 % + sigue subiendo (1-2 cuadros) | igual: 100 ms sólo si hay ≥ 0,12 s de hueco en esa franja (`sale_s`), si no corte seco |
| textos de placa | fundido + escala 80-90 % → 100 % (~150 ms); cápsulas 85 → 100 % (200 ms); títulos con «parpadeo» | escala 86 → 100 % en 250 ms + fundido + desenfoque 6→0 + sube 10 px; la tarjeta 94 → 100 % con desenfoque |
| placa karaoke (41-44 s) | texto entero atenuado desde que entra; cada palabra se enciende al decirse | tipo `karaoke` (`"datos": {"texto": …}`), 25 % → 100 % en 80 ms por palabra |

Comparado con las MISMAS curvas sobre nuestro render (tramo 12-18 s): GRANDE sube 11 px («FAMILIAS», «EL INSOMNIO»)
y se angosta 2,7-4,5 % con el 1er cuadro tenue; chicas suben 3-6 px. La base (GDR 1) usa la animación del ejemplo;
los presets de oportunidad (GDR 2/3) conservan la medida de videomm (aprobadas 29-09). `--anim medida` = todo videomm.
### Estilo de texto «robles» (02-10, 3ª pasada — Leandro: «no usaste cosas que sí usa el video de referencia. también
### replicar estilo (tipografía, animación, etc) de subtítulos/texto»)
Medido por el sistema: `tipografia_referencia.py` (forma de cada palabra contra 269 variantes de 113 fuentes, color,
anillo de sombra y contraste, sobre un cuadro LIMPIO del mismo plano) + `estilo_texto_referencia.py --inventario`
(Gemini 3.8, todo lo que usa: `robles_inventario.json`). Es el default de ugc-dinámico (`"estilo_texto": "videomm"` =
lo de antes).

| qué | la referencia (medido) | «robles» |
|---|---|---|
| GRANDE | **Roboto 800**: 81-94 % de la forma, proporción ±0,03-0,06 («modelo», «presentado», «hora», «espera»); minúsculas; mayúscula ~97 px a 1920 | Roboto ExtraBold (instancia estática), minúsculas (nombres propios y siglas con dígito tal cual), mayúscula 97 |
| chico | 600, oración (Gemini: Inter/Roboto/DM Sans; el píxel no decide a ese tamaño: 23-50 px de tinta) — DERIVADO | Roboto SemiBold, mayúscula 56 |
| bloque | chico / GRANDE / chico, muy compacto | re-apilado con interlínea 1,35 × mayúscula, centrado donde lo ubicó el plan (sólo achica: no toca cabeza/cuello) |
| color | #FFFBF7 (blanco), sin contorno | blanco — ⛔ y es el ESTÁNDAR (Leandro 03-10: «no les pongas amarillo. el estándar es sin el amarillo»): el planificador ya no pone el «a veces amarillo» del 29-09 ni el acento amarillo de los presets (sólo con `"amarillo": true` / `"acento": "amarillo"`) |
| sombra | difusa: oscurece ~10 niveles junto a la letra y ~4 a 11 px; contraste del texto **3,8-8,2:1** (mediana ~5) | misma FORMA (silueta expandida + desenfocada, sin contorno); la FUERZA se elige por pieza con una escalera emulada sobre los cuadros reales hasta ≥ 4,5:1 (`escalera_sombra`; R65/ad6: op 1,0 · 6 px → 5,0/5,4:1) |
| sobre una placa full | baja al tercio inferior, oscuro #111 + clave azul #0055FF | baja (borde de abajo en y 1440), #111 + GRANDE #0052FF sobre claro, blanco sobre azul, sin sombra |
| fondo de placa | blanco → #F0F4F8 con grilla de puntos · azul eléctrico #0052FF pleno · oscuro desenfocado | `fondo`: claro (default) · azul (contador y karaoke) · video (estilo videomm) |
| tarjetas | radio 16-24, borde sutil, sombra elevada | radio 22, borde #E3E8EF, sombra 0 22 60 |
| cifras | cromadas, degradado plateado, brillo que barre | `Cromado`: plateado sobre azul, acero oscuro sobre claro, un barrido de brillo al terminar de contar |
| otras letras | serif cursiva para líneas estilizadas, mono para etiquetas | Instrument Serif Italic (título chico, título de lista, «vs») · Roboto Mono (rótulos, líneas, hitos, cápsula) |
| cápsula | «• su nuevo mejor modelo» | `"pildora"` en contador/título (viñeta azul) y la línea del producto |
| transición a placa | corte directo o barrido ~100 ms | corte seco (`"transicion": "barrido"` opcional) |
| sonido | whoosh suave al entrar placas/íconos, clics al contar | whoosh (`SONIDOS/Fast Whoosh 10`, −14 dB bajo la voz) · pop en elementos (≥ 0,3 s entre sonidos) · clic cada 0,09 s al contar (−20 dB) — `sfx_presets.py` por tipo |
| final | fundido a negro | 0,5 s a negro |
| línea de tiempo / logo | indicador que avanza · anillo que gira y se expande | punto que avanza con halo · anillo punteado que gira en `producto` |

03-10 (FOUNDER-R3-GOTAS, «haz los 6»): ya se replican la **insignia ✓/✕** (en la GRANDE, `robles_marcas`) y un
**conteo que se llena** (placa `conteo`, cápsula «n/total» en la banda del subtítulo, clic por número) — la versión
chica de la «matriz de checks». NO replicado todavía (necesitan datos de la pieza o un componente propio): matriz de checks que se llena, pista de
carreras de logos, tabla con filas resaltadas, pila de hojas 3D, conectores punteados entre íconos, curva de
crecimiento, badges «÷5 / −5». Para Mentra lo más útil: conectores (nutrientes → oído) y curva (el pitido que baja,
sin cifras inventadas).

**Cómo se arma (cambió):** Remotion dibuja SÓLO la CAPA (texto + placas) con alfa (ProRes 4444 si hay ≥ 4 GB libres;
si no WebM VP8, 125× más liviano y ~3× más lento — `REMOTION_CAPA` lo fuerza) y ffmpeg la compone
sobre av_nosubs en una pasada (con el video adentro, Remotion cortaba «No frame found at position…»: su caché de
cuadros sin memoria, 2,1 GB libres de 15,2). El GATE corre sobre la capa: la letra = alfa alto Y color del texto
(con sombra densa el alfa junto a la letra también es ~255), cada renglón ±8 px de la tinta esperada (PIL, misma
fuente: máscara, no `getbbox`, que en x da el avance), contraste real contra el fondo inmediato.

## 2 · Las reglas (lo que corrige al ejemplo)
1. **La duración de una placa la decide la LECTURA, no la voz.** Queda **quieta y completa** (desde que entra su último
   elemento hasta que empieza a salir) **≥ max(0,8 s, letras/17)**. Si la frase termina antes, la placa se queda; si
   eso pisa a la siguiente placa → **rojo** (acortar el texto o mover). 17 letras/s = lectura SIN voz (el texto de una
   placa no se lee mientras se escucha; los renglones, que sí, siguen a 20/s).
   **Y entra ANTES de su palabra: 0,40 s** (Leandro 03-10, FOUNDER-R3-GOTAS: «solución al punto 4. intentar que
   ingrese un poco más antes la placa»; era 0,15). `PLACA_ADELANTO_S` · por placa `"adelanto"` · el adelanto se achica
   si pisaría a la placa anterior (+0,1 s), nunca la pisa.
2. **≤ 34 letras por placa** (rojo; `"largo_declarado": true` lo baja a aviso — la regla 1 no se declara).
3. **Una placa es LA oportunidad de su tramo**: cuenta en «≤ 2 oportunidades distintas y ≥ 1 cada 8 s» (29-09) y,
   bajo ella, la frase va con la base GDR 1 (`ugc_dinamico.py` lo hace solo al leer `"placas"`).
4. **Base GDR 1 palabra por palabra** (como el ejemplo): el renglón chico aparece con su primera palabra y cada palabra
   entra (fade 90 ms) cuando se dice; **queda COMPLETO ≥ 0,5 s** (piso de renglón) antes de salir — la última palabra
   nunca aparece y se va. Las GRANDES y los presets de oportunidad entran con su animación medida de videomm.
5. **Dónde va la placa = el ESPACIO** (regla fundamental 01-10): `"modo": "auto"` (default) → insert si hay ≥ 260 px
   libres arriba de la cabeza o abajo del cuello (sin las bandas de los renglones; arriba primero) y la tarjeta queda
   ≥ 42 % de su tamaño; si no, **pantalla completa** (el video de fondo se desenfoca y oscurece, sigue vivo).
   `"modo": "insert"` sin espacio = rojo; `"modo": "full"` siempre full. En full la tarjeta usa el alto libre que dejan
   los renglones (el subtítulo nunca queda tapado).
6. **El texto de la placa sale de lo que la voz DICE** (texto del cliente; los datos no se inventan: `/marcas`).
   Barras/contador sólo con números reales dichos.

## 3 · Cómo se usa
```
"estilo": "ugc-dinamico" en _edicion.json (igual que antes) + opcional "placas": [...]
python scripts/presets/ugc_dinamico.py <T> <p> --plan      # lee "placas": bajo ellas, la base
python scripts/presets/ugc_dinamico.py <T> <p> --aplicar
python editar.py <T> <p> --desde subs                      # subs = render_ugc.py (Remotion) → final.mp4
```
Prueba rápida de un tramo: `render_ugc.py <T> <p> --desde-s 12 --hasta-s 18` → `edit/_remotion/tramo_v.mp4`.
Sólo el gate: `--solo-props`. Motor viejo: `"motor": "ass"` en la pieza.

**Placas** (en la pieza de `_edicion.json`; `desde`/`hasta` = palabras dichas, como los presets):
```json
"placas": [
 {"tipo": "contador",     "desde": "Más de 5.000", "hasta": "personas", "datos": {"numero": 5000, "prefijo": "+", "rotulo": "personas"}},
 {"tipo": "comparacion",  "desde": "A diferencia de las pastillas", "hasta": "a la sangre",
  "datos": {"a": {"titulo": "Pastillas", "linea": "digestión"}, "b": {"titulo": "Sublingual", "linea": "sangre"}}},
 {"tipo": "lista",        "desde": "El insomnio", "hasta": "el aislamiento", "datos": {"titulo": "(opcional)", "items": ["Insomnio", "Ansiedad", "Aislamiento"]}},
 {"tipo": "linea_tiempo", "desde": "ese zumbido ocasional", "hasta": "ni de noche", "datos": {"hitos": [{"rotulo": "Ocasional"}, {"rotulo": "Constante", "sub": "(opcional)"}]}},
 {"tipo": "titulo",       "desde": "La Microcirculación", "hasta": "a fallar", "datos": {"chico": "La misma raíz", "grande": "MICROCIRCULACIÓN"}},
 {"tipo": "producto",     "desde": "Mentra los combina", "hasta": "sublingual", "datos": {"imagen": "<png recortado>", "nombre": "Mentra", "linea": "gotero sublingual"}},
 {"tipo": "barras",       "desde": "…", "hasta": "…", "datos": {"items": [{"rotulo": "Antes", "valor": 8}, {"rotulo": "Después", "valor": 3}], "destacar": 1}},
 {"tipo": "karaoke",      "desde": "El insomnio", "hasta": "el aislamiento", "datos": {"texto": "Insomnio, ansiedad, aislamiento"}}
]
```
Opcionales por placa: `"modo"` (auto/insert/full) · `"ritmo"` (`entra` 0,15 · `escalon` 0,22 · `cuenta` 0,7 ·
`sale` 0,2 s) · `"largo_declarado"`. Por pieza: `"tema"` (acento `#FFD400`, tarjeta blanca, texto `#111`, ok verde,
no rojo). Qué placa para qué momento: número dicho → contador · contraste / camino alternativo → comparacion ·
2-4 cosas enumeradas → lista · algo que cambia con el tiempo → linea_tiempo · la palabra clave del mecanismo → titulo
· el producto nombrado → producto · datos comparables reales → barras · una enumeración dicha de corrido (que conviene
leer entera desde el principio) → karaoke.

## 4 · Cómo funciona (para tocarlo)
1. `subs.py` con `PRESETS_META` + `SUBS_SIN_QUEMAR=1` escribe `master.ass` (lo siguen leyendo `subs_vs_guion` y
   `lista_carteles`) y el meta de cada renglón (`presets_texto.elemento`: texto, fuente, caja, línea de base, ancla,
   t0/t1 ya con la lectura, animación, `luego`) y NO quema. Si hay presets «detrás», `detras_cabeza.py` ya dejó
   `av_nosubs_detras.mp4` (esos siguen en ASS, debajo de la persona) y Remotion lo usa de fondo.
2. `render_ugc.py` arma `edit/_remotion/props.json`: renglones (font-size CSS = alto de mayúscula × UPM / cap, para
   dar el MISMO alto que libass; `<text y=base>` de SVG = línea de base exacta) + placas (tiempos, caja, escala) y
   corre el gate. Fuentes, video e imágenes se enlazan en `edit/_remotion/` (public dir del render).
3. Render `remotion/src/index.ts` → `UgcDinamico` (h264 CRF 18, sin audio, `--concurrency 4`) y mux con el audio de
   av_nosubs **copiado** (no se re-codifica). Si `master.ass` trae eventos que no son presets, se queman encima.
4. Verificación en números: `verificar_render.py <edit> --ref <render ASS>` — cada renglón medido en los dos renders
   con el mismo método (|Δ| ≤ 12 px en los cuatro bordes) y la tarjeta de cada placa presente.
Componentes: `Renglon.tsx` (port de `presets_texto.elemento`: fade desde op0, sube con ease-out, pop desde el centro,
revelado, `luego`, palabra por palabra) · `Placas.tsx` (los 7 tipos; `perfil()` de `render_ugc.py` es su espejo:
si cambia el ritmo de una, cambia en los dos) · `UgcDinamico.tsx` (capas y desenfoque del fondo en las full).

## 5 · Piloto (R65/ad6, copia en `Downloads/_PILOTO-REMOTION/R65/`) — 02-10
- Plan con placas: **verde** (303/303 palabras, 75 carteles, ≤ 2 oportunidades distintas y ≥ 1 cada 8 s contando las
  6 placas). Sin integrar las placas al plan daba 3-4 oportunidades distintas en 8 s → por eso la placa REEMPLAZA.
- Gate de placas: las 6 quietas ≥ su lectura (lista 1,59/1,59 s · línea 4,28/1,06 · título 2,11/1,59 · comparación
  4,98/2,00 · contador 0,82/0,82 · lista 3,94/1,76). La primera corrida dio 2 rojos por un error mío (la placa no
  sumaba su salida de 0,2 s): corregido, la placa se estira sola hasta cumplir.
- Las 6 fueron **pantalla completa**: en este plano cerrado no hay 260 px libres arriba de la cabeza y abajo del
  cuello está la base (y 1084).
- Render: **206 s para 92 s** de video (2,2× tiempo real, 4 pestañas; el ASS tarda ~40 s). Tramo de 6 s: 39 s.
- `verificar_render.py --ref` (render ASS del mismo plan): **45/45 renglones** con las letras en el mismo lugar
  (mediana ≤ 6 px) y arriba/abajo ± 12 px; 6/6 tarjetas presentes. Hubo que sacar el *kerning* de Chrome: libass no
  kernea y «DIFICULTAD» (Bebas) salía ~1 % más angosta.
- Ruta real: `editar.py <copia> ad6 --solo subs` → gate `ugc_dinamico --verificar` verde → `render_ugc.py` 188 s →
  «todos los pasos en verde».
- **Lectura medida con el MISMO método que el ejemplo** (OCR a 10 fps sobre el render): las 6 placas en pantalla
  **133-567 %** de su tiempo de lectura (lista 164 % · línea 567 % · título 189 % · comparación 285 % · contador
  188 % · oferta 133 %); en el ejemplo, 7 de 16 estaban entre 16 % y 60 %. 2ª pasada (animaciones del ejemplo +
  placa 1 como karaoke): 128-555 % (karaoke 128 %), 45/45 renglones iguales al ASS, todo verde por `editar.py`.
- 3ª pasada (estilo «robles»): gate de la capa **45/45 renglones a ±8 px de la tinta esperada** · contraste real
  **3,7-5,1:1** (la ref 3,8-8,2) con la sombra elegida por la escalera (op 1,0 · 6 px) · placas **133-566 %** de
  su lectura (OCR) · SFX 6 whoosh + 4 pop + 7 clic, a −14/−10/−20 dB de la voz, 0 cuadros de desfase · render
  271 s con capa VP8 (disco en 3,5 GB libres), 5 min 40 s todo.
- Muestras: `Downloads/MUESTRA-ugc-dinamico-REMOTION-R65-ad6.mp4` y, para comparar, el mismo plan en ASS sin placas
  `Downloads/MUESTRA-ugc-dinamico-ASS-R65-ad6.mp4` (capa de subtítulos: sin luz ni cierre).

## 6 · Pendiente / límites
- **producto**: falta un PNG del frasco recortado (el de `AVATARS/productoMentra.png` es 175×456 con fondo beige).
- Presets **detrás de la cabeza** siguen en ASS (debajo de la persona); el resto es Remotion.
- Licencia de Remotion: gratis para personas y empresas de hasta 3 empleados; con más, licencia de empresa.
- Los 17 letras/s y el piso 0,8 s de las placas son DERIVADOS (no medidos con Leandro): ajustables en `render_ugc.py`
  (`PLACA_LPS`, `PLACA_PISO_S`).
