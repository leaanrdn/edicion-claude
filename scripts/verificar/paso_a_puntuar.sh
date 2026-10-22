#!/bin/bash
# Re-analiza el OCR cacheado (sin repetir OCR), fusiona con el piloto y puntua. PYTHONUTF8=1.
# Uso: bash scripts/verificar/paso_a_puntuar.sh   (desde la raiz del proyecto)
export PYTHONUTF8=1
V=analisis/verdad-referencias
PY=.venv-voz/Scripts/python.exe
for i in 1 2 3 4 5 6 7; do
  $PY scripts/verificar/texto_en_video.py referencias/verdad/R68-jj$i.mp4 --planos $V/_piloto-gemini/R68-jj$i.json \
      --cache $V/_paso-A/_ocr/jj$i.json --out $V/_paso-A/_txt/jj$i.json > /dev/null
  $PY scripts/verificar/fusionar_ocr.py $V/_piloto-gemini/R68-jj$i.json $V/_paso-A/_txt/jj$i.json $V/_paso-A/R68-jj$i.json
done
$PY scripts/verificar/sistema_vs_auditoria.py --carpetas $V/_paso-A $V --json $V/_paso-A/_puntaje.json | grep -E "^(overlays|sub_|metrica)"
for i in 1 2 3 4 5 6 7; do
  $PY -c "
import json
d=json.load(open('$V/_paso-A/_txt/jj$i.json',encoding='utf8'));s=d['subtitulo']
print($i,s.get('y_centro'),s.get('altura_fija'),s.get('frac_en_sitio'),s.get('n_carteles'),'ov',len(d['overlays']),'img',len(d['texto_de_imagen']))
for o in d['overlays']: print('    OV',o['t0'],o['t1'],o['tipo'],o['texto'][:35])"
done
