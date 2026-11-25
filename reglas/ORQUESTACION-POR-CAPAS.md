# Orquestación por capas (PLAN, 07-10)

> **🗄 ARCHIVADO 24-10 (Leandro, CHOQUES §21: «rec aceptado»): congelado, sin borrar, hasta tener 1 semana de costo bien medido.**
> **Estado: PLAN, no vigente.** La regla vigente sigue siendo «AGENTES = SONNET» (Leandro 04-10, CLAUDE.md § Modelos).
> Nada de esto cambia el `model` de un agente hasta: (1) correr el piloto de abajo, (2) que los números den a favor,
> (3) OK explícito de Leandro. Hasta entonces, un `Agent(...)` sigue con `model: "sonnet"`.

## Por qué existe

Idea: bajar el costo de la orquestación sin bajar la calidad. Lo que pesa en el costo no es sólo el precio por token
(Haiku 5.5 $0.10 / $0.50 por MTok de entrada / salida; Sonnet 5.5 $2 / $10; Opus 5.5 $4 / $20, medido en la tabla
de modelos del 07-10), sino cuántos tokens consume cada capa.

Base medida (R68, `costo_edicion_tanda.py`): agentes ~210 M de 350-410 M por tanda. El coordinador en Opus paga el
contexto en cada paso (260 k → 640 k), así que bajar sólo los agentes no alcanza: también hay que tener menos pasos
del coordinador (ver «Sesión de coordinación» en `SISTEMA-Y-PROTOCOLO.md`).

## Riesgos de bajar a Haiku (por qué no todo)

- **Reglas densas:** el proyecto tiene decenas de reglas medibles (fonemas, banlists, orden de capas, cortes, subs). Un
  modelo más chico las cumple peor y el error se ve en un video publicado. Prioridad del proyecto: VELOCIDAD > TOKENS > NO FALLAR (24-11, pisa la del 24-10 → SISTEMA-Y-PROTOCOLO § Prioridad y jerarquía).
- **Reintentos:** Haiku es 20× más barato por token. Si necesita 2-3 intentos por tarea, el ahorro se achica mucho.
  Por eso el criterio del piloto es **costo por tarea aprobada por el gate**, no costo por llamada.
- **Juicio:** copy, guión, elección de b-roll por criterio, lectura de coherencia, decisiones de ritmo o transición
  NUNCA van a Haiku (ni con gate: el gate no ve el sentido).

## Las capas

| Capa | Quién | Qué hace | Verificación |
|---|---|---|---|
| 1 | Scripts (0 tokens) | Todo lo mecánico: estado, cola, prellenado, edición, gates | El propio script |
| 2 | **Haiku 5.5** (candidato, sin cambiar la regla) | Trabajo verificable: resumir logs, completar campos de una ficha a partir de datos ya calculados, buscar clips en el índice por descripción, comparar texto de subs contra el guión | **Gate determinista obligatorio** (`subs_vs_guion.py`, `bordes_broll.py`, `qa_reno`, `estado_reno.py`). Sin gate, no entra |
| 3 | **Sonnet 5.5** (`editor`, vigente) | Edición con criterio: cortes, subs, b-roll, pantalla dividida, reparación de rojos | Gates + lectura de coherencia |
| 4 | **Opus 5.5** (hilo principal) | Guión, decisiones, criterio, lectura de informes (una línea por agente) | Leandro |

### Escalada por fallo (sólo en capa 2)

1. Haiku hace la tarea → el gate la corre.
2. Gate en verde → se usa.
3. Gate en rojo → **Sonnet (`editor`) reintenta una vez** con el mismo brief + el `_ROJO.md`.
4. Sigue en rojo → Opus lo resuelve en el hilo principal (y el caso se anota en IMPREVISTOS como «Haiku no alcanzó»).

Regla: un reintento de Sonnet cuenta en el costo; si Haiku falla más del umbral del piloto, se saca de la capa 2 entera.

## Límites que NO cambian

- Tope de agentes a la vez: ≤3, y ≤2 con MatAnyone, rembg o Whisper en curso (RAM 15 GB, ver CLAUDE.md «TOPE DE AGENTES»).
  Un agente Haiku también consume RAM si lanza procesos: el tope se cuenta igual.
- Brief con `[TAREA: <TIPO> · <pieza>]`; nunca `fork` desde una sesión larga; si la sesión se corta, se reanuda con `SendMessage`.
- `find CLAUDE.md reglas <proyecto> -newer <_DECISIONES.md>` antes de lanzar cada agente (correcciones de otra sesión).
- El informe del agente se lee en una línea; el estado se lee con `estado_reno.py`, no con el `.output`.

## Piloto (lo que falta para decidir)

1. **Muestra:** 10-15 tareas reales de la capa 2 tomadas de UNA tanda cerrada (elegir de ellas las que tienen gate).
   Armar la lista con `scripts/analisis/costo_edicion_tanda.py` o a mano desde `_HISTORIAL.md`.
2. **Mismo brief, dos corridas:** Haiku y Sonnet, sobre las mismas tareas.
3. **Medir** por modelo: % que pasa el gate a la primera · tokens por tarea aprobada (no por llamada) · tiempo ·
   número de reintentos · errores que el gate NO vio (se revisan a mano sobre la muestra, con la lectura de coherencia).
4. **Criterio de decisión** (fijado ANTES de correr):
   - Haiku entra a la capa 2 sólo si: gate a la primera ≥ Sonnet − 5 puntos **y** cero errores no vistos por el gate **y**
     costo por tarea aprobada < 30 % del de Sonnet.
   - Si no cumple, la capa 2 queda para scripts y la regla de agentes sigue en Sonnet.
5. **Resultado:** se anota en `analisis/OPTIMIZACIONES-LEDGER.md` (framework en `analisis/OPTIMIZAR-FRAMEWORK.md`) con
   su nivel: medido / derivado / estimado. Cambiar la regla de CLAUDE.md sólo después de ese registro y del OK de Leandro.

## Coordinador en Opus: esfuerzo

Hipótesis a medir (no dada por hecha): `medium` alcanza para la rutina de coordinación (leer informes, lanzar gates,
cola) y `high` se reserva para decisiones de guión y criterio. Se mide con el mismo método del piloto antes de tocar la
configuración.

## Precios de referencia (07-10, tabla de modelos)

- Haiku 5.5: $0.10 entrada / $0.50 salida por MTok (prompts > 100 K: $0.50 / $2.50).
- Sonnet 5.5: $2 / $10.
- Opus 5.5: $4 / $20.
- Haiku 5.5 en `high` sigue costando 20× menos por token que Sonnet en `medium`; la comparación real es tokens por tarea aprobada.
