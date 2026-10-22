# -*- coding: utf-8 -*-
"""BANCO C - Gemma-4-E4B-it LOCAL en una GPU de 8 GB, sin bitsandbytes ni accelerate.

El checkpoint pesa 15 GB (bf16): capas de texto 8,0 GB · embed_tokens_per_layer 5,6 GB · embed_tokens 1,3 GB · visión 0,3 GB · audio 0,6 GB.
No entra en 8 GB ni en la RAM libre (hubo < 4 GB libres). Se carga a mano:
  - capas de texto (todos sus nn.Linear)  -> int8 por fila con escala (Int8Linear): 4,0 GB en GPU
  - embed_tokens (= lm_head) y torre de visión -> bf16 en GPU
  - embed_tokens_per_layer (5,6 GB, sólo se consulta por fila) -> se lee del .safetensors por mmap, fila por fila (PLEDisco)
  - torre de audio -> no se carga (config.audio_config = None)
El modelo se crea con nn.Linear / nn.Embedding en `meta` (parche temporal), así la RAM nunca ve los 15 GB.

Uso (SIEMPRE dentro de `with gpu(...)`):
    from banco_c_gemma_modelo import cargar, preguntar
    modelo, proc, info = cargar()
    texto = preguntar(modelo, proc, [PIL.Image, ...], "pregunta", max_nuevos=120)
"""
import glob
import os
import sys
import time

import torch
import torch.nn as nn
import torch.nn.functional as F

os.environ.setdefault("HF_HUB_OFFLINE", "1")
RUTA = glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--google--gemma-4-E4B-it/snapshots/*"))[0]
CKPT = os.path.join(RUTA, "model.safetensors")


_DT = {"BF16": torch.bfloat16, "F16": torch.float16, "F32": torch.float32, "I64": torch.int64, "I32": torch.int32,
       "U8": torch.uint8, "I8": torch.int8, "BOOL": torch.bool}


class Lector:
    """Lector de .safetensors SIN mmap (safe_open mapea los 15 GB con copia-al-escribir y Windows los cuenta contra el
    archivo de paginación: «OSError 1455 el archivo de paginación es demasiado pequeño»). Lee por seek+read."""

    def __init__(self, ruta):
        import json
        import struct
        self.ruta = ruta
        self.fh = open(ruta, "rb")
        n = struct.unpack("<Q", self.fh.read(8))[0]
        self.h = json.loads(self.fh.read(n))
        self.h.pop("__metadata__", None)
        self.base = 8 + n

    def keys(self):
        return list(self.h)

    def get_tensor(self, k):
        m = self.h[k]
        a, b = m["data_offsets"]
        self.fh.seek(self.base + a)
        buf = bytearray(self.fh.read(b - a))
        return torch.frombuffer(buf, dtype=_DT[m["dtype"]]).reshape(m["shape"])

    def fila(self, k, i):
        m = self.h[k]
        d = m["shape"][1]
        eb = 2 if m["dtype"] in ("BF16", "F16") else 4
        self.fh.seek(self.base + m["data_offsets"][0] + i * d * eb)
        return torch.frombuffer(bytearray(self.fh.read(d * eb)), dtype=_DT[m["dtype"]]).reshape(1, d)


class Int8Linear(nn.Module):
    """nn.Linear con pesos int8 por fila (+ escala bf16). y = (x @ W_int8^T) * escala."""

    def __init__(self, w, bias=None):
        super().__init__()
        amax = w.float().abs().amax(1, keepdim=True).clamp(min=1e-8)
        sc = amax / 127.0
        self.register_buffer("wq", (w.float() / sc).round().clamp(-127, 127).to(torch.int8))
        self.register_buffer("sc", sc.squeeze(1).to(w.dtype))
        self.in_features, self.out_features = w.shape[1], w.shape[0]
        self.bias = None

    @property
    def weight(self):                  # el código de HF a veces mira .weight.dtype / .device
        return self.sc

    def forward(self, x):
        return F.linear(x, self.wq.to(x.dtype)) * self.sc


class Fp8Linear(nn.Module):
    """nn.Linear con pesos fp8-e4m3 por fila y activación fp8 dinámica por tensor -> torch._scaled_mm (tensor cores fp8 de la
    4060 Ti, sm_89). Lee 4 GB por token en vez de mover ~20 GB (int8 -> bf16): unas 3 veces más rápido."""

    def __init__(self, w):
        super().__init__()
        rs = w.float().abs().amax(1, keepdim=True).clamp(min=1e-8) / 448.0
        self.register_buffer("wq", (w.float() / rs).to(torch.float8_e4m3fn))
        self.register_buffer("rs", rs.squeeze(1).to(w.dtype))
        self.register_buffer("uno", torch.ones((), dtype=torch.float32, device=w.device))
        self.in_features, self.out_features = w.shape[1], w.shape[0]
        self.bias = None

    @property
    def weight(self):
        return self.rs

    def forward(self, x):
        sh = x.shape
        x2 = x.reshape(-1, sh[-1])
        m = x2.shape[0]
        pad = (-m) % 16
        if pad:
            x2 = F.pad(x2, (0, 0, 0, pad))
        sx = (x2.abs().amax().float().clamp(min=1e-8) / 448.0).reshape(())
        xq = (x2.float() / sx).clamp(-448, 448).to(torch.float8_e4m3fn)
        y = torch._scaled_mm(xq, self.wq.t(), scale_a=sx, scale_b=self.uno, out_dtype=x.dtype)
        if isinstance(y, tuple):
            y = y[0]
        return (y[:m] * self.rs).reshape(*sh[:-1], -1)


class PLEDisco(nn.Module):
    """embed_tokens_per_layer leído por filas desde el .safetensors (mmap): no ocupa ni VRAM ni RAM."""

    def __init__(self, nombre, escala, dtype, device="cuda"):
        super().__init__()
        self.f = Lector(CKPT)
        self.nombre = nombre
        self.escala = escala
        self.dtype = dtype
        self.dev = device
        self.cache = {}
        self.weight = nn.Parameter(torch.empty(0, dtype=dtype, device=device), requires_grad=False)

    def forward(self, ids):
        flat = ids.reshape(-1).tolist()
        for u in set(flat):
            if u not in self.cache:
                self.cache[u] = self.f.fila(self.nombre, u).to(self.dev)
        rows = torch.cat([self.cache[u] for u in flat], 0).to(self.dtype)
        if len(self.cache) > 4096:
            self.cache.clear()
        return (rows * torch.tensor(self.escala, dtype=self.dtype, device=self.dev)).reshape(*ids.shape, -1)


def _crear_en_meta(config):
    from transformers import Gemma4ForConditionalGeneration
    lin0, emb0 = nn.Linear.__init__, nn.Embedding.__init__

    def lin(self, in_f, out_f, bias=True, device=None, dtype=None):
        lin0(self, in_f, out_f, bias=bias, device="meta", dtype=dtype)

    def emb(self, n, d, padding_idx=None, *a, device=None, dtype=None, **k):
        emb0(self, n, d, padding_idx, *a, device="meta", dtype=dtype, **k)
    nn.Linear.__init__, nn.Embedding.__init__ = lin, emb
    prev = torch.get_default_dtype()
    torch.set_default_dtype(torch.bfloat16)
    try:
        return Gemma4ForConditionalGeneration(config)
    finally:
        nn.Linear.__init__, nn.Embedding.__init__ = lin0, emb0
        torch.set_default_dtype(prev)


def cargar(verbose=True, modo=None):
    """-> (modelo en cuda bf16/int8|fp8, procesador, info{segundos_carga, vram_gb}). modo: 'int8' (por defecto) o 'fp8'
    (también por la variable de entorno BANCO_C_MODO)."""
    modo = modo or os.environ.get("BANCO_C_MODO", "int8")
    Lineal = Fp8Linear if modo == "fp8" else Int8Linear
    from transformers import AutoConfig, AutoProcessor
    t0 = time.perf_counter()
    cfg = AutoConfig.from_pretrained(RUTA)
    cfg.audio_config = None
    modelo = _crear_en_meta(cfg)
    f = Lector(CKPT)
    claves = set(f.keys())
    lm = modelo.model.language_model
    n_int8 = 0
    for k in sorted(claves):
        if "audio" in k:
            continue
        if k.endswith("embed_tokens_per_layer.weight"):
            continue
        modpath, _, pname = k.rpartition(".")
        try:
            mod = modelo.get_submodule(modpath)
        except AttributeError:
            continue
        w = f.get_tensor(k)
        en_capas = ".language_model.layers." in k
        if isinstance(mod, nn.Linear) and pname == "weight" and en_capas:
            padre_path, _, hijo = modpath.rpartition(".")
            padre = modelo.get_submodule(padre_path)
            setattr(padre, hijo, Lineal(w.cuda()))
            n_int8 += 1
            continue
        if pname in mod._parameters and mod._parameters[pname] is not None:
            mod._parameters[pname] = nn.Parameter(w.to("cuda", torch.bfloat16 if w.is_floating_point() and w.dtype != torch.float32 else w.dtype),
                                                  requires_grad=False)
        elif pname in mod._buffers:
            mod._buffers[pname] = w.to("cuda")
    # embed por capa desde disco
    escala = lm.embed_tokens_per_layer.embed_scale.item() if lm.embed_tokens_per_layer.embed_scale.device.type != "meta" else cfg.text_config.hidden_size_per_layer_input ** 0.5
    lm.embed_tokens_per_layer = PLEDisco("model.language_model.embed_tokens_per_layer.weight", escala, torch.bfloat16)
    if getattr(modelo, "lm_head", None) is not None:
        modelo.lm_head.weight = lm.embed_tokens.weight
    modelo.to("cuda")
    meta = [n for n, p in list(modelo.named_parameters()) + list(modelo.named_buffers()) if p.device.type == "meta"]
    if meta:
        raise RuntimeError(f"quedaron {len(meta)} tensores en meta: {meta[:6]}")
    modelo.eval()
    proc = AutoProcessor.from_pretrained(RUTA)
    info = {"segundos_carga": round(time.perf_counter() - t0, 1), "modo": modo, "int8_lineales": n_int8,
            "vram_gb": round(torch.cuda.memory_allocated() / 1e9, 2)}
    if verbose:
        print("gemma cargado:", info, file=sys.stderr, flush=True)
    return modelo, proc, info


def elegir(modelo, proc, imagenes, texto, opciones, max_soft_tokens=None):
    """Pregunta cerrada en UNA pasada (sin generar): devuelve (opcion, {opcion: prob}) comparando los logits del primer token de
    cada opción tras el turno del modelo. ~0,25 s por llamada (generar cuesta ~0,1 s por token: 42 capas lanzan kernels chicos).
    Las opciones deben empezar con tokens distintos (se avisa si no)."""
    contenido = [{"type": "image", "image": im} for im in imagenes] + [{"type": "text", "text": texto}]
    if max_soft_tokens:
        proc.image_processor.max_soft_tokens = max_soft_tokens
    x = proc.apply_chat_template([{"role": "user", "content": contenido}], add_generation_prompt=True, tokenize=True,
                                 return_dict=True, return_tensors="pt")
    x = {k: (v.to("cuda") if hasattr(v, "to") else v) for k, v in x.items()}
    tok = proc.tokenizer
    ids = [tok(o, add_special_tokens=False).input_ids[0] for o in opciones]
    if len(set(ids)) != len(ids):
        raise ValueError(f"opciones con el mismo primer token: {opciones} -> {ids}")
    with torch.no_grad():
        lg = modelo(**x, logits_to_keep=1, use_cache=False).logits[0, -1].float()
    p = torch.stack([lg[i] for i in ids]).softmax(0).cpu().tolist()
    return opciones[max(range(len(p)), key=p.__getitem__)], dict(zip(opciones, [round(v, 4) for v in p]))


def preguntar(modelo, proc, imagenes, texto, max_nuevos=150, max_soft_tokens=None):
    """Una pregunta con 0-N imágenes PIL -> texto. Greedy (temperatura 0)."""
    contenido = [{"type": "image", "image": im} for im in imagenes] + [{"type": "text", "text": texto}]
    if max_soft_tokens:      # valores admitidos: 70, 140, 280, 560, 1120 (tokens por imagen)
        proc.image_processor.max_soft_tokens = max_soft_tokens
    x = proc.apply_chat_template([{"role": "user", "content": contenido}], add_generation_prompt=True, tokenize=True,
                                 return_dict=True, return_tensors="pt")
    x = {k: (v.to("cuda") if hasattr(v, "to") else v) for k, v in x.items()}
    n_in = x["input_ids"].shape[1]
    with torch.no_grad():
        out = modelo.generate(**x, max_new_tokens=max_nuevos, do_sample=False)
    return proc.decode(out[0, n_in:], skip_special_tokens=True).strip(), n_in
