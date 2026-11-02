"""hook_mas_cuerpo_sufijo.py -- hook_mas_cuerpo.py CONSERVANDO el SUFIJO del cuerpo (la endcard muda tras el CTA).

28-10 (EDITOR completos H67-R1): `hook_mas_cuerpo.py` corta el cuerpo en "fin de la voz + 0,25 s"
(`b_fin = min(db, b1 + 0.25)`). El cuerpo H67-SI trae la endcard reciclada como SUFIJO mudo de 6 s
(prefijo_sufijo.py, 39,47-45,47) y su CTA termina en 39,44: el completo salia de 44,49 s SIN endcard y con
sus primeros 0,21 s (un destello al final del video).

Este envoltorio NO toca hook_mas_cuerpo.py: le cambia en memoria `voz_limites` SOLO para el archivo del cuerpo
(el --cuerpo y el mp4 donde se miden sus limites de voz) de modo que el "fin de voz" sea el fin del archivo
(b_fin = db). El completo lleva el cuerpo ENTERO: la endcard UNA vez (los hooks FOUNDER no llevan endcard
propia; si un hook la trajera, avisar: serian dos) y la musica sigue bajo la endcard con el fade-out final
de hook_mas_cuerpo. Todo lo demas (costura, luz, niveles, SFX, micro-plano, b-roll repetido) es igual.

Uso: IDENTICO a hook_mas_cuerpo.py (mismos argumentos):
    python scripts/componer/hook_mas_cuerpo_sufijo.py FOUNDER/<hooks> adN --cuerpo <entregable del cuerpo CON sufijo>
        --out-dir <carpeta> --musica "monton/<pista>.WAV"
Una pista por llamada (--musica es una sola) -> un completo por llamada si cada uno lleva otra cancion.
Extra de este envoltorio: --sin-whoosh = el completo NO re-pone el whoosh de apertura (hook renderizado con fx
`--apertura off --sin-whoosh`; mirar el comando de fx_pass en <T>/_logs/fx_pass.log: sin esos flags el hook SI lleva whoosh).
La pista tiene que cubrir hook + cuerpo ENTERO (el sufijo suma ~6 s): hook_mas_cuerpo FRENA si queda corta.
01-11: `--hook <mp4>` y `--sufijo <SUF>` pasan DERECHO a hook_mas_cuerpo.py (hook de una corrección -V2, completo
`<T>-adN-<SUF>-completo.mp4`, la V1 y su completo no se pisan; ver su docstring):
    python scripts/componer/hook_mas_cuerpo_sufijo.py FOUNDER/<hooks> adN --cuerpo <cuerpo CON sufijo>
        --hook "FINAL CLAUDE/<T>-adN-V2.mp4" --out-dir <carpeta> --musica "monton/<pista>.WAV"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hook_mas_cuerpo as HMC  # noqa: E402

COLA = 0.25            # el mismo margen que usa hook_mas_cuerpo (b_fin = min(db, b1 + 0.25))
_orig_voz_limites = HMC.voz_limites
_CUERPOS = set()       # rutas resueltas del cuerpo (--cuerpo)
AVISADOS = set()


def _resolver(p):
    try:
        return Path(p).resolve()
    except Exception:  # noqa: BLE001
        return None


def cuerpo_de_argv(argv):
    """--cuerpo X / --cuerpo=X de la linea de comandos -> X (o None)."""
    for i, a in enumerate(argv):
        if a == "--cuerpo" and i + 1 < len(argv):
            return argv[i + 1]
        if a.startswith("--cuerpo="):
            return a.split("=", 1)[1]
    return None


def es_del_cuerpo(p):
    """True si `p` es el --cuerpo o el mp4 donde hook_mas_cuerpo mide la voz del cuerpo (CUERPO_VOZ)."""
    rp = _resolver(p)
    if rp is None:
        return False
    if rp in _CUERPOS:
        return True
    voz = getattr(HMC, "CUERPO_VOZ", None)
    return bool(voz) and rp == _resolver(voz)


def voz_limites_con_sufijo(p, d):
    """(b0, b1) del cuerpo con el fin de voz corrido al fin del archivo; el resto de las llamadas (el hook) igual."""
    b0, b1 = _orig_voz_limites(p, d)
    if not es_del_cuerpo(p):
        return b0, b1
    nuevo = max(b1, d - COLA)          # b_fin = min(d, nuevo + COLA) = d
    clave = str(_resolver(p))
    if clave not in AVISADOS:
        AVISADOS.add(clave)
        print(f"  sufijo del cuerpo CONSERVADO: la voz termina en {b1:.2f} s y el cuerpo dura {d:.2f} s "
              f"-> el completo lleva los {max(d - b1, 0):.2f} s finales (endcard muda) enteros")
    return b0, nuevo


def whoosh_mudo():
    """wav mudo de 0,33 s (el largo de Fast Whoosh 10) para reemplazar HMC.WHOOSH."""
    import subprocess
    import tempfile
    d = Path(tempfile.mkdtemp(prefix="hmcs_"))
    w = d / "whoosh_mudo.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "0.33", str(w)],
                   check=True)
    return w


def main():
    # --sin-whoosh (solo de este envoltorio): hook_mas_cuerpo.py SIEMPRE re-pone el whoosh de apertura (Fast Whoosh 10 @0,05 s);
    # un hook renderizado con fx `--apertura off --sin-whoosh` (H67 ad2/ad5) no lo lleva -> el completo tampoco.
    sin_whoosh = "--sin-whoosh" in sys.argv
    if sin_whoosh:
        sys.argv = [a for a in sys.argv if a != "--sin-whoosh"]
    c = cuerpo_de_argv(sys.argv[1:])
    if c:
        rc = _resolver(c)
        if rc is not None:
            _CUERPOS.add(rc)
    HMC.voz_limites = voz_limites_con_sufijo
    if sin_whoosh:
        HMC.WHOOSH = whoosh_mudo()
        print("  --sin-whoosh: sin whoosh de apertura en el completo (el hook se renderizo con --apertura off --sin-whoosh)")
    HMC.main()


if __name__ == "__main__":
    main()
