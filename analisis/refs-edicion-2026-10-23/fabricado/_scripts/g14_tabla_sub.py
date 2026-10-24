"""G14: MIDE (no cambia) el tamano del sub de cada muestra: px de tinta del ascendente «lhk» (GRANDE 85 / CHICO 63). Python: .venv-voz."""
from PIL import ImageFont
R = 'C:/Users/user/Downloads/EdicionClaude/'
FD, GF = R + 'fonts/', R + 'fonts-tools/gfonts/'
POPB, POPR, POPSB = GF + 'Poppins/Poppins-Bold.ttf', GF + 'Poppins/Poppins-Regular.ttf', FD + 'Poppins/Poppins-SemiBold.ttf'
CRIM, IS = FD + 'CrimsonPro/CrimsonPro[wght].ttf', FD + 'InstrumentSerif/InstrumentSerif-Regular.ttf'
INTER_G = GF + 'Inter/Inter_opsz_wght.ttf'
BEBAS = FD + 'BebasNeue/BebasNeue-Regular.ttf'
MONT = GF + 'Montserrat/Montserrat_wght.ttf'


def fnt(p, sz, axes=None):
    f = ImageFont.truetype(p, int(sz))
    if axes:
        try:
            f.set_variation_by_axes(axes)
        except Exception:
            pass
    return f


def asc(p, sz, axes=None):
    x0, y0, x1, y1 = fnt(p, 200, axes).getbbox('lhk')
    return (y1 - y0) / 200 * sz


def fit(p, txt, tw, axes=None):
    sz = 200
    for _ in range(30):
        w = fnt(p, sz, axes).getlength(txt)
        if abs(w - tw) < 2:
            break
        sz = max(8, int(round(sz * tw / w)))
    return sz


w54 = fnt(POPB, 54).getlength('títulos')
rows = [
    ('v08a_CARTEL-DETRAS (antes G14)', 'Crimson Pro 400', CRIM, [400], 66, 'karaoke en caja'),
    ('v08a_CARTEL-DETRAS (G14)', 'Crimson Pro 400', CRIM, [400], 125, 'karaoke en caja'),
    ('v08b_CIFRAS-123', 'Crimson Pro 400', CRIM, [400], 66, 'karaoke en caja'),
    ('DETRAS', 'Poppins Bold', POPB, None, int(round(54 * 163 / w54)), 'ancho «títulos» de la ref'),
    ('POPOUT', 'Poppins Bold', POPB, None, fit(POPB, 'recortado', 263), 'fit «recortado» 263 px'),
    ('CIFRA', 'Poppins Bold', POPB, None, 46, ''),
    ('ESCALA', 'Poppins Bold', POPB, None, 55, 'ref medida 55'),
    ('v01d_PLACA-MANOS', 'Inter 600', INTER_G, [14, 600], 62, ''),
    ('v01b_REPETIDA-X2', 'Inter 600', INTER_G, [14, 600], 60, 'TARJETA usa el mismo script'),
    ('v01b_REPETIDA-X3', 'Inter 600', INTER_G, [14, 600], 60, ''),
    ('v11a_VENTANA-GIRA', 'Inter 700', INTER_G, [14, 700], 63, ''),
    ('v13d_CIFRA-CORAL / v10c / v11c', 'Bebas Neue', BEBAS, None, fit(BEBAS, '2 - 3 REELS', 497), 'fit «2 - 3 REELS» 497 px (sub)'),
    ('v09d_EVENTUAL-2-TAMANOS', 'Instrument Serif', IS, None, fit(IS, 'en oferta', 270), 'fit «en oferta» 270 px'),
    ('CTA_ACTUADO', 'Poppins Regular', POPR, None, max(s for s in range(20, 90) if fnt(POPR, s).getlength('and I will go ahead') <= 390), 'fit «and I will go ahead» 390 px'),
    ('BYN', 'Instrument Serif', IS, None, fit(IS, 'un viral', 180), 'fit «un viral» 180 px'),
    ('PLACA_LLENA (sub)', 'Poppins SemiBold', POPSB, None, fit(POPSB, 'la gente', 240), 'fit «la gente» 240 px'),
    ('CAPITULO (rotulo «estas tres»)', 'Inter 800', INTER_G, [14, 800], fit(INTER_G, 'estas tres', 330, [14, 800]), 'rotulo, no sub'),
]
print('| muestra | tipografia | fs | asc lhk px | clase |')
for n, fam, p, ax, sz, nota in rows:
    a = asc(p, sz, ax)
    cl = 'GRANDE' if abs(a - 85) <= 4 else 'CHICO' if abs(a - 63) <= 4 else ('mas grande que 85' if a > 89 else 'entre 63 y 85' if a > 67 else 'mas chico que 63')
    print('| %s | %s | %d | %.0f | %s %s |' % (n, fam, sz, a, cl, ('(' + nota + ')') if nota else ''))
