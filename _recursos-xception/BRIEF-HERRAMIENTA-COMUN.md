# Brief común — agentes HERRAMIENTA de la integración XCEPTION «edicion» (17-11)

Leandro guardó 41 videos con recursos visuales de edición (arranques, textos dinámicos/eventuales, subs, stickers,
inserts, zooms). Ya están analizados y catalogados. Tu paquete integra UNO de esos recursos al sistema local de
edición `C:\Users\user\Downloads\EdicionClaude` (el motor + `~/.claude/skills/edicion-aroll/`).

## Leé primero (en este orden, sólo lo necesario)
1. Tu paquete en `_recursos-xception/CATALOGO-Y-PLAN.md` § D.2 (buscá `#### <tu P>`): qué cubre, el EJEMPLO a copiar,
   los defaults MEDIDOS, cómo se pide, el TEST y la MUESTRA. Es tu especificación.
2. Las técnicas que cubre, en § A del mismo archivo (códigos D01, A07, I05…) y, si te hace falta ver la referencia,
   las fichas `_recursos-xception/edicion/fichas/<NN>_*.md` (curvas medidas a 30 fps) y los recortes
   `_recursos-xception/edicion/recortes/<NN>_<k>_*.png` (mirá sólo los que nombra tu paquete).
3. `_recursos-xception/INVENTARIO-SISTEMA.md` § de lo que tocás (qué existe hoy y dónde).
4. `reglas/SISTEMA-Y-PROTOCOLO.md` § «HERRAMIENTA: restar · alinear · demostrar» y, si tocás texto,
   `reglas/SUBS-CARTELES-OVERLAYS.md` § «REFORMA DE DEFINICIÓN … (17-11)» (al final del archivo).

## Reglas duras
- **RESTAR**: antes de escribir, buscá si ya existe (grep en `scripts/`, `texto_pantalla.py`, la skill). Extendé lo
  existente; un bug → causa raíz en la función compartida, nombrando a sus consumidores.
- **ALINEAR**: copiá la forma del ejemplo más cercano y NOMBRALO en el docstring («forma copiada de X»). Nunca una
  2.ª convención (flags, JSON, nombres). Curvas de entrada: una sola tabla, `scripts/comun/decisiones/entradas.json`
  (la crea P1; los demás la LEEN, no copian números).
- **DEMOSTRAR**: escribí PRIMERO el test (`scripts/verificar/test_<algo>.py`, estilo de los `test_*.py` existentes,
  p. ej. `test_zonas.py`), corrélo y mostrá que FALLA; después el cambio; después que PASA. Sin repro = opinión.
- **Default OFF / byte-igual**: sin la clave o flag nuevo, la salida (ASS, MP4, JSON) es idéntica byte a byte a la de
  hoy. Si tocás un archivo existente, el test incluye ese caso golden.
- **Archivos**: tocá SÓLO los de tu paquete (tabla § D.1). NO toques `editar.py`, `prellenar_edicion.py`,
  `reglas/*.md`, `CLAUDE.md`, `RECURSOS-EDICION.md`, `scripts/_RECETAS.md` ni archivos de otro paquete: el
  cableado y el registro los hace el coordinador al final. Otros agentes trabajan en paralelo en el mismo árbol.
- **Sin commits** (no hay que commitear). Antes de editar un archivo existente, copialo a
  `<carpeta>/_viejos/<nombre>.antes-xc-1711.py` (convención de la casa).
- Python: `python -P` (nunca `-I`). Temporales en `%TEMP%`, nunca sueltos en el repo. Windows/Git Bash.
- Archivos que ya existen pueden tener CRLF: leé/escribí preservando el fin de línea que tenía (`newline=""`).
- Nada de API de Gemini/Vertex. Datos de marca (cifras, nombres) sólo de `/marcas`: no inventar.
- Reglas de composición vigentes: nada de zona segura (bordes 0 y 1920), texto nunca tapa la cara, eventual SIN caja,
  sin LUZ, nunca achicar el a-roll (`aroll_escala`). Si tu recurso las roza, decilo en el informe.

## MUESTRA
Generá la MUESTRA de tu paquete en `C:\Users\user\Downloads\MUESTRA-XC-<P>-<qué>.png|mp4` (tira de cuadros o clip
corto). Material de prueba: un a-roll real de Mentra ya entregado, por ejemplo `C:\Users\user\Downloads\FINAL CLAUDE\`
o los `adN/` de `Downloads/H77*` (sólo LEER; nunca escribir dentro de una pieza entregada — copiá a `%TEMP%`).
Mirá la muestra vos antes de darla por buena (Read de la imagen).

## Informe final (corto, ≤ 25 líneas)
1. Archivos creados/tocados (con ruta) y el ejemplo copiado.
2. Test: comando, salida ANTES (falla) y DESPUÉS (pasa), golden byte-igual.
3. Cómo se pide (flag CLI y la clave de `_edicion.json[adN]` que propone para el cableado).
4. MUESTRA: ruta.
5. Lo que quedó afuera o roza una regla.
