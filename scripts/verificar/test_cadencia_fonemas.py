# -*- coding: utf-8 -*-
"""test_cadencia_fonemas.py — (16-11, HERRAMIENTA F) H77: los a-roll de Flow hablaron 7-20 % más lento que su ref y la ref 6
(PAUSADA) perdió sus pausas. Causa medida: la cola la armó un script de tanda que ESCALÓ el piso al largo de cada Omni
(toma de 5 s → «piso» 70); pedido 55-85 fonemas → 10,6 fon/s, 100-120 → 14,6 (H70-H75, piso 112: plano a 15,2 fon/s).
Leandro 27-09 «que el mínimo sea 112»: NO se baja; un clip más corto que 8 s no lo baja, uno más largo lo sube.

Copia la forma de test_manos_quien_habla.py (chk + fallas + exit 1; fixtures en `fixtures_manos_quien_habla/`; la alarma sobre
los ítems de una cola, como `cola.alarma_manos`; `cola.py --revisar` por subproceso). Nada vivo se escribe.
  1. cadencia_fonemas existe; el piso de su clip: 8 s = 112 · 5 s y 4 s NO lo bajan · 10 s = 140
  2. cola H77 original (ref2+ref6): ref2-T1 (77 fon, Omni «5 s», su script lo daba por bueno: piso 70) → ROJO; todo a-roll
     bajo el piso de su clip sale rojo y ninguno en/sobre el piso
  3. objetivo desde la ref: RÁPIDA (ref2) sube sobre el piso; PAUSADA (ref6) NO lo baja (112) y trae `frase_pausas`
  4. sílabas al lado de fonemas: fila_informe, `cadencia_ref.medir` (fon_s_es_objetivo) y cadencia_clip
  5. cola.py --revisar sobre la original: sale 1, «CADENCIA» en T1 y la línea de sílabas; sobre una cola OK de fonemas: sin CADENCIA
  6. cola_desde_doc: el control corre en H78+ (aplica) y no en H77
"""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
for _p in (EDIC / "scripts" / "comun", EDIC / "scripts" / "flow", EDIC / "scripts" / "analisis"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
FIX = Path(__file__).resolve().parent / "fixtures_manos_quien_habla"
ORIG, CAD = FIX / "cola-h77-original.ref2-ref6.json", json.loads((FIX / "cadencia-h77.json").read_text(encoding="utf-8"))
ENV = {**os.environ, "PYTHONIOENCODING": "utf-8"}
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        import cadencia_fonemas as CF
    except ImportError as e:
        chk("existe scripts/comun/cadencia_fonemas.py", False, f"({e})")
        sys.exit(1)
    O = {x["id"]: x for x in json.loads(ORIG.read_text(encoding="utf-8"))["items"]}
    its = [x for x in O.values() if x["tipo"] == "video_aroll"]

    chk("piso del clip: 8 s = 112; 5 s y 4 s NO lo bajan; 10 s = 140",
        [CF.piso_techo({"dur": d})[0] for d in ("8 s", "5 s", "4 s", "10 s")] == [112, 112, 112, 140])
    R = {i: (m, a, f) for i, m, a, f in CF.revisar(its, CAD)}
    t1 = O["ref2-aroll-T1"]
    chk("ref2-T1 (Omni «5 s», 77 fonemas; el script de tanda lo daba por bueno con piso 70) → ROJO con piso 112",
        R["ref2-aroll-T1"][0] and "112" in R["ref2-aroll-T1"][0] and R["ref2-aroll-T1"][2]["piso"] == 112, f"({t1.get('dur')} · {R['ref2-aroll-T1'][2]})")
    mal = [i for i, (m, _, f) in R.items() if bool(m) != (f["fon"] < f["piso"])]
    chk("rojo ⇔ pedido < piso de SU clip (ninguno bueno frenado, ninguno bajo el piso sin frenar)", not mal and len(R) == len(its), f"({mal})")
    chk("hay a-roll que pasan (en/sobre el piso) y a-roll que frena", any(not m for m, _, _ in R.values()) and any(m for m, _, _ in R.values()))
    ok8 = {"id": "x", "tipo": "video_aroll", "dur": "8 s", "ref": "2", "pieza": "ref2", "audioline": "Posta, eh. " * 33}
    r = CF.revisar([ok8], CAD)[0]
    chk("un clip de 8 s que llega al piso → verde", r[1] is None, f"({r[3]})")

    ob_r = CF.objetivo({"dur": "8 s", "ref": "2", "pieza": "ref2", "audioline": "x"}, CAD)
    ob_p = CF.objetivo({"dur": "8 s", "ref": "6", "pieza": "ref6", "audioline": "x"}, CAD)
    ob_r10 = CF.objetivo({"dur": "10 s", "ref": "2", "pieza": "ref2", "audioline": "x"}, CAD)
    chk("objetivo: ref RÁPIDA (ref2, 6,89 sil/s) sube sobre el piso", ob_r is not None and 112 < ob_r <= 119, f"({ob_r})")
    chk("objetivo: ref PAUSADA (ref6, 5,1 sil/s) NO baja el piso (112) y trae la pausa explícita",
        ob_p == 112 and "pausa" in (CF.frase_pausas(CAD["6"]) or "") and CF.frase_pausas(CAD["2"]) is None, f"({ob_p})")
    chk("objetivo: sin cadencia de la ref → None (sólo el piso)", CF.objetivo({"dur": "8 s", "ref": "9", "audioline": "x"}, CAD) is None)
    chk("fila_informe: sílabas al lado de fonemas", re.search(r"fon \d+ \(sil \d+\)", CF.fila_informe(R["ref2-aroll-T1"][2])) is not None)

    import cadencia_ref
    m = cadencia_ref.medir(Path.home() / "Downloads" / "H77" / "_referencias" / "_cadencia" / "2.en.json")
    chk("cadencia_ref.medir: objetivo también en fonemas (fon_s_es_objetivo = sil/s × 2,24)",
        m and abs(m["fon_s_es_objetivo"] - m["sil_s_es_objetivo"] * 2.24) < 0.06, f"({m and m.get('fon_s_es_objetivo')})")
    chk("cadencia_clip.py muestra sílabas", "silabas_es" in (EDIC / "scripts" / "verificar" / "cadencia_clip.py").read_text(encoding="utf-8"))

    def cli(*a):
        return subprocess.run([sys.executable, "-P", str(EDIC / "scripts" / "flow" / "cola.py"), "H77", *map(str, a)],
                              capture_output=True, text=True, encoding="utf-8", env=ENV)
    r = cli("--revisar", ORIG)
    out = r.stdout + r.stderr
    chk("cola.py --revisar (original): sale 1, marca CADENCIA en ref2 T1 con sílabas, y la línea PAUSADA de la ref 6",
        r.returncode == 1 and re.search(r"ref2 T1: ⛔ CADENCIA: pide 77 fonemas \(36 sílabas\)", out) and "ref 6 PAUSADA" in out, out[-500:])
    with tempfile.TemporaryDirectory() as td:
        bien = json.loads(ORIG.read_text(encoding="utf-8"))
        bien["items"] = [x for x in bien["items"] if x["tipo"] == "imagen"] + [{**ok8, "etiqueta": "ok", "carpeta": "ref2"}]
        f = Path(td) / "ok.json"
        f.write_text(json.dumps(bien, ensure_ascii=False), encoding="utf-8")
        r = cli("--revisar", f)
        chk("cola.py --revisar: un a-roll que llega al piso no da CADENCIA", "CADENCIA" not in r.stdout, r.stdout[-300:])
    chk("cadencia_fonemas.aplica: H78 sí, H77 no (lo ya generado no se frena en el armado)", CF.aplica("H78") and not CF.aplica("H77"))
    chk("cola.py corre la alarma en cola_desde_doc (H78+)", "alarma_fonemas(items, T)[0]" in (EDIC / "scripts" / "flow" / "cola.py").read_text(encoding="utf-8"))
    print("\nFALLAN:", fallas) if fallas else print("\nOK")
    sys.exit(1 if fallas else 0)
