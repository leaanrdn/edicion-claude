# -*- coding: utf-8 -*-
"""ping_gemini.py — ¿ANDA la API de Gemini desde esta PC? Un pedido mínimo por clave (y por modelo), con red REAL.

    .venv-voz/Scripts/python.exe scripts/verificar/ping_gemini.py [--modelos gemini-2.5-flash ...]

Nació el 07-10: los agentes se cortaban con «SSL certificate verification failed» y ese día no anduvo Google Flow
ni Gemini; la causa era Cloudflare WARP (desinstalado). Este script separa los casos:
  · ERROR SSL / conexión  → la RED (WARP, VPN, antivirus con análisis HTTPS): mirar el emisor del certificado
    (`openssl s_client -connect generativelanguage.googleapis.com:443` → «Google Trust Services» = directo).
  · HTTP 429              → la clave anda, sin cuota (se reinicia 04:00 ART; `scripts/analisis/uso_gemini.py`).
  · HTTP 402 (SALDO)      → créditos prepagos AGOTADOS de esa clave (AI Studio › proyectos): recargar o sacarla.
  · HTTP 404 (MODELO)     → modelo retirado para claves nuevas (07-10: toda la familia 2.5; usar gemini-3.x-flash).
  · HTTP 400/401/403      → clave inválida o sin permiso para ese modelo.
  · OK                    → anda; imprime la latencia (la más rápida va primera en `~/.gemini_keys`).
No imprime las claves (sólo 4 + 3 caracteres). Usa el mismo SDK que `scripts/comun/gemini.py` (`genai.Client`),
SIN su rotación, para ver cada clave por separado. Sale 0 si al menos una clave responde OK.
"""
import argparse
import sys
import time
from pathlib import Path


def claves():
    ks = []
    for f in (Path.home() / ".gemini_keys", Path.home() / ".gemini_key"):
        if f.exists():
            for l in f.read_text(encoding="utf-8").splitlines():
                l = l.strip()
                if l and not l.startswith("#") and l not in ks:
                    ks.append(l)
    return ks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelos", nargs="+", default=["gemini-2.5-flash"])
    a = ap.parse_args()
    from google import genai
    ks = claves()
    print(f"claves: {len(ks)} · modelos: {', '.join(a.modelos)}")
    ok = 0
    for i, k in enumerate(ks, 1):
        cli = genai.Client(api_key=k)
        for m in a.modelos:
            t = time.time()
            tag = f"clave {i} ({k[:4]}…{k[-3:]}) {m}"
            try:
                r = cli.models.generate_content(model=m, contents="Respondé sólo: OK")
                print(f"  OK   {tag}: «{(r.text or '').strip()[:20]}» {time.time() - t:.1f} s")
                ok += 1
            except Exception as e:
                s = f"{type(e).__name__}: {e}"
                kind = ("RED/SSL" if any(x in s for x in ("SSL", "CERTIFICATE", "ConnectError", "ConnectTimeout"))
                        else "CUOTA" if "429" in s else "SALDO" if "402" in s   # créditos prepagos agotados (AI Studio)
                        else "MODELO" if "404" in s                               # modelo retirado para esa clave
                        else "CLAVE" if any(x in s for x in ("400", "401", "403")) else "ERROR")
                print(f"  {kind:5} {tag}: {s[:180]}")
    print(f"{ok} OK de {len(ks) * len(a.modelos)}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
