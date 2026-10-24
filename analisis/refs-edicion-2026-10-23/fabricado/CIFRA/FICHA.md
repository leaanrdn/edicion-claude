# CIFRA — titular de 5 capas con la cifra DETRÁS de la cabeza

## Recursos independientes (se usan solos o juntos)
- **CIFRA GIGANTE DETRÁS DE LA CABEZA** · «+5000» serif blanca gigante (~14 % del alto) entre fondo y persona recortada, la cabeza la tapa en parte · una cifra que ancla la frase. ⚠ choca con: «cartel = renglón largo al 75 %» (va al 98 %) y requiere recorte de persona.
- **TEXTO EVENTUAL EN CONJUNTO (titular de 5 capas)** · «Hoy / somos / +5000 / en Argentina / personas»: sans chicos blancos, serif lima delante, entran juntos con corte seco, fijos ~3 s, salida seca; un conjunto por encuadre, sin sub durante · frase con cifra. ⚠ ≤1 acento (lima: ok); `cartel_contraste` justo.
- **RECORTE DE PERSONA POR TRAMO** · matte RVM+SAM sólo del tramo con texto detrás · se usa solo para cualquier texto/objeto detrás de la cabeza.
- **Qué es:** jerarquía tipográfica en un solo titular: dos chicos sans, un renglón serif lima, la cifra serif blanca gigante detrás de la cabeza y la palabra final serif lima delante.
- **Cuándo:** una cifra que ancla la frase (acá «Hoy somos más de 5000 personas en Argentina»; entra en «Hoy», 13,40 s del crudo 04).
- **Dónde (clip B, pelo y=452):** «Hoy somos» y=70 · «más de» y=160 · «+5000» centro y=492 (alto 261, ancho 1058) · «en/Argentina» x=842, y=757/812 · «personas» y=1047.
- **Tiempos:** los 5 elementos juntos con corte seco en «Hoy», fijos 3,0 s (13,40-16,40), salida seca. Sin curva (la ref no anima).
- **Letra:** Fraunces (opsz 144, wght 800; parecida a Playfair Bold): «+5000» 358 px blanco, «más de» 209 px lima, «personas» 226 px lima; Inter 800 56/42 px blanco; sombras 8-24 px.
- **Cómo se hizo:** `_scripts/replica.py cifra`. Recorte: `matte_matanyone.py` (venv-matanyone, estándar RVM+SAM) SÓLO del tramo 12,9-17,5 s (138 cuadros) → «OK: recorte estable»; capas: cifra → persona (`*(1-m)`) → resto delante.
- **Gates que toca:** `aroll_escala` OK; «cartel = renglón largo al 75 %» ✘ por diseño (la cifra va al 98 %: choque declarado); ≤1 acento: lima único (OK); `cartel_contraste`: lima sobre la pared de madera cálida queda justo (≈3:1; en la casa pediría sombreado más fuerte).
- **Costo:** recorte 98 s GPU (22,8 s de RVM+SAM + 47 s de análisis) + 48 s de render CPU.
- **Difiere de la ref:** la cifra mide 13,6 % del alto (la ref 24 %) porque «+5000» tiene 5 glifos y a ancho completo no da más; el bloque de arriba no se desplaza (clip B pelo 452 deja justo lugar); «más de» y «personas» reemplazan a «produzco» y «al mes»; sin sub durante el titular, igual que la ref.
- **G4 (23-10):** rehecha: Abril Fatface con interletra -0,055 em («+» grueso), sans Poppins ENCIMA del lima, texto «Hoy / somos / +5000 / en Argentina / personas» (sin «más de» duplicado), vida 2,9 s, par t1=2,87. Alto de cifra 14 % vs 24 % declarado. Script `g4_cifra.py`; detalle en ESPEC.

## G10 (23-10) · termina cuando termina de hablar
- Duración: 4,60 s -> **4,46 s**; termina con «bajarlo» (silencio 4,22-4,50 del clip). Script `_scripts/g10_cifra.py` (copia del anterior, sin tocar el resto).
