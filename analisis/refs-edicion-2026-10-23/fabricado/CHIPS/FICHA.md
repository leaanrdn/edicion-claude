# CHIPS (réplica fiel v11) — capas en ESPEC.md

## Recursos independientes (se usan solos o juntos)
- **CHIPS** · 3 tarjetas cuadradas blancas 192×192 con ícono a color en fila bajo el sub (fantasma→sólido 5-6 cuadros, escala 0,88→1, escalonadas 0,14/+0,37/+0,40 s) que se quedan hasta el final · cuando se enumeran 3 cosas dichas («estas tres razones»). Sirven con cualquier sub. (En RECURSOS-EDICION: «CHIP» figura como no existente.)
- **TEXTO EVENTUAL EN CONJUNTO (sub de 1-2 palabras)** · Inter ExtraBold blanca, 1.er bloque REVELA con desenfoque 5 cuadros, el resto SECO; un solo renglón por encuadre · frase corta de enumeración. ⚠ choca con: sub de la casa (animación según el modo).
- **PUNCH-IN** · zoom ×1,085 en ~10 cuadros ease-out que queda · al empezar la frase de la lista. Solo.
- **VIÑETA INFERIOR** · oscurecimiento del tercio inferior (alfa máx 0,72 estimado) · para dar contraste a chips/sub. Solo.
- **Qué es**: sub de 1 renglón (Inter ExtraBold blanca, 1-2 palabras por bloque) + 3 chips cuadrados blancos con ícono a color en fila bajo el sub.
- **Cuándo**: «estas son tres razones…» (clip E, «tres» a 4,76 s).
- **Dónde** (lienzo 1080): sub y=1180; chips 192×192, gap 36, centros x = 312 / 540 / 768 (=540∓228), y=1327; solape con cabeza 0 px², con sub 0 px².
- **Tiempos**: chip 1 a −2 cuadros de «tres» (0,893 s del tramo), los otros +0,33 s; fantasma→sólido 5 cuadros, escala 0,9→1; quedan hasta el final.
- **Letra**: Inter 800 interletra −3 %, blanco, sombra; px medido contra «estas tres»=330 px (`px_sub` en medidas.json).
- **Cómo se hizo**: `_scripts/replica_placas.py CHIPS` (íconos `icono_color`, dibujados a 4×).
- **Regla/gate**: réplica, no casa: íconos a color (varios acentos) y sub sin la posición estándar. Sólo «oído» sale del guión; gota y luna son ilustrativos.
- **Costo**: 7 s CPU.
- **Diferencia con la ref**: íconos propios en vez de emojis; sin viñeta oscura ni zoom del a-roll.

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Sub «oído» sin coma. Script `g12_g3.py CHIPS`.
