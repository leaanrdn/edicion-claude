# -*- coding: utf-8 -*-
"""fab_recursos.py — fabrica MUESTRAS de recursos visuales (carteles, textos eventuales, subs, placas, choques A/B)
sobre el a-roll de la casa, con sonido y contraste medido (29-10, HERRAMIENTA «muestras refs carteles»).

Uso (con .venv-voz, que trae cv2 + PIL):
  .venv-voz/Scripts/python.exe scripts/componer/fab_recursos.py --lista [--parte P|A|B]
  .venv-voz/Scripts/python.exe scripts/componer/fab_recursos.py NOMBRE [NOMBRE ...] [--out-dir D] [--preview]
  .venv-voz/Scripts/python.exe scripts/componer/fab_recursos.py --todas [--parte P|A|B] [--saltear-hechas] [--preview]
Opciones: --sin-esperar (no mira la RAM; sólo para pruebas cortas) · --max-espera MIN (30).
Salida: <out-dir>/MUESTRA-FAB-<NOMBRE>.mp4 (AAC) + <out-dir>/_fab_resultados.json (contraste mínimo por texto:
ratio WCAG, umbral 4,5 / 3,0 mayúscula >= 50 px, ok). --preview → copia con MP3 en Downloads/_PREVIEW/ (links del chat).
Las recetas viven en fab_recetas_a.py (P = prioritarias, A = refs v17-v20) y fab_recetas_b.py (B = v21-v23 + imágenes);
el motor (lectura en streaming, sprites, sombra «nube», sub de la casa, marco de selección, vidrio…) en fab_motor.py.
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fab_motor as M  # noqa: E402
import fab_recetas_a  # noqa: E402,F401
try:
    import fab_recetas_b  # noqa: F401
except ImportError:
    pass


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
    ap = argparse.ArgumentParser(description='Muestras fabricadas de recursos visuales sobre el a-roll de la casa')
    ap.add_argument('nombres', nargs='*')
    ap.add_argument('--lista', action='store_true')
    ap.add_argument('--todas', action='store_true')
    ap.add_argument('--parte', choices=['P', 'A', 'B'])
    ap.add_argument('--out-dir', default=str(M.DL / 'MUESTRAS-FAB'))
    ap.add_argument('--preview', action='store_true')
    ap.add_argument('--saltear-hechas', action='store_true')
    ap.add_argument('--sin-esperar', action='store_true')
    ap.add_argument('--max-espera', type=float, default=30)
    ap.add_argument('--probar', action='store_true', help='corre las recetas EN SECO (sin video ni RAM): caza errores')
    a = ap.parse_args()

    recs = [r for r in M.RECETAS.values() if not a.parte or r['parte'] == a.parte]
    if a.lista:
        for r in recs:
            var = ' A/B' if r['variantes'] else ''
            print(f"{r['parte']} · {r['nombre']:<26} {r['base']} {r['t0']:.2f}+{r['dur']:.1f}s{var} · {r['que']}")
        return 0
    nombres = [r['nombre'] for r in recs] if a.todas else a.nombres
    faltan = [n for n in nombres if n not in M.RECETAS]
    if faltan or not nombres:
        print('no conozco:', faltan or '(nada pedido)', '→ --lista')
        return 2
    if a.probar:
        import traceback
        malas = 0
        for n in nombres:
            try:
                print(f'OK    {n:<26} {M.probar(n)} ms/cuadro', flush=True)
            except Exception:
                malas += 1
                print(f'ERROR {n}\n' + ''.join(traceback.format_exc().splitlines(True)[-4:]), flush=True)
        return 1 if malas else 0
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    res_path = out / '_fab_resultados.json'
    try:
        res = json.loads(res_path.read_text(encoding='utf-8'))
    except Exception:
        res = {}
    for n in nombres:
        destino = out / M.nombre_archivo(n)
        if a.saltear_hechas and destino.exists():
            continue
        if not a.sin_esperar and not M.esperar_ram(a.max_espera, log=lambda s: print(s, flush=True)):
            res[n] = dict(nombre=n, estado='sin render: RAM alta')
            res_path.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
            return 3
        try:
            r = M.fabricar(n, out, log=lambda s: print(s, flush=True))
            r['estado'] = 'ok'
        except Exception as e:  # una receta rota no frena las demás
            r = dict(nombre=n, estado=f'ERROR: {e!r}'[:400])
            print(n, r['estado'], flush=True)
        res[n] = r
        res_path.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
        if a.preview and r['estado'] == 'ok':
            subprocess.run([M.PY_SISTEMA, str(M.RAIZ / 'scripts' / 'comun' / 'preview_con_sonido.py'), r['archivo']],
                           creationflags=M.NOWIN, capture_output=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
