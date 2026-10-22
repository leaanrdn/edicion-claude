cd /c/Users/user/Downloads/EdicionClaude
export PYTHONUTF8=1
for d in F4 H4D LEJO-F4 SUSC-F3 capas-H4-D capas-GOTAS-F1; do
  echo "=== $d $(date +%T)"
  .venv-matanyone/env/Scripts/python scripts/verificar/comparar_rvm_matanyone.py analisis/_comparar-rvm/$d/tramo.mp4 --rapido --reusar --out analisis/_comparar-rvm/$d 2>&1 | tail -22
done
echo FIN
