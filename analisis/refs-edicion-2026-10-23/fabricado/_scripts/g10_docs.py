"""g10: anota en ESPEC.md y FICHA.md de cada muestra la duración nueva (fin de frase). Idempotente (marca «## G10»)."""
from pathlib import Path
FAB = Path(__file__).resolve().parent.parent
R = {
 'CIFRA': ('4,60', '4,46', '«bajarlo» (silencio 4,22-4,50 del clip)', 'g10_cifra.py', ''),
 'ESCALA': ('6,20', '5,85', '«lengua.» (silencio 12,72-13,06 del material)', 'g10_escala.py', ''),
 'POPOUT': ('3,00', '4,08', '«y dejarla prendida» (silencio 5,46-5,60)', 'g10_popout.py', 'sub agrega «y», «dejarla», «prendida».'),
 'TARJETA': ('7,90 (fuente)', '8,84 (fuente; 7,71 s de video por el jump cut)', '«lengua.» (silencio 12,72-13,06)', 'g10_tarjeta.py', 'la 3.ª tarjeta queda hasta el final.'),
 'v01b_REPETIDA-X2': ('3,00', '3,28', '«noche,» (coma + silencio 11,18-11,52)', 'g10_x2.py', ''),
 'v01b_REPETIDA-X3': ('5,30', '7,32', '«nada.» (silencio 10,82-10,98)', 'g10_x3.py', 'sub: «no podés / hacer / nada»; no hizo falta recorte nuevo (los «NO» y la píldora salen antes de 8,2).'),
 'v01d_PLACA-MANOS': ('3,60', '4,48', '«prendida» (silencio 5,46-5,60)', 'g10_v01d.py',
   'CAPA NUEVA círculo rojo a mano alzada: ref v01 empieza 3,40 (trazo corto arriba a la derecha), se DIBUJA en 0,60 s por escalones de 0,1 s (la ref actualiza a 10 fps), '
   'sentido ANTIHORARIO (arriba hacia la izquierda, baja por la izquierda, cierra por abajo hacia la derecha), solape final de ≈37 px (óvalo abierto, espiral hacia afuera), '
   'se queda 0,57 s y sale SECO en 4,60. Bbox 172x53 px (720) = óvalo 3,2:1, color RGB(220,14,19), trazo ≈4 px (≈6 a 1080). '
   'Nuestro: alrededor de «la estás mirando» (placa fila 1), empieza 3,35 (con «la»), 0,60 s, sale 4,58; rojo (220,14,19), 5-7 px, DETRÁS de las manos (va sobre la placa).'),
 'v08a_CARTEL-DETRAS': ('2,96', '3,00', '«oído» (voz termina 8,00; silencio hasta 8,12)', 'g10_v08a.py',
   'REGLA 23-10 texto detrás de la cabeza (≤8 caracteres por renglón, 1-2 renglones, palabra que se dice, entra cuando se dice): «EL PITIDO / EN EL OÍDO» (9/10) -> «PRENDIDA» (8, dicha 5,04 = cuadro 0) / «PORQUE» (6, dicha 5,54 = u 0,41); reflow a 1 renglón «PRENDIDA PORQUE» (arriba, ya no detrás). cap tope 160 px.'),
 'v08b_CIFRAS-123': ('3,00', '3,40', '«mirando» (silencio 4,20-4,32)', 'g10_v08b.py',
   'CIFRAS rehechas: cap 27,5 % del alto (521 px, ref 340/1280 = 26,6 %), APRETADAS (huecos 93/61 px = 0,18/0,12 cap, ref 60/40 px de 340), centros a 0,59 cap, DETRÁS de la cabeza '
   '(visible «1» 100 %, «2» 47 %, «3» 92 %; ref «2» ≈60-65 %: nuestra cabeza es más alta y ancha). Se quita el tope «hueco sobre el pelo». Eventual «LA TELE PRENDIDA» pasa delante de la persona sobre el torso (y 1250).'),
 'v10c_PALABRAS-ENORMES': ('3,60', '5,80', '«selenio» (silencio 26,60-27,04)', 'g10_v10c.py', 'sub agrega «b12», «vitamina C», «y selenio».'),
 'v11a_VENTANA-GIRA': ('5,60', '6,50', '«oído» (voz termina 8,00)', 'g10_v11a.py', 'sub agrega «en el oído».'),
 'CTA_ACTUADO': ('3,20', '3,32', '«comentarios» (voz termina 19,42)', 'g10_cta.py c', 'solo +0,12 s de silencio final.'),
 'v11c_CTA-AMARILLO': ('3,00', '3,12', '«comentarios» (voz termina 19,42)', 'g10_v11c.py v11c', 'solo +0,12 s de silencio final.'),
 'DETRAS': ('3,03 (sin cambio)', '3,03', '«oído»', 'g10_detras.py',
   'REGLA 23-10: «ESCUCHAR / EL PITIDO / EN EL OÍDO» (8/9/10) -> «PITIDO» (6 caracteres, 1 renglón, ancho 88 %, fila a -0,55 anchos de cara sobre los ojos, 74 % visible); entra con «pitido» (-2 cuadros, fundido lineal 7 cuadros); el fondo oscuro sigue hasta el final.'),
}
for n, (v, nu, fin, scr, extra) in R.items():
    txt = (f"\n## G10 (23-10) · termina cuando termina de hablar\n- Duración: {v} s -> **{nu} s**; termina con {fin}. Script `_scripts/{scr}` (copia del anterior, sin tocar el resto)."
           f"{(chr(10) + '- ' + extra) if extra else ''}\n")
    for f in ('ESPEC.md', 'FICHA.md'):
        p = FAB / n / f
        if p.exists():
            s = p.read_text(encoding='utf-8')
            if '## G10 (23-10)' not in s:
                p.write_text(s.rstrip('\n') + '\n' + txt, encoding='utf-8')
print('ok')
