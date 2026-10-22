#!/bin/bash
# Validación de las reglas R1/R2/R4 de limites_plano (03-10): R68 (limites_eval) + sondas limites,cortes. CPU.
export PYTHONUTF8=1 HF_HUB_OFFLINE=1
cd /c/Users/user/Downloads/EdicionClaude
D=analisis/verdad-referencias/_final-03-10/_limites
mkdir -p $D
.venv-voz/Scripts/python.exe scripts/verificar/limites_eval.py analisis/verdad-referencias/_limites/_cache analisis/verdad-referencias > $D/limites_eval_R68.txt 2>&1
echo rc=$? >> $D/limites_eval_R68.txt
.venv-voz/Scripts/python.exe scripts/verificar/sondas_sinteticas.py --grupos limites,cortes > $D/sondas.txt 2>&1
echo rc=$? >> $D/sondas.txt
echo FIN > $D/_fin.txt
