# Plan — recorte RÁPIDO con RVM (pedido de Leandro 09-10)

> Origen: sesión 09-10 01:00. Medición base en `F4/_COMPARACION.md` (GON F4 10-16 s): nuestro sistema 101 s ·
> 562 ms/cuadro · 3 GB VRAM · 3,1 GB RAM; RVM solo 2,5 s · 10 ms/cuadro · 0,3 GB; IoU 99,7 % (peor 99,3 %).
> Medidor: `scripts/verificar/comparar_rvm_matanyone.py`. Leandro: «RVM solo en tramos sin nada en la mano»
> + «¿es posible un RVM con capas para el objeto en mano? al principio nuestro sistema tardaba mucho y no
> cargaba el producto en mano».

## PARTE 1 — RVM solo donde NO hay nada en la mano (pedido, se construye)

1. **Detector de tramos** (barato, reusa lo de `matte_matanyone.py`): pose YOLO (muñecas) + `isnet-general-use`
   cada 6 cuadros → objeto pegado a una muñeca que NO es persona de RVM ni fondo (función `acepta` / la placa).
   Salida: tramos `sin_objeto` / `con_objeto` con margen de ±0,5 s (el objeto que entra se ve antes).
2. **RVM corre el clip ENTERO** (necesita la memoria GRU de corrido; 10 ms/cuadro) → alfa base.
3. **Tramos `con_objeto`** → el recorte actual (MatAnyone) SÓLO en esos tramos (`--desde N`, recortado al tramo).
4. **Empalme**: en cada borde de tramo, fundido de alfa de 4-6 cuadros (sin salto); MISMA cantidad de cuadros.
5. **Control**: `alfa_parpadeo.py` sobre la alfa empalmada + el control final de objeto cubierto ≥ 75 %.
   Última línea `OK: recorte estable` / `!!` (como hoy: autónomo, sin mirar cuadros).
6. Flag nuevo en `matte_matanyone.py`: `--rapido` (o default si se aprueba), sin romper la salida
   `<nombre>_alfa.mp4` que lee `marco_pip.py`.
7. **Medir** con el comparador en 4 tramos: GON F4 (hecho) · otro founder (ALEJO o LEJO) · otra luz (contraluz) ·
   uno CON frasco. Criterio: IoU ≥ 99 % contra el actual en `sin_objeto` y objeto cubierto ≥ 75 % en `con_objeto`.

## PARTE 2 — «RVM con capas» para el objeto en mano (pregunta: ¿es posible? → SÍ, a medir)

Idea: alfa final = **capa persona (RVM)** ∪ **capa objeto** (sólo el frasco/gotero), en vez de MatAnyone entero.
- Falla conocida de RVM con el frasco (GON H4-D 30-09): toma el centro oscuro como mano y deja un ANILLO.
  La unión con la capa objeto + relleno de huecos (`binary_fill_holes`) lo tapa.
- Candidatos para la capa objeto (de más barato a más caro):
  a. isnet en cuadros clave (cada 6) ∧ cerca de la muñeca, propagado con flujo óptico entre claves (~50 ms/cuadro estimado).
  b. MatAnyone SÓLO sobre el RECORTE del objeto (caja chica alrededor de la mano), no el cuadro entero (estimado 5-10× más rápido que hoy).
  c. Un seguidor de objeto chico (familia SAM 2 tiny / EfficientTAM — lo que hace CapCut con `mobilevos` +
     `single_object_tracking`). Requiere instalar; ojo disco C: (~5 GB libres) y RAM (tope de agentes).
- ⭐ **DECISIÓN Leandro 09-10: opción C** (seguidor de objeto chico). Al 09-10 01:10: C: con 48,2 GB libres
  (ya no el ~5 GB del 30-09), `sam2` NO instalado. Instalar en `.venv-matanyone` reusando el torch del sistema
  (IMPREVISTOS: nunca bajar otro torch; numpy del sistema). Probar SAM 2.1 tiny (o EfficientTAM): máscara del
  frasco en el 1er cuadro donde aparece (isnet ∧ muñeca, como hoy) → seguirlo; capa final = RVM ∪ objeto + relleno.
- Medir C (y a/b sólo si C falla) en el tramo con frasco contra el sistema actual: objeto cubierto %, fondo colado %, tiempo.

## Costo estimado (no medido)
Parte 1: ~1 sesión de agente Sonnet (HERRAMIENTA), estimado 15-30 M tokens, 40-70 min. Parte 2: otra igual.
Todo local, 0 Gemini. Pesado en GPU → contar como «MatAnyone en curso» (máx. 2 agentes a la vez).
