export PYTHONUTF8=1 HF_HUB_OFFLINE=1
cd /c/Users/user/Downloads/EdicionClaude
D=analisis/verdad-referencias/_sistemas-R70/con-gemini
date +%s > $D/_t0.txt
.venv-voz/Scripts/python.exe scripts/verificar/analizar_referencias.py C:/Users/user/Downloads/R70 > $D/_stdout.log 2>&1
echo rc=$? >> $D/_stdout.log
date +%s > $D/_t1.txt
