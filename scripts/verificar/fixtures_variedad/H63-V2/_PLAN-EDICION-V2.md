# H63 FOUNDER RENOVADA 8 — PLAN DE EDICIÓN **V2** (24-10, coordinador «H63-V2 · chat 1»)

Sistema: VIGENTE. Re-edición de PRUEBA pedida por Leandro el 24-10. La V1 queda entregada en `FINAL CLAUDE/FOUNDER-H63-RENOVADA-8/` y no se toca; la V2 va a `FINAL CLAUDE/FOUNDER-H63-RENOVADA-8-V2/` (+ `COMPLETOS/`). Comunes: `_DECISIONES-COORDINADOR-V2.md`, que manda sobre la V1.

**Objetivo** (juez neutro de la auditoría sobre la V1: hook 5,3, el más bajo, y variedad 5,7): llegar al hook de H61-V1 con la variedad de H62.
- **H1:** el problema en pantalla antes de los 3 s.
- **A1:** suena el tono cuando se nombra el pitido.
- Cada pieza corrige lo que el juez marcó (columna «corrige»).

**Decisiones de Leandro sólo para esta prueba:**
- SIN apertura en los 6: `fx` con `--apertura off --no-audio`.
- RÁFAGA en UNA pieza (ad2).

## Tabla (una fila por video; cada ficha copia su fila en CRITERIO)
| video | ARRANQUE (formato · 1.er cuadro · qué comunica) | resto del hook | sub: letra · modo · animación · tamaño | acento · eventual (letra) | tono (A1) · inserts · b-roll | corrige (juez V1) |
|---|---|---|---|---|---|---|
| ad1 «Harto de los grillos» 10,9 s | **CROMA** con la persona a tamaño normal, nunca achicada, de 0 a ≈4,85 (pausa antes de «ese» 4,92). El fondo son grillos, literal «esos grillos DE FONDO»: 3 fondos ≤2,2 s cortados en límites de palabra. **F1** 0→1,48 pasto/campo de noche. **F2** 1,48→2,84 saltamontes o grillo macro sobre una hoja (puede ser el de la V1 de esta pieza, `stock/h63-ad1-saltamontes-hoja.mp4`). **F3** 2,84→4,85 otro grillo macro. Sin personas. 1.er cuadro: el médico parado delante de un pastizal de noche | eventual «HARTO» 1,48→2,30 con el sub oculto · a-roll full desde 4,92 · eventual «CANSA» 6,08→6,70 · ZOOM SECO en «pero» 6,72 · B-ROLL FULL PRODUCT «una solución» 7,16→≤8,50 (gotero o frasco, sin cara), sólo si hay un clip verde libre; si no, sigue el zoom · 8,54→fin COMENTARIOS REALES, máx. 2, de a uno, secos, cambiando en la minipausa ≈9,7 | POPPINS SemiBold · 2 renglones · REVELA · CHICO | naranja #FF8A00 en «solución» · eventuales BEBAS NEUE blancos, nube | tono `tono_planos` 3,06→4,85, suave, en «grillos» | el arranque enganchaba recién a 2,8 s → ahora hay grillos desde el cuadro 0. Cards ilegibles → letra ≥ 60 px y card ≈80 % del ancho |
| ad2 «Cuando llega el silencio» 8,4 s | **RÁFAGA de b-roll full** (excepción de la prueba, 3 planos ≥ 0,33 s, secos). **P1** 0→0,54 «Volvés»: manos con llaves abriendo la puerta (V1 de esta pieza, `stock/h63-ad2-llaves-puerta.mp4`, in 0,5). **P2** 0,54→1,28 «del trabajo,»: mochila o cartera que cae al piso, o llaves que se tiran sobre la mesa. **P3** 1,28→≈2,70 «por fin se hace silencio»: living a oscuras, lámpara que se apaga, quieto. Después vuelve el a-roll. 1.er cuadro: manos con llaves | eventual «SILENCIO» 1,96→2,70 al centro del b-roll, con el sub oculto · 2,74→4,68 a-roll con ZOOM PROGRESIVO lento («y ahí es cuando más se nota») · INSERT DEL OÍDO tipo ILUSTRACIÓN DE CORTE (dibujo del oído interno) 4,68→5,40, pegado al sub · eventual «“ACOSTUMBRATE”» 6,34→7,30, SIN blanco y negro · ZOOM SECO en «pero» 7,34 | INTER Bold · 1 renglón · REVELA SECO · GRANDE | celeste #5BC8FF en «otra opción» · eventuales FJALLA ONE blancos, nube (no suave) | tono que ROMPE EL SILENCIO, `tono_planos` ≈2,30→3,00, en la pausa después de «silencio» | «ACOSTUMBRATE» se perdía: serif fina blanca sobre el guardapolvo en blanco y negro → ahora condensada gruesa, sin blanco y negro, `cartel_contraste` ≥ 4,5, o ARRIBA de la cabeza si no llega |
| ad3 «No estás exagerando» 8,3 s | **A-ROLL + TEXTO EVENTUAL desde el cuadro 0**: «ZUMBIDO / EN EL OÍDO» de 0 a 1,10, resume «Si el zumbido en el oído», con «ZUMBIDO» en el acento. Sub oculto. 1.er cuadro: el médico con el texto grande amarillo | 1,10→2,60 sub · LISTA APILADA eventual: «TRABAJO» 2,60, «CHARLA» 3,52, «TELE» 4,54, entra de a una (sube), queda hasta 5,00, con el sub oculto · ZOOM SECO en «no estás» 5,00, «exagerando» en el acento · B-ROLL FULL ACTING de alivio 6,44→fin (persona sin cara que se relaja: suelta la lapicera y se estira, o taza de té junto a la ventana; NO 3D) | GOTHAM Bold · palabra por encuadre · POP · GRANDE | amarillo #FFD800 en «ZUMBIDO» y «exagerando» · eventuales PASSION ONE | `tono_planos` 0,42→1,10, suave, en «zumbido» | cuadro intruso de 0,03 s al abrir (zoom borroso) → sin apertura, sin split; el cuadro 0 tiene que ser a-roll limpio (`cuadro_intruso`, `micro_plano`) |
| ad4 «Días que no deja pensar» 8,7 s | **INSERT DE COMENTARIO desde el cuadro 0**, de 0 a 2,06: card REAL de `Downloads/comments/` (no usada en otro FOUNDER) que diga algo como «hay días que el pitido no me deja ni pensar»; si no hay, `card_comentario.py` armada. Va ARRIBA de la cabeza (en el hueco entre y=0 y el pelo), letra ≥ 60 px. Es el FOUNDER respondiendo. 1.er cuadro: el médico con la card arriba | ESCALONES 2,06→3,24: zoom seco a 1,12 en «tan» 2,06, a 1,24 en «tan» 2,56, y sostenido · B-ROLL FULL IMPACTO 3,24→≤5,30 «no puedes pensar en otra cosa»: persona agarrándose la cabeza con las manos en la sien, sin cara de frente (es el único clip con persona) · a-roll 5,32 · eventual «CADA VEZ / MENOS» 6,60→7,70 · ZOOM SECO en «te cuento» 7,78 | MONTSERRAT ExtraBold · 2 renglones · REVELA SECO · CHICO | violeta #A78BFA en «MENOS» · eventual INTER ExtraBold | `tono_planos` 1,00→1,72, suave, en «pitido» | 3 s de cara quieta después del cartel → ahora escalones y b-roll |
| ad5 «Antes que el despertador» 7,8 s | **INSERT DE IMÁGENES desde el cuadro 0**, en recuadros sin borde pegados al sub. **A** 0→1,40 «Te levantas y lo primero»: foto de cama deshecha con luz de amanecer por la persiana, sin persona. **OÍDO** 2,36→3,20: INSERT DEL OÍDO de otro tipo que ad2, uno que H60, H61 y H63 no hayan usado. **C** 3,92→4,70 «despertador»: foto de un despertador. 1.er cuadro: el médico con la foto de la cama | **BLANCO Y NEGRO** (lo ajeno, la cita «Te dijeron que va a ser así para siempre») 4,76→6,54 con `byn_tramo.py`, SIN texto eventual (otra manera que la V1 de ad2). El color vuelve SECO en «y» 6,54 + ZOOM SECO en «no» 6,92. «no tiene por qué» en el acento | ROBOTO ExtraBold · 1 renglón · REVELA · GRANDE | verde #22C55E en «no tiene por qué» · sin eventuales | `tono_planos` 2,36→3,20, suave, en «zumbido» | subs chicos en serif fina que se perdían en la almohada → sans gruesa GRANDE, con `qa_contraste_render` verde también en el tramo en blanco y negro |
| ad6 «Te está costando caro» 10,2 s | **PANTALLA DIVIDIDA** de 0 a ≈4,60: a-roll ARRIBA con la cabeza centrada en su mitad, b-roll ABAJO que cambia en cada consecuencia. **B1** 0→1,66 «mal humor»: IMPACTO, mano que golpea la mesa o papel que se arruga, sin cara. **B2** 1,66→2,48 «el sueño»: dormitorio de noche, reloj a las 3:00. **B3** 2,48→4,60 «nadie te entiende»: dos personas en un sillón, una de espaldas a la otra, sin caras de frente. Costura en degradé. 1.er cuadro: split con la mano golpeando la mesa | eventuales EN LA COSTURA, una altura, con el sub oculto en cada uno: «MAL HUMOR» 1,08→1,66 · «SUEÑO» 2,24→2,70 · «NADIE TE / ENTIENDE» 3,08→4,60 · B-ROLL FULL 3D DIGITAL de onda roja que sale del oído 4,62→6,60 (OTRO clip que el NEW24 de la V1) · eventual «MUY CARO» 6,70→7,80 · ZOOM SECO en «y tiene arreglo» 7,86 y vuelve SECO a 1,0 en «aunque» 9,06 · cierra en a-roll, sin b-roll final | REDHAT Bold · 1 renglón · REVELA SECO · CHICO | rojo #FF2D2D en «CARO» (el único rojo) · eventuales MONTSERRAT APRETADA ExtraBold | `tinnitus_en_clip.py` 4,62→6,60 en «pitido» 4,80. NO `sonido_broll` (lo pone en el 1.er clip) | la peor (4,0), «médico hablando a cámara palabra por palabra» → split desde el cuadro 0 y las consecuencias en imágenes |

## Control en COLUMNA (hecho antes de lanzar)
- **Arranques:** croma · ráfaga de b-roll full · a-roll + eventual · insert de comentario · insert de imágenes · split. Son 6 distintos.
  - Quedan afuera «a-roll + cartel» y «texto hook»: el texto hook era la V1 de ad6, la peor.
  - Ninguno repite el formato de la V1 de su pieza, salvo ad2 (b-roll full). Ahí cambia el cómo: ráfaga de 3 planos + silencio + tono, contra 1 clip.
- **1.er cuadro:** médico delante de un pastizal · manos con llaves · médico + texto amarillo grande · médico + card arriba · médico + foto de cama · split con una mano golpeando. Son 6 distintos.
- **Acentos:** naranja, celeste, amarillo, violeta, verde y rojo. Son 6 distintos y hay un solo rojo.
- **Tamaño de sub:** CHICO en ad1, ad4 y ad6; GRANDE en ad2, ad3 y ad5.
- **Modos de sub:** 2 renglones en ad1 y ad4 · 1 renglón en ad2, ad5 y ad6 · palabra en ad3 (POP, GRANDE).
- **Letras:**
  - Sin karaoke ni k-bold, sin ANTON en nada, sin serif.
  - Interletrado 0 en todas.
  - Letras de sub, 6 distintas: Poppins · Inter · Gotham · Montserrat · Roboto · RedHat.
  - Eventuales, 5 distintas, ninguna igual al sub de su video: Bebas · Fjalla · Passion One · Inter · Apretada.
- **Recursos especiales, cada uno 1 vez:**
  - RÁFAGA en ad2;
  - BLANCO Y NEGRO en ad5, como cita sin eventual.
  - Sin desenfoque, sin texto detrás/delante y sin íconos tachados: ya los usaron H60, H61-V2 y H63-V1.
- **Tono (A1):** ad1 3,06 · ad2 ≈2,30 · ad3 0,42 · ad4 1,00 · ad5 2,36 · ad6 4,80. Ninguno con `sonido_broll` (todos `tinnitus: false`).
  - ⚠ 24-10 12:0x: en las 6 va **`tinnitus_en_clip.py … T0 T1 --db 18`**, no `tono_planos` como dice la tabla.
  - `tono_planos` no escribe `_sonido_broll.json`, y `hook_mas_cuerpo` armaría el completo SIN el tono.
- **Problema antes de 3 s (H1):** ad1 grillos de fondo desde 0 + «HARTO» 1,48 · ad2 «SILENCIO» + tono ≈2,0 · ad3 texto a 0 · ad4 card a 0 · ad5 oído 2,36 · ad6 «MAL HUMOR» 1,08.
- **Inserts del oído:** 2, de tipos distintos (ad2 ilustración de corte; ad5 otro tipo).
- **Cards de comentario:** 2 (ad4 arranque, ad1 final), reales primero y distintas.

## Orden de editores (≤3 a la vez; croma y split NO juntos)
- **Tanda 1:** ad1 (croma, tiene matte), ad2 y ad3.
- **Tanda 2:** ad4, ad5 y ad6 (split).
- `quien_frena.py` verde antes de cada lanzamiento.
