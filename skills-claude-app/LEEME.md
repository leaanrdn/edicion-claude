# Skills de GUIONADO para Claude normal

Cinco skills portátiles con todo lo que es **escribir** una pieza de Mentra. Están pensadas para
**Claude en claude.ai o la app de escritorio**, donde no hay acceso a los scripts del estudio: cada
regla que acá vivía en un `qa_*.py` está reescrita como **criterio verificable a mano**.

## Las cinco, y en qué orden se llaman solas

| Skill | Qué contesta |
|---|---|
| **mentra-marca** | los hechos: activos, dosis, promesa, léxico prohibido, público, ángulos vivos y muertos |
| **mentra-guion** | el arco de 6 bloques, los 4 pilares, el largo, el ritmo interno, el CTA |
| **mentra-hook** | las tres patas, la regla de los 3 segundos, las familias, las construcciones virales |
| **mentra-bloques** | el guión convertido en prompts de avatar: formato, `Corte`, ACCENT, dualcast, el cartel |
| **mentra-renovacion** | la tanda entera: insumos, matriz, checkpoint con el cliente, los 6 controles |

`mentra-marca` es la base — las otras cuatro la dan por leída. Si sólo se sube una, que sea ésa.

## Cómo subirlas

En **claude.ai** → *Settings* → *Capabilities* → *Skills* → *Upload skill*, y se sube **un .zip por
skill**. Los cinco .zip están en esta misma carpeta.

En la **app de escritorio** el camino es el mismo menú de ajustes.

## Qué NO viene en estas skills

Todo lo que necesita los scripts o los archivos del estudio, porque en Claude normal no existen:

- los gates automáticos (`qa_reno.py`, `qa_tanda.py`, `qa_cruzado.py`) — sus reglas sí están, como
  checklist
- el generador de bloques (`armar_bloques.py`) — el formato exacto está, para escribirlos a mano
- todo el pipeline de **edición** (build, subs, encuadre-activo, b-roll, PDF)
- los corpus vivos: el banco de b-roll, el registro de formatos, el tablero de métricas

O sea: **acá está el guionado, no la producción.** Para editar y para correr los controles hay que
seguir usando Claude Code sobre la carpeta del estudio.

## Cuándo hay que actualizarlas

Cuando cambie un **hecho** (un activo, la dosis, un precio) o una **regla dura de copy**. Esas dos
cosas viven en `mentra-marca` y `mentra-guion`. El resto es método y se mueve poco.
