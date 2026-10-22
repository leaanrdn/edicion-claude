# Fricciones 22-10 noche — lista ÚNICA (Leandro: «no me presentes nuevos problemas, dímelos ya»)
Todo va al VIGENTE. Inventarios: `analisis/MIGRACION-PLAYGROUND-2026-10-22.md` · `PLAYGROUND/_pg/pruebas/k_ocr/INVENTARIO-ZONA-SEGURA.md`.

## A. Carteles, subs y zona segura
1. Tandas a medio hacer (H36, H45, H46, H49): reglas nuevas para todo lo que se edite desde ahora; lo entregado no se toca.
2. Sub sin cara medida: siempre pegado a cabeza+cuello; si no se pudo medir, rojo (nada de y 1450 por defecto).
3. Márgenes de los costados (x 35-980 / 60-1020): también fuera.
4. Cartel que no entra arriba: va al hueco de abajo; si tampoco, arriba pisando pelo (nunca frente) y se reescribe más corto; nunca bajo el mínimo.
5. Cartel abajo con el sub del mismo lado: el sub se ubica primero (pegado al cuello) y el cartel se centra en lo que queda; si no entra, el sub se esconde durante el cartel.
6. Fundido: se borra también la entrada «fundido» sola y las salidas con fundido (carteles, eventuales, presets, sub).
7. Presets de ugc-dinámico (hasta 34 letras): misma regla que los eventuales (MAYÚSCULA, 15/renglón, 75 %).
8. Control de caracteres: entra al cierre como obligatorio para piezas nuevas y reemplaza a `cartel_max_renglones` (lo incluye).
9. Oración = 1 sola mayúscula en todo el texto (estricto); si no, cuenta como MAYÚSCULA (15).
10. Con caja al 75 % la letra baja (~65 %): si queda bajo el mínimo por tipografía, se reescribe más corto.
11. Cartel sobre b-roll o split: se mide contra la persona que SE VE; sin persona, centro del espacio libre que no tape lo importante.
12. Sub sobre b-roll: manda «una sola altura» (15-10); los ≥150 px bajo la cara, sólo para b-roll con cara.
13. PIP: nunca se achica (se mueve el sub); pisa la regla FOUNDER del 12-10 «achicar de a 0,02».
14. Pendientes: texto del doc madre = cartel fijo (sí) · límite total del cartel inicial 30 car. en 2 renglones · tope 140 px de mayúscula · card dura su lectura exacta (sin tope 3 s) · cards: sacar «alto ≤30 %», dejar letra ≥45 px · apertura por defecto «movimiento + recorte» («movimiento solo» para variar) · hook palabra a palabra: ¿60 % o 50 %? · el «10»: ¿a qué te referías?

## B. Migración y fin del PLAYGROUND
15. Migrar las 8 mejoras aprobadas: tamaño de cartel por renglón · sub GRANDE/CHICO · insert pegado · mínimo por tipografía · control de caracteres · b-roll 2,6 s · bajar Drive con docs · análisis de texto de referencias. Las 3 primeras, portadas a mano (el vigente cambió esos archivos).
16. Las no aprobadas/en prueba (ONE-SHOT, b-roll por prompt, tiempos por paso, tablero, HyperFrames P1-P4 con 5 decisiones tuyas abiertas, recursos de movimiento, placas azul, b-roll generado): NO se migran ahora; quedan guardadas en GitHub y se retoman de a una si querés.
17. Borrar el PLAYGROUND: antes, historial git (único lugar de HyperFrames) → GitHub; muestras (~850 MB) → `Downloads/_ARCHIVO-PLAYGROUND/`; el resto (~10 GB: copias de pilotos, temporales) se borra.
18. Sin PLAYGROUND, cómo se prueba: cada cambio en una rama de git + prueba en pieza real; si sale bien, al principal. Lo que acordamos acá va directo. Reglas, skills, recordatorio y memoria que hablan de PLAYGROUND/«pasalo»/pg.py se actualizan; UPGRADES-PENDIENTES pasa a PENDIENTES-SISTEMA.md.
19. Lo sin guardar de las otras dos sesiones (banco-prompts 04:41 y piloto 15:08): lo de 15:08 entra con el punto 15; lo de banco-prompts queda guardado con el 16.

## C. GitHub
20. Cuenta: la conectada es `leaanrdn` (git firma con leaaroldan@gmail.com). Repo PRIVADO en esa cuenta.
21. Qué se sube (~155 MB): código, reglas, guiones, análisis en texto, hooks, las 12 skills propias, la memoria, RECURSOS-EDICION.md y las tipografías. Fuera: venvs, modelos, videos/audio/imágenes/PDF, node_modules, MUSIC, el clon de hyperframes, caches.
22. Datos: no hay ninguna clave en lo que se sube (la de Gemini vive fuera, `~/.gemini_keys`, y nunca entra); hay mails tuyos y guiones de Mentra → sólo privado, nunca público. El perfil personal sincronizado no sube.
23. Cuándo se respalda: automático al cerrar cada sesión y antes de cada cambio al motor (reemplaza `_backup-motor/`).
24. Restaurar: sirve en ESTA máquina; en otra hay que reinstalar venvs/modelos y cambiar rutas en ~130 archivos (se deja así).
