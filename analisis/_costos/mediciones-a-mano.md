# Mediciones a mano — 2026-10-02..2026-10-09

_Generado 2026-10-09 por `scripts/analisis/mediciones_a_mano.py`. Mediciones a mano 2026-10-02..2026-10-09: 3590 (601 coordinador, 2989 agentes), 1889 patrones, ≈756.6 M de contexto releído._

«M» = millones de tokens de contexto releídos en el paso de la medición (no el costo del comando). ⭐ = repetida y sin script que la cubra.

| # | veces | sesiones | coord/ag | M | patrón | QUÉ HACER |
|---|---|---|---|---|---|---|
| 1 | 130 | 13 | 15/115 | 21.44 | `cat <ruta.json>` | usar `pieza_info.py <T> <p> json <archivo>` (vista compacta de cualquier json de la pieza/edit/tanda) en vez de `cat`/`head` |
| 2 | 124 | 14 | 18/106 | 29.36 | `tail -<n> <ruta.log>` | usar `pieza_info.py <T> <p> log [parte]` (lista + líneas marcadas + cola del log de `<tanda>/_logs/`) en vez de `tail`/`cat` de .log |
| 3 | 84 | 8 | 0/84 | 19.62 | `ffprobe -v error -show_entries format=duration -of csv=p=<n> "/<ruta> <ruta.mp4>"` | duraciones de la pieza: `pieza_info.py <T> <p> media`; UN archivo: `pieza_info.py <T> <p> probe <archivo> [lufs]` |
| 4 | 72 | 8 | 12/60 | 20.9 | `tail -<n> /<ruta.log>` | usar `pieza_info.py <T> <p> log [parte]` (lista + líneas marcadas + cola del log de `<tanda>/_logs/`) en vez de `tail`/`cat` de .log |
| 5 | 66 | 15 | 7/59 | 12.41 | `head -c <n> <ruta.json>` | usar `pieza_info.py <T> <p> json <archivo>` (vista compacta de cualquier json de la pieza/edit/tanda) en vez de `cat`/`head` |
| 6 | 57 | 9 | 4/53 | 11.39 | `ffprobe -v error -show_entries format=duration -of csv=p=<n> <ruta.mp4>` | duraciones de la pieza: `pieza_info.py <T> <p> media`; UN archivo: `pieza_info.py <T> <p> probe <archivo> [lufs]` |
| 7 | 45 | 11 | 3/42 | 9.06 | `ffprobe -v error -show_entries format=duration -of csv=p=<n> "<ruta> <ruta.mp4>"` | duraciones de la pieza: `pieza_info.py <T> <p> media`; UN archivo: `pieza_info.py <T> <p> probe <archivo> [lufs]` |
| 8 | 39 | 9 | 3/36 | 13.32 | `cat <ruta.log>` | usar `pieza_info.py <T> <p> log [parte]` (lista + líneas marcadas + cola del log de `<tanda>/_logs/`) en vez de `tail`/`cat` de .log |
| 9 | 38 | 6 | 0/38 | 4.52 | `cat <ruta:split.json>` | usar `pieza_info.py <T> <p> config` (config RESUELTA + job/storyboard/split/compose) |
| 10 | 33 | 7 | 1/32 | 6.33 | `cat /<ruta.json>` | usar `pieza_info.py <T> <p> json <archivo>` (vista compacta de cualquier json de la pieza/edit/tanda) en vez de `cat`/`head` |
| 11 | 32 | 6 | 1/31 | 4.15 | `cat <ruta:_INFORME.json>` | usar `pieza_info.py <T> <p> informe` (una línea por campo del `_INFORME.json`) en vez de `cat` |
| 12 | 28 | 1 | 0/28 | 15.22 | `python.exe -c " import sys; sys.path.insert(<n>,'<ruta>') import eventos_video as ev, nump` | ⭐ ⭐ sin script: candidato a flag de `pieza_info.py` (o script nuevo); lo decide el coordinador |
| 13 | 20 | 9 | 5/15 | 3.78 | `cat <ruta.json> <n>>/<ruta>` | usar `pieza_info.py <T> <p> json <archivo>` (vista compacta de cualquier json de la pieza/edit/tanda) en vez de `cat`/`head` |
| 14 | 19 | 5 | 2/17 | 3.37 | `ffprobe -v error -show_entries format=duration -of csv=p=<n> "$f"` | duraciones de la pieza: `pieza_info.py <T> <p> media`; UN archivo: `pieza_info.py <T> <p> probe <archivo> [lufs]` |
| 15 | 19 | 5 | 1/18 | 2.29 | `cat <ruta:compose.json>` | usar `pieza_info.py <T> <p> config` (config RESUELTA + job/storyboard/split/compose) |
| 16 | 15 | 6 | 5/10 | 3.94 | `tail -<n> "<ruta.log>"` | usar `pieza_info.py <T> <p> log [parte]` (lista + líneas marcadas + cola del log de `<tanda>/_logs/`) en vez de `tail`/`cat` de .log |
| 17 | 15 | 2 | 0/15 | 3.51 | `tail -<n> <ruta:compose.log>` | usar `pieza_info.py <T> <p> log [parte]` (lista + líneas marcadas + cola del log de `<tanda>/_logs/`) en vez de `tail`/`cat` de .log |
| 18 | 14 | 1 | 3/11 | 3.52 | `ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of c` | duraciones de la pieza: `pieza_info.py <T> <p> media`; UN archivo: `pieza_info.py <T> <p> probe <archivo> [lufs]` |
| 19 | 14 | 5 | 1/13 | 3.06 | `head -<n> <ruta.log>` | usar `pieza_info.py <T> <p> log [parte]` (lista + líneas marcadas + cola del log de `<tanda>/_logs/`) en vez de `tail`/`cat` de .log |
| 20 | 14 | 1 | 0/14 | 3.06 | `tail -<n> "<ruta:compose.log>"` | usar `pieza_info.py <T> <p> log [parte]` (lista + líneas marcadas + cola del log de `<tanda>/_logs/`) en vez de `tail`/`cat` de .log |
| 21 | 13 | 7 | 4/9 | 2.09 | `cat <ruta:_edicion.json>` | usar `pieza_info.py <T> <p> config` (config RESUELTA + job/storyboard/split/compose) |
| 22 | 13 | 1 | 0/13 | 1.99 | `Get-Content $log` | ⭐ ⭐ sin script: candidato a flag de `pieza_info.py` (o script nuevo); lo decide el coordinador |
| 23 | 12 | 2 | 0/12 | 3.34 | `tail -n <n> /<ruta.log>` | usar `pieza_info.py <T> <p> log [parte]` (lista + líneas marcadas + cola del log de `<tanda>/_logs/`) en vez de `tail`/`cat` de .log |
| 24 | 12 | 7 | 3/9 | 2.83 | `ffprobe -v error -show_entries format=duration -of csv=p=<n> "$F"` | duraciones de la pieza: `pieza_info.py <T> <p> media`; UN archivo: `pieza_info.py <T> <p> probe <archivo> [lufs]` |
| 25 | 12 | 5 | 0/12 | 1.59 | `python -c " import json;d=json.load(open('<ruta:_edicion.json>',encoding='utf8'));print(js` | usar `pieza_info.py <T> <p> config` (config RESUELTA + job/storyboard/split/compose) |
| 26 | 12 | 1 | 1/11 | 1.25 | `cat <ruta:slideshow.json>` | usar `pieza_info.py <T> <p> config` (config RESUELTA + job/storyboard/split/compose) |
| 27 | 11 | 5 | 5/6 | 2.65 | `cat /<ruta.txt>` | usar `pieza_info.py <T> <p> log [parte]` (lista + líneas marcadas + cola del log de `<tanda>/_logs/`) en vez de `tail`/`cat` de .log |
| 28 | 11 | 5 | 1/10 | 2.16 | `tail -c <n> <ruta.log>` | usar `pieza_info.py <T> <p> log [parte]` (lista + líneas marcadas + cola del log de `<tanda>/_logs/`) en vez de `tail`/`cat` de .log |
| 29 | 11 | 6 | 1/10 | 1.7 | `ffprobe -v error -show_entries format=duration -of csv=p=<n> "<ruta.mp4>"` | duraciones de la pieza: `pieza_info.py <T> <p> media`; UN archivo: `pieza_info.py <T> <p> probe <archivo> [lufs]` |
| 30 | 10 | 4 | 0/10 | 1.89 | `tail -<n> <ruta.log> <n>>/<ruta>` | usar `pieza_info.py <T> <p> log [parte]` (lista + líneas marcadas + cola del log de `<tanda>/_logs/`) en vez de `tail`/`cat` de .log |

## Ejemplos literales

1. `cd /c/Users/user/Downloads/FOUNDER/FOUNDER-R4-MADRE/ad6 && ls -la --time-style=+%H:%M "../../../FINAL CLAUDE/FOUNDER-R4-MADRE-ad6.mp4" 2>&1 | awk '{print $6,$7}`
2. `cd /c/Users/user/Downloads/R68 && tail -8 _logs/analizar_referencias.log; ls _referencias/_analisis/_work/ | head -20`
3. `cd /c/Users/user/Downloads/R68/ad1/edit; ffprobe -v error -show_entries format=duration -of csv=p=0 "/c/Users/user/Downloads/FINAL CLAUDE/R68-ad1.mp4"; "/c/Prog`
4. `cd /c/Users/user/Downloads/EdicionClaude/analisis/verdad-referencias/_final-03-10 && cat _cadena.sh; ls _voz _limites | head -20; tail -3 /c/Users/user/Download`
5. `cd /c/Users/user/Downloads && head -c 400 FOUNDER/FOUNDER-R4-MADRE/ad1/edit/zooms.json; echo; cd EdicionClaude && grep -n "def \|CONTROLES\|controles = \|(\"[a-`
6. `cd "/c/Users/user/Downloads/FINAL CLAUDE" && ffprobe -v error -show_entries format=duration -of csv=p=0 FOUNDER-R4-MADRE-ad6.mp4; date -r FOUNDER-R4-MADRE-ad6.m`
7. `PY="/c/Program Files/Python312/python.exe"; PYTHONUTF8=1 "$PY" scripts/estado/tiempos_founder.py FOUNDER/FOUNDER-R4-MADRE --marca "corrección ad1 silueta 1.0 (c`
8. `cd /c/Users/user/Downloads/FOUNDER/FOUNDER-R4-ANG/_logs/ad7_cierre; cat qa_final_video.log; echo ====; cat intentos_repetidos.log`
9. `cd /c/Users/user/Downloads/R68/ad1; for p in "Hand_tilts_bottle_20261002001447.mp4 c1-HOOK-GINKGO.mp4" "Man_adjusts_headphones_listening_20261002001537.mp4 c1-H`
10. `grep -n "ad7" /c/Users/user/Downloads/R68/_SIGUIENTE-SESION.md | cut -c1-400 | head -5; cat /c/Users/user/Downloads/R70/_referencias/_musica.json | head -40; gr`
11. `cd /c/Users/user/Downloads/EdicionClaude; grep -n "fantasma\|detr[aá]s de la cabeza\|dorad" analisis/PRESETS-VIDEOMM.md | head -15; grep -n "dorad\|gold\|DORADO`
12. `export PYTHONUTF8=1 HF_HUB_OFFLINE=1 && .venv-voz/Scripts/python.exe -c " import sys; sys.path.insert(0,'scripts/verificar') import eventos_video as ev, numpy a`
