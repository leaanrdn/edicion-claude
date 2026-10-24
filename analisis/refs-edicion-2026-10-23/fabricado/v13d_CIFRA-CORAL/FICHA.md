# FICHA v13d · CIFRA CORAL

## Recursos independientes (se usan solos o juntos)
- **TEXTO EVENTUAL EN CONJUNTO (cartel de cifra)** · 3 renglones Bebas Neue MAYÚS sin caja (118/292/118 px) con la cifra gigante coral («15 GOTAS») que reemplazan al sub mientras se dice el dato; entran SECOS, salen en el corte; un conjunto por encuadre y el 2.º («NOCHE», 144/221/144) en el siguiente · cuando el dato es una cifra con contexto antes/después. ⚠ choca con: ≤1 acento (coral es el único: ok).
- **SOMBREADO DE PISO** · degradé negro 0→55 % (y 1245→1860) bajo el cartel 2 para contraste · cualquier texto sobre torso claro. Solo.
- **PUNCH-IN EN CORTE** · corte seco con reencuadre ×1,25 (cara 380→475 px) · al cambiar de bloque de idea. Solo.
- **SUB BEBAS REVELA POR PALABRA** · «Y NO, NO ES MÁGICO», 135 px, REVELA lineal 3-5 cuadros por palabra y la última palabra 8 cuadros 25→100 % + sube 13 px · tramo siguiente al cartel. Independiente del cartel.
- **Qué es**: dos TEXTOS EVENTUALES de 3 renglones con una cifra gigante coral («15 GOTAS», luego «NOCHE») que reemplazan al sub mientras se dice el dato; después corte con punch-in y vuelve un sub de 2 renglones palabra por palabra.
- **Cuándo**: «son 15 gotas a la mañana y 15 gotas a la noche, debajo de la lengua» (D 8,50-13,10); sub «Y no, no es mágico» (13,13+).
- **Dónde**: torso (mentón y≈940): cartel 1 centros 1252/1412/1572; cartel 2 centros 1238/1381/1524 con sombreado de piso 0→55 % (y 1245→1860); sub posterior y 1170/1286.
- **Tiempos**: carteles SECO (0 cuadros), el 2.º sale en el corte (13,10) y 1 cuadro después entra el sub: «Y» 5 cuadros, «NO,» 3, «NO» 4, «ES» 4 (REVELA por palabra, lineal); «MÁGICO» 8 cuadros 25→100 % y SUBE 13 px. Corte seco ×1,25.
- **Letra**: Bebas Neue MAYÚS; cartel 1: 118/292/118 px; cartel 2: 144/221/144 px (medidos de la ref: 144/223/145); sub 135 px; blanco con halo blanco, coral (236,92,98) con halo coral; sin caja.
- **Cómo se hizo**: `_scripts/eventual_lote1c.py v13d` (PIL + numpy cuadro a cuadro; reusa `eventual_lote1`/`1b`); 10 s de CPU para 7,1 s de video; sin GPU.
- **Regla/gate**: ≤1 acento (coral) ✔; sin caja ✔; cartel hasta 3 renglones ✔; `aroll_escala` ✔; `cartel_contraste` sin correr (sombra + sombreado de piso).
- **Difiere de la ref**: sin b-roll iPad, whip, luz, fondo desenfocado ni ventana IG (sin material); cifra «15 GOTAS» ocupa 78 % del ancho (8 caracteres); sin «TENGA TIEMPO / DE GANAR ALCANCE / ORGÁNICO» (el clip termina en «mágico»); el 2.º cartel replica el de 3 renglones «AL MENOS 4 HISTORIAS», no el de 2 «1 DÍA»; factor del reencuadre ×1,25 vs ×1,85.

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Sub «NO» sin coma. Fin en «no es mágico» (oración). Script `g12_v13d.py v13d`.
