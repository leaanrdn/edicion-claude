#!/bin/bash
# FOUNDER R2-LEJO: re-pega ad3 ad5 ad6 ad7 ad8 con hook SOLO VOZ; copia a FINAL CLAUDE sólo si todo salió 0.
cd /c/Users/user/Downloads/FOUNDER/FOUNDER-R2-LEJO || exit 1
export PYTHONUTF8=1
E=/c/Users/user/Downloads/EdicionClaude
F="/c/Users/user/Downloads/FINAL CLAUDE"
run() { # pieza pad luz_costura cuts...
  a=$1; pad=$2; luz=$3; shift 3
  echo "=== $a $(date +%H:%M)"
  df -h /c | tail -1 | awk '{print "libre",$4}'
  python $E/scripts/componer/pegar_hook_solovoz.py . $a --pad $pad --cuts "$*" --antes "$F/FOUNDER-R2-LEJO-$a.mp4" > _logs/solovoz_$a.log 2>&1
  rc=$?
  grep -a "^\[\|^!!" _logs/solovoz_$a.log
  if [ $rc -eq 0 ]; then
    if python $E/scripts/verificar/cuadro_intruso.py $a/_pegado/final_fx.mp4 --luz $luz 2>&1 | tail -1; then
      cp $a/_pegado/final_fx.mp4 "$F/FOUNDER-R2-LEJO-$a.mp4" && echo "COPIADO $a"
    fi
  else
    echo "FALLO $a rc=$rc"
  fi
}
run ad3 0.1 15.5 15.5
run ad5 0.0667 17.2667 6.55 17.2667
run ad6 0.1 17.633 7.15 17.633
run ad7 0.0333 17.7 7.89 17.7
run ad8 0 9.2 7.156 9.205
