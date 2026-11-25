# BROLL — reglas PISADAS (archivo)

Sacadas por `scripts/sistema/archivar_pisadas.py`. NO son vigentes: la vigente está en `reglas/BROLL.md`.

### Posición del b-roll en la frase (Leandro 06-10) — era la línea 316

- (PISADO 17-11 → b-roll dura el habla de sus palabras ancla, sin tope) ⛔ **Ningún CLIP dura más de ~2,5 s, en las TRES posiciones** (Leandro 06-10: «se puede añadir un segundo clip. un clip no puede durar más de lo que dije»). Si el tramo pide más, se AGREGA un 2.º clip consecutivo, con el corte entre ellos también ENTRE dos palabras. Sobre a-roll esto pisa el tope de 4 s.

### Tope de 3 s por clip (Leandro 07-10, regla fundamental) — era la línea 390

(PISADO 17-11 → sin tope fijo) Leandro 07-10: «UN CLIP B-ROLL NO DEBE DURAR MÁS DE 3 SEGS EN PANTALLA. REGLA FUNDAMENTAL SIEMPRE.» Pisa el «ningún clip de b-roll > 4 s» del 04-10 (donde este archivo o un script diga 4 s de tope de b-roll, vale 3,0). Cuenta: b-roll a pantalla completa, cutaway, cada plano de una pantalla dividida, fondo de pantalla verde/croma PIP, VO sobre b-roll y slideshow. No cuenta: la ENDCARD. Si el tramo pide más de 3 s → se agrega otro clip (del banco o generado) con el cambio en una minipausa o en un fin de oración —nunca entre dos palabras dichas de corrido (Leandro 08-10: el cambio b-roll→b-roll comparte la regla de bordes)—; nunca se estira. Los topes más estrictos siguen: ~2,5 s por clip sobre a-roll (06-10) y 2,5 s en rehook. Gate NO declarable en `cierre_pieza.py`. (Leandro 07-10: «UN CLIP B-ROLL NO DEBE DURAR MÁS DE 3SEGS EN PANTALLA. REGLA FUNDAMENTAL SIEMPRE.»)

### Reglas traídas del índice (2026-10-09) — era la línea 461

- (PISADO 17-11 → sin tope fijo) ⛔⛔⛔ **NINGÚN CLIP DE B-ROLL DURA MÁS DE 3,0 s EN PANTALLA — regla fundamental, SIEMPRE** (Leandro 07-10, en mayúsculas; PISA el tope de 4 s del 04-10): cuenta todo b-roll full, cutaway, plano de un split y fondo de pantalla verde; la endcard queda afuera; si el tramo pide más, un 2.º clip (el cambio en una minipausa o fin de oración, nunca entre palabras de corrido, 08-10). Siguen los topes más estrictos (~2,5 s sobre a-roll, 2,5 s en rehook). Gate NO declarable en el cierre. Detalle `reglas/BROLL.md` § Tope de 3 s.

### Estilos por video (20-10) — era la línea 515

(PISADO 29-10 → un solo estilo por video vale, pero nunca en TODOS los videos de la renovada: FILOSOFIA-EDICION-RENOVADAS) (20-10, Leandro, H59/H60) **Nunca un solo estilo de b-roll en un video**: los clips generados de un mismo hook/pieza ALTERNAN estilo de la lista cerrada (p. ej. 3D DIGITAL · 3D GOLDEN · 3D DIGITAL bajo un pip centro; ACTING + SELFIE; CÁMARA DE SEGURIDAD + ACTING). Vale también para el antes/después de la misma persona: el antes y el después pueden ir en estilos distintos (misma persona y lugar). Bajo PIP CROMA CENTRO sólo hay 3D DIGITAL · 3D GOLDEN · unboxing/frasco Mentra UGC → se alterna entre esos. Un video con UN solo clip generado no aplica. (Leandro 20-10: «no deben ser un solo estilo de b-roll por video»)
