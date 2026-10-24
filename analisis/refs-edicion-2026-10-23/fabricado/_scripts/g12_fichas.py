"""g12: agrega la seccion «G12» a cada FICHA.md tocada (y corrige el par.json de v08a). Uso: python g12_fichas.py"""
import json
from pathlib import Path
FAB = Path('C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado')
FIN = 'Fin en ORACIÓN (Whisper medium sobre nuestro.mp4): termina en «{}»'
N = {
 'POPOUT': FIN.format('...el pitido en el oído') + ' (8,10 s del clip A). Antes cortaba en «y dejarla prendida» (la oración seguía). 4,08 -> 6,60 s; sub palabra a palabra extendido con los onsets medidos. Script `g12_popout.py`. Sin freeze en el recorte de la cara.',
 'v01d_PLACA-MANOS': FIN.format('...el pitido en el oído') + '. 4,48 -> 7,00 s; la placa sale SECA a los 2,9 s de vida (como la ref: 2,10-5,0), el sub sigue. Script `g12_v01d.py`.',
 'v08b_CIFRAS-123': FIN.format('...el pitido en el oído') + '. 3,40 -> 7,20 s; las cifras + el eventual viven ~3 s y salen SECOS en 4,40; sub karaoke extendido. Script `g12_v08b.py`.',
 'v01b_REPETIDA-X2': FIN.format('...y 15 gotas a la noche debajo de la lengua') + ' (12,88 de D). Antes en «a la noche». 3,28 -> 4,95 s; sub +«debajo / de la / lengua». Script `g12_x2.py`.',
 'v01b_REPETIDA-X3': 'Termina en «...no podés hacer nada» (fin de oración, verificado). «NO» a >= 30 px de los bordes (antes 6 px: el derecho quedaba cortado): POS x = 1048 - ancho / 32, #3 y=830. Visibilidad del #3 detrás de la persona 0,59 (piso bajado de 0,60 a 0,55 por el margen). Script `g12_x3.py`.',
 'DETRAS': 'Corte de alejamiento + oscurecido + título «PITIDO» llegan JUNTOS en el cuadro de «pitido» -2 cuadros (onset por energía; antes el corte caía en «escuchar», 0,5 s antes). Fin en «oído» (oración). Script `g12_detras.py`; par palabra = pitido.',
 'v08a_CARTEL-DETRAS': 'Título = palabra CLAVE «ESCUCHAR» (8 car., 1 renglón) que entra cuando se dice (onset 6,56 -2 cuadros) y la cabeza tapa <= 1/3 de abajo (visible medio 0,88, mín 0,84). Antes «PRENDIDA / PORQUE» (pobre). Fin en «oído». Script `g12_v08a.py`.',
 'v13a_HOOK-DETRAS': '3.er renglón «EN EL OÍDO?» del MISMO tamaño que «POR EL PITIDO» (Anton 107 px, 43 % del ancho) y la cabeza (pelo y=279) cubre sólo el tercio de abajo; la pila se achicó a escala 0,80 para que el tope entre (>= 24 px). Legibilidad blanca mín 0,70 / media 0,89. Ref nueva termina en 5,64. Script `g12_v13a.py`.',
 'PLACA_LLENA': 'Tabla SÓLO con las celdas usadas: 3 col x (encabezado + 1 fila), caja 806 x 288 px (<= 810 = 75 %), Poppins Medium 54 px («l» 40 px = piso de la casa), 2 renglones por celda, nada se sale; fondo blanco, texto neutro, 1 acento (celeste del sub). Celdas resumidas para que entren: «2 semanas / 1 mes / 3 meses» · «mejor descanso / menos molestia / menos zumbido». Sin «.» final en el sub. Llenado al ritmo de la voz igual. Script `g12_placas.py`.',
 'CAPITULO': 'Sub sin «.» («zumbido», «son 3 meses»). Blanco de la placa: el mp4 salía (251,253,250) verdoso por BT.601 sin etiquetar; ahora BT.709 etiquetado -> (253,255,255) al decodificar (ref 255,255,255). Script `g12_placas.py CAPITULO`.',
 'ESCALA': 'Sin «,» ni «.» en «fácil», «noche», «lengua». Fin en «lengua» (oración). Script `g12_escala.py`.',
 'TARJETA': 'Sin «,» ni «.» en «Adentro», «fácil», «noche». Fin en «...debajo de la lengua» (oración). Script `g12_tarjeta.py`.',
 'BYN': 'Sub sin «.» final («algo distinto»); comillas de la cita se mantienen (están en la ref). Script `g12_byn.py`.',
 'CHIPS': 'Sub «oído» sin coma. Script `g12_g3.py CHIPS`.',
 'CONSTELACION': 'Sub sin comas ni «:» («con 7 activos», «melisa ginkgo biloba», «B6 B9 B12»). Script `g12_g3.py CONSTELACION`.',
 'CTA_ACTUADO': 'Sub «y no te lo digo yo» sin coma. Script `g12_cta.py c`.',
 'v13d_CIFRA-CORAL': 'Sub «NO» sin coma. Fin en «no es mágico» (oración). Script `g12_v13d.py v13d`.',
 'v09d_EVENTUAL-2-TAMANOS': 'Terminaba en «...siete activos:» (colon, la lista seguía). Ahora hasta «selenio» (26,74 de C): 3,00 -> 7,70 s, sub con cada activo. Script `g12_v09d.py`.',
}
for n, t in N.items():
    p = FAB / n / 'FICHA.md'
    s = p.read_text(encoding='utf-8') if p.exists() else ''
    if '## G12' in s:
        continue
    p.write_text(s.rstrip() + '\n\n## G12 (23-10) · fin de ORACIÓN + revisión del coordinador\n- ' + t + '\n', encoding='utf-8')
    print('ficha', n)
# par.json de v08a (estaba en cp1252)
p = FAB / 'v08a_CARTEL-DETRAS' / 'par.json'
d = json.loads(p.read_bytes().decode('cp1252'))
d.update({'palabra': 'escuchar', 't_palabra_nuestro': 1.54})
p.write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8')
