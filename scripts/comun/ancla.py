# -*- coding: utf-8 -*-
"""ancla.py — ¿esta palabra del transcript es el ancla «Corte.» que cierra la toma, o es guión? (12-11, H74 ad3)

    sys.path.insert(0, "<EdicionClaude>/scripts"); from comun.ancla import es_ancla, indices_ancla
    es_ancla(words, i)               -> True/False   (words = [{"text"|"t": …}] de Whisper, o strings)
    es_ancla(words, i, guion="…")    -> además NO cuenta si el texto del bloque dice esa palabra
    indices_ancla(words, guion=None) -> [i, …]  (en orden)
    python scripts/comun/ancla.py <transcript.json> [...]   # imprime las anclas de cada uno

UNA sola regla (antes la lista estaba copiada con contenidos DISTINTOS en normalizar_ancla, qa_clips_generados,
partir_multitoma, mfa_align y combo_layout, y «corta»/«cortó» contaban en cualquier lado → H74 ad3 «la zona se queda
corta y te avisa» daba `!! ANCLA` y normalizar_ancla truncaba el bloque):
  · «corte» exacta (sin tildes ni signos: «Corte.», «corte», «Corté») → ancla SIEMPRE.
  · VARIANTES que Whisper escribe de oído (corta · corto · cortá · cortó · cort · curte · korte · corten · courting ·
    cording · quarting) → ancla
    SÓLO como oración suelta: la palabra anterior termina en . ? ! … (o es la primera) Y además ella termina en
    . ? ! … o la siguiente arranca oración (mayúscula) o no hay siguiente.
    «se queda corta y te avisa» (H74 ad3) · «me lo cortó Mentra.» (H74 ad1) → guión, NO ancla.
  · Con `guion` (texto del bloque): una palabra que el bloque dice (contando apariciones hasta esa posición) no es
    ancla aunque sea suelta. Un «Corte.» al FINAL del texto del bloque no cuenta como guión (es el ancla escrita).
    «te quedás corto con el silencio» (R64-c6) también: el parche «tras una forma de QUEDAR» ya no hace falta.
La usan: normalizar_ancla.py, qa_clips_generados.py (con el guión del bloque asignado), partir_multitoma.py,
mfa_align.py (`integrar`), combo_layout.py, suggest_combos.py (ancla al final), scripts/watcher/qa_final_video.py
(«Corte» audible en el entregable; antes con parches sueltos «tras qued-» y «tras lo») y scripts/verificar/test_cortes.py
(--reales: ancla adentro del take). Con la misma regla y sin lista de variantes: qa_tanda.py y armar_job.py
(sólo «corte» exacta). Con contexto propio, sin este bug (miran sólo DESPUÉS de la última palabra del guión / desde el
final): skill edicion-aroll `build.py` (INEQ/AMBIG) y `scripts/anclar_bloques.py`.
Test: scripts/verificar/test_ancla.py.
"""
import re
import sys
import unicodedata

EXACTA = "corte"
VARIANTES = ("corta", "corto", "cort", "curte", "korte", "corten",       # sin tildes: cubre cortá/cortó/corté
             "courting", "cording", "quarting")                          # el inglés que oye Whisper (combos)
FIN_ORACION = ".?!…"
_CIERRA = "\"'»”’)]"
_ABRE = "\"'«“‘([¿¡"


def _txt(w):
    if isinstance(w, dict):
        return str(w.get("text", w.get("t", w.get("word", ""))) or "")
    return str(w or "")


def norm(t):
    """«¿Cortó?» -> «corto»: minúsculas, sin tildes, sólo letras/números."""
    t = unicodedata.normalize("NFD", str(t).lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", t)


def _cierra_oracion(t):
    t = t.strip().rstrip(_CIERRA)
    return bool(t) and t[-1] in FIN_ORACION


def _arranca_oracion(t):
    t = t.strip().lstrip(_ABRE)
    return bool(t) and t[0].isupper()


def _vecina(words, i, paso):
    k = i + paso
    while 0 <= k < len(words):
        if _txt(words[k]).strip():
            return _txt(words[k])
        k += paso
    return None


def _del_guion(words, i, guion):
    """La palabra i la dice el bloque: hay tantas o más apariciones en el guión que en words[:i+1]."""
    gw = [norm(x) for x in str(guion).split()]
    gw = [x for x in gw if x]
    while gw and gw[-1] == EXACTA:          # «… Corte.» escrito al cierre del bloque = el ancla, no contenido
        gw.pop()
    x = norm(_txt(words[i]))
    hasta_aca = sum(1 for w in words[:i + 1] if norm(_txt(w)) == x)
    return 0 < hasta_aca <= gw.count(x)


def es_ancla(words, i, guion=None):
    t = _txt(words[i])
    x = norm(t)
    if x != EXACTA and x not in VARIANTES:
        return False
    if guion and _del_guion(words, i, guion):
        return False
    if x == EXACTA:
        return True
    ant, sig = _vecina(words, i, -1), _vecina(words, i, +1)
    if ant is not None and not _cierra_oracion(ant):
        return False
    return _cierra_oracion(t) or sig is None or _arranca_oracion(sig)


def indices_ancla(words, guion=None):
    return [i for i in range(len(words)) if _txt(words[i]).strip() and es_ancla(words, i, guion)]


if __name__ == "__main__":
    import json
    sys.stdout.reconfigure(encoding="utf-8")
    for x in sys.argv[1:]:
        j = json.loads(open(x, encoding="utf-8").read())
        ws = j.get("words", []) if isinstance(j, dict) else j
        idx = indices_ancla(ws)
        print(f"{x}: " + (", ".join(f"[{i}] «{_txt(ws[i])}» → sigue «{' '.join(_txt(w) for w in ws[i + 1:i + 4])}»"
                                    for i in idx) if idx else "sin ancla"))
