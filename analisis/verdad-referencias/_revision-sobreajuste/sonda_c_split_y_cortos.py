"""Sonda C (revision de sobreajuste, CPU, SOLO LECTURA de R68):
 (1) SPLIT: movimiento de cada plano split de la verdad medido sobre el CUADRO ENTERO (como hace medir_planos) contra el medido
     SOLO en la mitad del b-roll (caja = la mitad que no es el a-roll).
 (2) PLANOS CORTOS: movimiento_plano() sobre sub-tramos de largo L (0,3 .. 1,2 s) tomados del INICIO de planos reales de video,
     para ver a partir de que largo deja de ser fiable (escala de la actividad con < 7 cuadros).
Uso: .venv-voz/Scripts/python.exe <este archivo> <video> <json_verdad> <json_eventos_E> <modo: split|cortos> [t0:t1 ...]
Sin rutas dentro.
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
import eventos_video as ev  # noqa: E402


def main(argv):
    video, verdad, evj, modo = argv[:4]
    v = json.loads(Path(verdad).read_text(encoding="utf-8"))
    E = json.loads(Path(evj).read_text(encoding="utf-8"))
    banda = E["eventos"].get("banda_subtitulo_filas")
    fps, u8 = ev.decodificar(video)
    if modo == "split":
        for p in v["planos"]:
            if p["composicion"] not in ("split_h", "split_v"):
                continue
            c = p["costura"] or 0.5
            # el a-roll es la mitad de ARRIBA en los split_h de R68 (la costura cae sobre el subtitulo): b-roll = debajo
            caja = [0, c, 1, 1] if p["composicion"] == "split_h" else [c, 0, 1, 1]
            todo = ev.movimiento_plano(u8, fps, p["t0"], p["t1"], banda=banda)
            mitad = ev.movimiento_plano(u8, fps, p["t0"], p["t1"], caja=caja, banda=banda)
            arriba = ev.movimiento_plano(u8, fps, p["t0"], p["t1"], caja=[0, 0, 1, c] if p["composicion"] == "split_h" else [0, 0, c, 1], banda=banda)
            print(f"{p['t0']:7.2f}-{p['t1']:7.2f} {p['composicion']} medio_verdad={p['medio']} tipo={p['tipo_imagen']} | "
                  f"CUADRO ENTERO {todo['movimiento']} act={todo.get('act_10fps')} dif={todo.get('dif_principio_fin')} | "
                  f"SOLO B-ROLL {mitad['movimiento']} act={mitad.get('act_10fps')} dif={mitad.get('dif_principio_fin')} | "
                  f"MITAD A-ROLL {arriba['movimiento']} act={arriba.get('act_10fps')}")
    else:
        for tr in argv[4:]:
            a, b = map(float, tr.split(":"))
            for L in (0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1.2, b - a):
                if L > b - a + 1e-6:
                    continue
                r = ev.movimiento_plano(u8, fps, a, a + L)
                print(f"base {a}-{b}  sub-plano {a}-{a + L:.2f} (L={L:.2f}) -> {r['movimiento']} act={r.get('act_10fps')} dif={r.get('dif_principio_fin')} "
                      f"n={r.get('n_cuadros')} {r.get('motivo', '')}")


if __name__ == "__main__":
    main(sys.argv[1:])
