# -*- coding: utf-8 -*-
"""alinear_modos_a_subs.py — mueve cada CAMBIO DE MODO del PIP (pip ↔ full/orig) al inicio del
subtítulo más cercano, para que el encuadre y la posición del sub cambien EN EL MISMO INSTANTE.

    python scripts/componer/alinear_modos_a_subs.py <adhN>            # mide y reescribe compose.json
    python scripts/componer/alinear_modos_a_subs.py <adhN> --ver      # sólo imprime, no escribe

⛔ POR QUÉ (Leandro 27-09): *«los cambios de pip croma centrado -> costado, hazlos a la vez que los
subtítulos»*. Antes el límite de modo lo fijaba la PALABRA (`_dice` de cada fondo) y el subtítulo
cambiaba de lugar en otro instante: o el sub quedaba sobre la cabeza con el `y` del modo anterior
(lejo4, «se coló feo»), o —con el parche de partir la línea— saltaba de lugar a MITAD de una frase.
Ahora el límite se mueve al borde de chunk y los dos cambian juntos.

RUTA (FOUNDER; matte cacheado, no se rehace):
    1. subs.py <adhN/pip/job.json>            → master.ass FRESCO (sin zonificar: sus starts son los chunks)
    2. alinear_modos_a_subs.py <adhN>          → compose.json con los límites de modo en inicios de chunk
    3. hook_pip_founder.py <adhN/edit>         → av_nosubs + zonas_sub.json con los límites nuevos
    4. subs.py <adhN/pip/job.json> → aplicar_zonas_pip.py <adhN/pip> (ya no parte nada: los límites
       coinciden) → (lejo1: aplicar_cards_reales) → concat + fx_pass → gate sub_vs_cabeza_pip.py.

Sólo se mueven los límites donde CAMBIA el modo (los cambios de fondo con el mismo modo se quedan).
Tope `--max` (0,6 s): si no hay un inicio de chunk tan cerca, NO se mueve y se avisa (queda el
parche de partir la línea en `aplicar_zonas_pip.py`, y hay que decidirlo). Backup del compose en
`<proyecto>/_BACKUP-COMPOSE/` (fuera de adhN).

⛔ 27-09 (medido en adh1, dos vueltas): el límite que se escribe acá tiene que caer EXACTO en un
cuadro de video (múltiplo de 1/30), no en el segundo crudo del chunk (p.ej. 5.02 s) — si no, video y
sub cambian en CUADROS VECINOS DISTINTOS, no en el mismo instante. El chunk real (5.02, de Whisper)
casi nunca cae justo en un múltiplo de 1/30 (150.6 cuadros): SIEMPRE hay que elegir para qué lado
redondear, y los dos lados tienen costo:
  · `ceil` (la fórmula `cuadro()` de `hook_pip_founder.py`, cuadro 151/5.0333 para 5.02): el fondo
    corta en su punto NATURAL (0 intrusos nuevos), pero el burn de subs decide con `floor(t·30)` — el
    cuadro 150 (t=5.000, ANTES del corte de fondo) ya muestra el texto/posición del tramo siguiente.
    Partir la línea en 5.0333 (lo que ya sabe hacer `aplicar_zonas_pip.py`) no alcanza: el pedazo que
    quedaría en la posición vieja dura <1 cuadro (150.6→151, 13 ms) y el renderer nunca lo muestra —
    `sub_vs_cabeza_pip.py` sigue ROJO en ese cuadro.
  · `floor` (`floor(s·30+1e-6)/30`, cuadro 150/5.000 para 5.02, la que queda): coincide con el cuadro
    en el que el burn de subs YA cambia solo → `sub_vs_cabeza_pip.py` da VERDE. Mueve el corte de
    FONDO 1 cuadro antes de su punto natural, y ese cuadro puntual puede leer como intruso en
    `cuadro_intruso.py` (medido en adh1: t=5.000, luma 138→99→131) — es un cambio de plano compuesto
    (crop/matte distinto), no un glitch real; se exime con `--luz <este t1>` igual que la luz de
    `fx_pass` (mismo mecanismo, ver la cabecera de `cuadro_intruso.py`). Entre partir una línea de
    subs por menos de 1 cuadro (imposible de renderizar) y eximir 1 cuadro ya conocido de un gate que
    tiene bandera para eso, se elige lo segundo.
Se aplica siempre, aunque el chunk ya pareciera alineado (`s==t`): esa igualdad es en segundos con
redondeo de centisegundo, no en cuadros — puede seguir cayendo entre dos cuadros igual.
"""
import argparse
import json
import math
import shutil
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")


def seg(s):
    h, m, x = s.split(":")
    return int(h) * 3600 + int(m) * 60 + float(x)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("adh")
    ap.add_argument("--max", type=float, default=1.5, help="s máximos que se mueve un cambio de modo hasta su minipausa")
    ap.add_argument("--ver", action="store_true")
    a = ap.parse_args()
    ADH = Path(a.adh).resolve()
    comp = ADH / "edit" / "compose.json"
    ass = ADH / "pip" / "master.ass"
    C = json.loads(comp.read_text(encoding="utf-8"))
    fondos = C.get("fondos") or []
    # ⛔⛔ 27-09 (Leandro: «el pip croma no lo puedes switchear cuando se te plazca, sino en una minipausa o
    # recorte por lo menos»). Medido ese día: los 13 cambios pip↔full de los 7 hooks caían EN PLENA VOZ
    # (también los «alineados al subtítulo»: un cartel puede empezar a mitad de frase). Ahora manda el AUDIO:
    # candidatos = minipausas reales de la voz (`scripts/verificar/pausas_audio.py`: ≥50 ms y ≥20 dB bajo el
    # p90 de la voz, sobre el audio del hook ya con cadencia). El cambio va en el ÚLTIMO cuadro de la pausa
    # (justo antes del ataque de la palabra siguiente) y `hook_pip_founder.py` pasa ese instante a
    # `cortes_forzados` → subs.py abre un cartel NUEVO que arranca en ese mismo cuadro.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
    from pausas_audio import envolvente, pausas
    audio = ADH / "pip" / "av_nosubs.mp4"
    ps, _ = pausas(envolvente(audio), min_ms=50, bajo=20)
    starts = [math.floor((pe - 0.005) * 30 + 1e-6) / 30 for _, pe, _, _ in ps]
    if not starts:
        sys.exit(f"!! {audio}: no encontré minipausas (≥50 ms, −20 dB) — decidir con Leandro")
    cambios, avisos = [], []
    for i in range(len(fondos) - 1):
        m0, m1 = fondos[i].get("modo", "pip"), fondos[i + 1].get("modo", "pip")
        # sólo importa donde el SUB cambia de lugar: pip (centrado) ↔ full/orig (abajo). orig↔full
        # comparten `y` (y en lejo1 el límite orig marca el fin de las CARDS: no se toca).
        if (m0 == "pip") == (m1 == "pip"):
            continue
        t = fondos[i]["t1"]
        # límites vecinos: no puede cruzar el límite anterior ni el siguiente
        lo = fondos[i - 1]["t1"] if i > 0 else 0.0
        hi = fondos[i + 1]["t1"]
        cand = [s for s in starts if lo + 0.3 < s < hi - 0.3]
        if not cand:
            avisos.append(f"   !! {t:.3f}s {m0}→{m1}: ninguna minipausa entre los límites vecinos — NO se mueve (decidir)")
            continue
        s = min(cand, key=lambda x: abs(x - t))
        if abs(s - t) > a.max:
            avisos.append(f"   !! {t:.3f}s {m0}→{m1}: la minipausa más cercana está a {s - t:+.2f}s (>{a.max}) — NO se mueve (decidir)")
            continue
        sf = s   # ya es un cuadro exacto (último cuadro de la pausa)
        cambios.append((i, t, s, sf, m0, m1))
    print(f"===== {ADH.name}: {len(cambios)} cambio(s) de modo a alinear")
    for i, t, s, sf, m0, m1 in cambios:
        extra = f" (chunk {s:.3f}, snap a cuadro {sf:.4f})" if abs(sf - s) > 1e-4 else ""
        print(f"   {t:.3f}s → {sf:.3f}s ({sf - t:+.3f})  {m0}→{m1}  · «{fondos[i].get('_dice', '')}» | «{fondos[i + 1].get('_dice', '')}»{extra}")
    for x in avisos:
        print(x)
    if cambios:
        luz = ",".join(f"{sf:.3f}" for _, _, _, sf, _, _ in cambios)
        print(f"   -> eximir estos t1 en cuadro_intruso.py: --luz {luz},<dur_hook> (el snap corre el corte de fondo 1 cuadro)")
    if a.ver or not cambios:
        return 1 if avisos else 0
    bk = ADH.parent / "_BACKUP-COMPOSE"
    bk.mkdir(exist_ok=True)
    shutil.copy2(comp, bk / f"{ADH.name}-compose-{time.strftime('%Y%m%d-%H%M%S')}.json")
    for i, t, s, sf, m0, m1 in cambios:
        fondos[i]["t1"] = sf
        fondos[i]["_t1_alineado"] = f"{t:.3f}→{sf:.3f} en MINIPAUSA de la voz, último cuadro antes del ataque (27-09, modo {m0}→{m1}); el sub abre cartel ahí (cortes_forzados)"
    comp.write_text(json.dumps(C, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"   compose.json reescrito (backup en {bk.name}/) → ahora hook_pip_founder.py {ADH / 'edit'}")
    return 1 if avisos else 0


if __name__ == "__main__":
    sys.exit(main())
