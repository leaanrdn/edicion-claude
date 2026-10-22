# Recetas nuevas — fix-subs (22-10 noche)

- **Sub grande/chico:** job `"sub_tamano": "grande"|"chico"` (sin `sub` en el job). `armar_job.py ... --sub-tamano chico`. Usa `texto_estandar.fs_sub` del vigente; si no existe, fallback 134/100.
- **Sub sin altura por defecto (T6):** `subs.py` ya no inventa `mv=470`: sin `mv`/`mv_hook`/`mv_zonas` que cubran el tramo sale `!! ROJO subs.py`. `armar_job.py` sin `--mv` NO escribe `mv`.
- **Sub sobre b-roll FULLSCREEN:** `subs.py` lee `edit/split_modos.json` (planos `modo: "full"`) y usa la altura del plano anterior (encadena full seguidos; al inicio de pieza, la del que sigue).
- **Split: sin sub mientras está el cartel:** `subs.py` oculta el sub donde un cartel se solapa con un plano `split` (de `edit/carteles_split.json` = `[{"desde","hasta","split":true}]`, o si no existe, de `<tanda>/_edicion.json[<pieza>]["cartel"]` con `--desde/--hasta` en `opts`).
- **Entradas/salidas sin fundido (T4):** `sub_entrada`/`sub_salida` tipo `fundido` ya no existen (aviso + `sube` / de golpe); `sube|baja|derecha|izquierda` sólo movimiento (sin `\fad`); `pop` igual.
- **Insert pegado:** `python scripts/componer/espacio_insert.py <base.mp4> --desde T0 --hasta T1 --alto 410 [--pegado auto|abajo|arriba]` (rc 2 = no entra); `insert_recuadro.py ... --pegado auto --info-json x.json` (rc 2 = no entra → full breve); `_insert_oido.json` con `"y": "auto"` (default) o un N fijo. Cache en `<edit>/_cabeza_cuello.json`.
- **Card de comentario (T8):** `pegar_comentario.py` dura `max(0,8 s, letras/17)` (letras del nombre del archivo de `Downloads/comments/` o `--letras=N`); sin ninguno → piso viejo de 3 s con aviso.
