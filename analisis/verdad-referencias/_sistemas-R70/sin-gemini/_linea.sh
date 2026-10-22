export PYTHONUTF8=1 HF_HUB_OFFLINE=1
cd /c/Users/user/Downloads/EdicionClaude
D=analisis/verdad-referencias/_sistemas-R70/sin-gemini
mkdir -p $D/linea-de-tiempo
for g in G1 G2 G3 G4 G5 G6; do
  .venv-voz/Scripts/python.exe scripts/verificar/linea_de_tiempo.py --json $D/_analisis/$g.json --transcript C:/Users/user/Downloads/R70/_referencias/edit/transcripts/$g.json --out $D/linea-de-tiempo
done
