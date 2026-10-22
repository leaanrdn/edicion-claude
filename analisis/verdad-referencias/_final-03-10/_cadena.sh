#!/bin/bash
# Cadena EN FRÍO, en serie, una tanda por vez (verificación final 03-10, con T nueva: voz aislada + transcribir.py, límites R1/R2/R4,
# T_INICIO 0,25 y placas unidas). Se lanza desacoplada (Start-Process): R69 + R68 pasan las 2 h del run_in_background.
D=/c/Users/user/Downloads/EdicionClaude/analisis/verdad-referencias/_final-03-10
rm -f $D/_cadena.fin
bash $D/_run.sh R71
bash $D/_run.sh R70
bash $D/_run.sh R69
bash $D/_run.sh R68 --sin-musica
echo CADENA_FIN > $D/_cadena.fin
