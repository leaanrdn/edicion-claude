"""elegir_musica.py — (4) la canción de cada pieza sale de cruzar el TONO del guión con el ÁNIMO de la pista.

Leandro, 2026-09-24: *«el 4 sería muy bueno implementarlo»* — antes se repartían 1:1 al azar
(«monton tiene 7 tracks y R64 son 7 piezas»). Sigue valiendo UNA canción por video sin repetir en
la tanda; lo que cambia es QUÉ canción va con QUÉ pieza.

    python scripts/musica/elegir_musica.py <TANDA>              # propone (no escribe)
    python scripts/musica/elegir_musica.py <TANDA> --escribir   # pone "music" en <TANDA>/_edicion.json
    flags: --todas (incluye piezas ya entregadas; por default sólo las que no tienen final)

TONOS (misma palabra para la pieza y para la pista):
  emotiva  — íntima, melancólica: el dolor, la resignación, el testimonio que se quiebra
  calida   — cercana y esperanzada: el testimonio del alivio, la pareja, el «ahora duerme»
  seria    — neutra, que no distrae: autoridad, educacional, checklist, mecanismo
  alegre   — liviana, positiva: unboxing, oferta, resultado celebrado
  energica — pulso alto: VO sobre b-roll, timeline, cortes rápidos

De dónde sale cada lado:
  · PISTA: `MUSIC/monton/_animo.json` ({"pista.WAV": "calida" | ["calida","alegre"]}) — la etiqueta
    de Leandro MANDA (+3). Sin etiqueta, se estima de los rasgos de `analizar_musica.py`
    (actividad = pulso + percusión; valencia = modo × confianza + brillo), en z contra el pool.
  · PIEZA: `"tono"` en `_edicion.json` de la pieza MANDA. Sin él, se infiere de la fila de la
    MATRIZ en `<TANDA>/_ESTADO.md` (formato · dinámica · ángulo) por palabras clave, y se imprime
    «(inferido)» para que se corrija declarándolo.
El reparto es ÓPTIMO sobre toda la tanda (no pieza por pieza): cada pista una sola vez.
"""
import itertools, json, re, sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from analizar_musica import ficha, POOL  # noqa: E402

TONOS = ("emotiva", "calida", "seria", "alegre", "energica")
CLAVES = [  # (regex sobre formato+dinámica+ángulo de la matriz, tono) — la PRIMERA que pega
    (r"resign|rindi|dolor|miedo|abandon", "emotiva"),
    (r"b-?roll|timeline|semana|vo sobre", "energica"),
    (r"pareja|marido|testimon|1ª persona|primera persona|alivio", "calida"),
    (r"unboxing|oferta|promo|bof|2x1", "alegre"),
    (r"autoridad|doctor|m[eé]dic|otorrino|fono|checklist|se[ñn]ales|mecanismo|charla|educa|animado", "seria"),
]


def tono_de_pieza(tanda: Path, pieza: str, cfg: dict):
    if cfg.get("tono"):
        return cfg["tono"], "declarado"
    est = tanda / "_ESTADO.md"
    n = str(cfg.get("n", pieza.lstrip("c")))
    if est.exists():
        for ln in est.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\|\s*" + re.escape(n) + r"\s*\|(.+)", ln)
            if m:
                txt = m.group(1).lower()
                for rx, t in CLAVES:
                    if re.search(rx, txt):
                        return t, "inferido"
                break
    return "seria", "default"


def perfiles(pistas):
    F = [ficha(p) for p in pistas]
    z = lambda v: (np.array(v) - np.mean(v)) / (np.std(v) + 1e-9)
    act = z([f["rasgos"]["pulso"] for f in F]) + z([f["rasgos"]["percusion"] for f in F])
    val = np.array([(0.8 if f["modo"] == "mayor" else -0.8) * f["tonalidad_conf"] for f in F]) \
        + 0.5 * z([f["rasgos"]["brillo"] for f in F])
    etq = {}
    ap = POOL / "_animo.json"
    if ap.exists():
        etq = json.load(open(ap, encoding="utf-8"))
    out = []
    for f, a, v in zip(F, act, val):
        s = {"emotiva": -a - v, "calida": -0.5 * a + v, "seria": -abs(a) - abs(v) + 0.5,
             "alegre": v + 0.5 * a, "energica": 1.2 * a}
        e = etq.get(f["pista"])
        for t in ([e] if isinstance(e, str) else (e or [])):
            if t in s:
                s[t] += 3.0
        out.append({"pista": f["pista"], "act": round(float(a), 2), "val": round(float(v), 2),
                    "score": s, "etiqueta": e})
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    tanda = Path(sys.argv[1]).resolve() if Path(sys.argv[1]).exists() else Path.home() / "Downloads" / sys.argv[1]
    if not tanda.exists():                        # 16-10: carpeta con el TIPO (H29-REF) / en Downloads/FOUNDER/
        sys.path.append(str(Path(__file__).resolve().parents[1] / "comun"))
        import tanda_nombre as _TN
        tanda = _TN.dl_o(sys.argv[1], True)
    E = json.load(open(tanda / "_edicion.json", encoding="utf-8"))
    piezas = [k for k in E if not k.startswith("_")]
    if "--todas" not in sys.argv:
        fin = Path.home() / "Downloads" / "FINAL CLAUDE"
        piezas = [k for k in piezas if not (fin / f"{tanda.name}-{k}.mp4").exists()]
    if not piezas:
        return print("todas las piezas ya están entregadas (--todas para ver el reparto completo)")
    pistas = sorted(POOL.glob("*.[wWmM][aApP][vV3]"))
    usadas = {E[k].get("music", "").split("/")[-1] for k in E if not k.startswith("_") and k not in piezas}
    libres = [p for p in pistas if p.name not in usadas] if "--todas" not in sys.argv else pistas
    P = {p["pista"]: p for p in perfiles(pistas)}
    # Pieza con música FIJA de su referencia (`referencias/…`, Leandro 30-09): no entra al reparto por tono.
    piezas = [k for k in piezas if not str(E[k].get("music", "")).startswith("referencias/")]
    tonos = {k: tono_de_pieza(tanda, k, E[k]) for k in piezas}
    # Tono inventado en `_edicion.json` (01-10: «testimonial» → KeyError mudo): decir cuáles valen.
    VALIDOS = ("emotiva", "calida", "seria", "alegre", "energica")
    malos = {k: t[0] for k, t in tonos.items() if t[0] not in VALIDOS}
    if malos:
        print(f"!! tono inválido en _edicion.json: {malos} — valen: {' · '.join(VALIDOS)}")
        return 2
    if not piezas:
        return print("ninguna pieza por repartir (las que quedan llevan la música de su referencia)")
    if len(libres) < len(piezas):
        print(f"!! {len(piezas)} piezas y {len(libres)} pistas libres: alguna se repite con una pieza entregada")
        libres = pistas
    best, mejor = None, -1e9
    # ⛔ MENOS PISTAS QUE PIEZAS (FOUNDER R1, 28-09: 7 pistas en todo `monton/`, 9 piezas): `permutations(libres, 9)`
    # de 7 es VACÍO y el script moría con «'NoneType' object is not iterable». Se reparten sin repetir las primeras
    # len(libres) piezas y el resto toma su mejor pista, marcada REPITE (avisar a Leandro: faltan pistas en el pool).
    n_perm = min(len(piezas), len(libres))
    combos = itertools.permutations(libres, n_perm) if len(libres) <= 9 else [libres[:n_perm]]
    for perm in combos:
        s = sum(P[p.name]["score"][tonos[k][0]] for k, p in zip(piezas, perm))
        if s > mejor:
            mejor, best = s, perm
    best = list(best or [])
    for k in piezas[len(best):]:
        best.append(max(libres, key=lambda p: P[p.name]["score"][tonos[k][0]]))
        print(f"!! {k}: REPITE pista ({best[-1].name}) — el pool no alcanza para una por video")
    print(f"{'pieza':6} {'tono':9} {'de dónde':10} {'pista propuesta':28} {'ajuste':>6}   hoy")
    for k, p in zip(piezas, best):
        t, org = tonos[k]; sc = P[p.name]["score"][t]
        hoy = E[k].get("music", "—").split("/")[-1]
        print(f"{k:6} {t:9} {org:10} {p.name:28} {sc:6.2f}   {hoy}{'' if hoy != p.name else '  (igual)'}")
    sin = [p for p in P.values() if not p["etiqueta"]]
    if sin:
        print(f"\n⚠ {len(sin)} pista(s) sin etiqueta en MUSIC/monton/_animo.json — el ánimo se ESTIMA de los rasgos:")
        for p in sin:
            t = max(p["score"], key=p["score"].get)
            print(f"   {p['pista'][:28]:28} actividad {p['act']:+.2f} · valencia {p['val']:+.2f} → parece «{t}»")
    if "--escribir" in sys.argv:
        for k, p in zip(piezas, best):
            E[k]["music"] = f"monton/{p.name}"
            E[k]["_music"] = f"elegir_musica.py: tono «{tonos[k][0]}» ({tonos[k][1]}) × pista (2026-09-24)"
        json.dump(E, open(tanda / "_edicion.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(f"\nescrito en {tanda / '_edicion.json'}")


if __name__ == "__main__":
    main()
