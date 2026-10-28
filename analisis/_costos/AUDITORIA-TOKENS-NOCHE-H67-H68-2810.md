# Auditoría de tokens — noche NON-STOP H67/H68 (27-10 20:00 → 28-10 15:15)

Pedido de Leandro (28-10): «gastaste un 30 % del uso semanal en el plan Max x20 (cantidad absurda de tokens) … tengas más control sobre el uso y gasto de tokens y agentes y procesos».
Medido con `scripts/analisis/uso_ventana.py` (lee TODAS las transcripciones del proyecto; unidades de `transcripts_claude.unidades()`: EQ_MODELO = Opus ×5/3, caché 1 h ×2, ESTIMADO). No se lanzó ningún agente para medir.

## 1. Cuánto

- Ventana 27-10 20:00 → 28-10 15:15: **427,7 M EQ_MODELO** (1.773 M crudos) = **30,8 % de los últimos 7 días** (1.389 M). Calza con el 30 % que ve Leandro → calibración ESTIMADA: **1 % del plan ≈ 14 M EQ_MODELO** (a confirmar con el % de claude.ai al abrir/cerrar un chat).
- Por sesión: este chat (7f58d01f, NON-STOP H67 + H68) **194 M (45 %)** · sesión Cola Flow 0.6.1 en paralelo (6ba06e0c) **139 M (32 %)** · chats anteriores de la noche H66-H69 (f314ca9a, 4ffa6aed, e94f1615, dd2523c8, bad1b30d) **83 M (19 %)** · otra sesión 14:29-15:01 (c19ad9af) 11 M.
- Por tipo: agentes Opus directos 42 % · agentes de workflow (Sonnet) 33 % · coordinadores 18 % · agentes Sonnet directos 7 %.
- Base: **H61 ≈ 66 M** la renovada · **H67 = 251 M** (7 piezas, ERRORES #86) = 3,8× · H68 ≈ 100 M con 2 piezas sin terminar.

## 2. En qué se fue este chat (194 M)

| en qué | M | % |
|---|---|---|
| Editar de verdad (25 editores) | ≈ 46 | 24 % |
| Planear H68 antes de editar (propuesta, criterio creativo Opus 2 h 25 / 398 pasos = 19 M, 6 fichas por agente = 14,7 M) | ≈ 46 | 24 % |
| Revisar / refutar / verificar / medir con agentes (35 agentes) | 29 | 15 % |
| Código con Opus (visuales H67/H68, sello y flecha, gate caché de cabeza, huecos_broll, contador de costo) | 31 | 16 % |
| Coordinador (668 pasos, contexto promedio 151 k, máx 210 k) | 35 | 18 % |
| otros | ≈ 7 | 3 % |

**Tirado a la basura (rehecho), dentro de lo anterior: ≈ 25 M** — agentes «Opus MAX» que corrieron en Sonnet dentro de workflows ≈ 13 M (#78) · editores duplicados del cuerpo H67 por SendMessage a agentes de workflow ≈ 11,5 M (#79).
Planear H68 costó lo mismo que editar todo, y aun así el plan traía 5 errores (#88) y los hooks arrancaron 1 h 44 tarde (#92): más agentes no compraron menos errores (la sombra 3,5 de #93 pasó por todos los revisores).

## 3. Causas raíz

1. **Ultracode prendido + «máquina al máximo»**: empujan a workflows con revisores, refutadores y críticos de completitud para todo, «el costo no importa». 35 agentes de revisión = 29 M.
2. **Sin presupuesto ni medidor en vivo**: nadie veía el gasto mientras pasaba; el contador de la tanda además no veía los agentes de workflow (#86).
3. **Plan sin tope**: criterio creativo Opus de 2 h 25 + revisión + 2 refutadores + 6 fichas por agente.
4. **Errores conocidos sin candado**: Opus dentro de Workflow y SendMessage a agentes de workflow estaban en memoria, no bloqueados → se repitieron.
5. **Opus de código durante el NON-STOP** para cosas que no frenaban una entrega (gates, contador: 12,7 M).
6. **Contextos grandes**: coordinador a 151 k de promedio (cada paso relee todo); agentes a 130-180 k de promedio, máx 297 k; la cola H66-H69 pesa 26 k (tope 8 k).
7. **Dos sesiones pesadas a la vez**: Cola Flow en paralelo = 1/3 de la noche.

## 4. Controles propuestos (⏳ esperan el OK de Leandro; ninguno asentado)

| # | control | ahorro esperado | choca con |
|---|---|---|---|
| 1 | Medidor en vivo (hook local, 0 tokens) + presupuesto: aviso a 8 % del plan por día, tope 12 %; renovada FOUNDER: aviso a 2× la vara (mediana H61-H66 = 15,6 M EQ → ≈ 32 M; ⚠ corregido 28-10 16:2x: el «≤ 70 M» mezclaba unidades, porque H61 ≈ 66 M y H67 = 251 M son tokens CRUDOS; vara en `Downloads/AUDITORIA-TOKENS-2026-10-28/5-vara-y-medidor.md`). Al tope: se terminan las piezas, no se lanza nada extra | hace visible todo; H68 habría frenado a las 09:00 | prioridad 24-10 «no fallar > velocidad > tokens» (el tope no corta piezas) |
| 2 | Plan de renovada en UNA pasada: 1 agente Opus, fichas con `ficha_pieza.py --decisiones-auto` (local) | ≈ 35-40 M por renovada | — |
| 3 | Sin cadenas de revisores/refutadores: verifica el cierre (gates); 1 agente sólo si un rojo no se resuelve; código del motor: 1 revisor. Ultracode apagado en renovadas | ≈ 20-25 M por noche | ultracode · «máquina al máximo» |
| 4 | Opus de código en NON-STOP sólo si frena una entrega; visuales con código siguen Opus MAX, 1 pasada | ≈ 10-13 M por noche | HERRAMIENTA = Opus xhigh (26-10) |
| 5 | Candados (hook): bloquear Workflow con Opus/`herramienta-max` adentro y SendMessage a agentes de workflow | ≈ 25 M cada vez que se repetiría | — |
| 6 | Contexto: coordinador corta a 160 k (hoy 250 k), editor a 220 k (hoy 350 k), cola ≤ 8 k | ≈ 10-15 M por noche (ESTIMADO; más cortes de chat) | corte 200/250 k de Leandro 26-10 |
| 7 | Una sola sesión con agentes a la vez mientras corre un NON-STOP | evita la doble quema (139 M esta noche) | «máquina al máximo» |

Implementar: 1, 5 y 6 = código (hooks + constantes de `control_contexto.py`) ≈ 4 M y 30-40 min; 2, 3, 4 y 7 = reglas con `asentar_regla.py` ≈ 1 M y 10 min.
