cd /c/Users/user/Downloads/EdicionClaude
export PYTHONUTF8=1
for d in capas-H4-D F4 LEJO-F4 SUSC-F3 capas-GOTAS-F1 capas-H4-N; do
  echo "=== $d $(date +%T)"
  .venv-matanyone/env/Scripts/python scripts/verificar/comparar_rvm_matanyone.py analisis/_comparar-rvm/$d/tramo.mp4 --rapido --reusar --out analisis/_comparar-rvm/$d > analisis/_comparar-rvm/$d/_log_sesion3.txt 2>&1
  tail -25 analisis/_comparar-rvm/$d/_log_sesion3.txt
done
echo FIN
