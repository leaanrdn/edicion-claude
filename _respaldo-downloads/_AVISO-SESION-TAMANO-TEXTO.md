# Aviso para la sesión «Tamaño de texto y caracteres por renglón» (22-10 noche)

Viene de la sesión 6ee36c88, a pedido de Leandro. Son reglas nuevas, ya asentadas en `reglas/SUBS-CARTELES-OVERLAYS.md` (al final), en las skills renovacion y composicion, en el recordatorio automático y en `Downloads/RECURSOS-EDICION.md` (A1/A3). Revisá que nada de lo que estás armando las contradiga.

1. ⛔⛔⛔ **REGLA DURA: la animación del SUBTÍTULO depende del MODO.** Las listas son cerradas.
   - **Sub de 2 renglones:** SÓLO REVELA (opacidad progresiva) o REVELA SECO (sin opacidad).
   - **Sub de 1 renglón:** KARAOKE, K-BOLD, REVELA o REVELA SECO. Karaoke y k-bold existen SÓLO en 1 renglón.
   - **Palabra por encuadre** (una palabra a la vez): POP (exclusivo de este modo), SECO (sin animación) o APERTURA de abajo hacia arriba.
   - Esto pisa la apertura sobre frases (1-2 renglones) y las aperturas baja, fundido, derecha e izquierda del sub.
2. **Tamaño del sub:** hay dos, GRANDE (≈85 px de «l») y CHICO (≈63 px).
   - Instrument Serif cursiva va SÓLO en GRANDE (Leandro: «CHICO ESTÁ MAL»).
   - Con Anton, el CHICO sube a 64 px (su mínimo compensado es 63,3).
   - Muestra: `Downloads/MUESTRA-TAMANOS-SUBTITULO.pdf`.
3. **Cartel inicial:** va del lado con MÁS aire (casi siempre abajo). El sub va SIEMPRE del lado con más aire.
   - Variantes por video: el cartel puede ir en el lado chico, y puede haber sub o no durante el cartel. No hay default: se varía entre los videos de una misma renovada.
   - Muestras: `Downloads/MUESTRA-LIMITE-CARTEL-INICIAL-ABAJO.pdf` y `Downloads/MUESTRA-CARTEL-Y-SUB.pdf`.
4. **Presets:** se retiran de las renovadas; ahora son textos eventuales.
5. **subs.py:** el recorte de `ocultar_sub` ahora descarta los pedazos de menos de 0,08 s. Antes dejaba 1 cuadro de sub después del cartel y `subs_vs_guion` lo marcaba INVISIBLE. Backup en `_backup-motor/2026-10-22-subs-recorte-ocultar/`.
