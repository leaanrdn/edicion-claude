# -*- coding: utf-8 -*-
"""test_zoom_palabra.py — P6a rehecho 17-11: ZOOM = LO QUE SE DICE (reglas/TRANSICIONES-RITMO-SONIDO.md § «ZOOM = LO QUE SE
DICE»). `scripts/componer/zoom_palabra.py` escribe/fusiona `edit/zooms.json` SÓLO desde anclas textuales del guión.

    python -P scripts/verificar/test_zoom_palabra.py                 (rc 0 = todo verde; ~30 s, 1 render de 25 s)
    python -P scripts/verificar/test_zoom_palabra.py --sin-reales    (sin el caso real H75 ad3)

1. SINTÉTICO (25,5 s, 50 palabras con texto real): corte de toma 6,1 · recorte 9,55 · b-roll full 2,6-3,6 · insert chico
   11,0-11,8 · cortes_forzados [16,45] · un zoom a mano 19,0-20,5 (se FUSIONA).
   - sin anclas → no escribe nada · anclas de _edicion.json[ad1].zoom_palabra → 1 tramo por ancla, cada uno con "por" y
     `_por` zoom_palabra; t0 = arranque de la 1.ª palabra − 1 cuadro; t1 = fin de la última (efímero) o de la oración (frase),
     recortado al corte forzado; el zoom a mano queda igual; sin solapes; nada sobre b-roll/insert; ningún tramo cruza un corte
   - zoom_tramos.py (sin --aplicar) lo acepta y renderiza · re-correr = mismo json · --out no toca edit/zooms.json
   - ERROR (rc 2, no escribe): ancla que no está (con parecidas) · repetida sin #n (con candidatas) · bajo b-roll · recorte
     < 0,4 s · efímero > 3 palabras · f fuera de 1,07-1,17 · ancla sin `por` · saltos_en sin `por` o fuera del tramo
   - «zumbido#2» elige la 2.ª · dos zooms a < 2 s → AVISO (escribe igual) · --ancla pisa a _edicion.json · --sugerir sólo imprime
   - tipo seguir: f 1,0-techo (1,3) y sus parámetros (saltos_en, techo…) pasan TAL CUAL; «deriva» (reloj) → ERROR (XC 17-11 fix 3;
     el resto del fix 3 —#n en saltos_en, techo— en test_cableado_xc.py § J)
2. REAL (copia de los json de `Downloads/H75/ad3/edit`): «más fuerte» está 2 veces → ERROR; «más fuerte el pitido» (frase,
   progresivo) + «Mentra» (seco) → 2 tramos con "por", sin pisar b-roll/inserts/el seco a mano ni cruzar cortes.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parents[2]
GEN = REPO / "scripts" / "componer" / "zoom_palabra.py"
ZT = REPO / "scripts" / "componer" / "zoom_tramos.py"
REAL = Path.home() / "Downloads" / "H75" / "ad3" / "edit"
PY = sys.executable
FPS, CUADRO = 30, 1 / 30
REALES = "--sin-reales" not in sys.argv
FALLAS = []
sys.path.insert(0, str(REPO / "scripts" / "verificar"))
sys.path.insert(0, str(REPO / "scripts" / "comun"))
import cortes_aroll as CA  # noqa: E402
import huecos_broll as HB  # noqa: E402


def chk(nombre, ok, info=""):
    print(("ok   " if ok else "FALLA ") + nombre + (f"  ({str(info)[-400:]})" if info and not ok else ""))
    if not ok:
        FALLAS.append(nombre)


def gen(edit, *extra):
    if not GEN.exists():
        return subprocess.CompletedProcess([], 2, f"no existe {GEN}", "")
    return subprocess.run([PY, "-P", str(GEN), str(edit), *extra], capture_output=True, text=True, encoding="utf-8",
                          errors="replace")


def lee(p, default=None):
    return json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else default


def byts(p):
    return Path(p).read_bytes() if Path(p).exists() else None


def edicion(raiz, ad, anclas):
    (raiz / "_edicion.json").write_text(json.dumps({ad: {"zoom_palabra": anclas}} if anclas is not None else {}, ensure_ascii=False),
                                        encoding="utf-8")


def palabra(words, txt, k=1):
    """La k-ésima palabra cuyo texto (sin puntuación) es `txt`."""
    m = [w for w in words if w["text"].strip(".,¿?") == txt]
    return m[k - 1]


def g(t):
    return round(t * FPS) / FPS


def revisar(nombre, Z, viejos, prohibidas, cortes, esperado):
    """esperado = [(por, t0, t1)] · prohibidas = [(t0, t1, qué)] · cortes = [t]."""
    nuevos = [z for z in Z if z.get("_por") == "zoom_palabra"]
    chk(f"{nombre}: un tramo por ancla ({len(esperado)})", len(nuevos) == len(esperado), [(z["t0"], z["t1"], z.get("por")) for z in nuevos])
    chk(f"{nombre}: cada tramo lleva «por» (las palabras que lo justifican)", nuevos and all(str(z.get("por") or "").strip() for z in nuevos))
    chk(f"{nombre}: los zooms que ya estaban quedan IGUALES", all(v in Z for v in viejos) and len(Z) == len(viejos) + len(nuevos))
    por = {z.get("por"): z for z in nuevos}
    for p, t0, t1 in esperado:
        z = por.get(p)
        chk(f"{nombre}: «{p}» {t0:.3f}-{t1:.3f} (arranque − 1 cuadro · fin de palabra/oración/corte)",
            z is not None and abs(z["t0"] - t0) < 1e-3 and abs(z["t1"] - t1) < 1e-3, z and (z["t0"], z["t1"]))
    Zs = sorted(Z, key=lambda z: z["t0"])
    pis = [(a["t0"], b["t0"]) for a, b in zip(Zs, Zs[1:]) if b["t0"] < (a.get("t_fin", a["t1"]) if a.get("mantener") else a["t1"]) - 1e-6]
    chk(f"{nombre}: sin solapes", not pis, pis)
    malos = [(z["t0"], z["t1"], q) for z in nuevos for a, b, q in prohibidas if z["t0"] < b - 1e-6 and z["t1"] > a + 1e-6]
    chk(f"{nombre}: ningún tramo sobre b-roll / insert / zoom viejo", not malos, malos)
    cruza = [(z["t0"], z["t1"], c) for z in nuevos for c in cortes if z["t0"] + CUADRO < c < z["t1"] - CUADRO]
    chk(f"{nombre}: ningún tramo cruza un corte (toma, recorte, forzado)", not cruza, cruza)
    chk(f"{nombre}: escala nunca < 1,0 y tramos ≥ 0,4 s", all(float(z["f"]) >= 1.0 and z["t1"] - z["t0"] >= 0.4 - 1e-6 for z in nuevos))


TXT = ("Hace años que no duermo bien. El zumbido no para nunca más. Probé de todo y nada. ¿Y qué te cambió? Mentra. "
       "Tiene melisa y ginkgo para el zumbido de noche. En treinta días bajó el ruido y dormí como antes. "
       "Lo uso todas las noches desde entonces y lo recomiendo. Tenés sesenta días de garantía.")


def words_sinteticos():
    ws, t = [], 0.1
    for x in TXT.split():
        d = round(0.12 + 0.06 * len(x.strip(".,?¿")), 3)
        ws.append({"take": 0 if t < 6.1 else 1, "text": x, "s": round(t, 3), "e": round(t + d, 3)})
        t += d + (0.22 if x[-1] in ".?" else 0.06)
    return ws


tmp = Path(tempfile.mkdtemp(prefix="test_zoom_palabra_"))
try:
    # ── SINTÉTICO ──────────────────────────────────────────────────────────────────────────────────────────────────────
    E = tmp / "ad1" / "edit"
    E.mkdir(parents=True)
    FIN = 25.5
    WS = words_sinteticos()
    tl = {"out_end": FIN, "words": WS, "takes": [
        {"i": 0, "m": "t0", "out0": 0.0, "out1": 6.1, "frames": 183, "removed": [], "cut0": 0.0, "ins": []},
        {"i": 1, "m": "t1", "out0": 6.1, "out1": FIN, "frames": 582, "removed": [[3.45, 3.75]], "cut0": 0.0, "ins": []}]}
    (E / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False), encoding="utf-8")
    (E / "split.json").write_text(json.dumps({"planos": [{"t0": 2.6, "t1": 3.6, "modo": "full"}]}), encoding="utf-8")
    (E / "compose.json").write_text(json.dumps({"inserts": [{"t0": 11.0, "t1": 11.8, "zona": [640, 1200, 1000, 1640],
                                                             "src": "BANCO/oido/x.png"}]}), encoding="utf-8")
    (E / "job.json").write_text(json.dumps({"cortes_forzados": [16.45]}), encoding="utf-8")
    VIEJO = [{"t0": 19.0, "t1": 20.5, "f": 1.08, "tipo": "progresivo", "_por": "a mano"}]
    (E / "zooms.json").write_text(json.dumps(VIEJO), encoding="utf-8")
    Z_VIEJO = byts(E / "zooms.json")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc2=s=1080x1920:r={FPS}:d={FIN}", "-f", "lavfi",
                    "-i", "anullsrc=r=48000:cl=stereo", "-t", str(FIN), "-c:v", "libx264", "-preset", "ultrafast", "-crf", "30",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", str(E / "av_nosubs.mp4")], check=True)
    cs = [c["t"] for c in CA.cortes(E)]
    chk("fixture: cortes de toma/recorte en 6,1 y 9,55", [round(c, 2) for c in cs] == [6.1, 9.55], cs)
    PROH = [(2.6, 3.6, "b-roll full"), (11.0, 11.8, "insert chico"), (19.0, 20.5, "zoom viejo")]
    CORTES = cs + [16.45]

    # sin anclas → no escribe
    r = gen(E)
    chk("sin anclas (sin _edicion.json): rc 0, avisa «sin anclas» y NO escribe", r.returncode == 0 and "sin anclas" in r.stdout
        and byts(E / "zooms.json") == Z_VIEJO, r.stdout + r.stderr)
    edicion(tmp, "ad1", [])
    r = gen(E)
    chk("sin anclas (zoom_palabra vacío): no escribe", r.returncode == 0 and byts(E / "zooms.json") == Z_VIEJO, r.stdout + r.stderr)

    ANCLAS = [{"por": "nunca más", "tipo": "seco", "f": 1.12, "dura": "efimero"},
              {"por": "Mentra", "tipo": "seco", "f": 1.15, "dura": "efimero"},
              {"por": "treinta días", "tipo": "progresivo", "f": 1.10, "dura": "frase"}]
    edicion(tmp, "ad1", ANCLAS)
    r = gen(E)
    chk("anclas de _edicion.json: corre (rc 0)", r.returncode == 0, r.stdout + r.stderr)
    chk("avisa que FUSIONA con el zoom que ya estaba", "ya hay 1 zoom" in r.stdout, r.stdout)
    chk("informa el recorte al corte forzado («treinta días» → 16,45)", "recortado al corte" in r.stdout, r.stdout)
    chk("sin AVISO de spam (las 3 anclas a > 2 s)", "AVISO spam" not in r.stdout, r.stdout)
    Z = lee(E / "zooms.json", [])
    w = {k: palabra(WS, k) for k in ("nunca", "más", "Mentra", "treinta", "antes")}
    ESP = [("nunca más", g(w["nunca"]["s"]) - CUADRO, g(w["más"]["e"])),
           ("Mentra", g(w["Mentra"]["s"]) - CUADRO, g(w["Mentra"]["e"])),
           ("treinta días", g(w["treinta"]["s"]) - CUADRO, g(16.45))]
    chk("fixture: la oración de «treinta días» termina después del corte forzado", w["antes"]["e"] > 16.45)
    revisar("sintético", Z, VIEJO, PROH, CORTES, ESP)
    tz = {z.get("por"): z for z in Z}
    chk("tipo/f/dura de cada ancla pasan al tramo", tz.get("treinta días", {}).get("tipo") == "progresivo"
        and tz.get("Mentra", {}).get("f") == 1.15 and tz.get("treinta días", {}).get("dura") == "frase")
    rz = subprocess.run([PY, "-P", str(ZT), str(E), str(E / "zooms.json")], capture_output=True, text=True, encoding="utf-8", errors="replace")
    chk("zoom_tramos.py acepta el json y renderiza (sin --aplicar)", rz.returncode == 0 and (E / "av_nosubs_zoom.mp4").exists(),
        (rz.stdout + rz.stderr)[-500:])
    antes = byts(E / "zooms.json")
    r2 = gen(E)
    chk("re-correr da el MISMO zooms.json (regenera sólo los suyos)", r2.returncode == 0 and byts(E / "zooms.json") == antes)
    alt = tmp / "otro.json"
    r3 = gen(E, "--out", str(alt))
    chk("--out escribe aparte y NO toca edit/zooms.json", r3.returncode == 0 and alt.exists() and byts(E / "zooms.json") == antes)

    def falla(nombre, anclas, debe, *extra):
        edicion(tmp, "ad1", anclas)
        r = gen(E, *extra)
        chk(f"ERROR {nombre}: rc 2, dice «{debe}» y no escribe", r.returncode == 2 and debe in r.stdout
            and byts(E / "zooms.json") == antes, r.stdout + r.stderr)
        return r

    falla("ancla que no está", [{"por": "zumbidos fuertes"}], "no está")
    r = falla("ancla que no está (muestra parecidas)", [{"por": "zumbidos"}], "«zumbido»")
    r = falla("ancla repetida sin #n", [{"por": "zumbido"}], "está 2 veces")
    chk("  … lista las dos candidatas (#1 bajo b-roll, #2 a-roll full)", "#1" in r.stdout and "#2" in r.stdout and "b-roll" in r.stdout, r.stdout)
    falla("ancla bajo b-roll", [{"por": "zumbido#1"}], "cae sobre")
    falla("recortada al corte queda < 0,4 s", [{"por": "y dormí", "dura": "frase"}], "< 0.4")
    falla("efímero > 3 palabras", [{"por": "Tenés sesenta días de"}], "≤ 3 palabras")
    falla("f 1,05 (bajo 1,07)", [{"por": "Mentra", "f": 1.05}], "fuera de")
    falla("f 1,20 (sobre 1,17)", [{"por": "Mentra", "f": 1.20}], "fuera de")
    falla("ancla sin `por`", [{"tipo": "seco", "f": 1.12}], "sin `por`")
    falla("seguir con f 0,95", [{"por": "Mentra", "tipo": "seguir", "f": 0.95}], "fuera de")
    falla("saltos_en sin `por`", [{"por": "treinta días", "tipo": "seguir", "dura": "frase", "saltos_en": [{"f": 1.2}]}], "sin `por`")
    falla("saltos_en fuera del tramo", [{"por": "treinta días", "tipo": "seguir", "dura": "frase", "saltos_en": [{"por": "Mentra", "f": 1.2}]}],
          "no está dentro")

    edicion(tmp, "ad1", [{"por": "zumbido#2"}])
    r = gen(E, "--probar")
    z2 = palabra(WS, "zumbido", 2)
    chk("«zumbido#2» elige la 2.ª (--probar no escribe)", r.returncode == 0 and f"{g(z2['s']) - CUADRO:7.3f}" in r.stdout
        and byts(E / "zooms.json") == antes, r.stdout + r.stderr)
    edicion(tmp, "ad1", [{"por": "nunca más"}, {"por": "Probé"}])
    r = gen(E, "--out", str(tmp / "spam.json"))
    chk("dos zooms a < 2 s → AVISO spam (y escribe igual)", r.returncode == 0 and "AVISO spam" in r.stdout and (tmp / "spam.json").exists(),
        r.stdout + r.stderr)
    edicion(tmp, "ad1", ANCLAS)
    r = gen(E, "--ancla", "Mentra", "--out", str(tmp / "cli.json"))
    zc = [z for z in lee(tmp / "cli.json", []) if z.get("_por") == "zoom_palabra"]
    chk("--ancla pisa a _edicion.json (1 tramo «Mentra», seco 1,12)", r.returncode == 0 and len(zc) == 1 and zc[0]["por"] == "Mentra"
        and zc[0]["tipo"] == "seco" and zc[0]["f"] == 1.12 and "pisa" in r.stdout, r.stdout + r.stderr)
    SEG = {"por": "treinta días", "tipo": "seguir", "f": 1.16, "dura": "frase", "ancla": [0.5, 0.35],
           "saltos_en": [{"por": "bajó", "f": 1.3}, {"por": "el ruido", "f": 1.0}]}
    edicion(tmp, "ad1", [SEG])
    r = gen(E, "--out", str(tmp / "seguir.json"))
    zs = [z for z in lee(tmp / "seguir.json", []) if z.get("_por") == "zoom_palabra"]
    chk("seguir: sus parámetros (saltos_en, ancla) pasan TAL CUAL", r.returncode == 0 and len(zs) == 1 and zs[0]["tipo"] == "seguir"
        and zs[0].get("saltos_en") == SEG["saltos_en"] and zs[0].get("ancla") == [0.5, 0.35] and zs[0]["por"] == "treinta días",
        r.stdout + r.stderr)
    falla("seguir con «deriva» (escala por reloj, XC 17-11 fix 3)", [dict(SEG, deriva=0.03)], "deriva")
    r = gen(E, "--sugerir")
    chk("--sugerir lista candidatas (Mentra, treinta, nunca, sesenta, garantía, la pregunta) y NO escribe",
        r.returncode == 0 and all(x in r.stdout for x in ("Mentra", "treinta", "nunca", "sesenta", "garantía", "cambió"))
        and byts(E / "zooms.json") == antes, r.stdout + r.stderr)
    E2 = tmp / "ad2" / "edit"
    shutil.copytree(E, E2, ignore=shutil.ignore_patterns("*.mp4", "zooms.json"))
    r = gen(E2, "--sugerir")
    chk("--sugerir sin zooms.json previo: no lo crea", r.returncode == 0 and not (E2 / "zooms.json").exists())

    # ── REAL H75 ad3 ───────────────────────────────────────────────────────────────────────────────────────────────────
    if REALES and REAL.exists():
        ER = tmp / "real" / "ad3" / "edit"
        ER.mkdir(parents=True)
        for f in REAL.glob("*.json"):
            shutil.copy2(f, ER / f.name)
        VR = lee(ER / "zooms.json", [])
        edicion(tmp / "real", "ad3", [{"por": "más fuerte", "tipo": "progresivo", "f": 1.10, "dura": "frase"}])
        r = gen(ER)
        chk("real H75 ad3: «más fuerte» (2 veces en el guión) → ERROR con candidatas", r.returncode == 2 and "está 2 veces" in r.stdout,
            r.stdout + r.stderr)
        ANR = [{"por": "más fuerte el pitido", "tipo": "progresivo", "f": 1.10, "dura": "frase"},
               {"por": "Mentra", "tipo": "seco", "f": 1.12, "dura": "efimero"}]
        edicion(tmp / "real", "ad3", ANR)
        r = gen(ER)
        chk("real H75 ad3: corre (rc 0)", r.returncode == 0, r.stdout + r.stderr)
        wr = lee(ER / "timeline.json")["words"]
        i = [k for k in range(len(wr) - 3) if [x["text"].strip(".,") for x in wr[k:k + 4]] == ["más", "fuerte", "el", "pitido"]][0]
        mr = [x for x in wr if x["text"].strip(".,") == "Mentra"][0]
        ESPR = [("más fuerte el pitido", g(wr[i]["s"]) - CUADRO, g(wr[i + 3]["e"])), ("Mentra", g(mr["s"]) - CUADRO, g(mr["e"]))]
        pre = float(lee(ER / "timeline.json").get("prefijo_s") or 0)
        PR = [(a, b, q) for a, b, q in HB.cobertura(ER)] + [(float(z["t0"]), float(z["t1"]), "zoom viejo") for z in VR]
        CR = [c["t"] for c in CA.cortes(ER)] + [float(x) for x in lee(ER / "job.json", {}).get("cortes_forzados") or []]
        revisar("real H75 ad3", lee(ER / "zooms.json", []), VR, PR, CR, ESPR)
    elif REALES:
        print(f"(sin {REAL}: salteo el caso real)")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print("\nTODO PASA" if not FALLAS else f"\n{len(FALLAS)} FALLA(N)")
sys.exit(1 if FALLAS else 0)
