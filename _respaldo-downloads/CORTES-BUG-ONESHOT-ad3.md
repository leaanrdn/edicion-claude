# Los «cortes bug» de la ad3 v2, explicados fácil

**Video:** MUESTRA-ONESHOT-R74-H16-ad3-v2 · **Cortes marcados:** 0:14, 0:27 y 0:37 · 20-10-2026

## En una frase

En las 3 uniones entre tomas se cuela **un cuadro de la chica en otra pose** justo antes del corte. El ojo ve dos saltos pegados en lugar de uno, y eso se siente como «bug».

## Como para un nene: el librito de dibujos

Un video es un **librito de dibujos que pasás rápido**: 30 dibujos por segundo. Cada toma de la chica es un librito, y el sistema los pega uno atrás del otro.

En las 3 uniones, **la última hojita que se pegó ya era de otro dibujo**.

<img src="_img-cortes-bug/esquema_librito.png" style="width:100%">

## Los 3 cortes, con los cuadros reales

Cada tira muestra el cuadro de **antes**, el **intruso** y el de **después**. Abajo de cada tira, el gráfico mide cuánto cambia la imagen de un cuadro al siguiente. Un corte limpio da **una sola barra alta**; acá hay **dos pegadas**.

### Corte 0:14

<img src="_img-cortes-bug/tira_1.png" style="width:88%">
<img src="_img-cortes-bug/diff_1.png" style="width:100%">

En 14,03 entra la pose rara y en 14,10 entra el b-roll. El cuadro raro se ve 2 veces, porque Veo graba a 24 cuadros por segundo y el video va a 30.

### Corte 0:27

<img src="_img-cortes-bug/tira_2.png" style="width:88%">
<img src="_img-cortes-bug/diff_2.png" style="width:100%">

En 27,77 entra la pose rara (también 2 veces) y en 27,83 entra la toma siguiente. **Además**, la barra gris alta de 28,13 es un b-roll que entra apenas 0,3 s después de la unión. Son **tres saltos en un tercio de segundo**: por eso este es el que más se nota. El arreglo también tiene que **alejar** ese b-roll de la unión (que entre al menos 0,5 s después), nunca pegarlo para tapar la unión.

### Corte 0:37

<img src="_img-cortes-bug/tira_3.png" style="width:88%">
<img src="_img-cortes-bug/diff_3.png" style="width:100%">

En 37,73 entra la pose rara (1 vez) y en 37,77 entra la toma siguiente.

## Por qué pasó: la cadena

<img src="_img-cortes-bug/cadena_causa.png" style="width:100%">

1. **Veo** a veces hace un saltito de pose dentro del clip.
2. El sistema **corta cada toma por el audio**: la última palabra más un poquito de aire (0,08 a 0,18 s).
3. Ese aire **cae un cuadro después del saltito**, y el saltito queda adentro.
4. **El sistema ya lo había detectado.** En el archivo de la edición dice «salto de plano» en 14,06, 27,80 y 37,73, pero ninguna pieza usa ese dato para cortar antes.
5. **Los controles no lo vieron.** El recortador de imagen busca saltos sólo cerca del final del clip (8 s), y acá se corta entre los 5 y los 7 s. El control de cuadros sueltos del cierre tampoco lo frenó.

## Qué pasos hice para encontrarlo

| Paso | Qué hice | Qué encontré |
|---|---|---|
| 1 | Saqué los tiempos de tus capturas | 0:14, 0:27 y 0:37 |
| 2 | Abrí el mapa de la edición | Los 3 caen **justo** donde termina una toma y empieza otra |
| 3 | Medí el cambio de imagen cuadro a cuadro (un número por cuadro, sin mirar el video) | En las 3 uniones hay **dos saltos pegados** |
| 4 | Lo crucé con lo que anotó el sistema | El salto estaba detectado («salto de plano») y nadie lo usó |

## Regla nueva (asentada el 20-10 en el SISTEMA VIGENTE y en el PLAYGROUND)

- **1.** Si el saltito de pose cae dentro del aire de la unión, la toma termina **un cuadro antes del saltito**. El aire se rellena con el último cuadro bueno, así que el audio y el largo no cambian.
- **2.** **Lo primero es siempre recortar.** Sólo si recortar no se puede, lo tapa **únicamente la LUZ**, nunca un b-roll. Y si esa luz quedaría a menos de 2 s de otra luz, **se recorta igual**.
- **3.** Ningún b-roll se mueve para tapar una unión. Si un b-roll queda a menos de 0,5 s de una unión, **se aleja**.
- **4. Control que frena la entrega:** un salto raro a menos de 0,1 s de una unión, sin luz encima, sale en rojo.
- **Falta:** pasarlo a código. Mientras tanto, el editor lo revisa a mano en cada toma. Quedó anotado como falla n.º 18 en FALLAS-ONESHOT.md.
- **Costo estimado:** 15-25 min de máquina para rehacer la ad3 como v3 y compararla, con poco costo de tokens.
