# ESCALA — palabra más grande dentro del sub (réplica fiel de v04 29,5-32,6 s)

## Recursos independientes (se usan solos o juntos)
- **PALABRA GRANDE EN EL SUB** · una palabra ×1,25 más grande y celeste en el mismo renglón del sub, sin pop · cifra/promesa dicha («15 GOTAS»). Solo, sin tabla ni card. ⚠ choca con: «texto eventual reemplaza al sub» (acá convive en el renglón).
- **SUB SECO ARRIBA DE LA CABEZA** · Montserrat SemiBold 58 px blanco, baseline a 57 px del pelo, cambio seco sin apertura · sub de cualquier tramo. ⚠ choca con: sub pegado a cabeza+cuello (va arriba del pelo).
- **Qué es**: sub de 1 renglón SECO arriba de la cabeza; «15 GOTAS» celeste y ×1,25 más grande en el mismo renglón, SIN pop.
- **Cuándo**: la cifra/promesa dicha («15 gotas», 8,50 y 10,04 s).
- **Dónde**: baseline fija a 57 px del pelo (pelo mediana 465; medido con `pelo_frames.py` sobre el clip D), centrado x=540.
- **Tiempos**: bloques «y se toma muy fácil,» 7,28 · «son 15 GOTAS» 8,50 · «a la mañana» 9,22 · «y 15 GOTAS» 10,04 · «a la noche,» 10,72; cambio seco, sin apertura.
- **Letra**: Montserrat SemiBold 58 px blanco (ref «"podrías hacer esto"» = 603 px); énfasis 72 px (×1,25 medido en la ref, no +40 %) celeste #A8E6F0; sombra suave r=6.
- **Cómo se hizo**: `_scripts/replica.py e`; capas en `ESPEC.md`.
- **Regla/gate**: choca con «texto eventual = reemplaza al sub» (acá convive en el mismo renglón); sin caja.
- **Costo**: 4,3 s render + ~110 s CPU del pelo.
- **Diferencia con la ref**: sin la tabla sobre la laptop ni la card de perfil (no hay laptop/perfil en el clip); la ref pone la palabra grande en minúscula, nosotros «GOTAS» en mayúscula por pedido.

## G10 (23-10) · termina cuando termina de hablar
- Duración: 6,20 s -> **5,85 s**; termina con «lengua.» (silencio 12,72-13,06 del material). Script `_scripts/g10_escala.py` (copia del anterior, sin tocar el resto).

## G12 (23-10) · fin de ORACIÓN + revisión del coordinador
- Sin «,» ni «.» en «fácil», «noche», «lengua». Fin en «lengua» (oración). Script `g12_escala.py`.
