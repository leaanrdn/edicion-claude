# CATÁLOGO DE COMBOS — subtítulo + imagen
### Vintti · medición frame a frame · coordenadas en fracción del cuadro (0 = arriba/izquierda, 1 = abajo/derecha)

Un **combo** es una composición gráfica que **reemplaza a la transcripción** y ocupa el
cuadro con dos o más elementos. No es lo mismo que un ícono o logo sueltos, que conviven
con la transcripción sin reemplazarla.

---

## ESTADO

| pieza | combos catalogados |
|---|---|
| **v3** · «Real connection is your superpower» (Zulay Kitchen) | **8 / 8** ✅ |
| v1 · «7 days to your first batch» | pendiente |
| v2 · «AI is creating…» | pendiente |
| v4 · «AI will replace repetitive tasks» | pendiente |

---

## v3 — ÍNDICE

| # | combo | in – out | plano | tipeo | zigzag | itálica serif |
|---|---|---|---|---|---|---|
| **C01** | HOOK · WHAT'S YOUR COMPANY'S *Superpower?* + 🦸 | 0.10 – 2.20 | **close-up** | — | escalera | ✅ última |
| C02 | EVERYONE can do almost EVERYTHING. | 4.00 – 5.80 | medio | — | ✅ | — |
| C03 | PLACA 89% OF B2B BUYERS say CUSTOMER | 11.50 – 15.30 | **placa azul, sin cabeza** | ✅ todo | ✅ | — |
| C04 | Is the #1st REASON they stay with a VENDOR. | 15.40 – 18.10 | **b-roll** | ✅ todo | ✅ | — |
| C05 | *Real Connection.* | 26.00 – 27.00 | medio | — | diagonal | ✅ **todo** |
| C06 | THAT CAN DO WHAT AI CAN'T. | 38.40 – 40.00 | medio | — | ✅ | — |
| C07 | It's a COMPETITIVE *Advantage.* | 46.90 – 48.30 | medio | — | — | ✅ última |
| **C08** | CIERRE · That's THE REAL *Superpower.* | 50.80 – 52.90 | **close-up** | — | — | ✅ última |

---

# LAS TRES REGLAS QUE SALEN DEL CATÁLOGO

## 1 · LA CABEZA NUNCA SE TAPA — y el margen es sistemático

| combo | base de la cabeza | techo del combo | separación |
|---|---|---|---|
| C01 | 0.48 | 0.46 | −0.02 (roza el mentón) |
| C02 | 0.50 | 0.565 | 0.065 |
| C04 | 0.28 *(caras del b-roll)* | 0.305 | 0.025 |
| C05 | 0.45 | 0.615 | 0.165 |
| C06 | 0.50 | 0.505 | 0.005 |
| C07 | 0.52 | 0.615 | 0.095 |
| C08 | 0.50 | 0.51 | 0.010 |

El combo **se apoya en la base de la cabeza** y baja desde ahí. En los dos close-up (C01,
C08) el margen es prácticamente cero: el texto empieza donde termina el mentón.
Y la regla se aplica **también a las caras del b-roll** (C04): el bloque esquiva las
cabezas de los dos ejecutivos igual que esquiva la de la presentadora.

## 2 · TRES REGISTROS DE ANIMACIÓN, Y CADA UNO TIENE SU LUGAR

| registro | tipografía | animación | dónde aparece |
|---|---|---|---|
| **POP seco** | sans bold | aparición instantánea, sin transición | sobre la presentadora · C01(1-3) C02(2,3) C06 C07(1,2) C08(1,2) |
| **TIPEO con cursor** | sans bold | cursor vertical + revelado letra a letra | **solo donde NO está la presentadora** · C03 (placa) · C04 (b-roll) |
| **SLIDE + motion blur** | **itálica serif** | barrido de ~0.30 s con desenfoque de movimiento | **siempre la palabra de marca** · C01 C05 C07 C08 |

**El tercero es el más estricto: la itálica serif nunca aparece seca y nunca se tipea.
Siempre barre. Y siempre cierra el combo.**

## 3 · LA COMPOSICIÓN ES ZIGZAG, NO ALINEACIÓN

Ningún combo está centrado ni alineado a un margen. El esquema es dos bloques en
diagonal opuesta —uno arriba-izquierda, otro abajo-derecha— con el centro del cuadro
vacío (C02, C03, C04, C06). Cuando hay un solo bloque, avanza en **escalera**: cada línea
arranca más a la izquierda que la anterior (C01: 0.20 → 0.23 → 0.18 → 0.155 → 0.13).

---

# EL HOOK ES ÚNICO — confirmado, y con cuatro marcas

C01 no se parece a ningún otro combo de la pieza:

1. **Plano close-up** que no vuelve a usarse (salvo el cierre)
2. **Zoom progresivo de +22.7 %** durante los 2 s del hook
3. **Es el único combo con imagen** (Superman recortado, a color, sobre un video donde
   todo lo demás es tipografía blanca)
4. **Es el único que sobrevive al corte**: en 2.20 corta al plano medio y `Superpower?`
   queda sola sobre el plano nuevo antes de morir

Y tiene un espejo: **C08 es C01 con el signo cambiado.** Mismo plano, misma altura, misma
estructura tipográfica, misma palabra. `Superpower?` → `Superpower.`
La pieza abre con una pregunta y cierra con la misma palabra afirmada.

---

## ARCHIVOS POR COMBO

```
v3-cNN-nombre/
   spec.md    ficha completa: encuadre, elementos, tipografía, color, cajas, tiempos, animación
   grid.jpg   frame del combo completo con grilla al 10% para leer coordenadas
   build.jpg  tira a 0.10 s de todo el armado — orden de aparición y animación
   full.jpg   frame limpio a 720 px
```
