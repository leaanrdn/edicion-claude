# {T} en Flow · lo propio de la tanda ({FECHA})

> Armado por `scripts/flow/brief_tanda_flow.py` desde el doc de producción. Las tablas salen del doc (que las saca
> del spec): **no se editan a mano**. Si algo está mal, se corrige el spec (`avatar`, `avatares`, `adjuntar` del
> b-roll) y se rearma el doc. Lo que no está en el spec va abajo, en «Lo que agrega el coordinador».

Las reglas comunes están en `scripts/flow/BRIEF-FLOW-COMUN.md`. Esto agrega lo de {T} y, donde lo pisa, lo dice.

- `<T>` = `{T}` · `<DOC>` = `{DOC}` · carpeta `{CARPETA}` · pieza adN = cN del doc.
- Proyecto «Mentra Labs» de siempre. Ahí ya están los avatares sueltos y `productoMentra.png`: no se sube nada.

## Nombres
- **Madre:** `{T}c<N> <Nombre> MADRE` · **derivada:** `{T}c<N> <Nombre>` (el nombre de la imagen en el doc, sin
  tildes ni «de/en/la…»). **B-roll y clips mudos:** `{T}c<N> B<K>` (los clips mudos «01 · 02 · 03» son B1 · B2 · B3).
- Cada video de b-roll (×2) lleva Iniciar = `{T}c<N> B<K>`, su imagen ya renombrada.
- «nada» = sólo texto: sacá con ✕ lo que quedó en el composer. «copia de X» = §2 del PROCEDIMIENTO (derivada).

{TABLAS}

## Por qué cada adjunto (Leandro 11-11)
- Madre de a-roll = avatar + gotero visible (excepciones aprobadas: pizarra faceless → nada; bocas en macro → sólo
  su avatar).
- ■ misma persona en **otro** lugar que el a-roll → la foto del **avatar**; en el **mismo** lugar → la **madre**, que
  por eso va antes. Producto en cuadro → `productoMentra.png`. Manos, objetos o 3D → nada.

## Orden en cada pestaña
1. Imágenes primero, en tanda larga: las madres de tus piezas, después las imágenes de b-roll. Las que adjuntan
   «la imagen …» van después de esa imagen.
2. Después los videos, según `cupos_flow.py {T} ver <pN>`: a-roll ×3 y videos de b-roll ×2 (Lite LP; modelo que cobra ×1 · 29-11, `scripts/flow/FLOW-RAPIDO.md` §5). Sin cupo, volvé a
   imágenes si te quedan.
3. Prioridad: **la primera pieza de tu lista completa antes que la segunda** (editar a medida que baja).

## Descargas (las hace cada pestaña con lo SUYO)
- Cuándo: cuando no tenés cupo ni imágenes pendientes, y al final.
- Destino: `{CARPETA}_flow/bajadas-<ddmm>/aroll/ad<N>-b<K>-<j>.mp4` y `…/broll/ad<N>-B<K>.mp4`. El método está en
  PROCEDIMIENTO §4.
- Qué falta: `python -P scripts/flow/vigilar_bajadas.py {T} --doc {DOC}{X1} --estado` (mirá sólo tus piezas).
- Sólo bajás tarjetas de tus piezas, identificadas con certeza. Si dudás, no la bajes y anotalo.

## Lo que agrega el coordinador (no está en el spec)
- Pestañas: qué piezas hace cada una y en qué orden.
- Criterio de cada pieza (qué mirar al elegir la imagen y el video).
- Endcard y cualquier paso propio de la tanda.
