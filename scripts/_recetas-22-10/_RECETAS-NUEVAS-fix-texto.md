# Recetas nuevas — fix-texto (22-10, T1-T5)

Archivos: `texto_pantalla.py`, `scripts/comun/texto_estandar.py`, `scripts/componer/cartel_auto.py`.

## texto_pantalla.py (cartel)
- **Tamaño por el renglón más largo (T2) — PRENDIDO por defecto.** Renglón más largo (tinta) al 75 % (810 px); CON FONDO la CAJA entera al 75 %;
  tope 140 px de mayúscula; nunca bajo el mínimo de la tipografía (`minimo_tipografia.fs_minimo`, nivel «piso»); ≤3 renglones;
  MAYÚS ≤15 car. por renglón / oración ≤22 (un renglón todo en mayúsculas cuenta como MAYÚS); no deja «EN EL» suelto al final.
  No entra → `⚠ REESCRIBIR MÁS CORTO` (y NO se achica). La palabra roja (`*asteriscos*` o `--palabras-estilo` rojo) va en MAYÚSCULA.
  Sin fases automáticas (cartel estático de un encuadre); `--fases si` / `--fases-texto` las siguen forzando.
  - `--no-tamano-por-renglon` = el estándar 07-10 (ascendente 49 px). Con `--fs` / `--ancho-pct` / emoji no actúa.
  - `--ancho-pct-renglon 75` · `--cap-max 140`.
  - `python scripts/comun/texto_estandar.py --tabla` = tabla car. → cap/fs por tipografía.
- **Zona segura fuera (T1):** `SAFE_Y=(0,1920)`, `PISO_ARRIBA=0`, `SUBS_TOP=1920` sin master.ass; el espacio de abajo llega a 1920 (antes 1460).
- **Posición (T3):** lado con más aire (auto) y, si no entra, el OTRO lado; si tampoco, ARRIBA pisando el pelo (nunca frente a la cara) + aviso.
  El centro del espacio coincide con: 1 renglón = centro de la altura de mayúscula · 2 renglones = centro del interlineado · 3 = centro del bloque
  de mayúsculas (`centro_cap()`, medido en el PNG; sin acentos ni colas).
  - `--split [Y]` PANTALLA DIVIDIDA: cartel centrado en (540, Y; default 960 = corte 50-50). El sidecar `.json` lleva `split: true`, `split_y`, `desde`, `hasta`
    (el agente de subs oculta el sub en ese tramo). También `ancho_pct` y `cap_px` medidos.
- **Entradas/salidas SIN fundido de alfa (T4):** `--entrada sube|baja|derecha|izquierda` (derecha = llega desde la derecha; izquierda = desde la izquierda),
  `--salida sube|baja|derecha|izquierda|corte`. POR RENGLÓN con desfase `--desfase-ms 120`. `--entrada-modo recorte` (DEFAULT: el renglón sale
  de detrás de un borde invisible = su banda, opaco) · `--entrada-modo solo` (se mueve entero). `fundido` (y la entrada de siempre sin flag = seco) →
  `fundido` se cambia por el default (entrada «sube», salida seca) con aviso. Los cuadros los arma PIL (`<png>/_anim/`) y ffmpeg los lee con concat:
  ningún cuadro con alfa intermedio nuevo. El estilo `renglon` (`--entrada sube|baja|derecha|izquierda|pop`) también va opaco (sin alfa).
- **Hook palabra a palabra (T5):** `--palabra-hook` (+ `texto_estandar.fs_palabra_hook`): la palabra MÁS LARGA al 55 % del ancho; todas con ese fs.
  El estilo ugc-dinámico palabra a palabra vive en `scripts/remotion/render_ugc.py` (no tocado): usar `fs_palabra_hook(palabras, ttf)` allá.

## texto_estandar.py (API nueva)
`cap_ratio`, `es_mayus`, `max_chars`, `partir_renglones(texto, mayusculas)`, `fs_cartel(renglones, ttf, con_fondo=)`, `info_cartel(...)`,
`fs_palabra_hook`, `fs_sub('grande'|'chico', ttf)`, `fs_minimo_tipografia`, `tabla()`.

## cartel_auto.py
`SAFE=(0,1920)`, `PISO_ARRIBA=0` (T1). Lo demás sin tocar (sigue pasando `--fs` explícito a texto_pantalla, así que no usa el tamaño por renglón).

## Pendiente
- `--clave "<palabra>"` (renglón que entra en el tiempo de su palabra): NO hecho.
- Fases (`--fases si`): la posición sigue centrando la tinta del bloque (no `centro_cap`) y las fases no usan el 75 % automático.
- Gates `cartel_centro_hueco` / `cartel_lado_aire` (`LIMITE_INF=1460`, centro de tinta) son de otro agente: el cartel ahora se centra en el hueco hasta 1920 y sobre la mayúscula.
