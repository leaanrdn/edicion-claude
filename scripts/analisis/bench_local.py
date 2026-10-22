# -*- coding: utf-8 -*-
"""BENCH LOCAL - ORQUESTADOR del banco único de modelos y herramientas locales (14-10). Mide UNA vez cada candidato contra verdad conocida.

    PYTHONUTF8=1 .venv-voz/Scripts/python.exe scripts/analisis/bench_local.py [--solo A|B1..B7|C] [--candidato X] [--seguir] [--seco]
                                                   [--smoke] [--conservar] [--fondo] [--informe] [--lista]
  --seco       no baja ni corre nada: lista lo que haría, los GB a bajar (HF API), el pico de disco y las horas estimadas
  --seguir     salta lo ya medido (analisis/bench-local/<etapa>/<candidato>.json con estado ok/no_entra/falta_licencia; los «fallo» se reintentan)
  --smoke      2 filas por adaptador (A: --prueba; C: una frase); resultados en <etapa>/_smoke/ y analisis/bench-local/_smoke.json
  --conservar  no borra los pesos al terminar el candidato (default: borra los que bajó este script, nunca lo que ya estaba en la caché)
  --fondo      se relanza sin ventana (scripts/sistema/sin_ventana.py) con la salida en analisis/bench-local/_corrida.log
  --informe    arma analisis/bench-local/_RESUMEN.json + _RESUMEN.md (tabla por etapa, con los ya medidos y los «no entra»)
Un candidato a la vez; antes de cada uno mide el disco y SE DETIENE si quedarían < 20 GB libres. Etapas: A VLM general sobre R68 (banco C3) ·
B1 zoom · B2 dirección · B3 cortes · B4 texto/emoji · B5 formas/cajas · B6 recorte · B7 transcripción · C criterio de b-roll (texto).
Resultado por candidato y etapa: analisis/bench-local/<etapa>/<candidato>.json (ver bench_comun.py). Todo modelo corre dentro de gpu_lock.
"""
import argparse
import fnmatch
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    import truststore
    truststore.inject_into_ssl()
except Exception:  # noqa: BLE001
    pass
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402

BENCH = RAIZ / "analisis" / "bench-local"
HF = Path(os.path.expanduser("~/.cache/huggingface/hub"))
MANIFIESTO = BENCH / "_descargas.json"
PISO_GB = 20
PY = {"voz": RAIZ / ".venv-voz" / "Scripts" / "python.exe", "bench": RAIZ / ".venv-bench" / "Scripts" / "python.exe",
      "matanyone": RAIZ / ".venv-matanyone" / "env" / "Scripts" / "python.exe"}
ADAPT = RAIZ / "scripts" / "analisis" / "bench_adaptadores.py"
B3LLAMA = RAIZ / "scripts" / "analisis" / "banco_c3_llama.py"
EVAL_C = RAIZ / "scripts" / "verificar" / "eval_elegir_broll.py"
SOLO_PESOS = ["*.json", "*.txt", "*.safetensors", "*.py", "*.jinja", "*.model", "*.tiktoken"]


def cand(venv, etapas, bajar=(), horas=0.1, a=None, c=None, **kw):
    """venv · etapas (A, B1..B7, C) · bajar [(repo, [patrones o nombres])] · horas estimadas (corrida completa) · a/c = parámetros de A (GGUF) y C."""
    return dict(venv=venv, etapas=list(etapas), bajar=[(r, list(p)) for r, p in bajar], horas=horas, a=a, c=c, **kw)


GGUF = lambda repo, g, m: (repo, [g, m])   # noqa: E731
CAND = {
    # --- herramientas clásicas (ya instaladas; sin bajada)
    "orb": cand("voz", ["B1"], horas=0.01),
    "farneback": cand("voz", ["B2"], horas=0.01),
    "raft": cand("bench", ["B2"], horas=0.03, nota="pesos torchvision (~100 MB) por torch.hub"),
    "rapidocr": cand("voz", ["B4"], horas=0.01),
    "paddleocr": cand("bench", ["B4"], horas=0.05, nota="PP-OCRv5 se baja solo a ~/.paddlex (~300 MB)"),
    "transnetv2": cand("voz", ["B3"], horas=0.1),
    "pyscenedetect_content": cand("bench", ["B3"], horas=0.05),
    "pyscenedetect_adaptive": cand("bench", ["B3"], horas=0.05),
    "sam2": cand("matanyone", ["B6"], horas=0.02),
    "whisper_medium": cand("voz", ["B7"], horas=0.05),
    "whisper_large_v3": cand("voz", ["B7"], horas=0.08),
    "whisper_large_v3_turbo": cand("voz", ["B7"], bajar=[("openai/whisper-large-v3-turbo", ["*.json", "*.safetensors", "*.txt"])], horas=0.05),
    "parakeet_tdt_v3": cand("bench", ["B7"], bajar=[("csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8", ["*.onnx", "tokens.txt"])], horas=0.05),
    # --- modelos de visión/lenguaje chicos con peso propio
    "florence2": cand("bench", ["B4", "B5"], bajar=[("florence-community/Florence-2-large", SOLO_PESOS)], horas=0.15),
    "owlv2": cand("bench", ["B5"], bajar=[("google/owlv2-base-patch16-ensemble", SOLO_PESOS)], horas=0.05),
    "owlv2_large": cand("bench", ["B5"], bajar=[("google/owlv2-large-patch14-ensemble", SOLO_PESOS)], horas=0.08),
    "grounding_dino_tiny": cand("bench", ["B5"], bajar=[("IDEA-Research/grounding-dino-tiny", SOLO_PESOS)], horas=0.05),
    "sam3": cand("bench", ["B5", "B6"], bajar=[("facebook/sam3", ["*.json", "*.safetensors", "*.txt"])], horas=0.1,
                 nota="gated: si da 403 -> «falta aceptar licencia» en huggingface.co/facebook/sam3", smoke_repo="tiny-random/sam3"),
    # --- VLMs en GGUF por llama.cpp (A = banco C3; B1/B2/B4/B5 = sintéticas)
    "e4b_gguf": cand("voz", ["B1", "B2", "B4", "B5"], horas=0.25, nota="GGUF de unsloth ya en la caché (lo usa el sistema): no se borra"),
    "qwen3vl8b": cand("voz", ["B1", "B2", "B4", "B5"], bajar=[GGUF("Qwen/Qwen3-VL-8B-Instruct-GGUF", "Qwen3VL-8B-Instruct-Q4_K_M.gguf", "mmproj-Qwen3VL-8B-Instruct-F16.gguf")], horas=0.3),
    "qwen3vl4b": cand("voz", ["A", "B1", "B2", "B4", "B5"], bajar=[GGUF("Qwen/Qwen3-VL-4B-Instruct-GGUF", "Qwen3VL-4B-Instruct-Q4_K_M.gguf", "mmproj-Qwen3VL-4B-Instruct-F16.gguf")],
                      horas=0.7, a={"clave": "qwen3vl4b"}),
    "minicpmv45": cand("voz", ["A"], bajar=[GGUF("openbmb/MiniCPM-V-4_5-gguf", "ggml-model-Q4_K_M.gguf", "mmproj-model-f16.gguf")], horas=0.6, a={"clave": "minicpmv45"}),
    "internvl3_8b": cand("voz", ["A"], bajar=[GGUF("ggml-org/InternVL3-8B-Instruct-GGUF", "InternVL3-8B-Instruct-Q4_K_M.gguf", "mmproj-InternVL3-8B-Instruct-f16.gguf")],
                         horas=0.6, a={"clave": "internvl3_8b"}),
    "smolvlm2": cand("voz", ["A"], bajar=[GGUF("ggml-org/SmolVLM2-2.2B-Instruct-GGUF", "SmolVLM2-2.2B-Instruct-Q4_K_M.gguf", "mmproj-SmolVLM2-2.2B-Instruct-f16.gguf")],
                     horas=0.3, a={"clave": "smolvlm2"}),
    "moondream2": cand("voz", ["A"], bajar=[GGUF("ggml-org/moondream2-20250414-GGUF", "moondream2-text-model-f16_ct-vicuna.gguf", "moondream2-mmproj-f16-20250414.gguf")],
                       horas=0.3, a={"clave": "moondream2"}),
    "gemma26b": cand("voz", ["A", "C"], bajar=[GGUF("unsloth/gemma-4-26B-A4B-it-GGUF", "gemma-4-26B-A4B-it-UD-Q4_K_M.gguf", "mmproj-BF16.gguf")], horas=4.5 + 2.5,
                     a={"clave": "gemma26b", "gguf": "gemma-4-26B-A4B-it-UD-Q4_K_M.gguf", "mmproj": "mmproj-BF16.gguf", "extra": "--n-cpu-moe 24 --reasoning off"},
                     c={"modelo": "gemma-4-26b-a4b"}, nota="A completa lo que hoy son sólo muestras (tipo 128, transiciones 35, actividad 128) · ~42 s/fila medido en C2"),
    # --- Molmo2 (transformers 4.57.1 + bitsandbytes 4-bit; el repo oficial pesa fp32)
    "molmo2_4b": cand("bench", ["A", "B1", "B2", "B4", "B5"], bajar=[("allenai/Molmo2-4B", SOLO_PESOS)], horas=0.6,
                      nota="smoke 14-10: 1-3 s/fila, 5,8 GB VRAM"),
    "molmo2_8b": cand("bench", ["A", "B1", "B2", "B4", "B5"], bajar=[("allenai/Molmo2-8B", SOLO_PESOS)], horas=8.5,
                      nota="smoke 14-10: 35-80 s/fila (VRAM 7,05/8 GB al límite) x ~420 filas = ~8 h; ¿vale la pena?"),
    # --- Etapa C: rerank de b-roll con texto (eval_elegir_broll.py --modelo)
    "c_gemma_e4b": cand("voz", ["C"], horas=1.5, c={"modelo": None}, nota="Gemma E4B = el default del sistema (base, nunca guardada)"),
    "c_qwen3_8b": cand("voz", ["C"], bajar=[("Qwen/Qwen3-8B-GGUF", ["Qwen3-8B-Q4_K_M.gguf"])], horas=1.5, c={"modelo": "qwen3-8b"}),
    "c_qwen3_30b_a3b": cand("voz", ["C"], bajar=[("Qwen/Qwen3-30B-A3B-GGUF", ["Qwen3-30B-A3B-Q4_K_M.gguf"])], horas=2.5, c={"modelo": "qwen3-30b-a3b"},
                            nota="17,3 GB > 16 GB de RAM: va con --n-cpu-moe y mmap; si la 1.ª frase tarda > 10 min se anota «no_entra»"),
}
ORDEN = ["orb", "farneback", "rapidocr", "transnetv2", "pyscenedetect_content", "pyscenedetect_adaptive", "sam2", "whisper_medium", "whisper_large_v3",
         "raft", "paddleocr", "parakeet_tdt_v3", "whisper_large_v3_turbo", "florence2", "owlv2", "owlv2_large", "grounding_dino_tiny", "sam3", "e4b_gguf",
         "qwen3vl8b", "qwen3vl4b", "smolvlm2", "moondream2", "minicpmv45", "internvl3_8b", "molmo2_4b", "molmo2_8b", "c_gemma_e4b", "c_qwen3_8b",
         "gemma26b", "c_qwen3_30b_a3b"]
NO_ENTRAN = [   # no se prueban (Leandro 14-10); GB = estimado a Q4 desde la cantidad de parámetros, NO medido
    ("GLM-5.x", "~744 B parámetros", "~430 GB"), ("DeepSeek-V4", "≥ 671 B (V3 = 404 GB en Q4_K_M)", "≥ 400 GB"),
    ("Kimi K2.5", "~1 T parámetros", "~600 GB (INT4 nativo)"), ("Qwen3-235B-A22B", "235 B", "~142 GB (Q4_K_M)"),
    ("Qwen3-VL-235B-A22B", "235 B + visión", "~143 GB + mmproj")]
YA_MEDIDOS_A = ["e4b", "qwen25vl_nat", "qwen3vl8b", "26b"]


# ---------------------------------------------------------------------------------------------------------------------------
def libre_gb():
    return shutil.disk_usage(str(RAIZ.anchor or "C:/")).free / 2**30


def leer_json(p, d=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf8"))
    except Exception:  # noqa: BLE001
        return d


def hecho(etapa, nombre, smoke=False):
    r = leer_json(BENCH / etapa / ("_smoke" if smoke else "") / f"{nombre}.json")
    return bool(r) and r.get("estado") in ("ok", "no_entra", "falta_licencia")


_TAM = {}


def siblings(repo):
    if repo not in _TAM:
        tok = Path(os.path.expanduser("~/.cache/huggingface/token"))
        h = {"Authorization": "Bearer " + tok.read_text().strip()} if tok.exists() else {}
        d = json.loads(urllib.request.urlopen(urllib.request.Request(f"https://huggingface.co/api/models/{repo}?blobs=true", headers=h), timeout=60).read())
        _TAM[repo] = {s["rfilename"]: s.get("size") or 0 for s in d["siblings"]}
    return _TAM[repo]


def elegidos(repo, pats):
    return {f: s for f, s in siblings(repo).items() if any(fnmatch.fnmatch(f, p) or f == p for p in pats)}


def gb_de(spec):
    try:
        return round(sum(sum(elegidos(r, p).values()) for r, p in spec["bajar"]) / 2**30, 2)
    except Exception:  # noqa: BLE001
        return None


def en_cache(repo, archivos):
    snaps = list((HF / ("models--" + repo.replace("/", "--")) / "snapshots").glob("*"))
    return bool(snaps) and all(any((s / f).exists() for s in snaps) for f in archivos)


def bajar(repo, pats, piso=PISO_GB):
    """-> (GB, preexistia). Se detiene (SystemExit) si quedarían < piso GB libres."""
    from huggingface_hub import snapshot_download
    files = elegidos(repo, pats)
    gb = sum(files.values()) / 2**30
    if en_cache(repo, list(files)):
        return round(gb, 2), True
    if libre_gb() - gb < piso:
        raise SystemExit(f"DISCO: libres {libre_gb():.1f} GB - {gb:.1f} GB a bajar < piso {piso} GB: me detengo (no se baja {repo})")
    m = leer_json(MANIFIESTO, {})
    m[repo] = {"gb": round(gb, 2), "t": time.strftime("%Y-%m-%d %H:%M"), "borrado": None}
    MANIFIESTO.parent.mkdir(parents=True, exist_ok=True)
    MANIFIESTO.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf8")
    snapshot_download(repo, allow_patterns=list(files))
    return round(gb, 2), False


def borrar(repo):
    m = leer_json(MANIFIESTO, {})
    if repo not in m or m[repo].get("borrado"):
        return 0.0
    d = HF / ("models--" + repo.replace("/", "--"))
    gb = sum(f.stat().st_size for f in d.rglob("*") if f.is_file()) / 2**30 if d.exists() else 0
    shutil.rmtree(d, ignore_errors=True)
    m[repo]["borrado"] = time.strftime("%Y-%m-%d %H:%M")
    MANIFIESTO.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf8")
    return gb


def correr(cmd, log, timeout=None, env_extra=None):
    """Subproceso sin ventana, salida a `log`; -> (código, cola del log)."""
    log.parent.mkdir(parents=True, exist_ok=True)
    env = {**os.environ, "PYTHONUTF8": "1", "HF_HUB_DISABLE_TELEMETRY": "1", **(env_extra or {})}
    with open(log, "a", encoding="utf8") as f:
        f.write(f"\n$ {' '.join(map(str, cmd))}\n")
        f.flush()
        try:
            r = subprocess.run([str(c) for c in cmd], stdout=f, stderr=subprocess.STDOUT, env=env, cwd=str(RAIZ), timeout=timeout, **kwargs_sin_ventana())
            codigo = r.returncode
        except subprocess.TimeoutExpired:
            codigo = -9
            f.write(f"\nTIMEOUT {timeout}s\n")
    return codigo, Path(log).read_text(encoding="utf8", errors="replace")[-900:]


def marcar(etapa, nombre, estado, motivo, smoke=False):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import bench_comun as BC
    BC.guardar(etapa, nombre, {"estado": estado, "motivo": motivo}, smoke=smoke)


# ---------------------------------------------------------------------------------------------------------------------------
def paso_adaptador(nombre, spec, etapas, smoke, log):
    es = [e for e in etapas if e.startswith("B") or (e == "A" and nombre.startswith("molmo2"))]
    if not es:
        return
    cmd = [PY[spec["venv"]], ADAPT, nombre, ",".join(es)] + (["--smoke"] if smoke else [])
    env = {"SAM3_REPO": spec["smoke_repo"]} if smoke and spec.get("smoke_repo") else {}
    codigo, cola = correr(cmd, log, timeout=6 * 3600, env_extra=env)
    for e in es:
        if not hecho(e, nombre, smoke):
            r = leer_json(BENCH / e / ("_smoke" if smoke else "") / f"{nombre}.json")
            if not r:
                marcar(e, nombre, "fallo", f"el proceso terminó (código {codigo}) sin resultado: ...{cola[-400:]}", smoke)


def paso_a_gguf(nombre, spec, smoke, log, repo_dir=None):
    a = spec["a"]
    argv = [a["clave"]]
    if a.get("gguf"):
        s = sorted((HF / ("models--" + spec["bajar"][0][0].replace("/", "--")) / "snapshots").glob("*"))[-1]
        argv += ["--gguf", s / a["gguf"], "--mmproj", s / a["mmproj"], "--dyn", "1"]
    argv += ["--motor", "cuda"]
    if a.get("extra"):
        argv += ["--extra", a["extra"]]
    if smoke:
        argv += ["--prueba"]
    codigo, cola = correr([PY["voz"], B3LLAMA, *argv], log, timeout=8 * 3600)
    if smoke:
        ok = codigo == 0 and "servidor listo" in cola + Path(log).read_text(encoding="utf8", errors="replace")[-3000:] and "FALLA" not in cola
        if ok:
            marcar("A", nombre, "ok", "smoke: el servidor cargó el GGUF+mmproj y respondió (--prueba)", True)
        else:
            marcar("A", nombre, "fallo", f"smoke: código {codigo}: ...{cola[-500:]}", True)
        return
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import bench_comun as BC
    try:
        import bench_adaptadores as BA
        res = BA.resultado_A(a["clave"])
        res.update({"estado": "ok", "version": {"llama.cpp": "b8642 (CUDA 12.4)"}, "comando": " ".join(map(str, [PY['voz'].name, 'banco_c3_llama.py', *argv])),
                    "s_por_fila": res["detalle"].get("s_por_fila_global"), "vram_pico_gb": res["detalle"].get("vram_servidor_pico_gb")})
        BC.guardar("A", nombre, res)
    except Exception as e:  # noqa: BLE001
        marcar("A", nombre, "fallo", f"sin resultados C3 ({type(e).__name__}: {str(e)[:200]}); ...{cola[-300:]}")


def paso_c(nombre, spec, smoke, log):
    import bench_comun as BC
    modelo = (spec["c"] or {}).get("modelo")
    mflag = ["--modelo", modelo] if modelo else []
    if smoke:
        cmd = [PY["voz"], RAIZ / "scripts" / "banco" / "elegir_broll.py", "Probé de todo y nada me bajó el pitido en el oído", "--forzar", "--json", "-n", "3", *mflag]
        codigo, cola = correr(cmd, log, timeout=1800)
        ok = codigo == 0 and ('"clip"' in cola or '"clips"' in cola or '"sin_broll"' in cola)   # 14-10: `--json` imprime una lista de {"clip": …}, no "clips"
        marcar("C", nombre, "ok" if ok else "fallo", "smoke: una frase con --modelo " + str(modelo) if ok else f"smoke: código {codigo}: ...{cola[-500:]}", True)
        return
    prop = BENCH / "C" / f"{nombre}-propuestas.json"
    prop.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    cmd = [PY["voz"], EVAL_C, RAIZ / "analisis/auditoria-broll/R4.json", RAIZ / "analisis/auditoria-broll/_feedback_db/feedback", "--correr", "--propuestas", prop, *mflag]
    codigo, cola = correr(cmd, log, timeout=int(8 * 3600))
    seg = time.perf_counter() - t0
    txt = Path(log).read_text(encoding="utf8", errors="replace")
    lin = [x for x in txt.splitlines() if x.startswith("MALO REPETIDO:")]
    P = leer_json(prop, [])
    if codigo == -9 or not lin:
        marcar("C", nombre, "no_entra" if codigo == -9 else "fallo", f"{'timeout' if codigo == -9 else 'sin línea de resultado'}; ...{cola[-400:]}")
        return
    import re
    nums = [tuple(map(int, m)) for m in re.findall(r"(\d+)/(\d+)", lin[-1])]
    rep, aci, mej = nums[0], nums[1], nums[2]
    err = sum(1 for x in P if x.get("error"))
    res = {"estado": "ok", "puntaje": round(aci[0] / max(aci[1], 1), 3), "metrica": "ACIERTO: el clip aprobado por Leandro está en el top 3 (R4, 102 frases)", "sentido": "mayor",
           "n": len(P), "unidad": len(P), "s_por_fila": round(seg / max(len(P), 1), 1), "segundos_total": round(seg),
           "detalle": {"malo_repetido": f"{rep[0]}/{rep[1]} (objetivo 0)", "acierto": f"{aci[0]}/{aci[1]}", "mejor_seria_en_top3": f"{mej[0]}/{mej[1]}", "linea": lin[-1],
                       "propuestas": len(P), "propuestas_con_error": err},
           "version": {"llama.cpp": "b8642 (Vulkan, WinGet)"}, "comando": f"eval_elegir_broll.py R4.json feedback --correr {' '.join(mflag)}"}
    BC.guardar("C", nombre, res)


def trabajar(nombre, args):
    spec = CAND[nombre]
    et = [e for e in spec["etapas"] if (not args.solo or e == args.solo)]
    et = [e for e in et if not (args.seguir and hecho(e, nombre, args.smoke))]
    if not et:
        return
    log = BENCH / "_logs" / f"{nombre}.log"
    print(f"=== {nombre}: {','.join(et)} ({time.strftime('%H:%M:%S')}) libres {libre_gb():.1f} GB", flush=True)
    bajados, gb_tot = [], 0.0
    try:
        for repo, pats in spec["bajar"] if not (args.smoke and spec.get("smoke_repo")) else [(spec["smoke_repo"], SOLO_PESOS)]:
            try:
                gb, pre = bajar(repo, pats)
            except SystemExit:
                raise
            except Exception as e:  # noqa: BLE001
                s = str(e)
                lic = "403" in s or "gated" in s.lower() or "restricted" in s.lower()
                for e_ in et:
                    marcar(e_, nombre, "falta_licencia" if lic else "fallo",
                           f"falta aceptar licencia en huggingface.co/{repo} (HTTP 403)" if lic else f"no se pudo bajar {repo}: {s[:300]}", args.smoke)
                print(f"   {repo}: {'403 falta licencia' if lic else 'ERROR ' + s[:120]}", flush=True)
                return
            gb_tot += gb
            if not pre:
                bajados.append(repo)
        if "C" in et and nombre.startswith("c_") and spec["c"].get("modelo") is None:
            pass
        paso_adaptador(nombre, spec, et, args.smoke, log)
        if "A" in et and spec.get("a"):
            paso_a_gguf(nombre, spec, args.smoke, log)
        if "C" in et:
            paso_c(nombre, spec, args.smoke, log)
    finally:
        if not args.conservar and not args.smoke_conservar:
            liberado = sum(borrar(r) for r in bajados)
            if bajados:
                print(f"   pesos borrados: {liberado:.1f} GB · libres {libre_gb():.1f} GB", flush=True)
        for e in et:       # anota los GB de disco en cada resultado
            p = BENCH / e / ("_smoke" if args.smoke else "") / f"{nombre}.json"
            r = leer_json(p)
            if r and "gb_disco" not in r:
                r["gb_disco"] = gb_tot
                p.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf8")
        if args.smoke:
            humo = leer_json(BENCH / "_smoke.json", {})
            for e in et:
                r = leer_json(BENCH / e / "_smoke" / f"{nombre}.json") or {}
                humo.setdefault(nombre, {})[e] = "OK" if r.get("estado") == "ok" else f"{r.get('estado', 'sin resultado')}: {str(r.get('motivo', ''))[:300]}"
            (BENCH / "_smoke.json").write_text(json.dumps(humo, ensure_ascii=False, indent=1), encoding="utf8")


# ---------------------------------------------------------------------------------------------------------------------------
def seco(nombres, args):
    tot_gb, pico, horas = 0.0, 0.0, 0.0
    print(f"{'candidato':26} {'etapas pendientes':22} {'GB a bajar':>10} {'horas':>6}  nota")
    for n in nombres:
        s = CAND[n]
        et = [e for e in s["etapas"] if (not args.solo or e == args.solo) and not (args.seguir and hecho(e, n))]
        if not et:
            continue
        gb = gb_de(s)
        pre = all(en_cache(r, list(elegidos(r, p))) for r, p in s["bajar"]) if s["bajar"] and gb is not None else False
        h = s["horas"] * (len(et) / len(s["etapas"]) if len(s["etapas"]) > 1 and n != "gemma26b" else 1)
        if n == "gemma26b":
            h = (4.5 if "A" in et else 0) + (2.5 if "C" in et else 0)
        g = 0.0 if pre else (gb or 0.0)
        tot_gb += g
        pico = max(pico, g)
        horas += h
        print(f"{n:26} {','.join(et):22} {('(en caché)' if pre else (f'{gb:.1f}' if gb is not None else '?')):>10} {h:6.2f}  {s.get('nota', '')[:70]}")
    print(f"\nTOTAL a bajar {tot_gb:.1f} GB (de a uno; pico {pico:.1f} GB + venv) · libres hoy {libre_gb():.1f} GB · piso {PISO_GB} GB · corrida ≈ {horas:.1f} h de máquina")
    print("No entran (no se prueban):", "; ".join(f"{a} {c}" for a, _b, c in NO_ENTRAN))


def informe():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    filas = {}
    for p in sorted(BENCH.glob("*/*.json")):
        if p.parent.name.startswith("_") or p.name.endswith("_filas.json") or p.name.endswith("-propuestas.json"):
            continue
        r = leer_json(p)
        if r and "etapa" in r:
            filas.setdefault(r["etapa"], []).append(r)
    try:
        import bench_adaptadores as BA
        for m in YA_MEDIDOS_A:
            try:
                r = BA.resultado_A(m)
                r.update({"etapa": "A", "candidato": m + " (ya medido)", "estado": "ya_medido"})
                filas.setdefault("A", []).append(r)
            except Exception:  # noqa: BLE001
                pass
    except Exception:  # noqa: BLE001
        pass
    for a, b, c in NO_ENTRAN:
        filas.setdefault("C", []).append({"etapa": "C", "candidato": a, "estado": "no_entra", "motivo": f"{b} → pide {c} de memoria; hay 16 GB de RAM + 8 GB de VRAM"})
    (BENCH / "_RESUMEN.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf8")
    md = ["# Resumen del banco local (generado por bench_local.py --informe)\n"]
    for et in sorted(filas):
        md.append(f"\n## {et}\n\n| candidato | estado | puntaje | métrica | n | s/fila | VRAM GB | disco GB | detalle |\n|---|---|---|---|---|---|---|---|---|")
        for r in sorted(filas[et], key=lambda r: (r.get("estado") != "ok", -(r.get("puntaje") or 0) * (1 if r.get("sentido", "mayor") == "mayor" else -1))):
            det = json.dumps(r.get("detalle") or r.get("motivo") or "", ensure_ascii=False)[:160]
            md.append(f"| {r['candidato']} | {r.get('estado')} | {r.get('puntaje', '')} | {r.get('metrica', '')} | {r.get('n', '')} | {r.get('s_por_fila', '')} | "
                      f"{r.get('vram_pico_gb', '')} | {r.get('gb_disco', '')} | {det} |")
    (BENCH / "_RESUMEN.md").write_text("\n".join(md) + "\n", encoding="utf8")
    print("→", BENCH / "_RESUMEN.json", "y _RESUMEN.md:", {k: len(v) for k, v in filas.items()})


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--solo")
    ap.add_argument("--candidato")
    ap.add_argument("--seguir", action="store_true")
    ap.add_argument("--seco", action="store_true")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--conservar", action="store_true")
    ap.add_argument("--fondo", action="store_true")
    ap.add_argument("--informe", action="store_true")
    ap.add_argument("--lista", action="store_true")
    ap.add_argument("--smoke-conservar", action="store_true", dest="smoke_conservar", help=argparse.SUPPRESS)
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    if args.lista:
        for n in ORDEN:
            print(n, CAND[n]["etapas"])
        return 0
    if args.informe:
        informe()
        return 0
    nombres = [n for n in ORDEN if (not args.candidato or n == args.candidato or args.candidato in n) and (not args.solo or args.solo in CAND[n]["etapas"])]
    if args.seco:
        seco(nombres, args)
        return 0
    if args.fondo:
        log = BENCH / "_corrida.log"
        resto = [a for a in argv if a != "--fondo"]
        p = subprocess.Popen([str(PY["voz"]), str(Path(__file__).resolve()), *resto], stdout=open(log, "a", encoding="utf8"), stderr=subprocess.STDOUT,
                             env={**os.environ, "PYTHONUTF8": "1"}, cwd=str(RAIZ), **kwargs_sin_ventana(detach=True))
        print(f"lanzado en segundo plano (pid {p.pid}); log: {log}")
        return 0
    for n in nombres:
        try:
            trabajar(n, args)
        except SystemExit as e:
            print(str(e), flush=True)
            return 3
    print("fin", time.strftime("%H:%M:%S"), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
