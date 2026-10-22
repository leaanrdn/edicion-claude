# Editor de retoques — V8: sombreado/nube + karaoke / kbold / recuadro (pedido Leandro 11-10)

Pedido literal: «que a los textos/subtítulos se les pueda modificar intensidad de sombreado/nube. a los subtítulos, si al
estilo actual se le puede hacer karaoke o kbold, + recuadro de color».

⛔ Se lanza DESPUÉS de V7 (encuadre): toca los mismos archivos (`Downloads/R74/_editor/index.html`, `scripts/artifact/aplicar_editor.py`,
`scripts/artifact/exportar_editor.py`). Leer antes `analisis/EDITOR-RETOQUES-PROGRESO.md` (V4–V7).

## Qué ya existe en el motor (no inventar claves nuevas si ya están)
- `~/.claude/skills/edicion-aroll/subs.py`: `cfg(k)` = job > estilo > default, así que toda clave del estilo se puede pisar por pieza en el job.
  - Sombreado del subtítulo: `shadow_style` (silueta/off/preset), `silueta_fuerza` (montserrat2 = 0,23), `sub_shadow`, `sub_bord`.
  - Karaoke: `karaoke` (bool), `karaoke_color` (&HBBGGRR).
  - KBOLD (recuadro de color en la palabra activa, con mini-animación): `karaoke_caja` (nombre de la paleta estándar naranja/azul/amarillo/rosa/verde, o &HBBGGRR libre), `karaoke_caja_pad`.
  - Recuadro de toda la frase: estilo `caja` (`caja: True`, BorderStyle 3). Ver si admite color; si no, decir qué haría falta.
- Presets de texto: `scripts/presets/presets_texto.py` `sombra()` = halo negro escalado por la fuerza de la PIEZA (`_FZA`, la elige `qa_contraste_render` contra el umbral).
- Cartel: `texto_pantalla.py` (buscar su sombra/contorno; ver `scripts/_RECETAS.md`).

## Qué pide la página
1. TEXTOS (preset y cartel) y SUBTÍTULO: deslizador «Sombreado / nube» (intensidad 0–200 %, 100 % = lo de la pieza hoy), con vista previa en vivo.
   Alcance: subtítulo = toda la pieza; preset/cartel = ese texto (si el motor sólo admite por pieza, decirlo en la página).
2. SUBTÍTULO, sobre el estilo actual: «Palabra activa» = Ninguna / Karaoke (color) / KBOLD (recuadro de color, paleta estándar
   de 5 + color libre). Y «Recuadro de toda la frase» (sí/no + color) si el motor lo permite. Vista previa en vivo (el karaoke y
   el kbold se animan con el cabezal, palabra a palabra con los tiempos de `words`).
3. Esquema `cambios`: se AGREGA (`sub_estilo.sombra`, `sub_estilo.karaoke`, `sub_estilo.karaoke_color`, `sub_estilo.kbold`,
   `sub_estilo.caja`, `sub_estilo.caja_color`; `presets[].sombra`); nada viejo cambia. Aplicador → claves del job → `editar.py --desde subs`.

## + APERTURA (pedido Leandro 11-10: «y también configuración de aperturas»)
- Motor: `fx_pass.py` (`SK/edicion-aroll/scripts/fx_pass.py`, flags en `scripts/_RECETAS.md`): `--apertura {agresiva,estandar,off}`,
  `--zoom V`, `--zoom-frames V`, `--leak-speed V`, `--apertura-sfx V`, `--sfx-vol V`. Ver cómo `editar.py` le pasa esos flags (job / `_edicion.json`).
- Página: al tocar el comienzo de la pista VIDEO (o un bloque «APERTURA» en la pista ZOOM/SONIDOS) → inspector «Apertura»:
  tipo (estándar / agresiva), intensidad del zoom, duración (cuadros), velocidad de la luz, sonido (lista de los whoosh disponibles) y su volumen.
  Vista previa aproximada en el monitor (zoom-out + destello) y el whoosh en la pista SONIDOS.
- ⛔⛔ «EL SONIDO DE APERTURA JAMÁS SE QUITA» (reglas/TRANSICIONES-RITMO-SONIDO.md): la página NO ofrece «sin apertura» ni
  volumen 0; si el motor tiene `off`, queda fuera de la página.
- Esquema `cambios.apertura = {tipo, zoom, frames, leak_speed, sfx, sfx_vol}` (se AGREGA). Aplicador → `editar.py --desde fx`.
- Prueba: render real en la copia con agresiva + otro whoosh; `leer_frames.py --local` sobre los primeros 0,5 s.

## Cuidado
- Contraste: `qa_contraste_render` sube la fuerza de la sombra si no llega al umbral; FOUNDER pide `silueta_fuerza` ≥ 1,0. Si
  Leandro baja el sombreado por debajo de lo que el gate pide: la página avisa, el aplicador lo deja declarado y el informe dice
  qué gate queda en rojo (no se esconde).
- Con presets en la pieza el subtítulo es estilo `presets` (subs.py l.142): karaoke/kbold sobre ese estilo → probar que no rompa.
- COPIA PREVIA en `_backup-motor/2026-10-11-editor-sombra-kbold/` de todo motor tocado; sin las claves nuevas, hash idéntico.
- Pruebas: página sin pantalla (driver CDP `.../59412cf0-.../scratchpad/v5/drive.mjs`), `aplicar_editor --seco`, render real en
  COPIA de R74-ad2 (se borra): sombra 50 % y 150 %, karaoke amarillo, kbold rosa; verificar con `leer_frames.py --local`.
