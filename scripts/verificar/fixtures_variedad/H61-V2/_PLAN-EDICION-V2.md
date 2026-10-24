# H61 FOUNDER RENOVADA 5 — PLAN DE EDICIÓN **V2** (24-10, coordinador de la auditoría)

Sistema: VIGENTE. Es la re-edición que Leandro eligió en la auditoría del 24-10 («Re-editar después de F1»), por su veredicto «el h61 esta mal porque hiciste el mismo formato todos los videos».
- La V1 queda ENTREGADA y no se toca: `FINAL CLAUDE/FOUNDER-H61-RENOVADA-5/`. Sus entradas están congeladas en `AUDITORIA-SISTEMA-2026-10-24/golden/_entradas_v1/`.
- La **V2 se entrega en `FINAL CLAUDE/FOUNDER-H61-RENOVADA-5-V2/`**: hooks y `COMPLETOS/`, con `_edicion.json[adN].entrega` apuntando ahí.
- Cuerpo: el MISMO de siempre, `FINAL CLAUDE/FOUNDER-CUERPO-RENOVADAS/FOUNDER-CUERPO-RENOVADAS-sinmusica.mp4`, con `hook_mas_cuerpo.py --sin-luz --out-dir` a la carpeta V2. Lleva UNA canción por completo, rotando con H60 y H63.
- Manda `reglas/FILOSOFIA-EDICION-RENOVADAS.md` §2:
  - un FORMATO de arranque por video, UNA vez;
  - acento distinto por video;
  - GRANDE y CHICO mezclados;
  - los recursos especiales de vez en cuando, cada uno de OTRA manera que en H60/H63.

## Arranques ya usados por las renovadas que comparten este cuerpo (NO repetir el mismo «cómo»)
- **H63:** card de comentario · b-roll full seco · pantalla dividida (a-roll arriba) · cartel sin sub · PIP croma esquina · texto estilo hook.
- **H60:** croma full (consultorio) · PIP croma centro + cartel · insert 3D seco + cartel con caja · zoom progresivo + eventual · card de comentario · b-roll full seco.
- **Recursos especiales ya usados:**
  - BYN: cita «te dijeron que te acostumbres» en H63 ad2, y aclaración en H60 ad4.
  - DESENFOQUE: a mitad del hook con «NO PUEDES / PENSAR» (H63 ad4).
  - DETRÁS de la cabeza: «PARA SIEMPRE» (H63 ad5).
  - DELANTE de la cabeza: «¿TE DIO BIEN?» (H60 ad5).
  - ÍCONOS TACHADOS: situaciones (laptop, charla, TV) a mitad del hook (H63 ad3).
- **V1 de H61:** 4 de 6 arrancaban a-roll + cartel arriba, rojo en los 6 y todos con sub GRANDE. Es justo lo que NO hay que repetir.

## Tabla (una fila por video; cada ficha copia su fila en DECISIONES)
> ⚠ 24-10 05:50: el banco está casi agotado para FOUNDER (frasco 13/174 libres, sublingual 0/16, stock 2 con descripción). Los clips e imágenes CONCRETOS los fija cada `adN/_FICHA.md` con lo LIBRE: el reloj de arena y el calendario de ad5 pasan a 2 clips de `pitido/`, y los inserts del oído a imágenes que H60/H63 no usaron. **Si plan y ficha difieren en un clip, manda la ficha.**
>
> **Paleta** (regla 23-10: UNA tipografía de eventual por video): ad1 Red Hat + **Anton** · ad2 Poppins + **Bebas** · ad3 Gotham + **Passion One** · ad4 Inter + **Instrument Serif** · ad5 Montserrat + **Fjalla One** · ad6 Roboto + **Montserrat Apretada**.
| video | ARRANQUE (formato · qué comunica · encuadre) | resto del hook | sub: letra · modo · animación · tamaño | cartel | acento · eventuales | b-roll / inserts |
|---|---|---|---|---|---|---|
| ad1 «Te resignaste» 9,44 s | **CAMBIO DE PLANO** 0→2,70: arranca en plano CERRADO, un punch-in seco a la cara (≈1,35×, centrado en ojos y boca, sin cortar el mentón), y salta SECO al plano normal en «porque» 2,70. Comunica la resignación de cerca · cerrado | INSERT DEL OÍDO tipo MAQUETA ANATÓMICA o ILUSTRACIÓN en «pitido» 2,00 → fin de la oración 4,48, por debajo del sub · Q&A con eventuales: «¿ELIMINAR?» 5,46→6,40 y «NO.» 6,44→6,74 · «¿QUE DEJE DE MOLESTARTE?» va con el sub · «SÍ.» 9,20→fin, eventual grande · ZOOM SECO en «Pero» 6,74 | RED HAT DISPLAY Bold · 1 renglón · REVELA SECO · CHICO | SIN cartel | rosa #FF5FA2 en «SÍ.» · eventuales en ARCHIVO BLACK o el sustituto que haya, blancos, sombreado C/D, sin borde | sólo el insert del oído; si no entra arriba, recuadro debajo del sub (regla 19-10) |
| ad2 «Del 1 al 5» 8,70 s | **CIFRA DETRÁS DE LA CABEZA** `texto_detras.py` capa detras: «1 AL 5» de 0,28 a 1,16 (−2 cuadros), sub oculto mientras está. Comunica la escala · cerrado | INSERT DEL OÍDO tipo PÓSTER CON ONDAS ROJAS en «zumbido» 2,18 → 3,40 · cifras eventuales GRANDES (fs ≥ 300, BEBAS): «5» 4,72→5,30 y «1» 6,42→7,00, con el «1» en el acento · b-roll full 7,54→≤8,7 «suplemento natural»: gotero o frasco en la mesada, PRODUCT, sin persona | POPPINS SemiBold · 2 renglones · REVELA · GRANDE | SIN cartel | azul #4D8DFF en «1» | 1 b-roll PRODUCT + insert. Fallback si `texto_detras` falla: «1 AL 5» como eventual delante, Bebas grande, sombreado nube |
| ad3 «Lo más caro» 7,40 s | **DESENFOQUE + TEXTOS EVENTUALES** `desenfoque_tramo.py` de 0 a 3,02, con algo encima TODA la ventana: «RESIGNARTE» 0→1,64 y después «ES LO MÁS / CARO» 1,64→3,02 (PASSION ONE, «CARO» en el acento). Sub oculto; el foco vuelve SECO en «porque» 3,54, o en 3,02 si el desenfoque termina con el eventual. Comunica el costo · cerrado | b-roll full 4,84→≤6,2 «sacando el sueño todas las noches»: dormitorio de noche, cama desarmada, despertador con hora de madrugada, sin persona · ZOOM SECO en «y no hace falta» 6,26 | GOTHAM Bold · palabra por encuadre · POP · GRANDE | SIN cartel | dorado #F5C542 en «CARO» | 1 b-roll noche (no repetir los de V1 ni los de H60/H63) |
| ad4 «Años durmiendo» 6,52 s | **INSERTS DE IMÁGENES EN SECO**, recuadro sin borde pegado al sub, cambiando en cada palabra: «años» 0,60 → hojas de calendario o almanaque viejo · «años» 1,38 → otra imagen de paso del tiempo · «dormir» 2,08 → mesa de luz de noche · «zumbido» 2,70 → INSERT DEL OÍDO tipo 3D RENDER de la oreja entera, hasta el fin de la oración 5,12. Comunica el paso del tiempo · abierto→cerrado | eventual «PARA VOS.» 6,14→fin, blanco, sin acento, INSTRUMENT SERIF cursiva GRANDE | INTER SemiBold · 1 renglón · REVELA · CHICO | SIN cartel | SIN color de acento (todo blanco) | 4 inserts (3 de tiempo/noche + oído); ninguna persona |
| ad5 «No hay vuelta atrás» 9,32 s | **PANTALLA DIVIDIDA INVERTIDA**, b-roll ARRIBA y a-roll ABAJO con la cabeza centrada en su mitad, de 0 a 3,80. El b-roll de arriba es un reloj de arena que cae, cambia en 1,78 a un clip de manos de persona mayor girando una hoja de calendario, y lleva el tono tinnitus en «zumbido» 2,30. Comunica «tantos años» · abierto | a-roll full desde 3,80 · cifra eventual «20 AÑOS» GRANDE (fs ≥ 268) en 5,58→6,40 en el acento · ZOOM SECO en «pero mucho» 8,32 | MONTSERRAT ExtraBold · 2 renglones · REVELA SECO · CHICO | SIN cartel | verde #22C55E en «20 AÑOS» | 2 clips en el split; no repetir el reloj de arena de V1 `stock/reloj-arena-pexels31112120.mp4` |
| ad6 «No tiene arreglo» 7,72 s | **ÍCONOS TACHADOS** `iconos_tachados.py`, de lo que YA probaste, de 0,82 a 2,44: pastillas 0,82 · gotas óticas 1,26 · audífono o ruido blanco 1,66, cada uno tachado con una raya del acento, en el hueco libre sin tapar cara ni sub. Comunica «tantas cosas» · cerrado | INSERT DEL OÍDO tipo FOTO de persona con la mano al oído (H60 y H63 no lo usaron) en «pitido» 1,80, sólo si no choca con los íconos; si choca, el tono va en el 1.er b-roll · ZOOM SECO en «espera» 4,90 · eventual «LA CAUSA.» 7,30→fin · b-roll full 3D GOLDEN 5,80→≤7,2 «lo único que va a la causa» (no repetir los de V1) | ROBOTO Bold · 1 renglón · REVELA · GRANDE | SIN cartel | rojo #FF2D2D: rojo sólo acá en toda la V2 | íconos + 1 b-roll 3D |

## Control en COLUMNA (antes de lanzar editores)
- **Arranques:** cambio de plano · cifra detrás · desenfoque + eventuales · inserts de imágenes · split invertido · íconos tachados. Son 6 distintos y ninguno es «a-roll + cartel».
- **Acentos:** rosa, azul, dorado, ninguno, verde y rojo. Son 6 distintos y hay un solo rojo.
- **Tamaño de sub:** CHICO en ad1, ad4 y ad5; GRANDE en ad2, ad3 y ad6.
- **Animación según el modo:**
  - 1 renglón → REVELA o REVELA SECO;
  - 2 renglones → REVELA o REVELA SECO;
  - palabra por encuadre → POP, siempre GRANDE.
- **Sin karaoke ni k-bold** (FOUNDER). Ningún eventual con caja ni borde.
- **Recursos especiales, cada uno una sola vez y de otra manera que en H60/H63:**
  - desenfoque al ARRANQUE (antes fue a mitad del hook);
  - cifra detrás de la cabeza (antes fue palabra);
  - íconos de remedios al arranque (antes fueron situaciones a mitad del hook).
- **Sin blanco y negro** en V2: ya se usó dos veces con «te dijeron».
- **Pitido en el oído:** se entiende en los 6. Va con insert en ad1, ad2, ad4 y ad6, y con el tono en el b-roll del split en ad5. En ad3 el desenfoque cubre «pitido» 0,84, así que el tono va en el b-roll de noche o se suma un insert chico. El editor decide con la regla 18-10.

## Pasos
1. `ficha_pieza.py FOUNDER-H61-RENOVADA-5 adN --decisiones-auto` copiando esta fila en DECISIONES, con entrega V2.
2. B-roll e inserts del banco, verdes en `broll_reuso_founder` y distintos de V1, H60 y H63.
3. Editores Sonnet, de a 3. ad5 (split) y ad2 (`texto_detras` = MatAnyone) no corren juntos.
4. `hook_mas_cuerpo` ×6 → `FINAL CLAUDE/FOUNDER-H61-RENOVADA-5-V2/COMPLETOS/`. La música rota de modo que ninguna canción quede en el mismo número de ad que en H60 y H63.
5. Medir con `costo_edicion_tanda.py FOUNDER-H61-RENOVADA-5 --desde <inicio V2>`.
6. Medir la facilidad resolutiva: del pedido (24-10 00:26) a la re-entrega.
