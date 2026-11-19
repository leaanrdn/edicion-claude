# Por qué la edición de H77 costó ~3× (diagnóstico 18-11)

Pedido de Leandro (18-11): «antes una renovada llevaba entre 13 y 20 M, incluso con agentes; ver cuándo costaba eso y qué se empezó a hacer mal».

Fuente: los `*-costo-edicion.md` de esta carpeta (los escribe `costo_edicion_tanda.py --cerrar`) + medición por disparo de turno con `costo_disparos.py` (scratchpad del chat 617181ca).

## Los números

Las «13-20 M» coinciden con el **eq de la edición de una tanda entera** (H63 16,1 · H64 11,2 · H65 12,4 · H73 10,5 · H74 18,5). También coinciden con los **M crudos por pieza** en negrita del reporte (12,9 · 14,8 · 18,7). H77: **eq 43,4 M · 48,0 M por pieza**.

| tanda | fecha | total crudo | eq | agentes (crudo · n · pasos) | coordinador (crudo · sesiones · pasos) |
|---|---|---|---|---|---|
| H64 | 25-10 | 77,4 | 11,2 | 34,9 · 6 · 376 | 42,6 · 2 · 197 |
| H65 | 25-10 | 89,0 | 12,4 | 46,9 · 6 · 439 | 42,0 · 2 · 191 |
| H69-R3 | 01-11 | 79,5 | 11,3 | 48,1 · 6 · 480 | 31,5 · 1 · 217 |
| H73 | 11-11 | 72,1 | 10,5 | 32,7 · 5 · 299 | 39,4 · 1 · 250 |
| H74 | 12-11 | 112,5 | 18,5 | 30,2 · 6 · 300 | 82,3 · 3 · 532 |
| **H77** | 15→18-11 | **288,1** | **43,4** | **91,2 · 16 · 874** | **192,8 · 11 · 1330** |
| picos anteriores: R74 (12-10) | | 335,8 | 60,3 | 102,6 · 15 · 1087 | 233,2 · 13 · 1392 |
| H67-R1 / H68-R1 (28-10) | | 251 / 314 | 44 / 55 | 148 · 17 / 147 · 13 | 66 · 3 / 66 · 2 (+ verificación 38 / 101) |
| H70 (10-11) | | 295,4 | 46,7 | 52,3 · 9 · 427 | 243,1 · 3 · 1634 |

## Qué NO cambió
- **Cada editor cuesta lo mismo que antes:** 91,2 M / 16 = 5,7 M por agente; en H64, 34,9 / 6 = 5,8.
- **El contexto por paso del coordinador no subió:** el promedio es 105-153 k ahora, contra 209-223 k en H64.
- **El Stop hook de links es el 1 %** (60 pasos y 10,9 M en 15 sesiones). No es la causa.

## Qué SÍ cambió (las 4 causas)
1. **Se editó cada pieza 2-3 veces.** Hubo 16 agentes para 6 piezas: la V1 (15-11), la V2 que pidió el cliente (b-roll + ×1,06), dos V3 por errores (voz de hombre en ad6, «respondimos así» en ad3) y un editor que quedó huérfano al cerrarse un chat. La V2 era trabajo nuevo; las V3 son rehechos.
2. **El coordinador dio ~7 veces más pasos** (1330 contra ~200) y se llevó 2/3 del total. Contra H64, por rubro:
   - OTRO (medir a mano: ffmpeg, python -c, tiras): 15 → 84 M.
   - PIPELINE (el coordinador corriendo editar.py): 0,7 → 16,7 M.
   - TEXTO: 6,7 → 34 M.
   - LEER_DOC: 11 → 34 M.

   El coordinador hace trabajo de editor.
3. **Sesiones gigantes mezcladas.** cce9d78b (banco de tomas UGC + coordinar H77) tuvo 1573 pasos y 242 M. 2d6bdebc (H74, Flow + edición) tuvo 1752 pasos y 270 M. Es la misma firma que H70 (Flow por Claude in Chrome desde el 10-11) y que R74. La regla del 18-11 (sesión corta, candados.py) ya apunta a esto.
4. **Despertadas por notificaciones:** el 24 % de los pasos del coordinador son avisos de agentes o tareas en segundo plano, y cada aviso se paga con el contexto entero. Además, las 10 sesiones chicas de H77 (los chats 1-8) costaron 3-14 M cada una, sólo en reorientarse con el piso de ~74 k.

## Patrón
- **Tanda barata:** ≤ 9 agentes (~1 por pieza) y un coordinador de ≤ 270 pasos en 1-3 sesiones.
- **Pico:** re-edición (V2/V3), coordinador con > 1000 pasos, o coordinación mezclada con Flow o herramientas.

No es una suba gradual: son picos que vuelven cada vez que se da alguna de esas condiciones.

## Arreglos propuestos (por palanca)
1. **Coordinador sin manos.** Un hook en la sesión principal (no en los agentes) que bloquee `editar.py`, ffmpeg y ffprobe, y que mande al brief o a un script. Hoy el hook de «medición a mano» sólo avisa.
2. **Tira de bordes como script del motor, corrida por el cierre** (`tira_bordes` del chat 7). Así ni el coordinador ni el editor la hacen a mano, y se ataca la causa de las V3 por bordes.
3. **Rehechos:** los gates que habrían frenado las V3 antes de entregar: la voz/género contra la ficha, y audio ↔ sub (la lección ad3).
4. **Alarma en vivo en `costo_edicion_tanda`:** agentes por pieza > 1,5 o coordinador > 300 pasos → aviso durante la tanda, no al cierre. También separar las pasadas V1/V2 en el reporte.
5. **Esperas:** una sola espera por agente; nada de loops de RAM ni tareas en segundo plano que despierten al coordinador.
6. **Piso:** apagar en claude.ai los 9 plugins sincronizados (sales, finance, marketing, data, design, engineering, product-management, productivity, pdf-viewer).

Ojo con la unidad: el «≈ 3,7 % semanal» que se informó al cerrar H77 estaba mal. El 1 % calibrado es en EQ_MODELO, y la edición fue 68,3 M EQ_MODELO, o sea ≈ 5,8 %. La renovada completa fue 6,9 % (`H77-costo-total.md`).
