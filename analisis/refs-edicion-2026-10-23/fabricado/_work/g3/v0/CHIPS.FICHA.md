# CHIPS (réplica fiel v11) — capas en ESPEC.md
- **Qué es**: sub de 1 renglón (Inter ExtraBold blanca, 1-2 palabras por bloque) + 3 chips cuadrados blancos con ícono a color en fila bajo el sub.
- **Cuándo**: «estas son tres razones…» (clip E, «tres» a 4,76 s).
- **Dónde** (lienzo 1080): sub y=1180; chips 192×192, gap 36, centros x = 312 / 540 / 768 (=540∓228), y=1327; solape con cabeza 0 px², con sub 0 px².
- **Tiempos**: chip 1 a −2 cuadros de «tres» (0,893 s del tramo), los otros +0,33 s; fantasma→sólido 5 cuadros, escala 0,9→1; quedan hasta el final.
- **Letra**: Inter 800 interletra −3 %, blanco, sombra; px medido contra «estas tres»=330 px (`px_sub` en medidas.json).
- **Cómo se hizo**: `_scripts/replica_placas.py CHIPS` (íconos `icono_color`, dibujados a 4×).
- **Regla/gate**: réplica, no casa: íconos a color (varios acentos) y sub sin la posición estándar. Sólo «oído» sale del guión; gota y luna son ilustrativos.
- **Costo**: 7 s CPU.
- **Diferencia con la ref**: íconos propios en vez de emojis; sin viñeta oscura ni zoom del a-roll.
