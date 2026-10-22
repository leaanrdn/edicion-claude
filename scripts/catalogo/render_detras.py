"""render_detras.py — catálogo (13-10): DETRÁS (presets_inserts texto_detras_sujeto) sobre el tramo base. Fase antes_subs
(texto detrás de la persona sobre av_nosubs) y después subs.py normal; frame a 1.3 s -> img/destacados/DETRAS.jpg"""
import subprocess, sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_subs_muestra as R

d = R.preparar("P_DETRAS", {"presets_inserts": [{"preset": "texto_detras_sujeto", "desde": "ese", "hasta": "el",
                                                  "texto": "ZUMBIDO", "color": "dorado"}]})
PI = Path(r"C:\Users\user\Downloads\EdicionClaude\scripts\presets\presets_inserts.py")
VOZ = r"C:\Program Files\Python312\python.exe"   # rembg: .venv-voz muere con cudnn (IMPREVISTOS 04-10); Python312 anda
r = subprocess.run([VOZ, str(PI), str(d), "--fase", "antes_subs"], capture_output=True, text=True, encoding="utf-8", errors="replace")
print((r.stdout + r.stderr)[-700:])
r = subprocess.run([sys.executable, str(R.SUBS), str(d / "job.json")], capture_output=True, text=True, encoding="utf-8", errors="replace")
if not (d / "final.mp4").exists():
    print("ERROR", (r.stdout + r.stderr)[-500:]); sys.exit(1)
p = d / "f.png"; R.frame(d / "final.mp4", 1.2, p)
Image.open(p).convert("RGB").resize((540, 960), Image.LANCZOS).save(R.ROOT / "img" / "destacados" / "DETRAS.jpg", quality=85)
print("OK DETRAS")
