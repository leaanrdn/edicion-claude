export PYTHONUTF8=1 HF_HUB_OFFLINE=1
cd /c/Users/user/Downloads/EdicionClaude
D=analisis/verdad-referencias/_sistemas-R71/limites
for g in G7 G8 G9 G10 G11 G12; do
 for m in conf amp; do
  a=""; [ $m = amp ] && a="--amplio"
  s=$(date +%s)
  .venv-voz/Scripts/python.exe scripts/verificar/limites_plano.py C:/Users/user/Downloads/R71/_referencias/$g.mp4 $a --out $D/$g-$m.json > $D/$g-$m.log 2>&1
  echo "$g $m $(( $(date +%s)-s ))s rc=$?" >> $D/_tiempos.txt
 done
done
echo FIN >> $D/_tiempos.txt
export PYTHONUTF8=1 HF_HUB_OFFLINE=1
D=analisis/verdad-referencias/_sistemas-R71/sin-gemini
date +%s > $D/_t0.txt
.venv-voz/Scripts/python.exe scripts/verificar/analizar_referencias.py C:/Users/user/Downloads/R71 --sin-gemini > $D/_stdout.log 2>&1
echo rc=$? >> $D/_stdout.log
date +%s > $D/_t1.txt
mkdir -p $D/linea-de-tiempo
for g in G7 G8 G9 G10 G11 G12; do
  .venv-voz/Scripts/python.exe scripts/verificar/linea_de_tiempo.py --json $D/_analisis/$g.json --transcript C:/Users/user/Downloads/R71/_referencias/edit/transcripts/$g.json --out $D/linea-de-tiempo >> $D/_linea.log 2>&1
done
echo FIN >> $D/_linea.log
