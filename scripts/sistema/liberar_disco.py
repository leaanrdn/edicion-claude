# -*- coding: utf-8 -*-
"""liberar_disco.py — cuánto espacio hay en C:, QUÉ lo ocupa y qué se puede liberar sin riesgo. Borra SÓLO con --aplicar
y sólo las categorías que se le pasen (Leandro decide; el modo automático deniega borrar sin su OK, 07-10).

    python scripts/sistema/liberar_disco.py                       # diagnóstico, no borra nada
    python scripts/sistema/liberar_disco.py --aplicar temp        # borra Temp con > 2 días
    python scripts/sistema/liberar_disco.py --necesito 6.5        # ¿entran 6,5 GB? (antes de bajar un modelo)

Por qué (07-10): el disco pasó de 15 a 0,8 GB libres en minutos SIN ningún archivo nuestro: Windows agrandó
`C:\\pagefile.sys` a 40 GB bajo presión de RAM/VRAM (se achica al reiniciar). Se perdió una vuelta buscando archivos.
Categorías: temp (`%TEMP%` > 2 días) · pip (caché de pip) · hf-sin-uso (modelos del caché de Hugging Face que ningún
script del repo nombra) — el pagefile sólo se informa (lo achica un reinicio).

    python scripts/sistema/liberar_disco.py --intermedios [<T> …]            # SECO: lista + GB (sin <T>: todas las tandas)
    python scripts/sistema/liberar_disco.py --intermedios <T> [<T2>] --aplicar  # borra (con OK de Leandro; pide <T>)
    … --solo _stock,_old,av_nosubs   # sólo esas categorías (28-10: Leandro eligió sin final_txt_N)
INTERMEDIOS (28-10, #73: H67 ad1/ad5 cortadas por DISCO LLENO): lo regenerable de una tanda ABIERTA, sin tocar lo entregado:
  av_nosubs     `av_nosubs_*.mp4` de `edit/` y `edit/_compose/` MENOS las BASES que el motor relee (av_nosubs.mp4,
                `_pre*` prebroll/precards/predetras/preinsert…, `_sin*` sin_zoom/sinwhip, `_detras`, `_marco`, `_ORIGINAL`,
                `_parch*`): borrarlas haría que zoom/cards/parche/hook_mas_cuerpo apilen o no arranquen (el plan decía «todo
                menos av_nosubs.mp4»; se achicó a lo que ningún paso lee: `_zoom`, `_cards_largo`, `_coninsert`, `_whip`…)
  final_txt_N   `edit/final_txt_<N>.mp4` (pasos intermedios de carteles encadenados; se rehacen en cada corrida)
  _old          los medios de `edit/_old/**` (respaldos pre-fv4/pre-verdes; las carpetas y los .json quedan) MENOS
                `_old/pre-quitar-*` (quitar_tramo lo relee al reanudar) y `final*` (un entregado viejo)
  _stock        ⛔ 04-11: VACÍA — el clip de stock es un CLIP B-ROLL y se guarda siempre (Leandro: «también guarda las cards,
                inserts y clips b-rolls»; `liberar_tandas.motivo_siempre`). Lo de abajo queda como 2.º filtro si eso se levanta.
                `_stock/**/<pexels|mixkit>_<id>.mp4` NO adoptados al banco (`stock/*.json` con ese id), NO usados en ningún
                entregado (`broll_reuso_founder.reunir_entregados`) y NO citados en ningún .json/.md de la tanda. Su lista de
                ids NO se pierde: queda en el `.json` de al lado y en `_candidatos.md` (texto, no se borra) — ningún gate lee
                los candidatos del disco (`broll_reuso_founder` lee rutas en jsons/ledgers), así que no cambia ningún veredicto.
Nunca: junctions/symlinks (no se entra), `FINAL CLAUDE`/`_PREVIEW`/banco, lo que protege `liberar_tandas.protegidos()`
(citado por código/reglas/skills/otras tandas), fuera de Downloads. Sólo archivos (os.remove), nunca rmtree. Con --aplicar,
la huella de broll_reuso_founder antes/después de cada categoría: si cambia, FRENA (rc 3).
"""
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sin_ventana import kwargs_sin_ventana  # noqa: E402  (nunca abrir ventanas de consola, 09-10)

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[2]
GB = 1024 ** 3


def tam(p):
    t = 0
    for r, _, fs in os.walk(p):
        for f in fs:
            try:
                t += os.path.getsize(os.path.join(r, f))
            except OSError:
                pass
    return t


def temp_viejos(dias=2):
    lim, out = time.time() - dias * 86400, []
    for r, _, fs in os.walk(os.environ.get("TEMP", "")):
        for f in fs:
            p = os.path.join(r, f)
            try:
                if os.path.getmtime(p) < lim:
                    out.append((p, os.path.getsize(p)))
            except OSError:
                pass
    return out


# (25-11, Leandro «recupera lo posible») modelos HF de programas que viven FUERA del repo: ningún .py de acá los nombra,
# pero están en uso. 24-11 19:3x `--aplicar hf-sin-uso` borró la caché de RVC (C:/Users/user/code/RVC-WebUI).
# Test: scripts/verificar/test_liberar_hf.py
HF_FUERA_DEL_REPO = (
    "lj1995--VoiceConversionWebUI",   # RVC (voz «fede», FORMATOS-13): hubert_base, rmvpe, pretrained_v2, mute
    "JusperLee--Apollo",              # Apollo (C:/Users/user/code/apollo): restaura voz comprimida de WhatsApp, 27-11
)


def hf_sin_uso():
    hub = Path.home() / ".cache" / "huggingface" / "hub"
    if not hub.exists():
        return []
    codigo = "\n".join(HF_FUERA_DEL_REPO) + "\n"
    for f in (RAIZ / "scripts").rglob("*.py"):
        try:
            codigo += f.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            pass
    out = []
    for d in hub.glob("models--*"):
        nombre = d.name.split("--", 2)[-1]          # p. ej. gemma-4-E4B-it-GGUF
        if nombre not in codigo and nombre.split("-GGUF")[0] not in codigo:
            out.append((str(d), tam(d)))
    return out


BASES_MOTOR = re.compile(r"^av_nosubs(\.mp4|_pre.*|_sin.*|_detras.*|_marco.*|_original.*|_parch.*)$", re.I)
FINAL_TXT_N = re.compile(r"^final_txt_\d+\.mp4$", re.I)
STOCK_CAND = re.compile(r"^(pexels|mixkit)_(\d{4,})\.mp4$", re.I)
CATS_INTER = ("av_nosubs", "final_txt_N", "_old", "_stock")


def _archivos(raiz, nunca):
    """(ruta, bytes) de todo archivo bajo `raiz` SIN entrar en junctions/symlinks (24-10: el borrado recursivo de Windows
    entra en los junctions) ni en carpetas_nunca."""
    pila = [Path(raiz)]
    while pila:
        d = pila.pop()
        try:
            it = list(os.scandir(d))
        except OSError:
            continue
        for e in it:
            try:
                if e.is_symlink() or (hasattr(e, "is_junction") and e.is_junction()):
                    continue
                if e.is_dir(follow_symlinks=False):
                    if e.name.lower() not in nunca:
                        pila.append(Path(e.path))
                elif e.is_file(follow_symlinks=False):
                    yield Path(e.path), e.stat(follow_symlinks=False).st_size
            except OSError:
                continue


def _categoria(rel):
    """categoría de intermedio de una ruta relativa a la tanda, o None."""
    partes = [p.lower() for p in rel.parts]
    nom = rel.name
    if "_stock" in partes[:-1]:
        return "_stock" if STOCK_CAND.match(nom) else None
    if "_old" in partes[:-1]:
        i = partes.index("_old")
        if any(p.startswith("pre-quitar-") for p in partes[i + 1:-1]) or nom.lower().startswith("final"):
            return None
        return "_old" if rel.suffix.lower() in (".mp4", ".mov", ".wav", ".npy", ".png") else None
    padre = partes[-2] if len(partes) > 1 else ""
    if padre in ("edit", "_compose") and nom.lower().startswith("av_nosubs_") and nom.lower().endswith(".mp4") \
            and not BASES_MOTOR.match(nom):
        return "av_nosubs"
    if padre == "edit" and FINAL_TXT_N.match(nom):
        return "final_txt_N"
    return None


def intermedios_de(c, P=None, usados=None, adoptados=None):
    """-> (a_borrar {cat: [(ruta, bytes)]}, protegidos [(ruta, bytes, motivo)]) de la tanda `c`."""
    import liberar_tandas as LT
    from comun import decisiones
    nunca = {n.lower() for n in decisiones.valor("liberar_disco", "carpetas_nunca")}
    if P is None:
        P = LT.protegidos()
    if usados is None:
        import broll_reuso_founder as BRF
        usados = set(BRF.reunir_entregados())
    if adoptados is None:
        adoptados = set()
        for j in (LT.DL / "BANCO CLIPS MENTRA LABS" / "stock").glob("*.json"):
            try:
                import json
                m = json.loads(j.read_text(encoding="utf-8"))
                adoptados.add(f"{m.get('fuente')}_{m.get('id')}".lower())
            except Exception:  # noqa: BLE001
                pass
    cr = Path(c).resolve()
    citas = []   # texto de la config de la tanda (fuera de _stock/_old/_logs): lo citado ahí no se borra
    for f, _ in _archivos(c, nunca):
        rp = [p.lower() for p in f.relative_to(c).parts]
        if f.suffix.lower() in (".json", ".md") and not {"_stock", "_old", "_logs"} & set(rp[:-1]):
            try:
                citas.append(f.read_text(encoding="utf-8", errors="ignore").lower())
            except OSError:
                pass
    citas = "\n".join(citas).replace("\\\\", "/").replace("\\", "/")
    borrar, prot = {k: [] for k in CATS_INTER}, []
    for f, s in _archivos(c, nunca):
        rel = f.relative_to(c)
        cat = _categoria(rel)
        if not cat:
            continue
        try:
            fr = f.resolve()
            fr.relative_to(cr)
        except (OSError, ValueError):
            continue            # fuera de la tanda (junction colado): nunca
        nom = f.name.lower()
        if cat == "_old":       # en _old los nombres repiten los vivos (av_nosubs.mp4): cuenta la ruta desde «_old/»
            rp = [p.lower() for p in rel.parts]
            nom = "/".join(rp[rp.index("_old"):])
        why = P.get(str(fr))
        if not why and nom in citas:
            why = "citado en la config de la tanda"
        if not why and cat == "_stock":
            sid = f.stem.lower()
            if sid in adoptados:
                why = "adoptado al banco"
            elif f"stock:{sid}" in usados:
                why = "usado en un entregado (broll_reuso_founder)"
            elif sid in citas:
                why = "citado en la config de la tanda"
        (prot.append((str(f), s, why)) if why else borrar[cat].append((str(f), s)))
    return borrar, prot


def intermedios(a):
    import liberar_tandas as LT
    solo = set(CATS_INTER)
    if "--solo" in a:
        j = a.index("--solo")
        solo = set(a[j + 1].split(","))
        if solo - set(CATS_INTER):
            sys.exit(f"!! --solo: categorías válidas {', '.join(CATS_INTER)}")
        a = a[:j] + a[j + 2:]
    i = a.index("--intermedios")
    ts = [x for x in a[i + 1:] if not x.startswith("--")]
    aplicar = "--aplicar" in a
    if aplicar and not ts:
        sys.exit("!! --intermedios --aplicar pide la tanda: `--intermedios <T> --aplicar` (Leandro decide cuál)")
    carpetas = [LT.resolver_tanda(t) for t in ts] if ts else LT.tandas_cerradas()
    P = LT.protegidos()
    import broll_reuso_founder as BRF
    usados = set(BRF.reunir_entregados())
    tot, todos = {k: 0 for k in CATS_INTER}, []
    planes = []
    for c in carpetas:
        b, pr = intermedios_de(c, P, usados)
        b = {k: (v if k in solo else []) for k, v in b.items()}
        planes.append((c, b))
        fila = " · ".join(f"{k} {sum(s for _, s in v) / GB:.2f} GB ({len(v)})" for k, v in b.items() if v)
        print(f"  {c.name:42} {fila or 'nada'}" + (f"   | protegidos {len(pr)}" if pr else ""))
        for k, v in b.items():
            tot[k] += sum(s for _, s in v)
            todos += [(s, k, p) for p, s in v]
        if ts:
            for p, s, why in pr[:12]:
                print(f"     protegido: {Path(p).relative_to(c)} — {why}")
    print("POR CATEGORÍA: " + " · ".join(f"{k} {v / GB:.2f} GB" for k, v in tot.items())
          + f" · TOTAL {sum(tot.values()) / GB:.2f} GB · C: libre {shutil.disk_usage('C:/').free / GB:.1f} GB")
    for s, k, p in sorted(todos, reverse=True)[:5]:
        print(f"   {s / 2 ** 20:7.0f} MB  [{k}]  {p}")
    if not aplicar:
        print("SECO: no se borró nada. Para borrar (con OK de Leandro): "
              "`python scripts/sistema/liberar_disco.py --intermedios <T> --aplicar`")
        return 0
    antes = LT.huella()
    lib = 0
    for c, b in planes:
        for k in CATS_INTER:
            for p, s in b[k]:
                try:
                    os.remove(p)
                    lib += s
                except OSError as e:
                    print(f"   (no pude borrar {p}: {e})")
            if b[k] and LT.huella() != antes:
                print(f"!! FRENO: tras borrar «{k}» de {c.name} la huella de broll_reuso_founder cambió · liberado {lib / GB:.2f} GB")
                return 3
    print(f"liberado {lib / GB:.2f} GB · huella broll_reuso_founder igual · C: libre {shutil.disk_usage('C:/').free / GB:.1f} GB")
    return 0


def main():
    a = sys.argv[1:]
    if "--intermedios" in a:
        sys.path.insert(0, str(RAIZ / "scripts"))
        sys.path.insert(0, str(RAIZ / "scripts" / "banco"))
        return intermedios(a)
    if "--aplicar" in a and a[a.index("--aplicar") + 1:a.index("--aplicar") + 2] == ["tandas"]:
        import liberar_tandas      # §32 (24-10): medios de UNA tanda cerrada, con OK y control de broll_reuso_founder
        return liberar_tandas.aplicar(a)
    libre =shutil.disk_usage("C:\\").free
    print(f"C: libre {libre / GB:.1f} GB")
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "Get-CimInstance Win32_PageFileUsage | % { \"$($_.Name) asignado $($_.AllocatedBaseSize) MB - "
                        "uso $($_.CurrentUsage) MB - pico $($_.PeakUsage) MB\" }"],   # sin «·»: PowerShell sale en cp1252
                       capture_output=True, text=True, encoding="utf-8", errors="replace", **kwargs_sin_ventana())
    print("pagefile: " + " ".join(l.strip() for l in r.stdout.splitlines() if l.strip()) +
          " (asignado mucho mayor que el uso = lo achica REINICIAR la PC)")
    print("  ⚠ hf-sin-uso = ningún .py del repo lo nombra; puede usarlo otro entorno (whisper de video-use, TTS): "
          "preguntar a Leandro antes de --aplicar hf-sin-uso")
    cats = {"temp": temp_viejos(), "pip": [(str(p), tam(p)) for p in
                                            [Path(os.environ.get("LOCALAPPDATA", "")) / "pip" / "Cache"] if p.exists()],
            "hf-sin-uso": hf_sin_uso()}
    for c, items in cats.items():
        print(f"  {c:11} {sum(s for _, s in items) / GB:6.1f} GB  ({len(items)} {'archivos' if c == 'temp' else 'carpetas'})"
              + ("" if c == "temp" else "  " + ", ".join(Path(p).name for p, _ in items[:6])))
    if "--necesito" in a:
        n = float(a[a.index("--necesito") + 1])
        ok = libre / GB - n >= 2
        print(("ENTRA" if ok else "NO ENTRA") + f": quedarían {libre / GB - n:.1f} GB (piso de seguridad 2 GB para renders)")
        if not ok:
            return 1
    if "--aplicar" in a:
        borrar = [x for x in a[a.index("--aplicar") + 1:] if not x.startswith("--")]
        lib = 0
        for c in borrar:
            for p, s in cats.get(c, []):
                try:
                    (shutil.rmtree if os.path.isdir(p) else os.remove)(p)
                    lib += s
                except OSError:
                    pass
        print(f"liberado {lib / GB:.1f} GB · C: libre {shutil.disk_usage('C:/').free / GB:.1f} GB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
