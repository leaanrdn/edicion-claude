# -*- coding: utf-8 -*-
"""test_sync_sub_job.py — 11-11 (H29 diversif.: 4/6 correcciones con `job.json` a mano; ad1/ad7 con 0 eventos KCaja):
`editar.sync_sub_job` / `editar.sincronizar_sub_job` = TODAS las claves de sub de `_edicion.json` → job antes de `subs`.
(1) EN SECO sobre la tanda real (default H29): cada pieza da 0 cambios (ya estaban arregladas a mano) y NINGÚN archivo de la
tanda cambia (sha antes/después) · (2) COPIA en un temporal de cada job de la tanda, con las claves que declara su
`_edicion.json` BORRADAS y, en k-bold, `karaoke: false` + `karaoke_color` metidos → `sincronizar_sub_job` lo deja IGUAL al
original, con backup en `edit/_viejos/` · (3) casos sintéticos: manda `_edicion.json`, sin la clave el job queda, k-bold sin
`karaoke`/`karaoke_color` (+ aviso sin `karaoke_caja`), font del `_default` no pisa, caja/fix/rotulos nunca pasan, `-n` no escribe.
Uso: PYTHONIOENCODING=utf-8 python -P scripts/verificar/test_sync_sub_job.py [TANDA=H29] [--tmp <dir>]   (exit 0 = pasa)
"""
import contextlib
import hashlib
import io
import json
import shutil
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts"))
sys.stdout.reconfigure(encoding="utf-8")

import editar  # noqa: E402

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def wj(p, d):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")


def rj(p):
    return json.loads(p.read_text(encoding="utf-8"))


def callado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as b:
        r = fn(*a, **k)
    return r, b.getvalue()


def sha_tanda(t):
    """sha de `_edicion.json` y de cada `adN/edit/job.json` (lo único que el sync podría tocar)."""
    fs = [t / "_edicion.json"] + sorted(t.glob("*/edit/job.json"))
    return {str(f): hashlib.sha256(f.read_bytes()).hexdigest() for f in fs if f.exists()}


def piezas_de(t):
    return sorted(p.parent.parent.name for p in t.glob("*/edit/job.json"))


def real(nombre, base):
    t = Path.home() / "Downloads" / nombre
    if not (t / "_edicion.json").exists():
        print(f"(sin {t}/_edicion.json: se saltean (1) y (2))")
        return
    antes = sha_tanda(t)
    cfg, _ = callado(editar.Cfg, t)
    # ---- (1) en seco sobre la tanda real ----
    for p in piezas_de(t):
        jj = rj(t / p / "edit" / "job.json")
        (nuevo, cambios, avisos), out = callado(editar.sync_sub_job, jj, cfg, p,
                                                editada=(t / p / "edit" / "final.mp4").exists())   # como sincronizar_sub_job
        chk(f"(1) {nombre} {p}: sync en seco = 0 cambios", not cambios,
            "; ".join(f"{k}: {a!r} → {d!r}" for k, a, d, _ in cambios))
        for a in avisos:
            print(f"      aviso {p}: {a}")
    chk(f"(1) {nombre}: ningún job ni _edicion.json cambió", sha_tanda(t) == antes)
    # ---- (2) copia con las claves borradas → restaurada ----
    tc = base / f"{nombre}-copia"
    tc.mkdir(parents=True, exist_ok=True)
    shutil.copy2(t / "_edicion.json", tc / "_edicion.json")
    ed = rj(t / "_edicion.json")
    cfgc, _ = callado(editar.Cfg, tc)
    for p in piezas_de(t):
        orig = rj(t / p / "edit" / "job.json")
        pz = ed.get(p, {})
        borrar = [k for k in (*editar.CLAVES_SUB_JOB, "estilo", "font", "peso", "silueta_fuerza", "tracking_pct") if k in orig
                  and (k in pz or k == "tracking_pct" or (k == "estilo" and "estilo" in ed.get("_default", {})))]
        roto = {k: v for k, v in orig.items() if k not in borrar}
        kb = editar.es_kbold(orig)
        if kb:
            roto.update({"karaoke": False, "karaoke_color": "&H00FFFF"})   # lo que dejaba el armado viejo / la línea ~1009
        job = tc / p / "edit" / "job.json"
        wj(job, roto)
        if (t / p / "edit" / "final.mp4").exists():      # (22-11) editada/entregada: el sync no le pisa el tracking
            (job.parent / "final.mp4").write_bytes(b"0")
        cambios, out = callado(editar.sincronizar_sub_job, job, cfgc, p)
        quedo = rj(job)
        dif = {k: (orig.get(k), quedo.get(k)) for k in set(orig) | set(quedo) if orig.get(k) != quedo.get(k)}
        chk(f"(2) {p}: borradas {len(borrar)} ({', '.join(borrar)}){' + karaoke:false en k-bold' if kb else ''} → "
            f"restaurado igual al original", not dif, dif)
        if kb:
            chk(f"(2) {p}: k-bold sin `karaoke` ni `karaoke_color` en el job", "karaoke" not in quedo and "karaoke_color" not in quedo)
        baks = list((job.parent / "_viejos").glob("job.antes-sync-sub-*.json"))
        chk(f"(2) {p}: backup del job antes de escribir", len(baks) == 1 and rj(baks[0]) == roto)
        chk(f"(2) {p}: 1 línea por clave cambiada", 0 < len(cambios) == out.count("sub del job:"), out)
    chk(f"(2) {nombre} real intacta tras la copia", sha_tanda(t) == antes)


def sinteticos(base):
    t = base / "R99"
    job = t / "ad1" / "edit" / "job.json"

    def corrida(ed, jj, dry=False, editada=False):
        wj(t / "_edicion.json", ed)
        wj(job, jj)
        shutil.rmtree(job.parent / "_viejos", ignore_errors=True)
        (job.parent / "final.mp4").unlink(missing_ok=True)
        if editada:
            (job.parent / "final.mp4").write_bytes(b"0")
        cfg, _ = callado(editar.Cfg, t)
        cambios, out = callado(editar.sincronizar_sub_job, job, cfg, "ad1", dry)
        return rj(job), cambios, out

    # manda _edicion.json: claves que antes NO llegaban (karaoke_caja, shadow_style, sub_salida, revela_ms…)
    J, c, out = corrida({"ad1": {"estilo": "montserrat2", "mayus": True, "sub_entrada": {"tipo": "pop"}, "shadow_style": "off",
                                 "revela_ms": 90, "sub_salida": {"tipo": "fade"}, "sub": 110, "karaoke": True}},
                        {"estilo": "montserrat2", "mayus": False, "sub": 134, "karaoke": False, "tracking_pct": 0})
    chk("(3) manda _edicion.json (mayus, sub_entrada, shadow_style, revela_ms, sub_salida, sub, karaoke true)",
        J["mayus"] is True and J["sub_entrada"] == {"tipo": "pop"} and J["shadow_style"] == "off" and J["revela_ms"] == 90
        and J["sub_salida"] == {"tipo": "fade"} and J["sub"] == 110 and J["karaoke"] is True, J)
    chk("(3) una línea por clave cambiada (7)", out.count("sub del job:") == 7 == len(c), out)
    # sin la clave en _edicion.json → el job queda
    J, c, _ = corrida({"ad1": {"estilo": "1"}}, {"estilo": "1", "sub": 112, "karaoke": True, "revela": True, "tracking_pct": 0,
                                                  "silueta_fuerza": 0.6, "shadow_style": "silueta", "mayus": False})
    chk("(3) sin la clave en _edicion.json el job queda como está", not c and J["sub"] == 112 and J["silueta_fuerza"] == 0.6, c)
    # karaoke false explícito (no k-bold) se escribe aunque el job no traiga la clave (28-10)
    J, c, _ = corrida({"ad1": {"estilo": "2", "karaoke": False}}, {"estilo": "2", "tracking_pct": 0})
    chk("(3) karaoke false explícito (no k-bold) llega al job", J.get("karaoke") is False, J)
    # k-bold: false → se borra · true de _edicion.json no entra · color fuera · aviso sin karaoke_caja
    J, c, out = corrida({"ad1": {"estilo": "5", "karaoke_caja": "verde", "mayus": False}},
                        {"estilo": "5", "karaoke": False, "tracking_pct": 0})
    chk("(3) k-bold: `karaoke: false` se BORRA y llega karaoke_caja/mayus",
        "karaoke" not in J and J.get("karaoke_caja") == "verde" and J.get("mayus") is False, J)
    J, c, out = corrida({"ad1": {"estilo": "5", "karaoke": True, "karaoke_caja": "amarillo"}},
                        {"estilo": "5", "karaoke": False, "karaoke_color": "&H00FFFF", "tracking_pct": 0})
    chk("(3) k-bold con `karaoke: true` en _edicion.json (H70 ad4): ni karaoke ni karaoke_color en el job",
        "karaoke" not in J and "karaoke_color" not in J and J.get("karaoke_caja") == "amarillo", J)
    J, c, out = corrida({"ad1": {"estilo": "5", "karaoke": False}}, {"estilo": "5", "karaoke": False, "tracking_pct": 0})
    chk("(3) k-bold sin karaoke_caja → aviso en 1 línea", out.count("SIN `karaoke_caja`") == 1 and "karaoke" not in J, out)
    J, c, out = corrida({"ad1": {"estilo": "montserrat2", "karaoke_caja": "rosa"}}, {"estilo": "montserrat2", "tracking_pct": 0})
    chk("(3) karaoke_caja con estilo sin karaoke → aviso «0 KCaja»", "0 KCaja" in out, out)
    # el karaoke_vs_kbold del cierre da verde sobre lo que deja el sync
    sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
    import karaoke_vs_kbold as KK
    J, c, _ = corrida({"ad1": {"estilo": "5", "karaoke": True, "karaoke_caja": "azul"}},
                      {"estilo": "5", "karaoke": True, "karaoke_color": "&HFFFFFF", "tracking_pct": 0})
    rc, _ = callado(KK.main, [str(job)])
    chk("(3) karaoke_vs_kbold verde sobre el job sincronizado", rc == 0)
    # font del _default no pisa; la de la pieza sí; caja/fix/rotulos/presets nunca pasan
    J, c, _ = corrida({"_default": {"font": "Poppins"}, "ad1": {"estilo": "2", "caja": True, "caja_color": "rojo",
                                                                "fix": {"5000": "cinco mil"}, "rotulos": [{"t": 1}],
                                                                "presets": [{"preset": "x"}]}},
                      {"estilo": "2", "font": "Roboto", "tracking_pct": 0, "fix": {"a": "b"}})
    chk("(3) font del _default NO pisa; caja/caja_color/fix/rotulos/presets NO pasan al job",
        J["font"] == "Roboto" and not {"caja", "caja_color", "rotulos", "presets"} & set(J) and J["fix"] == {"a": "b"}, J)
    # estilo y silueta (absorbe propagar_silueta: 60 → 0.6)
    J, c, _ = corrida({"ad1": {"estilo": "palabra", "silueta_fuerza": 60}}, {"estilo": "montserrat2", "tracking_pct": 0})
    chk("(3) estilo y silueta_fuerza 60 → 0.6 llegan", J["estilo"] == "palabra" and J["silueta_fuerza"] == 0.6, J)
    # ugc-dinámico: sólo silueta
    J, c, _ = corrida({"ad1": {"estilo": "ugc-dinamico", "mayus": True, "silueta_fuerza": 0.5}}, {"estilo": "presets"})
    chk("(3) ugc-dinámico: sólo silueta (ni estilo ni mayus)", J == {"estilo": "presets", "silueta_fuerza": 0.5}, J)
    # (22-11, Leandro) INTER −74 le gana a «sin espaciado negativo»: default = el del PRESET de inter; el resto sigue en 0
    chk("(4) tracking_preset lee subs.ESTILOS: inter −7,4 · montserrat2/palabra −12 (en el preset) · 5 = 0",
        editar.tracking_preset("inter") == -7.4 and editar.tracking_preset("montserrat2") == -12
        and editar.tracking_preset("palabra") == -12 and editar.tracking_preset("5") == 0,
        {e: editar.tracking_preset(e) for e in ("inter", "montserrat2", "palabra", "5")})
    J, c, _ = corrida({"ad1": {"estilo": "inter"}}, {"estilo": "montserrat2", "tracking_pct": 0})
    chk("(4) pieza NUEVA estilo inter sin tracking en _edicion.json → job con tracking_pct −7,4 (antes 0)",
        J.get("estilo") == "inter" and J.get("tracking_pct") == -7.4, J)
    J, c, _ = corrida({"ad1": {"estilo": "inter"}}, {"estilo": "inter"})
    chk("(4) inter nueva con job SIN la clave → −7,4", J.get("tracking_pct") == -7.4, J)
    J, c, _ = corrida({"ad1": {"estilo": "inter", "tracking_pct": 0}}, {"estilo": "inter"})
    chk("(4) tracking_pct EXPLÍCITO en _edicion.json manda (inter con 0 → 0)", J.get("tracking_pct") == 0, J)
    J, c, _ = corrida({"_default": {"tracking_pct": -3}, "ad1": {"estilo": "inter"}}, {"estilo": "inter"})
    chk("(4) tracking_pct del _default también manda (−3)", J.get("tracking_pct") == -3, J)
    J, c, _ = corrida({"ad1": {"estilo": "inter"}}, {"estilo": "inter", "tracking_pct": 0}, editada=True)
    chk("(4) inter YA EDITADA (edit/final.mp4) con 0 en el job → queda 0 (lo entregado no se pisa)", not c and J["tracking_pct"] == 0, c)
    J, c, _ = corrida({"ad1": {"estilo": "inter"}}, {"estilo": "inter", "tracking_pct": -7.4}, editada=True)
    chk("(4) inter editada después del 22-11 (−7,4 en el job) → queda −7,4", not c and J["tracking_pct"] == -7.4, c)
    for e in ("montserrat2", "palabra", "5", "1", "poppins"):
        J, c, _ = corrida({"ad1": {"estilo": e}}, {"estilo": e})
        chk(f"(4) estilo {e} (nueva, sin la clave): tracking_pct 0 como hasta hoy", J.get("tracking_pct") == 0, J)
    # -n: dice y no escribe
    J, c, out = corrida({"ad1": {"estilo": "5", "karaoke_caja": "verde"}}, {"estilo": "5", "karaoke": False}, dry=True)
    chk("(3) -n: imprime los cambios y NO escribe ni hace backup",
        c and "[DRY" in out and J == {"estilo": "5", "karaoke": False} and not (job.parent / "_viejos").exists(), out)


def main(a):
    nombre = next((x for x in a if not x.startswith("-") and (a.index(x) == 0 or a[a.index(x) - 1] != "--tmp")), "H29")
    base = Path(tempfile.mkdtemp(prefix="test_sync_sub_", dir=a[a.index("--tmp") + 1] if "--tmp" in a else None))
    try:
        real(nombre, base)
        sinteticos(base)
    finally:
        shutil.rmtree(base, ignore_errors=True)
    print("\n" + (f"FALLAN {len(fallas)}: {fallas}" if fallas else "OK"))
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
