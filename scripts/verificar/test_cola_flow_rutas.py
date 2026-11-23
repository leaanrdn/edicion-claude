# -*- coding: utf-8 -*-
"""test_cola_flow_rutas.py — la ruta de las variantes de un ítem de cola y la bajada que cae FUERA (0.7.2.38, CHIARA 23-11).

La cola de CHIARA trae «carpeta»: "." → cargarCola armaba «<T>/./_variantes/<id>»; Chrome rechaza el «./», la bajada cae en
la RAÍZ de Descargas con el nombre de Flow y el manifiesto anotaba «<T>/./_variantes/<nombre de Flow>» (una ruta que no
existe), sin aviso. Las funciones puras viven en comun.js (CF.rutaItem · CF.rutaLimpia · CF.bajadaFuera), probadas con
node (forma: test_aroll_ingredientes.py).
Uso: python scripts/verificar/test_cola_flow_rutas.py [ruta/a/comun.js]   (sin argumento, el de extension-v2)
"""
import json
import subprocess
import sys
from pathlib import Path

COMUN = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "flow" / "extension-v2" / "comun.js"
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


JS = r"""
const CF = require(process.argv[1]);
const out = {};
const T = 'CHIARA-MARCA-PERSONAL-2026-11-23';
// sin CF.rutaItem (versión vieja) = la plantilla que usaba cargarCola: así el test da ROJO contra la 0.7.2.37
const fn = typeof CF.rutaItem === 'function' ? CF.rutaItem : (t, c, id) => `${t}/${c}/_variantes/${id}`;
out.punto = fn(T, '.', 'ch-B1');
out.vacia = fn(T, '', 'ch-B1');
out.nula = fn(T, null, 'ch-B1');
out.ad1 = fn(T, 'ad1', 'c1-B1');
out.ad1_barra = fn(T, './ad1/', 'c1-B1');
out.limpia = typeof CF.rutaLimpia === 'function' ? CF.rutaLimpia(T + '/./_variantes/ch-B1') : 'NO_EXISTE';
const bf = typeof CF.bajadaFuera === 'function' ? CF.bajadaFuera : null;
out.fuera_raiz = bf ? bf(T + '/_variantes/ch-B1__v1.mp4', 'C:\\Users\\user\\Downloads\\Father_confronts_son_over_money_c8b7fbf3_1080p.mp4') : 'NO_EXISTE';
out.dentro = bf ? bf(T + '/_variantes/ch-B1__v1.mp4', 'C:\\Users\\user\\Downloads\\' + T + '\\_variantes\\ch-B1__v1 (1).mp4') : 'NO_EXISTE';
out.dentro_img = bf ? bf(T + '/_variantes/ch-IMG__v1.jpg', 'C:/Users/user/Downloads/' + T + '/_variantes/ch-IMG__v1.png') : 'NO_EXISTE';
out.sin_dir = bf ? bf('suelto.mp4', 'C:/Users/user/Downloads/suelto.mp4') : 'NO_EXISTE';
console.log(JSON.stringify(out));
"""

p = subprocess.run(["node", "-e", JS, str(COMUN)], capture_output=True, text=True, encoding="utf-8")
try:
    r = json.loads(p.stdout.strip().splitlines()[-1])
except Exception:
    chk("node corre comun.js", False, (p.stderr or p.stdout)[-300:])
    print("\nFALLAN", len(fallas))
    sys.exit(1)

T = "CHIARA-MARCA-PERSONAL-2026-11-23"
chk("«carpeta»: \".\" = la raíz de la tanda (sin «./»)", r["punto"] == f"{T}/_variantes/ch-B1", r["punto"])
chk("carpeta vacía = la raíz de la tanda", r["vacia"] == f"{T}/_variantes/ch-B1", r["vacia"])
chk("carpeta null = la raíz de la tanda", r["nula"] == f"{T}/_variantes/ch-B1", r["nula"])
chk("carpeta normal sigue igual", r["ad1"] == f"{T}/ad1/_variantes/c1-B1", r["ad1"])
chk("«./ad1/» → ad1", r["ad1_barra"] == f"{T}/ad1/_variantes/c1-B1", r["ad1_barra"])
chk("CF.rutaLimpia saca el «./» de una cola ya cargada", r["limpia"] == f"{T}/_variantes/ch-B1", r["limpia"])
fr = r["fuera_raiz"]
chk("bajada en la RAÍZ de Descargas = fuera, con la ruta REAL",
    isinstance(fr, dict) and fr.get("fuera") is True and fr.get("archivo") == "Father_confronts_son_over_money_c8b7fbf3_1080p.mp4", repr(fr))
d = r["dentro"]
chk("bajada en su carpeta (uniquify « (1)») = dentro", isinstance(d, dict) and d.get("fuera") is False, repr(d))
di = r["dentro_img"]
chk("imagen con otra extensión en su carpeta = dentro", isinstance(di, dict) and di.get("fuera") is False, repr(di))
sd = r["sin_dir"]
chk("pedida sin carpeta = nunca fuera", isinstance(sd, dict) and sd.get("fuera") is False, repr(sd))

print("\nOK" if not fallas else f"\nFALLAN {len(fallas)}")
sys.exit(1 if fallas else 0)
