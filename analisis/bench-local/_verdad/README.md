BENCH LOCAL - generador de las VERDADES SINTÉTICAS exactas (14-10). Todo con semilla fija: se puede regenerar idéntico.

PYTHONUTF8=1 .venv-voz/Scripts/python.exe scripts/analisis/bench_verdad.py [B1 B2 B4 B5 B6 B7] [--forzar]

Salida: analisis/bench-local/_verdad/<etapa>/ (imágenes/video/audio + verdad.json) y _verdad/README.md.
  B1 zoom      12 cuadros reales del banco de b-roll × escalas 1,00/1,05/1,10/1,20 (ffmpeg crop+scale desde el centro) -> 48 filas
  B2 dirección 12 cuadros × paneo de 1 s con recorte móvil (izq/der/arriba/abajo) + control quieto -> 60 filas (mp4 + 1.er/último cuadro)
  B4 texto     cartel de la casa (texto_pantalla.render, Poppins Bold, estilos reales) sobre cuadros: 16 textos y 8 emojis (código conocido)
  B5 formas    flechas y círculos dibujados con caja EXACTA + cuadros sin forma (control)
  B6 recorte   PNG del producto (alfa por umbral de fondo liso) pegado sobre cuadros -> máscara exacta
  B7 audio     clips generados de una tanda en disco (R75 ad1/ad2: job.json takes[].g = texto del guión) -> wav 16 kHz + texto
Los cuadros base salen de BANCO CLIPS MENTRA LABS (b-roll generado: sin subtítulos ni texto quemado), vertical 9:16, a 540×960.
