# -*- coding: utf-8 -*-
"""test_cartel_viejo_sin_cartel.py — 15-11 (H77 ad1/ad4, Leandro «si la ref no tiene cartel, no le pones cartel»).
Una pieza a la que se le SACA el cartel (`"cartel": []`) tenía un `edit/final_txt.mp4` de la corrida anterior CON cartel;
`fx` lo tomaba porque existía y se entregó con el cartel quemado aunque el agente reportó «sin cartel».
(1) `editar.cmds_pieza("cartel")` sin cartel ni rótulos aparta final_txt*.mp4 / final_rot_*.mp4 viejos (en seco sólo avisa)
(2) `editar.cmds_pieza("fx")` en seco parte de final.mp4 si la pieza no declara cartel ni rótulos, aunque final_txt.mp4 exista
(3) con cartel declarado, fx sigue partiendo de final_txt.mp4 (no se rompe el caso normal).
Todo en un temporal (ninguna tanda real).
Uso: PYTHONIOENCODING=utf-8 python scripts/verificar/test_cartel_viejo_sin_cartel.py   (exit 0 = todo pasa)
Copia la forma de test_sub_encima_cartel.py (callar + chk + temporal)."""
import io
import json
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts"))
import editar  # noqa: E402

RES = []


def chk(n, ok, d=""):
    RES.append((n, "PASA" if ok else "FALLA", d))


def callar(fn, *a, **k):
    buf = io.StringIO()
    with redirect_stdout(buf):
        r = fn(*a, **k)
    return r, buf.getvalue()


def fuente_fx(cmds):
    """El video del que parte fx_pass (el argumento que sigue a --in / -i, o el 1.er .mp4 de final*)."""
    for c in cmds or []:
        s = [str(x) for x in c]
        if any("fx_pass" in x for x in s):
            for x in s:
                if x.endswith(".mp4") and Path(x).name.startswith("final"):
                    return Path(x).name
    return None


def main():
    with tempfile.TemporaryDirectory() as td:
        T = Path(td) / "H99"
        for ad in ("ad1", "ad2"):
            e = T / ad / "edit"
            e.mkdir(parents=True)
            (e / "final.mp4").write_bytes(b"x")
            (e / "final_txt.mp4").write_bytes(b"viejo con cartel")
        (T / "ad1" / "edit" / "final_rot_1.mp4").write_bytes(b"rotulo viejo")
        (T / "_edicion.json").write_text(json.dumps({
            "ad1": {"cartel": [], "cartel_auto": False, "pieza": "H99-ad1"},
            "ad2": {"cartel": "CARTEL DE PRUEBA", "pieza": "H99-ad2"},
        }), encoding="utf-8")
        cfg = editar.Cfg(T)

        # (2) fx en seco ANTES de correr el paso cartel (caso `--desde fx`): ad1 sin cartel → final.mp4
        c1, _ = callar(editar.cmds_pieza, "fx", T, "ad1", cfg, {}, False, dry=True)
        chk("fx sin cartel parte de final.mp4 aunque haya final_txt.mp4 viejo", fuente_fx(c1) == "final.mp4", fuente_fx(c1))
        # (3) ad2 con cartel → final_txt.mp4
        c2, _ = callar(editar.cmds_pieza, "fx", T, "ad2", cfg, {}, False, dry=True)
        chk("fx con cartel parte de final_txt.mp4", fuente_fx(c2) == "final_txt.mp4", fuente_fx(c2))

        # (1) paso cartel en seco: avisa, no mueve
        _, out = callar(editar.cmds_pieza, "cartel", T, "ad1", cfg, {}, False, dry=True)
        chk("cartel en seco no mueve nada", (T / "ad1" / "edit" / "final_txt.mp4").exists(), out[-200:])
        # paso cartel real: aparta final_txt y final_rot
        r, out = callar(editar.cmds_pieza, "cartel", T, "ad1", cfg, {}, False, dry=False)
        e = T / "ad1" / "edit"
        chk("cartel sin cartel aparta final_txt.mp4 viejo",
            not (e / "final_txt.mp4").exists() and (e / "_viejo_final_txt.mp4").exists(), out[-300:])
        chk("cartel sin cartel aparta final_rot_*.mp4 viejo",
            not (e / "final_rot_1.mp4").exists() and (e / "_viejo_final_rot_1.mp4").exists())
        chk("cartel sin cartel no devuelve comandos", r == [], r)

    falla = [x for x in RES if x[1] == "FALLA"]
    for n, v, d in RES:
        print(f"{v:5}  {n}" + (f"  ({d})" if v == "FALLA" and d else ""))
    print(f"\n{len(RES) - len(falla)}/{len(RES)} pasan")
    sys.exit(1 if falla else 0)


if __name__ == "__main__":
    main()
