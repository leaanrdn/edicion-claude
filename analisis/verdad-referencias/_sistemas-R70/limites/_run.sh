export PYTHONUTF8=1 HF_HUB_OFFLINE=1
cd /c/Users/user/Downloads/EdicionClaude
D=analisis/verdad-referencias/_sistemas-R70/limites
for g in G1 G2 G3 G4 G5 G6; do
 for m in conf amp; do
  a=""; [ $m = amp ] && a="--amplio"
  s=$(date +%s)
  .venv-voz/Scripts/python.exe scripts/verificar/limites_plano.py C:/Users/user/Downloads/R70/_referencias/$g.mp4 $a --out $D/$g-$m.json > $D/$g-$m.log 2>&1
  echo "$g $m $(( $(date +%s)-s ))s rc=$?" >> $D/_tiempos.txt
 done
done
echo FIN >> $D/_tiempos.txt
