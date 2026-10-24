"""g12: transcribe el nuestro.mp4 de cada muestra (Whisper medium, palabras) -> fabricado/_work/g12/<N>.json
y imprime las ultimas palabras + duracion. Uso: python g12_trans.py [NOMBRE ...]"""
import sys, json, subprocess
from pathlib import Path
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude')
import transcribir as T
FAB = Path('C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado')
OUT = FAB / '_work' / 'g12'; OUT.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding='utf-8')
m = T.cargar_modelo()
nombres = sys.argv[1:] or sorted(d.name for d in FAB.iterdir() if (d / 'par.json').exists())
for n in nombres:
    p = FAB / n / 'nuestro.mp4'
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)],
                               capture_output=True, text=True).stdout)
    txt, w, av = T.transcribir(str(p), m)
    (OUT / f'{n}.json').write_text(json.dumps({'dur': dur, 'texto': txt, 'words': w}, ensure_ascii=False), encoding='utf-8')
    print(f'{n} dur={dur:.2f} :: {txt}')
    print('   ult:', [(x['text'], x['start'], x['end']) for x in w[-3:]])
