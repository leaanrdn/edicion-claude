# -*- coding: utf-8 -*-
"""`qa_clips` sale del camino de la pieza (Ola 1 · ítem 3, revisión real 14-11 B.5).

    python -P -X utf8 scripts/verificar/test_qa_clips_tanda.py

⛔ POR QUÉ EXISTE. `qa_clips_generados` frenó 16 piezas («!! qa_clips salió en rojo — se para»), una vez cada una, por
cosas del CLIP o del DOC que la edición no arregla (FALTAN / BLOQUES SIN CLIP de la endcard reciclada, DRIFT de un
ad-lib, ACENTO, EDICIÓN MANUAL). Las 16 veces el editor siguió con `--saltear qa_clips` o `--seguir`: el freno no
protegía nada y costaba una vuelta. Ahora el paso `qa_clips` de `editar.py` (el disparo vive del lado de la edición):
  · juzga cada pieza UNA vez por set de clips (firma = transcripts + clips + guión + el control; `_logs/_qa_clips.json`),
  · deja sus rojos en la lista de la tanda `<T>/_CLIPS-A-DECIDIR.md` (regenerar el clip o declararlo),
  · y NO frena la pieza. Un `_cierre_clips` «aceptado <pieza>…» la saca de la lista (la misma declaración de siempre).

CASO REAL: H75 ad1 — 12-11 17:59, `qa_clips_generados … ad1` rc=1 («FALTAN 1», «DRIFT [OFERTA + CTA] 0.90», «BLOQUES
SIN CLIP: ENDCARD · OFERTA»: la endcard es reciclada, no se genera) → la pieza se paró. Con los transcripts de HOY (el
DRIFT se fue con el anclado) sigue rc=1 por «BLOQUES SIN CLIP: ENDCARD · OFERTA». Se reproduce en una COPIA
temporal (los transcripts reales + el `_edicion.json` real; los mp4 son marcadores vacíos: el control sólo mira que
existan) y se corre `editar.py <copia> ad1 --solo qa_clips` — ninguna pieza real se toca.

CHEQUEOS
  C1  `editar.py --solo qa_clips` no frena la pieza (rc 0, sin «se para») y dice en UNA línea dónde está la lista
  C2  el rojo de ad1 queda en `<T>/_CLIPS-A-DECIDIR.md` («BLOQUES SIN CLIP: ENDCARD · OFERTA»)
  C3  segunda corrida con los mismos clips → el control NO vuelve a correr (1 sola entrada en su log)
  C4  llega un clip nuevo (otro set) → se vuelve a juzgar (2 entradas)
  S1  no se afloja: el log del control sigue con rc=1 (lo cuenta `rojos_por_gate`) y `estado_reno` le muestra la
      pieza pendiente al coordinador
  C5  `_cierre_clips` «aceptado ad1: …» → ad1 sale de la lista y de `estado_reno`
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
H75 = Path(r"C:\Users\user\Downloads\H75")
PIEZA = "ad1"
ENV = {**os.environ, "PYTHONUTF8": "1"}


def copia(tmp):
    """Tanda temporal con nombre que NO es una tanda (no entra al registro de costo): `_edicion.json` real + transcripts
    reales de ad1 + un mp4 vacío por transcript que tiene su clip en la pieza real."""
    t = tmp / "QACLIPS-TEST"
    tr_src = H75 / PIEZA / "edit" / "transcripts"
    tr = t / PIEZA / "edit" / "transcripts"; tr.mkdir(parents=True)
    for j in sorted(tr_src.glob("*.json")):
        shutil.copy2(j, tr / j.name)
        if (H75 / PIEZA / f"{j.stem}.mp4").exists():
            (t / PIEZA / f"{j.stem}.mp4").write_bytes(b"")
    shutil.copy2(H75 / "_edicion.json", t / "_edicion.json")
    return t


def editar(t):
    r = subprocess.run([sys.executable, "-X", "utf8", str(REPO / "editar.py"), str(t), PIEZA, "--solo", "qa_clips"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV, cwd=str(REPO))
    return r.returncode, r.stdout + r.stderr


def corridas_del_control(t):
    log = t / "_logs" / "qa_clips_generados.log"
    if not log.exists():
        return []
    return re.findall(r"^\$ \[[^\]]*rc=(\d+)", log.read_text(encoding="utf-8"), re.M)


def estado(t):
    r = subprocess.run([sys.executable, "-X", "utf8", str(REPO / "scripts" / "estado" / "estado_reno.py"), str(t)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV, cwd=str(REPO))
    return r.stdout + r.stderr


def main():
    res = []
    tmp = Path(tempfile.mkdtemp(prefix="test_qa_clips_"))
    try:
        t = copia(tmp)
        lista = t / "_CLIPS-A-DECIDIR.md"

        rc, out = editar(t)
        qa = [ln for ln in out.splitlines() if "qa_clips" in ln or "CLIPS-A-DECIDIR" in ln or "se para" in ln]
        print("  1.ª corrida (consola):\n" + "\n".join("    " + ln.strip() for ln in qa[-6:]))
        res.append((rc == 0 and "se para" not in out and "_CLIPS-A-DECIDIR" in out,
                    f"C1 no frena la pieza (rc {rc}) y nombra la lista"
                    + ("" if rc == 0 else "\n          " + "\n          ".join(ln.strip() for ln in out.splitlines()
                                                                           if "se para" in ln or "!! rc=" in ln))))
        txt = lista.read_text(encoding="utf-8") if lista.exists() else ""
        res.append((f"## {PIEZA}" in txt and "BLOQUES SIN CLIP: ENDCARD" in txt,
                    f"C2 los rojos de {PIEZA} quedan en {lista.name}" + ("" if txt else " (no existe)")))
        n1 = corridas_del_control(t)

        rc2, out2 = editar(t)
        n2 = corridas_del_control(t)
        res.append((rc2 == 0 and len(n2) == 1, f"C3 mismos clips → el control no se repite ({len(n2)} corrida(s) en su log, "
                                               f"rc {rc2})"))

        src = t / PIEZA / "edit" / "transcripts" / "c1-OFERTA-CTA__v2.json"
        shutil.copy2(src, src.with_name("c1-OFERTA-CTA__v3.json"))
        (t / PIEZA / "c1-OFERTA-CTA__v3.mp4").write_bytes(b"")
        rc3, _ = editar(t)
        n3 = corridas_del_control(t)
        res.append((rc3 == 0 and len(n3) == 2, f"C4 llega un clip nuevo → se vuelve a juzgar ({len(n3)} corrida(s), rc {rc3})"))

        est = estado(t)
        lin = [ln for ln in est.splitlines() if "Clips a decidir" in ln]
        res.append((bool(n1) and n1[0] == "1" and any(PIEZA in ln for ln in lin),
                    f"S1 no se afloja: el control sigue en rc=1 ({n1[:1]}) y estado_reno muestra {PIEZA} pendiente"
                    + (f"\n          {lin[0].strip()}" if lin else "")))

        ed = json.loads((t / "_edicion.json").read_text(encoding="utf-8"))
        ed.setdefault(PIEZA, {})["_cierre_clips"] = f"aceptado {PIEZA}: la endcard es reciclada (no se genera) y el DRIFT es la cola del CTA"
        (t / "_edicion.json").write_text(json.dumps(ed, ensure_ascii=False, indent=1), encoding="utf-8")
        rc4, _ = editar(t)
        txt4 = lista.read_text(encoding="utf-8") if lista.exists() else ""
        est4 = estado(t)
        res.append((rc4 == 0 and lista.exists() and f"## {PIEZA}" not in txt4
                    and not any("Clips a decidir" in ln and PIEZA in ln for ln in est4.splitlines()),
                    f"C5 `_cierre_clips` aceptado → {PIEZA} sale de la lista y de estado_reno"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for ok, msg in res:
        print(f"  {'✓' if ok else '✗'} {msg}")
    print("\n" + "=" * 60)
    if all(ok for ok, _ in res):
        print("OK — qa_clips: una vez por set de clips, a la lista de la tanda, sin frenar la pieza.")
        return 0
    print("!! FALLA — ver arriba.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
