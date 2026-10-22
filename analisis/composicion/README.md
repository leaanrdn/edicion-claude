# Composición + b-roll de las referencias — R64 y R65 (2026-09-23)

Un archivo por pieza, cada uno hecho por un subagente con `analisis/_PROMPT-analisis-referencia.md`
(medición numérica por zonas + máx. 2 imágenes). **Esto manda sobre las tablas de b-roll de
`R64-R65-BROLL-Y-ENCUADRE.md` §2**, que se contaron con el método viejo y fallan seguido (c3, c4,
c7 de R64 y c2, c4, c5 de R65 tenían conteos o formato mal).

| pieza | ref | estado | lo más importante |
|---|---|---|---|
| [R64-c1](R64-c1.md) | tinn1 | entregada | faltan **9 de 13 b-roll** (incl. los 2 de producto) · lámina en INGLÉS |
| R64-c2 | tinn4 | ✅ compuesta 2026-09-23 (`marco_pip.py`) | ~~faltan las **2 PIP** (hook bordó 0–6,75 · hombre toda la pieza) + 2 carteles + marco de madera — tabla en `R64-R65-BROLL-Y-ENCUADRE.md` §R64·c2~~ |
| [R64-c3](R64-c3.md) | tinn5 | ✅ compuesta 2026-09-23 (`matte_pip.py` + `marco_pip.py` sin marco) | PIP recortado desde 11,8 s · 28 b-roll · 3 luces como la ref |
| [R64-c4](R64-c4.md) | tinn6 | sin clips | b-roll puro, **19 planos** (no 24), ~17 cortes/min |
| [R64-c5](R64-c5.md) | tinn2 | ✅ entregada completa (2026-09-23, 56,7 s) | cartel del hook + destape de la bandeja en el hook + escena de uso (`r53-USO1_gotero-boca-cerrada_2`) + cartel de CTA · 0 luces como tinn2 |
| [R64-c6](R64-c6.md) | tinn3 | ✅ compuesta 2026-09-23 (`marco_pip.py` + `zona_default` = split) | split y=1188 · 28 planos · 1 luz en 51,3 · card 2x1 |
| [R64-c7](R64-c7.md) | tinn7 | sin clips | b-roll puro, ~23 planos, ~25 cortes/min · el doc estaba **corrido un tramo** |
| [R65-c1](R65-c1.md) | vid1 | sin clips | b-roll SÓLO en 0–38 s, con **recuadros flotantes** |
| [R65-c2](R65-c2.md) | vid2 | sin clips | formato **LLAMADA** (al teléfono, sin mirar a cámara), 13 b-roll + placa |
| [R65-c3](R65-c3.md) | vid3 | sin clips | cartel amarillo en el hook · 2 inserts de la **misma doctora** (generar) |
| [R65-c4](R65-c4.md) | vid4 | sin clips | **~20 b-roll** (no 6), cartel + recuadro 1:1 en el hook |
| [R65-c5](R65-c5.md) | vid5 | sin clips | **9 b-roll** (no 0), 4 de la **misma doctora** (generar) · card CTA |
| [R65-c6](R65-c6.md) | vid6 | sin clips | hook compuesto (PIP de otra persona + cartel) · cuerpo **0 cortes** |
| [R65-c7](R65-c7.md) | vid7 | sin clips | hook de 5 planos + 216 s fijos · escena 2 en B/N |

📐 **¿La lámina/pizarra de fondo se detalla o va mínima?** → [LAMINAS-cuando-se-detalla.md](LAMINAS-cuando-se-detalla.md) (7 referencias medidas, criterio de 5 señales).

## Lo que se repite — DECIDIDO por Leandro (2026-09-23: *«crealo por si acaso, pero al editar sigue con el estilo predeterminado/estándar nuestro»* + *«sí a todo el resto»*)
1. **Subtítulo en CAJA blanca** (9 de 14 refs) → creado el estilo **`caja`**, pero **NO se usa al editar**: va el estándar (`montserrat2` / el declarado en la tanda).
2. **Karaoke con CAJA de color por palabra** → creados **`4`** (roja) y **`5`** (naranja). Mismo criterio: existen, no se usan por default.
3. **Carteles de hook largos** (17–30 palabras) → **se comprimen a ≤5 palabras**.
4. **Cards de CTA / placas de cierre** en casi todas: se traducen (sin dominio, sin precio, ≤1 dato de oferta).
5. **Planos de la MISMA autoridad** (microscopio, paciente, B/N): hay que GENERARLOS con el avatar de la pieza (`medico/ugc` tiene 0 libres y otra cara contradice a quien habla).
6. **PIP de otra persona** (R64-c2 hombre, R65-c6 mujer) → **SÍ, como reacción MUDA y declarada** en la sección de la pieza.
7. **Noche / exterior / competencia** en b-roll de casi todas → reemplazos (de día, interior, frasco Mentra).
