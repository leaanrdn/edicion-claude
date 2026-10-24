# Informe 11-10 — los rojos se ven en cada paso, no al final

## Qué pasaba
1. Casi todos los chequeos que daban rojo corrían recién en el CIERRE, después de renderizar.
2. Medido en 14 días: **86 de 93 piezas** dieron rojo en su primer cierre; cada pieza pasó **~10 veces** por el cierre;
   en H21/H22, 3 a 8 corridas de `editar.py` por pieza (12-31 min).
3. Además: el editor seguía de largo con `--seguir` y renderizaba igual; y nada impedía entregar con rojo.

## Qué cambió
1. **Copia previa** de todo lo tocado: `EdicionClaude/_backup-motor/2026-10-11-gates-por-paso/` (con `LEEME.md` para volver atrás).
2. **ETAPAS automáticas** en `editar.py`:
   - antes de `subs` → etapa **av**: b-roll (3 s, bordes, reúso FOUNDER, degradé), micro-plano, cuadro intruso, congelado,
     coherencia, voz escondida, «Corte»/relleno audible, inserts, pip en minipausa.
   - antes de `fx` → etapa **texto**: cartel sobre la persona, texto sobre caras, sub sobre la cabeza del pip, caption, tamaño, presets.
   - **Rojo = ese render no corre**: se arregla ahí mismo. Si nada cambió desde la última vez en verde, no se repite (0 s).
3. **`entregar.py … final` se niega** si el cierre está en rojo o no hay cierre.
4. **«Terminado» sólo con el cierre verde** (agente `editor` y coordinador, con `estado_reno`).
5. El cierre final quedó **igual** (es la confirmación; ahora debería salir verde a la primera).

## Cómo lo verifiqué (piezas reales ya editadas)
| prueba | resultado |
|---|---|
| cierre completo, antes vs. después (H22 ad1, H22 ad3, H21 ad5, R74 ad2) | idéntico en las 4 |
| etapas en piezas con cierre verde (H22 ad1, ad3) | 0 rojos falsos |
| etapas en piezas con rojo real | lo agarran ANTES del render (H21 ad5 reúso b-roll · R74 ad2 micro-plano) |
| rojo que vos aceptaste (H21 ad5 reúso) | no frena |
| 2.ª corrida sin cambios | 0 s |
| `entregar.py final` en una pieza con rojo (H21 ad3) | se niega, no copia nada |
| `editar.py -n` | etapa av antes de subs, texto antes de fx; `--sin-etapas` las apaga |

## Tiempo y tokens
- **Medido:** etapa av 63-89 s la primera vez (15 s con caché); etapa texto 32-100 s; sin cambios 0 s.
- **Estimado, sin medir todavía:** cada vuelta de arreglo que se evita (re-render + cierre + pasos del agente) ahorra
  varios minutos y tokens; la meta es pasar de 3-8 corridas por pieza a ~2. **Se mide en la próxima tanda editada** (piloto).

## Lo que encontré y NO toqué (para que decidas vos)
1. **R74 ad2**: `micro_plano` da 3 planos de **0 cuadros** (0,008 s). Parece un falso positivo del chequeo (un plano de 0 cuadros no se ve).
   Propuesta: que `micro_plano` ignore planos de menos de 1 cuadro.
2. **H21 ad3** está entregada con `broll_reuso_founder` en rojo y sin declarar.
3. **`tamano_texto`**: su «chequeo del estándar 07-10» nunca corre en el cierre (no encuentra el `.ass`) y, cuando corre, se cae con un error.
4. Otra sesión había escrito recetas dentro de `_RECETAS.md` (que se regenera solo): al regenerar se borraban. Las recuperé de la copia y
   quedaron en `_RECETAS-MANUAL.md`, donde no se pierden.
