# Muestras: aperturas por renglón

Sistema: PLAYGROUND. Cada renglón con su apertura (movimiento, sin degradé). Las 8 combinaciones + 2 con palabra clave. Miralos con sonido en `_PREVIEW`.

### 0 · ANTES (como hoy)
![](MUESTRA-APERTURAS/_thumbs/APER_00_ANTES-con-fundido.jpg)
Sube 56 px y se funde (alfa 250 ms), los dos renglones juntos. Referencia. · [ver video](_PREVIEW/APER_00_ANTES-con-fundido.mp4)

### 1 · subiendo · movimiento + recorte
![](MUESTRA-APERTURAS/_thumbs/APER_sube_movimiento+recorte.jpg)
Sale de detrás de un borde invisible del renglón y se desliza a su lugar. Siempre opaco. · [ver video](_PREVIEW/APER_sube_movimiento+recorte.mp4)

### 2 · subiendo · movimiento solo
![](MUESTRA-APERTURAS/_thumbs/APER_sube_movimiento-solo.jpg)
Aparece entero y opaco, ya corrido, y se desliza (56 px vertical, 160 px de costado). · [ver video](_PREVIEW/APER_sube_movimiento-solo.mp4)

### 3 · bajando · movimiento + recorte
![](MUESTRA-APERTURAS/_thumbs/APER_baja_movimiento+recorte.jpg)
Sale de detrás de un borde invisible del renglón y se desliza a su lugar. Siempre opaco. · [ver video](_PREVIEW/APER_baja_movimiento+recorte.mp4)

### 4 · bajando · movimiento solo
![](MUESTRA-APERTURAS/_thumbs/APER_baja_movimiento-solo.jpg)
Aparece entero y opaco, ya corrido, y se desliza (56 px vertical, 160 px de costado). · [ver video](_PREVIEW/APER_baja_movimiento-solo.mp4)

### 5 · de izquierda a derecha · movimiento + recorte
![](MUESTRA-APERTURAS/_thumbs/APER_izq_der_movimiento+recorte.jpg)
Sale de detrás de un borde invisible del renglón y se desliza a su lugar. Siempre opaco. · [ver video](_PREVIEW/APER_izq_der_movimiento+recorte.mp4)

### 6 · de izquierda a derecha · movimiento solo
![](MUESTRA-APERTURAS/_thumbs/APER_izq_der_movimiento-solo.jpg)
Aparece entero y opaco, ya corrido, y se desliza (56 px vertical, 160 px de costado). · [ver video](_PREVIEW/APER_izq_der_movimiento-solo.mp4)

### 7 · de derecha a izquierda · movimiento + recorte
![](MUESTRA-APERTURAS/_thumbs/APER_der_izq_movimiento+recorte.jpg)
Sale de detrás de un borde invisible del renglón y se desliza a su lugar. Siempre opaco. · [ver video](_PREVIEW/APER_der_izq_movimiento+recorte.mp4)

### 8 · de derecha a izquierda · movimiento solo
![](MUESTRA-APERTURAS/_thumbs/APER_der_izq_movimiento-solo.jpg)
Aparece entero y opaco, ya corrido, y se desliza (56 px vertical, 160 px de costado). · [ver video](_PREVIEW/APER_der_izq_movimiento-solo.mp4)

### PALABRA CLAVE · «EN 30 DÍAS» al decir «30 días» · movimiento + recorte
![](MUESTRA-APERTURAS/_thumbs/APER_PALABRA-CLAVE_30-dias_movimiento+recorte.jpg)
Renglón 1 sube al arrancar; «EN 30 DÍAS» (oculto hasta 4,32 s) entra de derecha a izquierda justo en «30». · [ver video](_PREVIEW/APER_PALABRA-CLAVE_30-dias_movimiento+recorte.mp4)

### PALABRA CLAVE · «EN 30 DÍAS» al decir «30 días» · movimiento solo
![](MUESTRA-APERTURAS/_thumbs/APER_PALABRA-CLAVE_30-dias_movimiento-solo.jpg)
Renglón 1 sube al arrancar; «EN 30 DÍAS» (oculto hasta 4,32 s) entra de derecha a izquierda justo en «30». · [ver video](_PREVIEW/APER_PALABRA-CLAVE_30-dias_movimiento-solo.mp4)

### MOSAICO · las 8 juntas
![](MUESTRA-APERTURAS/_thumbs/APER_MOSAICO-8.jpg)
Fila de arriba: movimiento + recorte; abajo: movimiento solo. Orden: subiendo, bajando, izq→der, der→izq. · [ver video](_PREVIEW/APER_MOSAICO-8.mp4)

## Medición

Alfa del TEXTO, cuadro por cuadro (30 fps): en las 10 muestras nuevas, **0 cuadros con alfa intermedio** (sólo opaco o nada). La referencia con fundido tiene 7 cuadros intermedios (de 86 visibles).

Números: vertical 250 ms (solo 56 px; recorte = alto del renglón), costado 300 ms (solo 160 px; recorte = ancho del renglón), ease-out cuadrático como el motor; renglón 2 entra 120 ms después del 1.º. Base: ad5 de H60 RENOVADA 4 (`av_nosubs.mp4` + audio de `final_sinmusica.mp4`), cartel Bebas 95 igual al entregado, tramo 0-3,2 s (palabra clave 0-5,7 s).
