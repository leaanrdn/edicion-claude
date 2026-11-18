# -*- coding: utf-8 -*-
"""Prueba del gate `audio_vs_sub` (lo que DICE el audio del entregable contra lo que MUESTRA el subtítulo quemado).

    "C:\\Program Files\\Python312\\python.exe" scripts/verificar/test_audio_vs_sub.py      (PYTHONUTF8=1)

⛔ POR QUÉ EXISTE (18-11, H77 ad3 V2, Leandro: «"entonces les respondimos así" se escucha mal»): el clip OFERTA-1 decía
«les respondo. Mirá todo lo que trajimos» y el editor puso en el job el `fix` «respondo» → «respondimos así» para que el
sub dijera el GUIÓN. `subs_vs_guion` (sub contra guión) quedó verde justamente por eso, y `coherencia` (audio contra guión)
dio rojo pero es declarable y quedó «aceptado». Nadie comparaba el AUDIO con el SUB.

Copié la forma de `scripts/verificar/test_voz_vs_ficha.py` (chequeo/saltear, entregables reales; si el archivo ya no está,
el caso se SALTEA, no falla).

Casos:
  1. PURO  candidatas: «respondo» ↔ «respondimos así» → sí · lo que Whisper escribe distinto y suena igual (antojo/antojos,
           o slim/oslim, belia/velia, chingo/ginkgo, mientras/mentra, «5 .000»/«cinco mil», bajo/abajo…) → no · audio con
           palabras que el sub no muestra (ocultar_sub, cartel) → no · número distinto → sí · palabra REPETIDA en el sub
           («para para», «lados. lados») → sí
  2. PURO  confirmar con la re-transcripción AISLADA: la palabra aparece → resuelta · repetida en el sub y una sola vez en
           el audio → rojo igual
  3. REAL V2   `_viejos/H77-ad3-V2-respondo.mp4` (audio «les respondo») contra el sub con «respondimos así» → ROJO
  4. REAL V3   `H77-V2/H77-ad3.mp4` entregado: SIN rojo en «respondimos» (la toma nueva lo dice) · ROJO en «para para» /
               «lados. lados» (45-48 s: el sub los quema dos veces y el audio los dice una — defecto real del entregable)
  5. FP    los otros 5 finales de H77-V2 (ad1 ad2 ad4 ad5 ad6) → verdes
  6. barrido de 48 piezas: H71-LEAN ad1 «Shingo» (= ginkgo) verde · H70-LEAN ad6 «acá»/«aquí» y H72-LEAN ad5
     «pedís»/«pediste» ROJOS (3 Whisper sin prompt coinciden: Veo dijo otra cosa que el guión y el sub quemó el guión)
"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
try:
    import audio_vs_sub as AVS  # noqa: E402
except ImportError as e:
    AVS = None
    _err = e

DL = Path.home() / "Downloads"
FIN = DL / "FINAL CLAUDE" / "H77-V2"
H77 = DL / "H77"
ok = True


def chequeo(bien, nom, detalle):
    global ok
    ok &= bool(bien)
    print(f"  {'✅' if bien else '⛔'} {nom}")
    print(f"       {detalle}")


def saltear(nom, falta):
    print(f"  ·· SALTEADO {nom} (no está {falta})")


if AVS is None or not all(hasattr(AVS, f) for f in ("tokens_audio", "tokens_sub", "candidatas", "confirmar", "revisar")):
    chequeo(False, "existe audio_vs_sub con tokens_audio/tokens_sub/candidatas/confirmar/revisar",
            f"NO ({_err if AVS is None else 'faltan funciones'}): ningún control compara el AUDIO del entregable con el SUB "
            "quemado — «les respondo» con el sub «respondimos así» pasa (subs_vs_guion verde, coherencia aceptada)")
    print("\n⛔ test_audio_vs_sub FALLA")
    sys.exit(1)


def A(txt, t0=0.0, paso=0.3):
    """Audio falso: cada palabra cruda dura `paso` s (forma de `transcribir_entregable`)."""
    return AVS.tokens_audio([{"text": " " + w, "start": t0 + k * paso, "end": t0 + (k + 1) * paso}
                             for k, w in enumerate(txt.split())])


def S(txt, t0=0.0, paso=0.3):
    """Sub falso: (palabra, t, dur) como `subs_vs_guion.leer_ass`."""
    return AVS.tokens_sub([(w, t0 + k * paso, paso) for k, w in enumerate(txt.split())])


def cands(audio, sub):
    return [" ".join(c["relevantes"]) for c in AVS.candidatas(A(audio), S(sub))]


print("1 · PURO: qué diferencia es candidata")
c = cands("me dijeron que era muy caro entonces les respondo", "me dijeron que era muy caro entonces les respondimos así")
chequeo(any("respondimos" in x for x in c), "«les respondo» (audio) ↔ «les respondimos así» (sub) → candidata", f"{c}")
for au, su in (("antojo", "antojos"), ("piensas", "piensa"), ("de bajo", "de abajo"), ("o slim", "oslim"),
               ("reacelerada", "re acelerada"), ("belia", "velia"), ("chingo", "ginkgo"), ("Shingo", "ginkgo"),
               ("gingoviloba", "Ginkgo Biloba"), ("mientras", "Mentra"), ("aparezcan", "aparezca en"), ("mejor", "mejora"),
               ("más de 5 .000 personas", "más de cinco mil personas"), ("son 5.000 pesos", "son 5000 pesos")):
    c = cands(f"hola vos {au} y chau", f"hola vos {su} y chau")
    chequeo(not c, f"Whisper escribe «{au}», el sub «{su}» → no es candidata", f"{c}")
c = cands("y a los días de antes se fue", "y los días se fue")
chequeo(not c, "el audio dice palabras que el sub no muestra (ocultar_sub / cartel) → no es candidata", f"{c}")
c = cands("tomá tres gotas por día", "tomá dos gotas por día")
chequeo(any("2" in x for x in c), "«tres» (audio) ↔ «dos» (sub): número distinto → candidata", f"{c}")
c = cands("ideal para llevarlo a todos lados está en descuento",
          "Ideal para para llevarlo a todos lados. lados Está en descuento")
chequeo(any("para" in x for x in c) and any("lados" in x for x in c),
        "sub «para para» / «lados. lados» con el audio diciéndolas una vez → candidatas (H77 ad3 V3, 46 s)", f"{c}")

print("2 · PURO: la re-transcripción AISLADA confirma o resuelve")
au, su = A("hola vos tomá el gotero y chau"), S("hola vos tomá el gotero sublingual y chau")
c = AVS.candidatas(au, su)
r = [AVS.confirmar(x, au, su, None, 3.0, aislado=lambda src, i, f: ("vos tomá el gotero sublingual y", i, f)) for x in c]
chequeo(c and not any(r), "Whisper largo se comió «sublingual», el tramo aislado la oye → resuelta (no rojo)", f"{r}")
au, su = A("ideal para llevarlo a todos lados está"), S("ideal para llevarlo a todos lados lados está")
c = AVS.candidatas(au, su)
r = [AVS.confirmar(x, au, su, None, 3.0, aislado=lambda src, i, f: ("para llevarlo a todos lados. Está", i, f)) for x in c]
chequeo(c and all(r), "«lados» 2 veces en el sub, 1 en el tramo aislado → rojo igual", f"{r}")

print("3 · REAL V2: el audio dice «les respondo», el sub «respondimos así»")
v2 = FIN / "_viejos" / "H77-ad3-V2-respondo.mp4"
ass3 = H77 / "ad3" / "edit" / "master.ass"
# El master.ass de la V2 no quedó guardado: el de la V3 muestra en OFERTA-1 el MISMO texto que la V2 quemaba con el `fix`
# («…entonces les respondimos así»), que es lo que la toma nueva dice; contra el audio de la V2 es la V2.
if v2.exists() and ass3.exists():
    rc, rojos = AVS.revisar(H77, "ad3", video=v2, ass=ass3)
    chequeo(rc == 1 and any("respondimos" in " ".join(x["relevantes"]) for x in rojos),
            "V2: ROJO en «respondimos así» (el audio dice «les respondo»)",
            f"rc {rc} · rojos {[(round(x['t'], 2), ' '.join(x['relevantes'])) for x in rojos]}")
else:
    saltear("V2", v2 if not v2.exists() else ass3)

print("4 · REAL V3: el ad3 entregado")
v3 = FIN / "H77-ad3.mp4"
if v3.exists() and ass3.exists():
    rc, rojos = AVS.revisar(H77, "ad3", video=v3, ass=ass3)
    pal = [" ".join(x["relevantes"]) for x in rojos]
    chequeo(not any("respondimos" in x for x in pal), "V3: «respondimos así» ya NO es rojo (la toma nueva lo dice)", f"{pal}")
    chequeo(rc == 1 and all(45.0 <= x["t"] <= 48.5 for x in rojos) and any("lados" in x for x in pal),
            "V3: ROJO sólo en «para para» / «lados. lados» (45-48 s, el sub los quema dos veces)",
            f"rc {rc} · rojos {[(round(x['t'], 2), ' '.join(x['relevantes'])) for x in rojos]}")
else:
    saltear("V3", v3)

print("5 · FP: los otros finales de H77-V2")
for ad in ("ad1", "ad2", "ad4", "ad5", "ad6"):
    v, ass = FIN / f"H77-{ad}.mp4", H77 / ad / "edit" / "master.ass"
    if not (v.exists() and ass.exists()):
        saltear(ad, v if not v.exists() else ass)
        continue
    rc, rojos = AVS.revisar(H77, ad, video=v, ass=ass)
    chequeo(rc == 0, f"H77-{ad}.mp4: verde", f"rc {rc} · rojos {[(round(x['t'], 2), ' '.join(x['relevantes'])) for x in rojos]}")

print("6 · barrido 18-11 (48 piezas H29-H77): el falso rojo que salió y dos rojos verdaderos de entregas viejas")
for T, ad, rojo, pal in (("H71-LEAN", "ad1", False, ""),         # «Shingo Biloba» = ginkgo (Whisper; ahora en equivalencias)
                         ("H70-LEAN", "ad6", True, "aca"),       # el audio dice «el link de AQUÍ abajo», el sub «acá»
                         ("H72-LEAN", "ad5", True, "pedis")):    # el audio dice «¿cómo lo PEDISTE?», el sub «pedís»
    v, ass = DL / "FINAL CLAUDE" / f"{T}-{ad}.mp4", DL / T / ad / "edit" / "master.ass"
    if not (v.exists() and ass.exists()):
        saltear(f"{T} {ad}", v if not v.exists() else ass)
        continue
    rc, rojos = AVS.revisar(DL / T, ad, video=v, ass=ass)
    pals = [" ".join(x["relevantes"]) for x in rojos]
    chequeo((rc == 1 and any(pal in x for x in pals)) if rojo else rc == 0,
            f"{T}-{ad}: {'ROJO en «' + pal + '»' if rojo else 'verde'}", f"rc {rc} · rojos {pals}")

AVS.soltar()
print("\n" + ("✅ test_audio_vs_sub OK" if ok else "⛔ test_audio_vs_sub FALLA"))
sys.exit(0 if ok else 1)
