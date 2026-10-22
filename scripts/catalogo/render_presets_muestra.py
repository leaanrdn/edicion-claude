"""render_presets_muestra.py — catálogo de recursos (13-10): cada DESTACADO (presets_texto) quemado con subs.py REAL sobre
el tramo base.mp4 (R70/ad2 23.27-26.27 s). Frame con la animación ya asentada. Imprime los textos del .ass activos en ese t
(verificación determinista, sin mirar la imagen).
Uso: python render_presets_muestra.py [NOMBRE ...]   (sin args = todos)
"""
import json, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_subs_muestra as R

# nombre -> (spec del preset, t del frame)
D, H = "ese", "el"   # tramo 0.78-1.5 s ("ese zumbido en el"); el «oído» del timeline R70 viene roto
SPECS = {
    "PREGUNTA": ({"preset": "hook_pregunta_apilada", "desde": "ese", "hasta": "el", "acento": "dorado"}, 1.45),
    "REPITEN": ({"preset": "todos_repiten", "desde": D, "hasta": H, "acento": "dorado"}, 1.45),
    "KEYWORD": ({"preset": "keyword_dos_niveles", "desde": D, "hasta": H, "textos": ["ese", "ZUMBIDO"], "acento": "dorado"}, 1.45),
    "ATRIBUTO": ({"preset": "atributos", "desde": D, "hasta": H, "acento": "dorado"}, 1.45),
    "FANTASMA": ({"preset": "palabra_fantasma", "desde": D, "hasta": H, "fantasma": True, "acento": "dorado"}, 1.45),
    "CIFRA": ({"preset": "cifra_cruza_cortes", "desde": D, "hasta": H, "textos": ["+30", "DÍAS"], "acento": "dorado"}, 1.45),
    "ESCALONADO": ({"preset": "dos_carteles_escalonados", "desde": D, "hasta": H, "textos": ["ese zumbido", "en el"], "acento": "dorado"}, 1.45),
    "ITEMS": ({"preset": "enumeracion_items", "desde": D, "hasta": H, "textos": ["ZUMBIDO", "OÍDO"], "acento": "dorado"}, 1.45),
    "ESCALERA": ({"preset": "nombre_producto", "desde": D, "hasta": H, "textos": ["ese", "zumbido"], "acento": "dorado"}, 1.45),
    "CORO": ({"preset": "coro_acumulado", "desde": D, "hasta": H, "acento": "dorado"}, 1.45),
    "APILADA": ({"preset": "lista_apilada", "desde": D, "hasta": H, "textos": ["ZUMBIDO", "OÍDO"], "acento": "dorado"}, 1.45),
}


def _seg(x):
    h, m, sec = x.split(':'); return int(h) * 3600 + int(m) * 60 + float(sec)


def activos(ass, t):
    out = []
    for ln in ass.read_text(encoding='utf-8').splitlines():
        if not ln.startswith('Dialogue:'):
            continue
        c = ln.split(',', 8)
        if c[3] == 'Sub' or not (_seg(c[1]) <= t < _seg(c[2])):
            continue
        out.append(re.sub(r'\{[^}]*\}', '', c[8]).strip())
    return [x for x in dict.fromkeys(out) if x]


def main():
    nombres = sys.argv[1:] or list(SPECS)
    for n in nombres:
        spec, t = SPECS[n]
        d = R.preparar("P_" + n, {"presets": [spec]})
        r = subprocess.run([sys.executable, str(R.SUBS), str(d / "job.json")], capture_output=True, text=True, encoding="utf-8", errors="replace")
        if not (d / "final.mp4").exists():
            print("ERROR", n, (r.stdout + r.stderr)[-600:]); continue
        p = d / "f.png"; R.frame(d / "final.mp4", t, p)
        Image.open(p).convert("RGB").resize((540, 960), Image.LANCZOS).save(R.ROOT / "img" / "destacados" / f"{n}.jpg", quality=85)
        print("OK", n, "t=", t, "textos:", activos(d / "master.ass", t))


if __name__ == "__main__":
    main()
