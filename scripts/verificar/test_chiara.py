"""test_chiara.py (29-11) — scripts/chiara/chiara.py: filtro «menores», prompts = armar_v6fmt.py, cola para Cola Flow, montaje = armar_v6.py.
  python -I scripts/verificar/test_chiara.py            (rápido: sin render)
  python -I scripts/verificar/test_chiara.py --render   (+ base/audio/final del V6 a una carpeta de prueba y compara con armar_v6)
DEMOSTRAR: antes del armador, el texto que salía de armar_v6fmt.py (ejemplos/v6-la-ex.textos-armar_v6fmt.md) traía «chica» y
«Mirá qué linda» (los rechazos «menores» de V6 C1) → test_filtro_textos_viejos lo detecta; el armador no los deja pasar."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "chiara"))
import chiara  # noqa: E402

EJ = RAIZ / "scripts" / "chiara" / "ejemplos"
V6 = EJ / "v6-la-ex.json"
FALLAS = []


def ok(cond, msg):
    print(("OK   " if cond else "FALLA ") + msg)
    if not cond:
        FALLAS.append(msg)


def test_filtro_textos_viejos():
    reglas = chiara.reglas_filtro()
    viejo = (EJ / "v6-la-ex.textos-armar_v6fmt.md").read_text(encoding="utf-8")
    _, cambios, errores = chiara.filtrar(viejo, reglas, "textos viejos")
    ok(any("chica" in c for c in cambios) and any("linda" in c.lower() for c in cambios),
       f"el texto viejo de V6 traía frases «menores» que Flow rechazó ({len(cambios)} cambios, {len(errores)} errores)")


def test_filtro_casos():
    r = chiara.reglas_filtro()
    casos = {
        "le muestra la foto de una chica en su celular: «Mirá qué linda.»": "le muestra la foto de una mujer en su celular: «Mirá, es ella.»",
        "el celular en la oreja y la otra mano en el pecho, emocionado": "el celular en la oreja y, boquiabierta, emocionado",
        "Chiara entra al cuarto de su mamá": "Chiara entra al cuarto",
        "la cocina de la casa de sus padres de noche": "la cocina de la casa familiar de noche",
        "«Quiero ganar plata con una tienda online, te muestro cómo.»": "«Quiero salir adelante con una tienda, te cuento.»",
        "Un almacenero de 50 años": "Un almacenera de 50 años",
    }
    for src, esperado in casos.items():
        t, _, e = chiara.filtrar(src, r)
        ok(not e and t == esperado, f"reemplazo «{src[:40]}…» → «{t}»")
    for src in ("Graciela, mamá de Chiara, 52 años", "Un almacenero de 65 años, pelado.", "«Te escribo por privado.»", "¡Qué lindo!"):
        _, _, e = chiara.filtrar(src, r)
        ok(bool(e), f"FALLA con motivo: «{src}» → {e[:1]}")
    v = chiara.cargar(V6)
    v["personajes"]["MAMA"] = "Graciela, mamá de Chiara, 52 años. "
    try:
        chiara.filtrar_video(v)
        ok(False, "filtrar_video no frenó «mamá de Chiara»")
    except chiara.Rechazo as e:
        ok("mamá de Chiara" in str(e) and "filtro_menores.json" in str(e), "filtrar_video frena ANTES de mandar con mensaje claro")


def test_prompts_equivalentes():
    v = chiara.cargar(V6)
    viejo = (EJ / "v6-la-ex.textos-armar_v6fmt.md").read_text(encoding="utf-8")
    ok(chiara.textos(v) == viejo, "prompts SIN filtro = armar_v6fmt.py byte a byte (formato corto V1)")
    vf, cambios = chiara.filtrar_video(v)
    t = chiara.textos(vf)
    ok("chica" not in t and "qué linda" not in t.lower() and "«Mirá, es ella.»" in t, "prompts CON filtro: C1 sale como el envío que pasó")
    ok(sum(1 for c in cambios if c.startswith("B1")) >= 2 and not any(c.startswith(("B2", "B4", "B12b")) for c in cambios),
       f"el filtro sólo toca C1 (+ lo que diga el resto): {[c[:30] for c in cambios]}")
    ok(t.count("Cada una mira a la persona con la que habla") == 4, "mirada en los 4 clips, no en el CTA")


def test_cola():
    v, _ = chiara.filtrar_video(chiara.cargar(V6))
    c = chiara.cola(v)
    ok(c["proyecto"] == "f498d226-5f03-4774-9cca-8af49502585e" and c["ignorar_ajenas"] is True and c["resolucion_minima"] == "720p",
       "cola con SU proyecto (Chiara V5), ignorar_ajenas y 720p")
    vids = [i for i in c["items"] if i["tipo"] == "video_aroll"]
    ok(len(vids) == 5 and all(i["modelo"] == "omni" and i["copias"] == 1 and i["modo"] == "Ingredientes" for i in vids), "5 videos Omni ×1 Ingredientes")
    ok([i["dur"] for i in vids] == ["8 s", "6 s", "6 s", "6 s", "8 s"], "duraciones 8/6/6/6/8")
    ok(vids[0]["ingredientes"] == ["CH MADRE CHIARA", "CH6 HOJA"] and vids[-1]["ingredientes"] == ["CH MADRE CHIARA"]
       and vids[0]["depende_de"] == ["ch6-IMG-HOJA"], "ingredientes por nombre + la hoja antes que sus videos")
    ok(vids[0]["destino"] == "Downloads/CHIARA-V6-2026-11-29/flow/ch6-B1.mp4", "destino fijo flow/<prefijo>-<id>.mp4")
    img = [i for i in c["items"] if i["tipo"] == "imagen"]
    ok(len(img) == 1 and img[0]["modelo_imagen"] == "Nano Banana 2.1" and img[0]["calidad_imagen"] == "Medio", "imagen Nano Banana 2.1 «Medio»")
    cf = (RAIZ / "scripts/flow/extension-v2/comun.js").read_text(encoding="utf-8")
    faltan = [k for k in ("modelo_imagen", "calidad_imagen", "ingredientes", "dur", "copias", "modelo", "destino") if f"'{k}'" not in cf]
    ok(not faltan or faltan == ["ingredientes"], f"campos de ítem que Cola Flow conoce (CF.CAMPOS): faltan {faltan}")


def test_guion_montaje():
    """el guion del montaje (subs) = el GUION de armar_v6.py (con el filtro aplicado, C1 dice «Mirá, es ella.»)"""
    v, _ = chiara.filtrar_video(chiara.cargar(V6))
    g = {c["id"]: chiara.guion(c) for c in v["clips"]}
    viejo = Path(r"C:/Users/user/Downloads/CHIARA-V6-2026-11-29/armar_v6.py")
    if not viejo.exists():
        print("(sin armar_v6.py: salteo)")
        return
    spec = importlib.util.spec_from_file_location("armar_v6", viejo)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    ok(g == {k: list(x) for k, x in m.GUION.items()}, "guion del montaje = GUION de armar_v6.py")
    mon = chiara.Montaje(v, work=m.WORK)
    if not (m.WORK / "elegidos.json").exists():
        return
    s1, p1, d1 = mon.timeline()
    s2, p2, d2 = m.timeline()
    ok(abs(d1 - d2) < 1e-9 and [(a, str(b), c, d, e) for a, b, c, d, e in s1] == [(a, str(b), c, d, e) for a, b, c, d, e in s2] and p1 == p2,
       f"timeline (cortes y palabras) = armar_v6.py ({d1:.2f} s)")


def test_render():
    import hashlib
    import shutil
    import subprocess
    v, _ = chiara.filtrar_video(chiara.cargar(V6))
    viejo = Path(r"C:/Users/user/Downloads/CHIARA-V6-2026-11-29/_work")
    work = Path(sys.argv[sys.argv.index("--render") + 1]) if len(sys.argv) > sys.argv.index("--render") + 1 else Path.cwd() / "_test_chiara"
    work.mkdir(parents=True, exist_ok=True)
    for f in viejo.glob("*.words.json"):
        shutil.copy2(f, work / f.name)
    shutil.copy2(viejo / "elegidos.json", work / "elegidos.json")
    mon = chiara.Montaje(v, work=work, fin=work)
    mon.paso_base()
    md5 = lambda p: subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:v", "-f", "md5", "-"], capture_output=True, text=True).stdout.strip()
    ok(md5(work / "base_v.mp4") == md5(viejo / "base_v.mp4"), "base_v.mp4: mismos cuadros que armar_v6 (md5 de video decodificado)")
    h = lambda p: hashlib.sha1(Path(p).read_bytes()).hexdigest()
    if h(work / "voz.wav") == h(viejo / "voz.wav") and (viejo / "voz_sep").exists():
        shutil.copytree(viejo / "voz_sep", work / "voz_sep", dirs_exist_ok=True)
        (work / "voz_sep" / ".fuente").write_text(h(work / "voz.wav"))
        ok(True, "voz.wav idéntico a armar_v6 → reuso su voz aislada")
    mon.paso_audio()
    mon.paso_final(mon.salida())
    fin_viejo = Path(r"C:/Users/user/Downloads/FINAL CLAUDE/CHIARA/chiara-la-ex.mp4")
    if fin_viejo.exists():
        r = subprocess.run(["ffmpeg", "-i", str(mon.salida()), "-i", str(fin_viejo), "-lavfi", "psnr", "-f", "null", "-"],
                           capture_output=True, text=True, errors="ignore").stderr
        ps = r[r.rfind("average:"):].split()[0] if "average:" in r else "?"
        print("PSNR final vs FINAL CLAUDE/CHIARA/chiara-la-ex.mp4:", ps)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    test_filtro_textos_viejos()
    test_filtro_casos()
    test_prompts_equivalentes()
    test_cola()
    test_guion_montaje()
    if "--render" in sys.argv:
        test_render()
    print(f"\n{len(FALLAS)} falla(s)" if FALLAS else "\nTODO OK")
    sys.exit(1 if FALLAS else 0)
