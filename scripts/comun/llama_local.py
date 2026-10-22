# -*- coding: utf-8 -*-
"""llama_local.py — Gemma LOCAL por llama-server (llama.cpp, Vulkan) para pedidos de TEXTO (07-10).

    from llama_local import servidor, consultar
    with servidor() as propio:          # usa el vivo en :8098 o arranca uno propio (gpu_lock) y lo cierra al salir
        txt, ptok, ctok = consultar("prompt…", json_obj=True)

- `viva()` -> True si hay un llama-server sano en el puerto (p. ej. el de `indexar_gemma_local.py`).
- `servidor()` -> si hay uno vivo lo usa y NO lo toca; si no, toma `gpu_lock`, arranca uno (mismo GGUF Q4_K_M, sin mmproj:
  no hace falta imagen) y lo cierra SÓLO si lo arrancó este proceso (`propio=True`).
- Los pedidos al vivo comparten GPU con el indexado en curso: va en cola (-np 1), tarda más pero no choca.
"""
import json
import os
import subprocess
import time
import urllib.request
from contextlib import contextmanager
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
LLAMA = Path(r"C:/Users/user/AppData/Local/Microsoft/WinGet/Packages/ggml.llamacpp_Microsoft.Winget.Source_8wekyb3d8bbwe/llama-server.exe")
SNAP = Path(os.path.expanduser("~/.cache/huggingface/hub/models--unsloth--gemma-4-E4B-it-GGUF/snapshots"))
PUERTO = 8098
MODELO = "gemma-4-E4B-it llama.cpp Q4_K_M"     # va en la clave de las cachés (no mezclar con la API)
LOG = RAIZ / "analisis" / "auditoria-broll" / "_llama_server.log"

# --- Modelo ALTERNATIVO (bench-local 14-10) -------------------------------------------------------------------------------
# Sólo si existe la variable de entorno LLAMA_LOCAL_MODELO=<clave> (la pone `elegir_broll.py --modelo <clave>`). Sin ella TODO
# queda exactamente como antes (E4B en :8098). Con ella: otro GGUF de TEXTO, otro puerto (nunca toca el servidor vivo de la E4B)
# y `modelo_id()` distinto para que las cachés no se mezclen. Copia previa: _backup-motor/2026-10-14-bench-local/.
# clave -> (repo HF con '--', glob del gguf, puerto, args extra de llama-server)
MODELOS_ALT = {
    "gemma-4-e4b": ("unsloth--gemma-4-E4B-it-GGUF", "gemma-4-E4B-it-Q4_K_M.gguf", 8105, ["--reasoning", "off"]),
    "qwen3-8b": ("Qwen--Qwen3-8B-GGUF", "Qwen3-8B-Q4_K_M.gguf", 8106, ["--reasoning", "off"]),
    "qwen3-30b-a3b": ("Qwen--Qwen3-30B-A3B-GGUF", "Qwen3-30B-A3B-Q4_K_M.gguf", 8107, ["--n-cpu-moe", "36", "--reasoning", "off"]),
    "gemma-4-26b-a4b": ("unsloth--gemma-4-26B-A4B-it-GGUF", "gemma-4-26B-A4B-it-UD-Q4_K_M.gguf", 8108, ["--n-cpu-moe", "24", "--reasoning", "off"]),
}


def modelo_alt():
    """Clave del modelo alternativo activo (LLAMA_LOCAL_MODELO) o None = el de siempre."""
    k = (os.environ.get("LLAMA_LOCAL_MODELO") or "").strip()
    if not k or k == "default":
        return None
    if k not in MODELOS_ALT:
        raise RuntimeError(f"LLAMA_LOCAL_MODELO={k!r} desconocido; claves: {', '.join(MODELOS_ALT)}")
    return k


def modelo_id():
    """Identificador del modelo para las claves de caché (el de siempre = MODELO)."""
    k = modelo_alt()
    return MODELO if k is None else f"{k} llama.cpp Q4_K_M"


def _puerto():
    k = modelo_alt()
    return PUERTO if k is None else MODELOS_ALT[k][2]


def viva(puerto=None):
    puerto = puerto or _puerto()
    try:
        return urllib.request.urlopen(f"http://127.0.0.1:{puerto}/health", timeout=2).status == 200
    except Exception:  # noqa: BLE001
        return False


def _arrancar(puerto, ctx, con_mmproj):
    k = modelo_alt()
    if k is None:
        ggufs = list(SNAP.glob("*/gemma-4-E4B-it-Q4_K_M.gguf"))
        if not ggufs:
            raise RuntimeError("falta unsloth/gemma-4-E4B-it-GGUF (Q4_K_M) en el caché de HF")
        extra = ["--reasoning", "off"]
    else:
        repo, glob_, _p, extra = MODELOS_ALT[k]
        ggufs = list((Path(os.path.expanduser("~/.cache/huggingface/hub")) / f"models--{repo}" / "snapshots").glob("*/" + glob_))
        if not ggufs:
            raise RuntimeError(f"falta {repo}/{glob_} en el caché de HF (lo baja bench_local.py)")
    g = ggufs[0]
    cmd = [str(LLAMA), "-m", str(g)]
    if con_mmproj:
        cmd += ["--mmproj", str(g.parent / "mmproj-F16.gguf")]
    cmd += ["-ngl", "99", "-c", str(ctx), "-np", "1", *extra, "-fa", "on",
            "--port", str(puerto), "--host", "127.0.0.1", "--no-warmup"]
    LOG.parent.mkdir(parents=True, exist_ok=True)
    log = open(LOG.with_name("_llama_server_texto.log"), "w", encoding="utf8")
    import sys
    if str(RAIZ) not in sys.path:
        sys.path.insert(0, str(RAIZ))
    try:
        from scripts.sistema.sin_ventana import kwargs_sin_ventana
        sv = kwargs_sin_ventana()
    except Exception:  # noqa: BLE001  (fallback: sólo CREATE_NO_WINDOW)
        sv = {"creationflags": 0x08000000} if os.name == "nt" else {}
    pr = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT, **sv)
    for _ in range(300):
        if pr.poll() is not None:
            raise RuntimeError("llama-server murió; ver analisis/auditoria-broll/_llama_server_texto.log")
        if viva(puerto):
            return pr
        time.sleep(1)
    pr.terminate()
    raise RuntimeError("llama-server no quedó listo en 5 min")


@contextmanager
def servidor(puerto=None, ctx=4096, con_mmproj=False):
    """Yield True si arrancó uno propio, False si usó el vivo."""
    puerto = puerto or _puerto()
    if viva(puerto):
        yield False
        return
    import sys
    sys.path.insert(0, str(RAIZ))
    from scripts.comun import gpu_lock
    with gpu_lock.gpu("llama_local (texto)"):
        if viva(puerto):          # alguien lo levantó mientras esperábamos el candado
            yield False
            return
        pr = _arrancar(puerto, ctx, con_mmproj)
        try:
            yield True
        finally:
            pr.terminate()
            try:
                pr.wait(timeout=20)
            except Exception:  # noqa: BLE001
                pr.kill()


def consultar(prompt, max_tokens=700, json_obj=True, puerto=None, timeout=600):
    """-> (texto, tokens_prompt, tokens_salida). temperature 0."""
    puerto = puerto or _puerto()
    cuerpo = {"messages": [{"role": "user", "content": prompt}], "temperature": 0, "max_tokens": max_tokens}
    if json_obj:
        cuerpo["response_format"] = {"type": "json_object"}
    rq = urllib.request.Request(f"http://127.0.0.1:{puerto}/v1/chat/completions", json.dumps(cuerpo).encode(),
                                {"Content-Type": "application/json"})
    r = json.loads(urllib.request.urlopen(rq, timeout=timeout).read())
    u = r.get("usage") or {}
    return (r["choices"][0]["message"]["content"] or "").strip(), u.get("prompt_tokens"), u.get("completion_tokens")
