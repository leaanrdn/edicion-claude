"""Sonda I (revision de sobreajuste, CPU): aisla el efecto del FUNDIDO LENTO de un cartel de la banda del subtitulo. Corre la pasada 1 de
eventos_video (escalones -> eventos -> overlays_sin_corte) con la banda del subtitulo FIJADA (la del a-roll de base) y SIN OCR.
Uso: .venv-voz/Scripts/python.exe <este archivo> <banda_r0> <banda_r1> <clip1.mp4> [<clip2.mp4> ...]
Sin rutas dentro.
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
import eventos_video as ev  # noqa: E402


def main(argv):
    banda = (int(argv[0]), int(argv[1]))
    for f in argv[2:]:
        fps, u8 = ev.decodificar(f)
        prof = ev.perfil_desde(u8, fps)
        r = ev.tv.detectar(None, ev.tv.NORMAL, prof)
        M, S = ev.caracteristicas_bloque(u8)
        F, sm, ss = ev.mapa_escalones(M, S, fps)
        E = ev.seguir(ev.grupos_por_cuadro(F), fps)
        cuts = ev.unir_cortes(r["cortes"], [e["t"] for e in E if e["corte"]])
        ovs, cand = ev.overlays_sin_corte(E, M, S, fps, cuts, banda)
        print(Path(f).name, "cortes", cuts, "->", [(o["tipo"], o["t0"], o["t1"]) for o in ovs] or "NADA",
              "| candidatos", [(c["t_ini"], c["t_fin"], c["kind"], c["step"], c["nmax"]) for c in cand], flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
