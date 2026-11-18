# -*- coding: utf-8 -*-
"""test_mensajes_por_envio.py — costo_clips_tropiezos: «mensajes por envío», la vara del presupuesto nuevo (12-11).

BRIEF-FLOW-COMUN § Capturar punto 6 pasó el presupuesto de capturas a MENSAJES por envío (a-roll 2 · b-roll 3), porque
lo medido en H70–H74 dice que un envío cuesta lo que suman sus mensajes: cada mensaje relee todo el contexto del agente
(2 msgs = 53 k, 3 = 79 k, 4 = 98 k, 7 = 186 k en un mismo agente). El medidor ya corta cada agente en ventanas de un
PEGAR al siguiente, y `w["pasos"]` es la lista de mensajes de esa ventana. Falta contarlos y mostrarlos por tanda.
Copia la forma de test_bajada_flow.py (chk + fallas + exit 1). Ventanas falsas, sin transcripciones:
  1. mediana de mensajes y de costo por tipo, sólo con las ventanas LIMPIAS (la misma vara que las medianas del óptimo);
  2. quedan fuera: con señal, última del agente, dos etiquetas, reenvío, pre-bitácora, costo 0, tipo raro, otra tanda;
  3. T=None junta todas las tandas;
  4. el renglón del informe dice la meta y cuántos envíos la cumplen.
"""
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "analisis"))
sys.stdout.reconfigure(encoding="utf-8")

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


import costo_clips_tropiezos as CT  # noqa: E402

if not hasattr(CT, "mensajes_por_envio") or not hasattr(CT, "mensajes_md"):
    chk("existen mensajes_por_envio y mensajes_md en costo_clips_tropiezos.py", False)
    print(f"\n{len(fallas)} FALLA(S): " + " · ".join(fallas))
    sys.exit(1)


def v(T, tipo, msgs, costo, sen=(), ultima=False, labs=None, rep=None, pre=False):
    return {"a": {"pre": pre, "id": "x"}, "pasos": list(range(msgs)), "sen": set(sen), "ultima": ultima, "costo": costo,
            "labs": labs if labs is not None else [(T, "ad1", "b1", tipo, rep)], "ts": "2026-11-12T10:00:00"}


limpias = [v("HX", "aroll", 2, 53e3), v("HX", "aroll", 2, 55e3), v("HX", "aroll", 4, 98e3),
           v("HX", "broll", 3, 79e3), v("HX", "broll", 6, 142e3), v("HX", "broll", 3, 81e3),
           v("HY", "aroll", 7, 186e3)]
fuera = [v("HX", "aroll", 9, 300e3, sen={"AVISO"}), v("HX", "aroll", 9, 300e3, ultima=True),
         v("HX", "aroll", 9, 300e3, labs=[("HX", "ad1", "b1", "aroll", None), ("HX", "ad1", "b2", "aroll", None)]),
         v("HX", "aroll", 9, 300e3, rep="falla"), v("HX", "aroll", 9, 300e3, pre=True), v("HX", "aroll", 9, 0),
         v("HX", "otro", 9, 300e3)]
W = limpias + fuera

m = CT.mensajes_por_envio(W, "HX")
chk("1. a-roll HX: mediana 2 mensajes · 55 k · 3 envíos", m.get("aroll") == (2, 55e3, 3, 2), f"({m.get('aroll')})")
chk("1. b-roll HX: mediana 3 mensajes · 81 k · 3 envíos, 2 dentro de la meta 3", m.get("broll") == (3, 81e3, 3, 2), f"({m.get('broll')})")
chk("2. lo sucio y lo de otra tanda no entra (sin imagen, sin 9 mensajes)", "imagen" not in m and "otro" not in m)

t = CT.mensajes_por_envio(W)
chk("3. T=None: a-roll de HX + HY = 4 envíos, mediana 3 mensajes", t.get("aroll") == (3, 76.5e3, 4, 2), f"({t.get('aroll')})")

md = CT.mensajes_md(W, "HX", 14e6)
txt = "\n".join(md)
chk("4. el informe trae el título y las metas", "Mensajes por envío" in txt and "meta 2" in txt and "meta 3" in txt, f"({txt[:160]!r})")
chk("4. dice cuántos cumplen la meta (2 de 3)", "2/3" in txt, f"({txt!r})")
chk("4. sin envíos limpios de la tanda → nada", CT.mensajes_md(W, "HZ", 14e6) == [])

# 5. crecimiento del contexto por envío (BRIEF punto 7, 12-11): cuánto suma el contexto de un agente de un envío al
#    siguiente. Por agente y en orden de hora (dos agentes intercalados no se mezclan); un salto negativo = compactación,
#    fuera; sin ctx0 → no cuenta; otra tanda sólo con T=None.
if not hasattr(CT, "crecimiento_por_envio"):
    chk("5. existe crecimiento_por_envio", False)
else:
    def c(ag, T, ts, ctx0, pre=False):
        w = v(T, "aroll", 2, 50e3, pre=pre)
        w["a"] = {"pre": pre, "id": ag}
        w["ts"], w["ctx0"] = ts, ctx0
        return w
    G = [c("a1", "HX", "10:00", 100e3), c("b1", "HX", "10:01", 90e3), c("a1", "HX", "10:02", 106e3),
         c("b1", "HX", "10:03", 93e3), c("a1", "HX", "10:04", 112e3), c("b1", "HX", "10:05", 96e3),
         c("a1", "HX", "10:06", 60e3), c("a1", "HX", "10:08", 66e3), c("a1", "HX", "10:09", 0),
         c("y1", "HY", "10:00", 100e3), c("y1", "HY", "10:01", 110e3), c("y1", "HY", "10:02", 120e3),
         c("p1", "HX", "09:00", 50e3, pre=True), c("p1", "HX", "09:01", 90e3, pre=True)]
    g = CT.crecimiento_por_envio(G, "HX")
    chk("5. HX: saltos 6,6,6,3,3 (sin la compactación ni el pre) → mediana 6 k, n 5", g == (6e3, 5), f"({g})")
    g = CT.crecimiento_por_envio(G)
    chk("5. T=None suma los 10 k de HY → n 7, mediana 6 k", g == (6e3, 7), f"({g})")
    chk("5. tanda sin datos → (0, 0)", CT.crecimiento_por_envio(G, "HZ") == (0, 0))
    txt = "\n".join(CT.mensajes_md(G, "HX", 14e6))
    chk("5. el informe dice cuánto suma cada envío", "Contexto que suma cada envío" in txt and "6.0 k" in txt, f"({txt[-200:]!r})")

print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
sys.exit(1 if fallas else 0)
