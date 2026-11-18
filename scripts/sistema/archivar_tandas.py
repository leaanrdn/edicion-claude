# -*- coding: utf-8 -*-
"""archivar_tandas.py — tandas y entregados de 8 días o más: a Drive lo importante, a la Papelera lo repetido (Leandro 03-11).

Regla (Leandro 03-11, ESTRATEGIA chat 13), sólo para lo de 8 DÍAS O MÁS (lo más nuevo queda como está):
  · los ENTREGADOS se eliminan (FINAL CLAUDE con 8+ días y las copias de piezas terminadas);
  · lo REPETIDO se elimina: el CRUDO cuyos recortes están en la tanda («prefiero que elimines el crudo»), los renders e
    intermedios de `edit/` (se rehacen con el plan de edición), backups/versiones viejas y los duplicados exactos;
  · el resto IMPORTANTE (recortes, stock, referencias, audio, imágenes) va al Drive de 100 GB (leaaroldan, `drive/u/1/`);
  · queda acá lo liviano y útil: guiones, docs y el plan de edición (todo el TEXTO no se toca nunca).
Claude no borra nada sin copia: lo que no va a Drive pasa a la PAPELERA de Windows (la vacía Leandro) en tandas que entran en
su capacidad (si se pasa, Windows purga lo más viejo de la Papelera). Lo subido se borra recién cuando el tamaño del .zip en
Drive (conector, `fileSize`) coincide byte a byte.

    python scripts/sistema/archivar_tandas.py --seco                      # clasifica y resume; escribe el manifiesto (no toca nada)
    python scripts/sistema/archivar_tandas.py --papelera                  # lo PAPELERA a la Papelera, hasta el tope (repetir tras vaciarla)
    python scripts/sistema/archivar_tandas.py --zip                       # .zip SIN comprimir de lo SUBIR en Downloads/_ARCHIVO-DRIVE/
    python scripts/sistema/archivar_tandas.py --borrar-subidos <zip>=<bytes en Drive> [...]   # borra originales + zip verificados

Datos (días, carpetas «repetidas», topes, cuenta y carpeta de Drive): `scripts/comun/decisiones/liberar_disco.json` § archivar.
Nunca toca: el CUERPO EDITADO y las CARDS, INSERTS y CLIPS B-ROLL (Leandro 04-11: `liberar_tandas.motivo_siempre`; quedan acá, ni
zip ni Papelera, NI SIQUIERA las copias repetidas: «b-rolls no quiero que borres. ni tampoco cards ni inserts»; si alguno aparece
en la Papelera → `papelera_protegidos.py --restaurar`, sin preguntar), lo protegido por `liberar_tandas.protegidos()`, texto, banco,
`_PREVIEW`, fuera de Downloads. Frena (rc 3) si la huella
de `broll_reuso_founder` cambia. Índice que queda en cada tanda: `_ARCHIVADO.md` (qué fue a Drive, en qué zip, y qué a la Papelera).
"""
import ctypes
import ctypes.wintypes as W
import datetime as dt
import hashlib
import json
import os
import re
import sys
import winreg
import zipfile
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")  # 04-11: con la salida en un pipe (cp1252) el «→» del final cortaba --papelera ANTES de indices()
AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(RAIZ / "scripts"))
import liberar_tandas as L  # noqa: E402
from comun import decisiones  # noqa: E402

DL = L.DL
GB = 1024 ** 3
ARCH = DL / "_ARCHIVO-DRIVE"
MANI = ARCH / "_manifiesto.json"
ZIPS = ARCH / "_zips.json"
FC = DL / "FINAL CLAUDE"
PIEZA = re.compile(r"^adh?\d+", re.I)
RENGLON = re.compile(r"^- `([^`]+)` · ")


def cfg(k):
    return decisiones.valor("liberar_disco", "archivar", k)


def corte():
    """Medianoche de hace (dias-1) días: con 8, el 03-11 corta en el 27-10 00:00 → entra lo de 26-10 o antes (8+ días)."""
    d = dt.date.today() - dt.timedelta(days=int(cfg("dias")) - 1)
    return dt.datetime.combine(d, dt.time.min).timestamp()


def mas_nuevo(carpeta):
    m = 0.0
    for r, _, fs in os.walk(carpeta):
        for f in fs:
            if f == "_ARCHIVADO.md":                 # el índice que escribe este script no hace «nueva» a la tanda
                continue
            try:
                m = max(m, os.path.getmtime(os.path.join(r, f)))
            except OSError:
                pass
    return m


def tiene_recortes(crudos):
    """FOUNDER-H21-CRUDOS -> FOUNDER-H21 si existe y tiene carpetas de pieza (adN): ahí están los recortes."""
    h = crudos.parent / re.sub(r"[-_ ]?CRUDOS$", "", crudos.name, flags=re.I)
    return h if h.is_dir() and any(x.is_dir() and PIEZA.match(x.name) for x in h.iterdir()) else None


def _hash(p):
    x = hashlib.blake2b(digest_size=16)
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 22), b""):
            x.update(c)
    return x.hexdigest()


def puede_ir_a_papelera(p):
    """Último freno de a_papelera: el CUERPO EDITADO y toda CARD, INSERT y CLIP B-ROLL NUNCA, ni siquiera una copia repetida
    (Leandro 04-11: «b-rolls no quiero que borres. ni tampoco cards ni inserts. bastante claro te lo dejé.»)."""
    return L.motivo_siempre(p) is None


def clasificar():
    """-> lista de dicts {p, b, c: SUBIR|PAPELERA|QUEDA, por, t} de lo que tiene 8+ días (tandas + FINAL CLAUDE)."""
    rep = re.compile(cfg("carpeta_repetida_re"), re.I)
    ent = re.compile(cfg("archivo_entregado_re"), re.I)
    c0 = corte()
    out = []
    for t in L.tandas_cerradas():
        if mas_nuevo(t) >= c0:
            continue
        borrar, prot = L.partir(t)
        for p, s, why in prot:
            out.append({"p": p, "b": s, "c": "QUEDA", "por": "protegido: " + why, "t": t.name})
        her = tiene_recortes(t) if re.search(r"CRUDOS$", t.name, re.I) else None
        for p, s in borrar:
            rel = Path(p).relative_to(t)
            dirs = [d.lower() for d in rel.parts[:-1]]
            if her and not dirs:
                # sólo las TOMAS sueltas en la raíz de -CRUDOS (F1…F10 = a-roll; sus recortes son <hermana>/adN/01.mp4).
                # Subcarpetas (BROLL/, «H# - ESCÉPTICOS…») no tienen recorte probado → van a Drive (03-11: 5,9 GB de b-roll
                # original, sólo 29 idénticos al banco)
                c, por = "PAPELERA", f"crudo: sus recortes están en {her.name}"
            elif any(rep.match(d) for d in dirs):
                d = next(d for d in dirs if rep.match(d))
                c, por = "PAPELERA", ("render/intermedio (se rehace con el plan)" if d == "edit" else f"repetido: versión vieja/backup ({d})")
            elif ent.search(rel.name):
                c, por = "PAPELERA", "entregado"
            else:
                c, por = "SUBIR", "importante"
            out.append({"p": p, "b": s, "c": c, "por": por, "t": t.name})
    # FINAL CLAUDE: los entregados con 8+ días (sólo medios; el texto queda)
    ext = {e.lower() for e in decisiones.valor("liberar_disco", "extensiones_medios")}
    P = L.protegidos()
    for r, _, fs in os.walk(FC):
        for f in fs:
            p = os.path.join(r, f)
            if os.path.splitext(f)[1].lower() not in ext or os.path.getmtime(p) >= c0:
                continue
            k = str(Path(p).resolve())
            c, por = ("QUEDA", "protegido: " + P[k]) if k in P else ("PAPELERA", "entregado (FINAL CLAUDE)")
            out.append({"p": p, "b": os.path.getsize(p), "c": c, "por": por, "t": "FINAL CLAUDE"})
    # duplicados exactos de lo SUBIR: si ya está en el BANCO (que queda acá) o repetido entre tandas, queda uno y el resto a la Papelera
    por_b = defaultdict(list)
    for x in out:
        if x["c"] == "SUBIR" and x["b"] > 1_000_000:
            por_b[x["b"]].append(x)
    banco = defaultdict(list)
    for r, _, fs in os.walk(DL / "BANCO CLIPS MENTRA LABS"):
        for f in fs:
            p = os.path.join(r, f)
            try:
                s = os.path.getsize(p)
            except OSError:
                continue
            if s in por_b:
                banco[s].append(p)
    for s, xs in por_b.items():
        if len(xs) < 2 and s not in banco:
            continue
        vistos = {_hash(p): p for p in banco.get(s, [])}
        for x in sorted(xs, key=lambda y: y["p"]):
            h = _hash(x["p"])
            if h in vistos:
                x["c"], x["por"] = "PAPELERA", "duplicado exacto de " + str(Path(vistos[h]).relative_to(DL))
            else:
                vistos[h] = x["p"]
    # card/insert/clip b-roll: QUEDA aunque esté repetido (Leandro 04-11: «b-rolls no quiero que borres. ni tampoco cards ni inserts»)
    for x in out:
        if x["c"] != "QUEDA" and L.motivo_siempre(x["p"]):
            x["c"], x["por"] = "QUEDA", "protegido: " + L.motivo_siempre(x["p"])
    return out


def resumen(items):
    tot = defaultdict(lambda: [0, 0])
    por = defaultdict(lambda: [0, 0])
    for x in items:
        tot[x["c"]][0] += 1
        tot[x["c"]][1] += x["b"]
        k = x["c"] + " · " + x["por"].split(":")[0].split(" (")[0].split(" de ")[0]
        por[k][0] += 1
        por[k][1] += x["b"]
    print(f"corte: lo de {dt.datetime.fromtimestamp(corte() - 1):%d-%m} o antes ({cfg('dias')}+ días) · tandas: "
          f"{len({x['t'] for x in items})}")
    for k in ("SUBIR", "PAPELERA", "QUEDA"):
        print(f"  {k:9} {tot[k][0]:6} archivos  {tot[k][1] / GB:7.2f} GB")
    for k, (n, b) in sorted(por.items(), key=lambda kv: -kv[1][1]):
        print(f"     {b / GB:7.2f} GB  {n:6}  {k}")


def guardar(items):
    ARCH.mkdir(exist_ok=True)
    MANI.write_text(json.dumps({"creado": dt.datetime.now().isoformat(timespec="seconds"), "items": items},
                               ensure_ascii=False, indent=0), encoding="utf-8")


# ---------- Papelera (nunca borrado permanente) ----------
class _SHFILEOP(ctypes.Structure):
    _fields_ = [("hwnd", W.HWND), ("wFunc", W.UINT), ("pFrom", ctypes.c_void_p), ("pTo", ctypes.c_void_p),
                ("fFlags", ctypes.c_ushort), ("fAnyOperationsAborted", W.BOOL), ("hNameMappings", ctypes.c_void_p),
                ("lpszProgressTitle", ctypes.c_void_p)]


class _RBINFO(ctypes.Structure):
    _fields_ = [("cbSize", W.DWORD), ("i64Size", ctypes.c_longlong), ("i64NumItems", ctypes.c_longlong)]


def papelera_estado():
    """-> (bytes en la Papelera de C:, capacidad en bytes). Sale si la Papelera está apagada (borraría para siempre)."""
    buf = ctypes.create_unicode_buffer(64)
    if not ctypes.windll.kernel32.GetVolumeNameForVolumeMountPointW("C:\\", buf, 64):
        sys.exit("!! no pude leer el volumen de C: — no muevo nada")
    guid = re.search(r"\{[^}]+\}", buf.value).group(0)
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, rf"Software\Microsoft\Windows\CurrentVersion\Explorer\BitBucket\Volume\{guid}") as k:
            cap = winreg.QueryValueEx(k, "MaxCapacity")[0] * 1024 * 1024
            nuke = winreg.QueryValueEx(k, "NukeOnDelete")[0]
    except OSError:
        sys.exit("!! no encuentro la configuración de la Papelera de C: — no muevo nada")
    if nuke:
        sys.exit("!! la Papelera de C: está APAGADA (NukeOnDelete=1): mover sería borrar para siempre — no muevo nada")
    info = _RBINFO()
    info.cbSize = ctypes.sizeof(_RBINFO)
    if ctypes.windll.shell32.SHQueryRecycleBinW("C:\\", ctypes.byref(info)) != 0:
        sys.exit("!! no pude leer la Papelera — no muevo nada")
    return info.i64Size, cap


def a_papelera(rutas):
    """Manda `rutas` a la Papelera (FOF_ALLOWUNDO). FOF_WANTNUKEWARNING: si algo no entrara, Windows PREGUNTA (no borra callado).
    Último freno (Leandro 04-11): el CUERPO EDITADO y toda card/insert/clip b-roll no se mandan NUNCA, aunque vengan en la lista
    (`puede_ir_a_papelera`)."""
    rutas = [r for r in rutas if puede_ir_a_papelera(r)]
    if not rutas:
        return 0, False
    s = "\0".join(str(Path(r).resolve()) for r in rutas) + "\0\0"
    b = ctypes.create_unicode_buffer(s, len(s) + 1)
    op = _SHFILEOP()
    op.wFunc = 3                                     # FO_DELETE
    op.pFrom = ctypes.addressof(b)
    op.fFlags = 0x40 | 0x10 | 0x4 | 0x400 | 0x4000   # ALLOWUNDO · NOCONFIRMATION · SILENT · NOERRORUI · WANTNUKEWARNING
    return ctypes.windll.shell32.SHFileOperationW(ctypes.byref(op)), bool(op.fAnyOperationsAborted)


def papelera():
    items = clasificar()
    guardar(items)
    usado, cap = papelera_estado()
    libre = cap - usado - float(cfg("margen_papelera_gb")) * GB
    tope = min(float(cfg("tope_papelera_gb")) * GB, libre)
    pend = [x for x in items if x["c"] == "PAPELERA" and os.path.isfile(x["p"]) and os.path.getsize(x["p"]) == x["b"]]
    print(f"Papelera: {usado / GB:.2f} GB usados de {cap / GB:.1f} · tope de esta vuelta {max(tope, 0) / GB:.1f} GB · "
          f"pendiente {sum(x['b'] for x in pend) / GB:.2f} GB")
    if tope <= 0:
        print("Papelera llena: que Leandro la vacíe y se corre de nuevo.")
        return 0
    antes = L.huella()
    por_t = defaultdict(list)
    for x in pend:
        por_t[x["t"]].append(x)
    movido = 0
    for t in sorted(por_t, key=lambda n: min(os.path.getmtime(x["p"]) for x in por_t[n])):
        lote = [x for x in por_t[t] if len(str(Path(x["p"]).resolve())) < 259]
        if movido + sum(x["b"] for x in lote) > tope:
            lote2, acum = [], movido
            for x in lote:
                if acum + x["b"] <= tope:
                    lote2.append(x)
                    acum += x["b"]
            lote = lote2
        if not lote:
            break
        u0, _ = papelera_estado()
        for i in range(0, len(lote), 150):
            rc, abortado = a_papelera([x["p"] for x in lote[i:i + 150]])
            if rc or abortado:
                print(f"!! FRENO: la Papelera devolvió {rc} (abortado={abortado}) en {t}. Lo movido sigue en la Papelera.")
                return 2
        faltan = [x for x in lote if os.path.exists(x["p"])]
        u1, _ = papelera_estado()
        mov = sum(x["b"] for x in lote if not os.path.exists(x["p"]))
        if u1 - u0 < 0.95 * mov:
            print(f"!! FRENO: en {t} salieron {mov / GB:.2f} GB pero la Papelera creció {(u1 - u0) / GB:.2f} GB. Revisar YA la Papelera.")
            return 2
        movido += mov
        print(f"  {t:42} {len(lote) - len(faltan):5} a la Papelera  {mov / GB:6.2f} GB" + (f"  (quedaron {len(faltan)})" if faltan else ""))
        if L.huella() != antes:
            print(f"!! FRENO: la huella de broll_reuso_founder cambió tras {t}. Restaurar de la Papelera lo de {t}.")
            return 3
        if movido >= tope:
            break
    resto = sum(x["b"] for x in pend if os.path.exists(x["p"]))
    print(f"movido a la Papelera: {movido / GB:.2f} GB · queda por mover: {resto / GB:.2f} GB"
          + (" → vaciar la Papelera y correr --papelera otra vez" if resto else ""))
    indices(items)
    return 0


# ---------- zip para Drive y borrado de lo verificado ----------
def zips_leer():
    return json.loads(ZIPS.read_text(encoding="utf-8")) if ZIPS.is_file() else {}


def hacer_zips():
    items = clasificar()
    guardar(items)
    ya = {p for z in zips_leer().values() for p in z["archivos"]}
    sub = defaultdict(list)
    for x in items:
        if x["c"] == "SUBIR" and os.path.isfile(x["p"]) and x["p"] not in ya:
            sub[x["t"]].append(x)
    parte = float(cfg("parte_zip_gb")) * GB
    Z = zips_leer()
    for t in sorted(sub):
        grupos, g, acc = [], [], 0
        for x in sorted(sub[t], key=lambda y: y["p"]):
            if g and acc + x["b"] > parte:
                grupos.append(g)
                g, acc = [], 0
            g.append(x)
            acc += x["b"]
        if g:
            grupos.append(g)
        for i, g in enumerate(grupos, 1):
            libre = __import__("shutil").disk_usage(str(ARCH)).free
            if libre < sum(x["b"] for x in g) + 2 * GB:
                print(f"!! sin lugar en disco para {t} parte {i} ({libre / GB:.1f} GB libres): vaciar la Papelera y seguir")
                ZIPS.write_text(json.dumps(Z, ensure_ascii=False, indent=1), encoding="utf-8")
                return 2
            nombre = f"{t}__p{i}.zip" if len(grupos) > 1 else f"{t}.zip"
            dst = ARCH / nombre
            if dst.exists() or nombre in Z:
                print(f"!! {nombre} ya existe (de una corrida anterior): no lo piso — salteo {t}")
                break
            with zipfile.ZipFile(dst, "w", zipfile.ZIP_STORED, allowZip64=True) as zf:
                for x in g:
                    zf.write(x["p"], Path(x["p"]).relative_to(DL).as_posix())
            with zipfile.ZipFile(dst) as zf:
                ok = sorted(zi.file_size for zi in zf.infolist()) == sorted(x["b"] for x in g)
            if not ok:
                print(f"!! {nombre}: los tamaños dentro del zip no coinciden — lo dejo y freno")
                return 2
            Z[nombre] = {"bytes": dst.stat().st_size, "tanda": t, "archivos": [x["p"] for x in g], "subido": None}
            print(f"  {nombre:52} {len(g):5} archivos  {dst.stat().st_size / GB:6.2f} GB")
    ZIPS.write_text(json.dumps(Z, ensure_ascii=False, indent=1), encoding="utf-8")
    pend = {n: z for n, z in Z.items() if not z["subido"]}
    print(f"zips pendientes de subir: {len(pend)} · {sum(z['bytes'] for z in pend.values()) / GB:.2f} GB en {ARCH}")
    return 0


def borrar_subidos(pares):
    Z = zips_leer()
    antes = L.huella()
    for par in pares:
        nombre, _, b = par.rpartition("=")
        z = Z.get(nombre)
        if not z:
            print(f"!! {nombre}: no está en {ZIPS.name}")
            continue
        local = (ARCH / nombre).stat().st_size if (ARCH / nombre).is_file() else None
        if not b.isdigit() or int(b) != z["bytes"] or (local is not None and local != z["bytes"]):
            print(f"!! {nombre}: Drive dice {b} bytes, el zip tiene {z['bytes']} — NO borro nada de este zip")
            continue
        lib = nb = 0
        for p in z["archivos"]:
            m = L.motivo_siempre(p)                # Leandro 04-11: cuerpo editado / card / insert / clip b-roll: ni con copia en Drive
            if m:
                print(f"  queda: {Path(p).name} — {m}")
                continue
            if os.path.isfile(p):
                lib += os.path.getsize(p)
                nb += 1
                os.remove(p)                       # su copia está verificada en Drive (dentro del zip)
        if local is not None:
            (ARCH / nombre).unlink()
        z["subido"] = dt.datetime.now().isoformat(timespec="seconds")
        print(f"  {nombre}: verificado en Drive · borrados {nb} originales ({lib / GB:.2f} GB) y el zip local")
        if L.huella() != antes:
            ZIPS.write_text(json.dumps(Z, ensure_ascii=False, indent=1), encoding="utf-8")
            print("!! FRENO: la huella de broll_reuso_founder cambió. Lo borrado está en Drive (bajar el zip).")
            return 3
    ZIPS.write_text(json.dumps(Z, ensure_ascii=False, indent=1), encoding="utf-8")
    indices(json.loads(MANI.read_text(encoding="utf-8"))["items"] if MANI.is_file() else [])
    return 0


def indices(items):
    """`<tanda>/_ARCHIVADO.md`: qué zip de Drive tiene cada archivo y qué se mandó a la Papelera (liviano, queda acá).
    04-11: el índice ACUMULA: los renglones de una corrida anterior cuyo archivo ya no está (fue a la Papelera o se borró tras
    subirlo) se conservan; lo que sigue en el disco lo decide la clasificación de ahora (p. ej. un cuerpo editado → «queda acá»)."""
    Z = zips_leer()
    en_zip = {p: n for n, z in Z.items() for p in z["archivos"]}
    por_t = defaultdict(list)
    for x in items:
        por_t[x["t"]].append(x)
    for t, xs in por_t.items():
        base = FC if t == "FINAL CLAUDE" else (DL / "FOUNDER" / t if t.upper().startswith("FOUNDER-") else DL / t)
        if not base.is_dir():
            continue
        ln = [f"# {t} — archivado (archivar_tandas.py, regla Leandro 03-11)", "",
              f"Drive: {cfg('drive_cuenta')} › {cfg('drive_carpeta')}. Re-editar = bajar el zip y extraerlo en Downloads/ "
              "(las rutas van relativas a Downloads). El texto (guiones, docs, plan de edición) quedó acá.", ""]
        for x in sorted(xs, key=lambda y: y["p"]):
            rel = Path(x["p"]).relative_to(DL).as_posix()
            if x["c"] == "SUBIR":
                z = en_zip.get(x["p"])
                est = (f"Drive › {z}" + (" ✅" if Z[z]["subido"] else " (zip armado, falta subir)")) if z else "va a Drive (sin zip todavía)"
            elif x["c"] == "PAPELERA":
                est = ("Papelera — " if not os.path.exists(x["p"]) else "va a la Papelera — ") + x["por"]
            else:
                est = "queda acá — " + x["por"]
            ln.append(f"- `{rel}` · {x['b'] / 1048576:.1f} MB · {est}")
        idx = base / "_ARCHIVADO.md"
        nuevos = {m.group(1) for m in map(RENGLON.match, ln) if m}
        if idx.is_file():
            for v in idx.read_text(encoding="utf-8").splitlines():
                m = RENGLON.match(v)
                if m and m.group(1) not in nuevos and not (DL / m.group(1)).exists():
                    ln.append(v.replace(" · va a la Papelera — ", " · Papelera — "))
        idx.write_text("\n".join(ln) + "\n", encoding="utf-8")


def main(a):
    if "--seco" in a:
        items = clasificar()
        guardar(items)
        resumen(items)
        indices(items)          # 04-11: el índice no queda diciendo «va a la Papelera» de algo que ahora QUEDA (texto; ningún medio se toca)
        print(f"manifiesto: {MANI} (no se movió nada; _ARCHIVADO.md al día)")
        return 0
    if "--papelera" in a:
        return papelera()
    if "--zip" in a:
        return hacer_zips()
    if "--borrar-subidos" in a:
        return borrar_subidos(a[a.index("--borrar-subidos") + 1:])
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
