"""Fixture para registrar_bajadas.py: arma una tanda falsa en una carpeta TEMPORAL (nunca dentro del repo) y corre
el script en seco y real."""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

R = Path(tempfile.mkdtemp(prefix="colaflow-reg-")) / "T_PRUEBA"
shutil.rmtree(R, ignore_errors=True)
(R / "ad1" / "_variantes").mkdir(parents=True)
(R / "_flow" / "extension").mkdir(parents=True)
V = R / "ad1" / "_variantes"
for n in ["c1-P01__v1.mp4", "c1-P01__v2.mp4", "c1-P01__v3.mp4",            # fallo viejo
          "c1-P01__v4.mp4", "c1-P01__v5.mp4", "c1-P01__v6.mp4",            # corrida nueva (manifiesto)
          "c1-HOOK__v1.mp4", "c1-HOOK__v2.mp4", "c1-HOOK__v3.mp4",         # sin manifiesto
          "c1-HOOK__v1 (1).mp4",                                           # sufijo de Chrome
          "c1-IMG-A__v1.png", "c1-IMG-B__v1.png", "c1-YA__v1.mp4"]:
    (V / n).write_bytes(b"x" + n.encode())
(R / "ad1" / "c1-IMG-B.png").write_bytes(b"entregada")                     # destino ocupado
cola = {"tanda": "T_PRUEBA", "items": [
    {"id": "c1-P01", "tipo": "video_broll", "carpeta": "ad1", "destino": "x/ad1/c1-P01.mp4"},
    {"id": "c1-HOOK", "tipo": "video_aroll", "carpeta": "ad1", "destino": "x/ad1/a-roll/c1-HOOK.mp4"},
    {"id": "c1-IMG-A", "tipo": "imagen", "carpeta": "ad1", "destino": str(R / "ad1" / "c1-IMG-A.png")},
    {"id": "c1-IMG-B", "tipo": "imagen", "carpeta": "ad1", "destino": str(R / "ad1" / "c1-IMG-B.png")},
    {"id": "c1-YA", "tipo": "video_broll", "carpeta": "ad1", "destino": "x"}]}
(R / "_flow" / "cola.json").write_text(json.dumps(cola), encoding="utf-8")
est = {"c1-P01": {"estado": "fallo", "variantes": [str(V / f"c1-P01__v{k}.mp4") for k in (1, 2, 3)], "intentos": 1,
                  "motivo": "no coincide", "regenerar": True, "puntajes": {}},
       "c1-YA": {"estado": "elegido", "variantes": [], "intentos": 1, "elegido": "c1-YA__v1.mp4"}}
(R / "_flow" / "estado.json").write_text(json.dumps(est), encoding="utf-8")
man = lambda d: (R / "_flow" / "extension" / f"{d['id']}.json").write_text(json.dumps(d), encoding="utf-8")
man({"id": "c1-P01", "tipo": "video_broll", "variantes": [str(V / f"c1-P01__v{k}.mp4") for k in (4, 5, 6)],
     "favorito_leandro": "c1-P01__v5.mp4", "imagen_elegida": {"titulo": "Woman", "como": "❤"}, "extension": "0.2.0"})
man({"id": "c1-IMG-A", "tipo": "imagen", "variantes": [str(V / "c1-IMG-A__v1.png")], "favorito_leandro": "c1-IMG-A__v1.png",
     "destino": str(R / "ad1" / "c1-IMG-A.png"), "extension": "0.2.0"})
man({"id": "c1-IMG-B", "tipo": "imagen", "variantes": [str(V / "c1-IMG-B__v1.png")], "favorito_leandro": "c1-IMG-B__v1.png",
     "destino": str(R / "ad1" / "c1-IMG-B.png"), "extension": "0.2.0"})
S = r"C:\Users\user\Downloads\EdicionClaude\scripts\flow\registrar_bajadas.py"
for extra in (["--seco"], []):
    r = subprocess.run([sys.executable, "-I", S, str(R), *extra], capture_output=True, text=True, encoding="utf-8")
    print("---", extra, "rc", r.returncode); print(r.stdout, r.stderr)
e = json.loads((R / "_flow" / "estado.json").read_text(encoding="utf-8"))
assert e["c1-YA"]["estado"] == "elegido" and e["c1-YA"]["elegido"] == "c1-YA__v1.mp4"
assert e["c1-P01"]["estado"] == "bajado" and e["c1-P01"]["intentos"] == 2 and len(e["c1-P01"]["variantes"]) == 3
assert e["c1-P01"]["favorito_leandro"] == "c1-P01__v5.mp4" and "motivo" not in e["c1-P01"]
assert e["c1-HOOK"]["estado"] == "bajado" and len(e["c1-HOOK"]["variantes"]) == 3
assert e["c1-IMG-A"]["estado"] == "elegido" and (R / "ad1" / "c1-IMG-A.png").read_bytes() == b"xc1-IMG-A__v1.png"
assert e["c1-IMG-B"]["estado"] == "bajado" and (R / "ad1" / "c1-IMG-B.png").read_bytes() == b"entregada"
assert (R / "_flow" / "estado.antes-registrar.json").exists()
print("TODO OK")
