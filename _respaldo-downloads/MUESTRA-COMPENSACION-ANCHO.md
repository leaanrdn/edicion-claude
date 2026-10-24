# Compensación por ancho

Referencia: Inter Bold. Piso 40 px, estándar 45 px (alto de la «l», a 1080 de ancho). 22-10. Gemelo de `MUESTRA-COMPENSACION-ANCHO.pdf`.

**La idea:** una tipografía más angosta que Inter Bold se agranda hasta que el mismo texto ocupe el mismo ancho que en Inter Bold. Una tipografía igual o más ancha no se toca: queda en 40 y 45.

**Cómo se mide el ancho:** una sola vez por tipografía, con un texto de prueba fijo de 84 letras («El zumbido no me dejaba dormir. Probé de todo y nada funcionaba hasta que encontré esto»). Queda un número fijo por tipografía; no depende de la frase de cada video.

| Tipografía | Ancho comparado con Inter Bold | Agrandar × | Piso | Estándar |
|---|---|---|---|---|
| Inter Bold (referencia) | 100 % | — | 40 px | 45 px |
| Poppins Bold | 106 % | — (más ancha) | 40 px | 45 px |
| Montserrat Bold | 109 % | — (más ancha) | 40 px | 45 px |
| Red Hat Display Bold | 98 % | ×1,02 | 41 px | 46 px |
| Anton | 71 % | ×1,41 | 56 px | 63 px |
| Bebas Neue | 72 % | ×1,39 | 56 px | 62 px |
| Instrument Serif | 70 % | ×1,43 | 57 px | 64 px |

**Para tener en cuenta al mirar:**

1. Compensadas, las angostas quedan más altas: Anton a 56 px ocupa más lugar arriba y abajo. En un cartel de varios renglones, el bloque crece en alto.
2. El ancho en px de cada renglón está en su etiqueta. Compensadas, todas quedan entre 511 y 527 px, contra 519 px de Inter.
3. Instrument Serif compensada tiene el ancho correcto, pero sigue siendo finita: el ancho no corrige el grosor del trazo.

## Muestras

Para el celular, a pantalla completa: `Downloads/MUESTRA-COMPENSACION-ANCHO/`.

- Piso 40: [B-40px-sin.png](MUESTRA-COMPENSACION-ANCHO/B-40px-sin.png) contra [B-40px-con.png](MUESTRA-COMPENSACION-ANCHO/B-40px-con.png)
- Estándar 45: [B-45px-sin.png](MUESTRA-COMPENSACION-ANCHO/B-45px-sin.png) contra [B-45px-con.png](MUESTRA-COMPENSACION-ANCHO/B-45px-con.png)
- Por tipografía (gris = Inter, rosa = sin compensar, verde = compensada):
  - [Anton](MUESTRA-COMPENSACION-ANCHO/A-Anton.png)
  - [Bebas Neue](MUESTRA-COMPENSACION-ANCHO/A-Bebas-Neue.png)
  - [Instrument Serif](MUESTRA-COMPENSACION-ANCHO/A-Instrument-Serif.png)
  - [Red Hat Display Bold](MUESTRA-COMPENSACION-ANCHO/A-Red-Hat-Display-Bold.png)
  - [Poppins Bold](MUESTRA-COMPENSACION-ANCHO/A-Poppins-Bold.png)
  - [Montserrat Bold](MUESTRA-COMPENSACION-ANCHO/A-Montserrat-Bold.png)

## Qué falta decidir

1. **¿La compensación es como la querés?** Las angostas se agrandan para igualar el ancho de Inter Bold y las anchas no se tocan. Recomendación: sí, si en el celular B-40-con se ve más parejo que B-40-sin.
2. **Siguen abiertos los 4 choques con lo vigente:**
   - el estándar baja de 49 a 45;
   - el 45 no vale para los subtítulos (hoy salen a 63-82 px);
   - la regla «nunca menor que el subtítulo»;
   - compensar sólo para agrandar.

Esto todavía no cambia nada en el sistema. Son sólo muestras.
