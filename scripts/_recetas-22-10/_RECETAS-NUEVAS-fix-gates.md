# Recetas nuevas — fix-gates (22-10 noche)

- **cartel_caracteres (gate NO declarable, T2)**: `python scripts/verificar/cartel_caracteres.py <T> <adN> [--json] [--sin-video]`.
  MAYÚS <=15 car./renglón, oración <=22 (palabras clave en mayúscula no la vuelven MAYÚS), <=3 renglones, 75 % +-2 (CON fondo = la CAJA),
  tope 140 px de mayúscula (más angosto por el tope = OK), mínimo por tipografía (`scripts/comun/minimo_tipografia.py`, caché en
  `analisis/_cache/`), cards >=45 px sólo si `cards.json` trae `letra_px`. Reemplaza a `cartel_max_renglones` en `cierre_pieza.py`
  (el archivo queda). Corre SÓLO en piezas nuevas: `_edicion.json[<adN>]["gate_cartel_caracteres"]: true|false` manda; sin marca,
  `final_txt.mp4`/`final.mp4` con fecha >= 2026-10-23 00:00 local. Para forzarlo en una pieza vieja: poner la marca en true.
- **insert_cerca (AVISO, no frena)**: `python scripts/verificar/insert_cerca.py <T> <adN> [--aviso-px 80]`; el cierre lo corre con `.venv-voz`
  (cv2) si existe `edit/_insert_oido.json`; rc 1 = AVISO (se muestra como ACEPTADO «AVISO nuevo 22-10»).
- **Zona segura fuera (T1)**: `espacio_libre.Y0,Y1 = 0,1920`; `cartel_centro_hueco.LIMITE_INF = 1920`; `cartel_lado_aire` mentón->1920;
  `autocorregir` sub "arriba" ya no exige >=230; `qa_composicion` safe por defecto = cuadro entero (`[0, H]`).
- **b-roll tolerancia 2,6 s**: `tope_broll.evaluar_estirado(clips, ya_usados=0)`; `broll_vs_reglas.py` (b-roll_3s) imprime `~ ... tolerancia 1/1`
  para el 1.º clip 2,2-2,6 s (no camina) y sólo es rojo el 2.º, >2,6 s o persona caminando.
- Probar la copia: copiar `modelos/*.onnx` del vigente (no está en git); sin eso los gates de cara dicen «sin cara medible».
