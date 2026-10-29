# Plan — análisis de referencias de CARTELES / arranques / inserts / textos (29-10, pedido de Leandro 15:0x)

Material: 7 videos de `Downloads/` (v17-v23, `refs.json`) + 5 imágenes de carteles estáticos (`imagenes/i1-i5.png`).
Brief de los analistas: `_BRIEF.md` (base = brief del 23-10 + foco nuevo + «lo confiable no se verifica con Opus»).

1. 🔄 MEDICIÓN local (0 tokens en medir): Agent `refs-carteles-medir` (herramienta-max, Opus xhigh, lanzado 15:1x) —
   parametriza la cadena del 23-10 (`--refs`), mide v17-v23 + i1-i5 → `_MEDICION.md`, `vNN/TIMELINE.md`, `imagenes/MEDIDAS.md`.
2. ANÁLISIS al terminar 1: 2 Agent `general-purpose` `model: "opus"` `effort: "max"` (pedido de Leandro), prompt =
   «Leé `analisis/refs-carteles-2026-10-29/_BRIEF.md` · tus videos: …» — A = v17, v18, v19, v20 · B = v21, v22, v23 + i1-i5.
   ≤ 3 agentes a la vez (cuenta el prep H6x vivo).
3. SÍNTESIS (1 Agent opus max): `Downloads/ANALISIS-REFS-CARTELES-2026-10-29.md` (+ PDF gemelo): criterios por recurso
   (espacio · frecuencia · cuándo · guión · proporciones), comparado contra `RECURSOS-EDICION.md` + menú a-j +
   `fabricado/_INVENTARIO.md`, lista ADQUIRIR priorizada, § CHOQUES (nada se asienta sin Leandro).
4. ADQUIRIR: `herramienta-max` Opus MAX fabrica lo que no choca (MUESTRA-… en `Downloads/`, flags en
   `texto_pantalla.py`/Remotion, fila en `RECURSOS-EDICION.md`); lo que choca, después de su OK.

ESTIMADO (sin medir): medición 25-35 min · análisis 45-60 min · síntesis ~20 min → ≈ 1,5-2 h y ≈ 2-3 M tokens de
agentes (23-10: 16 refs, 8 Sonnet = 1,39 M medidos). Fabricar: aparte (menú a-j 03:4x = 46 min, 199 k).
Pregunta abierta a Leandro (15:1x): paleta Mentra en CARTELES (ver cola H66-H69).
