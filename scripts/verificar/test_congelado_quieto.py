# -*- coding: utf-8 -*-
"""Congelado: lo QUIETO A PROPÓSITO (endcard, placas del sufijo) es dato, no rojo (Ola 1 · ítem 4b/4c, 14-11).

    python -P -X utf8 scripts/verificar/test_congelado_quieto.py          (≈ 1,5 min: 2 build_av sobre una COPIA)

⛔ POR QUÉ EXISTE. Los dos controles de congelado frenaban por cuadros quietos que la pieza TIENE que tener:
  · `build_av.py` (freezedetect −60 dB ≥0,1 s sobre video_concat) — H75 ad2 12-11: 9 de 10 corridas en rc 4; la última
    «!! CONGELADO medido en video_concat: 39.20s (0.10)» = beat 19 `H74-ENDCARD.mp4` (out 36,50-39,60), la placa de Veo con
    cuadros repetidos. Se «arregló» poniéndole a la endcard un zoom 1,0→1,04 para que se mueva.
  · `cierre_pieza.py` paso 5 (−60 dB ≥1,0 s sobre el entregable) — H74 ad4 12-11: «!! CONGELADO medido: 5.77s (1.00s),
    6.77s (1.00s), 7.77s (1.80s)» = las tarjetas «Todo lo tapa.» / «Menos Mentra.» / logo del SUFIJO de
    `prefijo_sufijo.py` (5,17-13,57 s) → `_cierre_freezedetect` declarado a mano.
Regla (en el control): no se mira la ventana de la endcard ni la del sufijo declarado; lo que cae ENTERO adentro se
informa como dato; lo que empieza o termina afuera sigue rojo. Helper compartido: `scripts/comun/quieto_declarado.py`.

CASOS REALES (sólo lectura; build_av corre sobre una COPIA temporal de H75 ad2, nunca sobre la pieza)
  B1  H75 ad2 con la endcard SIN zoom (como en la corrida roja de 18:15:22) → build_av rc 0, la endcard como dato.
  B2  NO SE AFLOJA: el MISMO mp4 de la endcard con otro nombre (no es endcard declarada) → build_av sigue en rc 4.
  C1  H74 ad4: freezedetect d=1,0 sobre `FINAL CLAUDE/H74-ad4.mp4` + su timeline (sufijo_s 8,4) → el veredicto del cierre
      (`cierre_pieza.veredicto_freeze`) da rc 0 y nombra el sufijo.
NO SE AFLOJA (con la medida y el timeline REALES)
  C2  el mismo timeline SIN `prefijo_s` (prefijo_sufijo no aplicado) → rojo 4.
  C3  un congelado en el a-roll (2,0-3,2) y uno que cruza a-roll → sufijo (4,6-6,0) → rojo 4.
  C4  quieto hasta el último cuadro (ffmpeg no cierra el `freeze_end`): adentro del sufijo = dato; desde el a-roll = rojo.
  Q1  H75 ad2 corrida roja de 18:13:09 (log real): 1.40/1.57/1.90/2.57 s siguen rojos; 38.20/38.87/39.20/39.33 = endcard.
  Q2  un congelado que arranca en el b-roll anterior y entra a la endcard (36,0-37,0) → rojo.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
BUILD_AV = Path.home() / ".claude" / "skills" / "ugc-broll-ad" / "build_av.py"
H75AD2 = DL / "H75" / "ad2"
H74AD4 = DL / "H74" / "ad4"
ENT_H74AD4 = DL / "FINAL CLAUDE" / "H74-ad4.mp4"
ENV = {**os.environ, "PYTHONUTF8": "1"}


def copia_h75_ad2(tmp, renombrar_endcard=False):
    """Pieza temporal: storyboard real (la endcard SIN `zoom`, como estaba en la corrida roja) + voz + clips propios +
    transcript. Los clips del banco y la endcard de H74 se leen donde están (rutas absolutas, sólo lectura)."""
    p = tmp / ("ad2-renombrada" if renombrar_endcard else "ad2")
    (p / "edit" / "transcripts").mkdir(parents=True)
    sb = json.loads((H75AD2 / "storyboard.json").read_text(encoding="utf-8"))
    for f in [sb["audio"]] + [b["clip"] for b in sb["beats"] if not Path(b["clip"]).is_absolute()]:
        if not (p / f).exists():
            shutil.copy2(H75AD2 / f, p / f)
    for j in (H75AD2 / "edit" / "transcripts").glob("*.json"):
        shutil.copy2(j, p / "edit" / "transcripts" / j.name)
    ec = [b for b in sb["beats"] if "ENDCARD" in b["clip"]]
    assert len(ec) == 1, "H75 ad2: esperaba UNA endcard en el storyboard"
    ec[0].pop("zoom", None)
    if renombrar_endcard:
        shutil.copy2(ec[0]["clip"], p / "placa-fija.mp4")
        ec[0]["clip"] = ec[0]["_b"] = "placa-fija.mp4"
    (p / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1), encoding="utf-8")
    return p


def build_av(p):
    r = subprocess.run([sys.executable, "-X", "utf8", str(BUILD_AV), str(p / "storyboard.json")], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", env=ENV, cwd=str(REPO))
    out = r.stdout + r.stderr
    return r.returncode, [ln.strip() for ln in out.splitlines() if "CONGELADO" in ln or "quieto" in ln.lower()]


def stderr_de(congs):
    """salida de ffmpeg freezedetect armada desde (inicio, fin|None) — None = quieto hasta el último cuadro (sin end)."""
    out = []
    for a, b in congs:
        out.append(f"[Parsed_freezedetect_0 @ 0] lavfi.freezedetect.freeze_start: {a}")
        if b is not None:
            out += [f"[Parsed_freezedetect_0 @ 0] lavfi.freezedetect.freeze_duration: {round(b - a, 6)}",
                    f"[Parsed_freezedetect_0 @ 0] lavfi.freezedetect.freeze_end: {b}"]
    return "\n".join(out)


def main():
    res = []
    # ── C: el cierre (H74 ad4) ────────────────────────────────────────────────────────────────────────────────
    fz = subprocess.run(["ffmpeg", "-v", "info", "-i", str(ENT_H74AD4), "-vf", "freezedetect=n=-60dB:d=1.0", "-f",
                         "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    fin = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                str(ENT_H74AD4)], capture_output=True, text=True).stdout.strip())
    tl = json.loads((H74AD4 / "edit" / "timeline.json").read_text(encoding="utf-8"))
    print(f"  H74 ad4 medido hoy: {', '.join(re.findall(r'freeze_start: ([\d.]+)', fz))} (fin {fin:.3f} s, "
          f"sufijo_s {tl.get('sufijo_s')})")
    sys.path.insert(0, str(REPO / "scripts" / "verificar"))
    try:
        import cierre_pieza as C
        ver = C.veredicto_freeze
    except Exception as ex:  # noqa: BLE001
        res.append((False, f"C1-C4 `cierre_pieza.veredicto_freeze` no existe ({type(ex).__name__}: el cierre da «!! "
                           "CONGELADO medido: 5.77s (1.00s), 6.77s (1.00s), 7.77s (1.80s)» → rc 4, sólo pasa declarado)"))
        ver = None
    if ver is not None:
        rc, txt = ver(fz, tl, fin)
        res.append((rc == 0 and "sufijo" in txt and "!!" not in txt, f"C1 H74 ad4 real: rc {rc} · {txt[:150]}"))
        sin = {k: v for k, v in tl.items() if k not in ("prefijo_s", "sufijo_s", "out_total")}
        rc, txt = ver(fz, sin, fin)
        res.append((rc == 4 and "!! CONGELADO" in txt, f"C2 sin prefijo_sufijo aplicado → rc {rc} · {txt[:110]}"))
        rc, txt = ver(stderr_de([(2.0, 3.2), (4.6, 6.0)]), tl, fin)
        res.append((rc == 4 and "2.00s" in txt and "4.60s" in txt, f"C3 a-roll y cruce a-roll→sufijo → rc {rc} · {txt[:110]}"))
        rc_a, _ = ver(stderr_de([(10.0, None)]), tl, fin)
        rc_b, txt_b = ver(stderr_de([(3.0, None)]), tl, fin)
        res.append((rc_a == 0 and rc_b == 4, f"C4 quieto hasta el final: en el sufijo rc {rc_a} · desde el a-roll rc {rc_b}"))

    # ── Q: el helper con el log y el timeline reales de H75 ad2 ─────────────────────────────────────────────────
    sys.path.insert(0, str(REPO / "scripts" / "comun"))
    try:
        import quieto_declarado as QD
    except Exception as ex:  # noqa: BLE001
        res.append((False, f"Q1-Q2 `scripts/comun/quieto_declarado.py` no existe ({type(ex).__name__})"))
        QD = None
    if QD is not None:
        tl2 = json.loads((H75AD2 / "edit" / "timeline.json").read_text(encoding="utf-8"))
        log = [(a, round(a + 0.10, 3)) for a in (1.40, 1.57, 1.90, 2.57, 38.20, 38.87, 39.20, 39.33)]
        rojos, quietos = QD.separar(QD.congelados(stderr_de(log)), QD.ventanas(tl2))
        res.append(([round(a, 2) for a, _ in rojos] == [1.40, 1.57, 1.90, 2.57] and len(quietos) == 4,
                    f"Q1 H75 ad2 18:13:09: rojos {[round(a, 2) for a, _ in rojos]} · endcard {len(quietos)}"))
        rojos, _ = QD.separar(QD.congelados(stderr_de([(36.0, 37.0)])), QD.ventanas(tl2))
        res.append((len(rojos) == 1, f"Q2 b-roll → endcard (36,0-37,0): {len(rojos)} rojo(s)"))

    # ── B: build_av real sobre una copia de H75 ad2 ─────────────────────────────────────────────────────────────
    tmp = Path(tempfile.mkdtemp(prefix="test_quieto_"))
    try:
        rc, lns = build_av(copia_h75_ad2(tmp))
        res.append((rc == 0 and not any(ln.startswith("!!") for ln in lns) and any("endcard" in ln for ln in lns),
                    f"B1 H75 ad2 endcard sin zoom: build_av rc {rc}" + "".join(f"\n          {ln[:170]}" for ln in lns)))
        rc, lns = build_av(copia_h75_ad2(tmp, renombrar_endcard=True))
        res.append((rc == 4 and any("39.20s" in ln and ln.startswith("!!") for ln in lns),
                    f"B2 la misma placa SIN declarar (otro nombre): build_av rc {rc}"
                    + "".join(f"\n          {ln[:170]}" for ln in lns)))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    for ok, msg in res:
        print(f"  {'✓' if ok else '✗'} {msg}")
    print("\n" + "=" * 60)
    if all(ok for ok, _ in res):
        print("OK — lo quieto a propósito es dato; un congelado fuera de la endcard/sufijo sigue en rojo.")
        return 0
    print("!! FALLA — ver arriba.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
