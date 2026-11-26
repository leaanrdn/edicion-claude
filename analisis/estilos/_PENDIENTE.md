# PENDIENTE — guardar los estilos de la colección «edicion» de xception (frenado 26-11, Leandro «dejalo para otro momento»)

Hecho: 2 fichas (`xception-vistas-clientes` = CLONES · `xception-silencio-viral` = REMATE SERIF) + `CATALOGO.md`.
Falta: 42 videos → lista con slug y url en `_cola_edicion.json` (6 lotes = `L[k::6]`).

Para retomar (en sesión nueva):
1. Agentes Sonnet con `_BRIEF-AGENTE-ESTILO.md` (ahí está todo: script, ficha, condiciones, fila de catálogo).
2. La medición es `python scripts/verificar/medir_estilo_ref.py "<url>" <slug>` (reusa lo ya medido: ocr_crudo,
   palabras, texto.json). ⚠ Las carpetas `xcep-*` que existen quedaron A MEDIAS (procesos cortados): si falta
   `med/RESUMEN.md`, borrar `med/` entera y re-medir (un `ocr_crudo.json`/`texto.json` cortado no se detecta).
3. ⚠ Que cada agente lance UNA medición por vez (el 26-11 algunos lanzaron sus 7 en paralelo → ~40 procesos
   esperando GPU). Agregarlo al brief si se repite.
4. Al final: juntar las filas en `CATALOGO.md` y los imprevistos en `IMPREVISTOS.md` (el coordinador; no los agentes).
Estimado: 1,5-3 h y ≈ 3 M tokens Sonnet (no medido).
