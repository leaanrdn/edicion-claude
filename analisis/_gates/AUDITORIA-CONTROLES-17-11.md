# Auditoría de herramientas y controles — 17-11

Objetivo (Leandro 17-11): perfeccionar las herramientas para quitar controles innecesarios; menos controles = menos tiempo de edición.

## 1. Las herramientas: 150 tests

| Resultado | Tests | Qué significa |
|---|---|---|
| Pasan | 139 | Hay 135 que pasan de entrada y 4 que pasan al correrlos solos (ver abajo). |
| Fallaron sólo por el disco/la carga | 4 | `test_cola_cero` (OSError 28, sin espacio), `test_congelado_quieto`, `test_texto_sub_propio`, `test_zoom_kf`: corridos de a uno, pasan. |
| Test viejo (la regla cambió, el test no) | 9 | Detalle abajo. La herramienta anda; el test no la mide más. |
| Falla real de la herramienta | 1 | `anclar_broll.py`: un plano que empieza justo en el fin del video queda de 0,00 s en vez de salir, y dispara un falso «mismo clip repetido sin reuso_ref» (`test_split_aroll_fin`, caso 2). |
| Debilidad real (menor) | 1 | `desempacar_aroll.py` deduplica por bytes: en H74 ad4 los clips de la carpeta ya no son iguales byte a byte a los del zip, así que re-desempacar crearía 10 copias `__v3/__v4` (`test_bajadas_a_pieza`). |

Tests viejos:
- `test_apertura_fx` — `zoom_punch` ahora exige `--zoom-kf` y `--punch-en` (el contrato cambió).
- `test_broll_fx` — compara el timeline.json con un build.py viejo. El timeline ganó campos nuevos; video y audio salen idénticos (framemd5).
- `test_post_fx` — el orden de post_fx ahora incluye `overlay_card` (commit del 01-11).
- `test_x2_subs_mvzonas` — el parche que probaba ya está en la skill viva («ORIGINAL debe dar rojo» ya no aplica).
- `test_zonas` — el caché `_cabeza_cuello.json` pasó a v2 el 16-11 y la fixture escribe uno sin «v».
- `test_variedad_tanda` — la regla `arranque_aroll` («como mucho 1 en a-roll») es nueva y las calibraciones H61–H63 no se actualizaron (8 de 9 fallas).
- `test_voz_escondida` — su batería usa entregables FOUNDER-R4 que ya no están en FINAL CLAUDE: 15 de 16 casos no se pueden medir. Hoy el control **no tiene test que funcione**.
- `test_control_gasto` — suma el consumo REAL del día (no está aislado).
- `test_tipeo_mitad` — modelo de tipeo de Flow recalibrado el 15-11 (no es de edición).

Ningún test tocó piezas reales ni dejó cambios en git. Sólo `test_voz_escondida` regenera wav dentro de `scripts/verificar/_bateria_voz` (ignorados por git).

## 2. Cuánto tarda cada control (medido en H77 ad4, sin caché ni reuso)

Pared: etapa av 18 s · etapa texto 35 s · cierre ≈ 52 s. En el cierre, los controles suman 113 s de trabajo repartidos en carriles paralelos.

| Control | Etapa | Cierre | Nota |
|---|---|---|---|
| texto_vs_cara_final | 34 s (texto) | 32 s | El más caro. Corre dos veces y en el cierre es el camino crítico (arranca a los 19,7 s). |
| qa_contraste_render | — | 19 s | |
| qa_final_video | 14 s (av) | 19 s | Whisper medium. |
| sub_un_renglon | 11,5 s (texto) | 9 s | |
| qa_caption_face | 8,6 s (texto) | 7,5 s | Haar, 19-09. Mismo terreno que texto_vs_cara_final. |
| aire_bloques | — | 6 s | |
| voz_escondida | 2,9 s (av) | 5,7 s | |
| cuadro_intruso · qa_cortes · micro_plano · freezedetect | 2–3 s | 1,6–4 s | |
| Los otros 15 | ≤ 1,2 s | ≤ 1 s | Correrlos cuesta ≈ 0. |

**Conclusión:** sacar controles baratos no ahorra tiempo. El tiempo se va en (a) 4 controles pesados y (b) las **vueltas** que fuerzan los rojos, sobre todo los falsos.

## 3. Rojos desde el 06-11 (49 piezas, 8 tandas): causa de fondo y veredicto

| Control | Piezas | Vueltas | Arreglado / aceptado / declarado | Causa de fondo | Veredicto |
|---|---|---|---|---|---|
| aire_bloques | 23 | **210** | 12 / 7 / 5 | «Cabeza larga». El motor (build.py:1152-1212) busca el ataque con 3 detectores y **adopta el más temprano**. El angosto (agregado por la «Y» floja) saca el umbral de su propia ventana y cuenta como voz un clic del cuadro 0, una respiración o el tono de sala. Hay un sonido así en las **11 de 11** costuras finales con cabeza larga (H71–H77). Por eso `start` y `recortar_cabeza --ss` no movían nada: la búsqueda vuelve a caer en el ruido. | ARREGLAR HERRAMIENTA (build.py) |
| subs_vs_guion | 35 | 77 | 34 / 2 / 0 | EXTRA = palabras repetidas en la costura («y cada mes y cada mes»), defecto real del corte. INVISIBLE = Whisper alucina «Mmm». SUSTITUCIÓN = números («3x2» vs «tres por dos»). Además cuenta dos veces la capa KCaja del k-bold. | HERRAMIENTA (build: sacar la repetición en la costura) + ARREGLAR CONTROL (Mmm, números con numeros_es, k-bold) |
| cartel_caracteres · capa_vs_persona · cartel_contraste · cartel_centro_hueco · cartel_lado_aire · cartel_hook_una_altura · interlineado | 10/9/8/11/11/5/2 | **≈190** | 43 arreglados / **20 aceptados en la entrega** | Miden por diferencia de píxeles: fallan con cajas de color (H72 ad7, H71 ad6) y no conocen las excepciones de formato (pizarra arriba, split mitad superior). capa_vs_persona confunde la espiral de la cóclea, papeles del escritorio, un muñeco dibujado. | PASAR A LA HERRAMIENTA: texto_pantalla ya sabe la geometría exacta (`final_txt*.json`); que aplique la regla al ubicar y que el control lea ese sidecar en vez de píxeles |
| texto_vs_cara_final | 24 | 56 | 27 / 1 / 0 | Encuentra cosas reales. | MANTENER; que el cierre **reuse** el resultado de la etapa texto cuando fx no movió ni texto ni cara (−32 s de pared por cierre) |
| qa_contraste_render | 15 | 54 | 13 / 0 / 2 | Real. | MANTENER |
| qa_cortes · coherencia | 4 / 15 | 26 / 27 | reales | | MANTENER |
| cuadro_intruso | 6 | 20 | 9 / 2 | Falsos: efecto de apertura pedido (H73 ad3), sub que cambia 1 cuadro después del corte (H73 ad2), corte con cambio de zoom (H77 ad6). | ARREGLAR CONTROL: leer los efectos declarados en el job |
| bordes_broll | 8 | 20 | 6 / 2 | Falso: misma persona, mismo cuarto (H29 ad5, H70 ad4). | ARREGLAR CONTROL |
| tamano_texto | 6 | 18 | 5 / 0 / **5 declarados** | | PASAR A LA HERRAMIENTA (texto_pantalla elige el tamaño por regla) |
| qa_caption_face | 1 | 2 | — | Duplica a texto_vs_cara_final (Haar, menos preciso); 8 s ×2 por pasada. | QUITAR |
| sub_un_renglon | 1 | 1 | — | Sin test; 9–11 s ×2 por pasada. | PASAR A LA HERRAMIENTA (subs.py mide el ancho con la fuente real) + test, después quitar |
| tramos_minipausa | 10 | 0 | 10 declarados | Aviso que nunca se acciona. | QUITAR |
| qa_final_video | 1 | 1 | 7 atrapadas reales desde el 22-10, ninguna vista por otro control | | MANTENER |
| musica (352 corridas) · aroll_escala (299) · qa_subs_guion (230) · voz_recortada (15) · costura_degrade (0 recientes) | 0 | 0 | — | Nunca dieron rojo; tienen test que pasa; cuestan ≈ 0 s. | MANTENER (quitarlos no ahorra tiempo) |
| interlineado_cartel · ocultar_sub_huerfano · qa_caption_face · sub_un_renglon | — | — | — | **Sin ningún test.** | Test antes de tocar |

## 4. Otro hallazgo

C: tiene **2,77 GB libres** (930 GB usados). Con 4 tests en paralelo llegó a cero; un render de edición con eso también se cae. TEMP sólo ocupa 2,5 GB: el resto son archivos del usuario.
