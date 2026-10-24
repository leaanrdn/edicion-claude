# Piso de lectura: ¿35 px o más?

La misma frase («Me zumbaba el oído») a distintos tamaños de letra real, en 7 tipografías de la casa. Blanca con borde negro, sobre un cuadro real de founder de 1080×1920. 22-10. Gemelo de `MUESTRA-PISO-LECTURA.pdf`.

**Cómo mirarlas bien:** en la compu todo se ve más grande que en el celular. Las imágenes están en `Downloads/MUESTRA-PISO-LECTURA/`: pasalas al celular y abrilas a pantalla completa.

**Qué significa «35 px»:** la altura de la «l», desde la línea de apoyo hasta la punta, en un video de 1080 de ancho. Es la misma medida del estándar de carteles (49 px). Cada tamaño está medido: sale con 1 px de diferencia como mucho.

**Hoy:** el piso del control equivale a ≈ 33-35 px de letra real. El estándar de carteles es 49 px.

## Lo que se ve en las muestras

Con la misma altura de «l», Anton, Bebas e Instrument Serif se ven mucho más chicas que Poppins. No es por la altura: son angostas (la frase ocupa un 30 % menos de ancho) e Instrument Serif además es finita.

| Tipografía | Ancho de la frase (letra de 40 px) | Alto de la «x» |
|---|---|---|
| Poppins Bold | 535 px | 30 px |
| Montserrat Bold | 533 px | 29 px |
| Inter Bold | 523 px | 30 px |
| Red Hat Display Bold | 507 px | 29 px |
| Anton | 370 px | 34 px |
| Bebas Neue (todo mayúscula) | 361 px | 40 px |
| Instrument Serif | 366 px | 28 px |

**Conclusión:** un solo piso para todas las tipografías no alcanza.

## 1 · Todas las tipografías al mismo tamaño

Son las que sirven para decidir el piso.

- [B-35px.png](MUESTRA-PISO-LECTURA/B-35px.png): 35 px, ≈ el piso de hoy
- [B-40px.png](MUESTRA-PISO-LECTURA/B-40px.png): 40 px
- [B-45px.png](MUESTRA-PISO-LECTURA/B-45px.png): 45 px
- [B-49px.png](MUESTRA-PISO-LECTURA/B-49px.png): 49 px, el estándar de carteles

## 2 · Cada tipografía de 30 a 55 px

Tamaños: 30, 35, 40, 45, 49 y 55 px.

- [A-Poppins-Bold.png](MUESTRA-PISO-LECTURA/A-Poppins-Bold.png)
- [A-Montserrat-Bold.png](MUESTRA-PISO-LECTURA/A-Montserrat-Bold.png)
- [A-Inter-Bold.png](MUESTRA-PISO-LECTURA/A-Inter-Bold.png)
- [A-Red-Hat-Display-Bold.png](MUESTRA-PISO-LECTURA/A-Red-Hat-Display-Bold.png)
- [A-Anton.png](MUESTRA-PISO-LECTURA/A-Anton.png)
- [A-Bebas-Neue.png](MUESTRA-PISO-LECTURA/A-Bebas-Neue.png)
- [A-Instrument-Serif.png](MUESTRA-PISO-LECTURA/A-Instrument-Serif.png)

## 3 · Qué tenés que decidir

1. **¿Dónde va el piso para las tipografías anchas (Poppins, Montserrat, Inter, Red Hat)?** Opciones: 35 px (como hoy), 40 px o 45 px. Recomendación: mirá B-35 y B-40 en el celular y elegí el más chico que se lea cómodo a la primera.
2. **¿Las angostas o finitas (Anton, Bebas, Instrument Serif) llevan un piso propio más alto?** Recomendación: sí. El número sale de mirar A-Anton, A-Bebas y A-Instrument-Serif en el celular.

Esto no cambia nada todavía. El piso nuevo entra con el plan de medir la letra real (`PLAYGROUND/_pg/pruebas/k_ocr/PLAN-TAMANO-TEXTO.md`), que tiene su prueba antes de pasar al sistema.
