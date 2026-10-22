#!/bin/bash
# Corrida EN FRÍO de una tanda (verificación final 03-10). Uso: bash _run.sh R71 [--sin-musica]
export PYTHONUTF8=1 HF_HUB_OFFLINE=1 GPU_LOCK_VERBOSE=1
cd /c/Users/user/Downloads/EdicionClaude
T=$1; shift
D=analisis/verdad-referencias/_final-03-10/$T
mkdir -p $D
date +%s > $D/_t0.txt
.venv-voz/Scripts/python.exe scripts/verificar/analizar_referencias.py C:/Users/user/Downloads/$T --sin-gemini --rehacer "$@" > $D/_stdout.log 2>&1
echo rc=$? >> $D/_stdout.log
date +%s > $D/_t1.txt
rm -rf $D/_analisis
cp -r /c/Users/user/Downloads/$T/_referencias/_analisis $D/_analisis
echo FIN >> $D/_stdout.log
