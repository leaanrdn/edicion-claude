#!/bin/bash
FC="C:/Users/user/Downloads/FINAL CLAUDE"
COMP="$FC/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad1-completo.mp4"
HOOK="$FC/FOUNDER-H68-R1-REVERTIR-V2/FOUNDER-H68-R1-REVERTIR-ad1.mp4"
CUE="$FC/FOUNDER-CUERPO-H68-DD-ad1.mp4"
SRC="C:/Users/user/Downloads/FOUNDER/FOUNDER-CUERPO-H68-DD/ad1/edit/final_flecha_sello.mp4"
OFF=8.2667
echo "== SSIM comp vs cuerpo FINAL CLAUDE (ventana 1 s) y vs fuente final_flecha_sello"
for t in 1 6 12 20 30 38 42 46 52 55 56; do
  c=$(awk -v t=$t -v o=$OFF 'BEGIN{printf "%.4f", t+o}')
  a=$(ffmpeg -nostats -v info -ss $c -t 0.8 -i "$COMP" -ss $t -t 0.8 -i "$CUE" -lavfi "[0:v]scale=540:960,setpts=PTS-STARTPTS[a];[1:v]scale=540:960,setpts=PTS-STARTPTS[b];[a][b]ssim" -f null - 2>&1 | grep -o "All:[0-9.]*" | tail -1)
  b=$(ffmpeg -nostats -v info -ss $c -t 0.8 -i "$COMP" -ss $t -t 0.8 -i "$SRC" -lavfi "[0:v]scale=540:960,setpts=PTS-STARTPTS[a];[1:v]scale=540:960,setpts=PTS-STARTPTS[b];[a][b]ssim" -f null - 2>&1 | grep -o "All:[0-9.]*" | tail -1)
  echo "cuerpo t=$t comp_t=$c  FC: $a  SRC: $b"
done
echo "== SSIM comp vs hook"
for t in 0.5 2 4 6 7.5; do
  a=$(ffmpeg -nostats -v info -ss $t -t 0.6 -i "$COMP" -ss $t -t 0.6 -i "$HOOK" -lavfi "[0:v]scale=540:960,setpts=PTS-STARTPTS[a];[1:v]scale=540:960,setpts=PTS-STARTPTS[b];[a][b]ssim" -f null - 2>&1 | grep -o "All:[0-9.]*" | tail -1)
  echo "hook t=$t  $a"
done
