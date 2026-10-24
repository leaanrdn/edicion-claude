# CAPITULO (réplica fiel v11) — capas en ESPEC.md

## Recursos independientes (se usan solos o juntos)
- **PLACA DE CAPÍTULO** · placa blanca a pantalla completa con «1. Título» en UN renglón negro centrado (Inter 800), que se achica ×1,19→1,0 en 0,93 s y corta seco · cambio de bloque / sección numerada. Solo, sin fundido ni split.
- **FUNDIDO A BLANCO** · velo blanco de 3 cuadros, más fuerte abajo, que entra a la placa · transición a la placa o a otro formato. ⚠ choca con: «nunca luz» (es el recurso de la ref; excepción por réplica).
- **FORMATO SPLIT (panel arriba + a-roll abajo)** · panel oscuro arriba (0-740) con imagen y a-roll a escala 1,0 debajo, corte seco · después de la placa, para mostrar el producto/captura. Se usa solo.
- **SUB INTER 800** · sub blanco 1 renglón sobre el pelo, seco · tramo normal de a-roll. Independiente de la placa.
- **Qué es**: fundido a blanco (10 cuadros) → placa blanca con «1. Tratamiento» en UN renglón negro centrado → corte seco; en el a-roll, sub v11.
- **Cuándo**: cambio de bloque: «Por eso el tratamiento completo son 3 meses» (clip B, 10,54 s). El clip no trae frase de capítulo; es la más cercana y el nombre sale de lo dicho.
- **Dónde** (lienzo 1080): placa pantalla completa, texto centrado en (540, 960), ancho 63 %; sub a-roll y=1180.
- **Tiempos** (tramo 9,6-13,2 s): fundido 0,60→0,93 s; placa 0,93→1,83 s (0,90 s); corte seco. La voz sigue bajo la placa (como la ref). Sub apagado durante fundido y placa.
- **Letra**: Inter 800, interletra −4 %, #0B0B0B (placa); sub Inter 800 −3 % blanco (px por «estas tres»=330 px).
- **Cómo se hizo**: `_scripts/replica_placas.py CAPITULO`.
- **Regla/gate**: el fundido a blanco choca con «nunca luz»: es el recurso (como en la ref).
- **Costo**: 8 s CPU.
- **Diferencia con la ref**: nombre y ancho (63 %, como la placa larga de la ref) distintos; vuelve al a-roll, no a un split.

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Sub sin «.» («zumbido», «son 3 meses»). Blanco de la placa: el mp4 salía (251,253,250) verdoso por BT.601 sin etiquetar; ahora BT.709 etiquetado -> (253,255,255) al decodificar (ref 255,255,255). Script `g12_placas.py CAPITULO`.
