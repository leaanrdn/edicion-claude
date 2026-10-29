# Brief — 7 referencias + 5 imágenes: CARTELES, ARRANQUES, INSERTS y TEXTOS (29-10-2026)

Pedido de Leandro (verbatim): «analizar y adquirir: las imagenes son carteles simples estáticos (en la segunda imagen,
hay 2 o 3 reducidos inserts legibles sobre el texto. en la ultima imagen, es el texto estatico + insert grande abajo,
detrás de cabeza). aqui mas referencias de carteles dinámicos (es decir, con aperturas/animaciones), arranques, estilos
de edición (uso de inserts: relacion con el espacio, frecuencia de uso, cuando se usa, relacion con el guion.
subtitulos y/o textos eventuales: relacion con el espacio, frecuencia de uso, cuando se usa, relacion con el guion).
entre todas las cosas que sabes, tambien tener en cuenta uso del espacio y proporciones porfavor.» · «los carteles no
importa si el estilo de carteles no coincide con Mentra, son estilos de carteles estandar en las redes sociales» ·
«analisis con opus 5.5 max».

## BASE = el brief del 23-10
`analisis/refs-edicion-2026-10-23/_BRIEF.md`: material (TIMELINE, hojas, tiras, recortes de tipografía), los 5 EJES
medidos, el VOCABULARIO de la casa y el formato de `vNN.md`. TODO vale igual, con estas diferencias:

1. **Carpeta** `R = analisis/refs-carteles-2026-10-29/`. Videos v17-v23 (tabla en `R/refs.json`). Rutas de TIMELINE,
   hojas y el comando TIRA de esta carpeta: `R/_MEDICION.md`. Tus informes: `R/vNN.md`.
2. **FOCO** (además de lo del 23-10), en este orden:
   a. **CARTELES estáticos y DINÁMICOS** — cada uno con su FICHA DE FABRICACIÓN medida en lienzo 1080x1920: ancho del
      renglón más largo (% del ancho) · alto de mayúscula (px) · relación de tamaños entre renglones (p. ej.
      1 : 0,72 : 0,45) · interlineado (px y % del alto de letra) · interletra · alineación · caja (color hex, alfa,
      radio, padding en px y relativo al alto de letra) · sombra/contorno (grosor, difusión, color) · color de cada
      palabra · centro x,y y distancia a pelo / mentón / borde · APERTURA (tipo, curva, cuadros a 30 fps, orden de
      entrada de renglones/palabras, salida) · cuánto dura · qué palabra lo dispara.
   b. **ARRANQUES 0-3 s** con `analisis/refs-edicion-2026-10-23/arranques/_CHECKLIST-ARRANQUE.md`: cuadro 0, qué
      entra y cuándo (cuadros), cuántos estímulos, qué promete.
   c. **INSERTS**: ESPACIO (tamaño en % del cuadro, dónde vs cabeza, si tapa sub/cartel, delante o DETRÁS de la
      persona) · FRECUENCIA (cuántos por minuto, intervalo medio y mínimo, % del tiempo con insert) · CUÁNDO (qué tipo
      de frase: ejemplo, cifra, objeto nombrado, prueba, CTA…) · GUIÓN (literal / metáfora / prueba; palabra que lo
      dispara y cuadros de adelanto o atraso).
   d. **SUBTÍTULOS y TEXTOS EVENTUALES**: los mismos 4 (espacio · frecuencia: eventuales por minuto y % del tiempo con
      sub / con eventual / sin texto · cuándo · guión).
   e. **PROPORCIONES y USO DEL ESPACIO** del cuadro entero: por tramo, qué ocupa cada zona (ARRIBA / CABEZA / ABAJO /
      LADO), escala de la persona (alto de cabeza en px y % del cuadro), cuántas zonas de lectura a la vez, aire entre
      elementos (px), pilas (cartel → cabeza → sub → insert).
3. **Estilo y color: NO evalúes si encaja con Mentra** (Leandro 29-10: son estilos estándar de redes). Se registra
   FIEL (familia, hex aproximado, caja) para poder copiarlo tal cual. Sí se marcan los choques de ESTRUCTURA con las
   reglas de la casa (zona de lectura, sub vs cabeza, eventual con caja, tope de b-roll, etc.) en `## Choques con la
   casa` de cada `vNN.md`. No se asienta nada.
4. **ADQUIRIR** — al final de cada `vNN.md`, `## Para adquirir`, por recurso candidato: nombre corto propuesto
   (MAYÚSCULAS, 1-2 palabras, como en `Downloads/RECURSOS-EDICION.md`) · ¿ya lo tenemos? (buscar en
   `Downloads/RECURSOS-EDICION.md`, `scripts/_RECETAS-MANUAL.md` § Menú de TIPOS de cartel (a-j, 29-10, muestras
   `Downloads/MUESTRA-CARTELES-TIPOS-ARRIBA.png` y `-ABAJO.png`) y `analisis/refs-edicion-2026-10-23/fabricado/_INVENTARIO.md`)
   → si sí, ¿EN QUÉ SE DIFERENCIA? · ficha de fabricación (link a sus medidas) · con qué sale (`texto_pantalla.py`
   y qué flags / Remotion / herramienta nueva) · cuadro de referencia (vNN t=…) para la muestra.
5. **Imágenes** (sólo el agente que las tenga): `R/imagenes/i1-i5.png` + `R/imagenes/MEDIDAS.md` (si una sale de un
   video, dice cuál y en qué t: analizala ahí, con su apertura). Escribí `R/imagenes/IMAGENES.md` con la ficha 2a +
   «Para adquirir» por imagen. Notas de Leandro: i2 = 2-3 inserts REDUCIDOS y legibles SOBRE el texto; i5 = texto
   estático + insert grande abajo, DETRÁS de la cabeza.
6. Videos que ENSEÑAN (v18 títulos llamativos · v19 efectos de sonido · v23 Claude edita · los que sea): el método en
   pasos y cómo lo haríamos nosotros (qué herramienta nuestra).
7. Sólo TUS videos; escribí cada `vNN.md` apenas termines ESE (si te cortan, lo hecho queda). Al final
   `R/_PAR-<tus ids>.md` (≤ 40 renglones): «¿en qué se diferencian?» entre tus videos y contra los 16 del 23-10 que
   se parezcan (sus informes: `analisis/refs-edicion-2026-10-23/vNN.md`).
8. ⛔ Leandro 29-10: «lo que ya sabes que es confiable no lo verificas con opus». Las medidas del TIMELINE (tiempos
   de palabras, cortes «seguros», cajas y alto de texto del OCR, cabeza/mentón de YOLO, duraciones) se USAN tal cual:
   no se re-miden ni se confirman mirando. Esto PISA el «confirmá con los ojos» y el «miralas TODAS» del brief del
   23-10. Mirás (hojas, tiras, recortes) SÓLO: (1) lo que ningún script mide: apertura y curva de un cartel/eventual,
   familia tipográfica (recortes), qué muestra un insert y por qué, detrás de la cabeza, estilo; (2) lo que el 23-10
   marcó poco confiable: OCR que junta/parte palabras o lee UI/capturas, «zona vs cabeza» en split/pip/b-roll con
   gente, zoom ORB con texto animado o movimiento, cortes «dudosos». Tope ~8 tiras por video. Sin Gemini. Lo que no
   viste → «no confirmado».
9. Devolvé ≤ 12 renglones: archivos escritos · 3 hallazgos más fuertes · candidatos a adquirir (nuevos / ya tenemos
   con diferencia) · choques con la casa.
10. ⛔ Leandro 29-10 15:2x: «análisis FRAME POR FRAME». La medición local va CADA CUADRO (OCR y zoom `--paso 1`; entradas
   y salidas en n.º de cuadro; `vNN/aperturas.json` si existe). Cada apertura y salida de CARTEL, TEXTO EVENTUAL e
   INSERT se describe CUADRO A CUADRO (c1: …, c2: …, hasta que asienta), con los números de `aperturas.json` y, sólo
   para lo que el número no dice (tipo de movimiento, curva, desenfoque, máscara), la tira a 30 fps sobre esa entrada.
   Para esas entradas no hay tope de tiras; el sub corriente sigue con 3 ejemplos.
