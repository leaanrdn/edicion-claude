# -*- coding: utf-8 -*-
"""armar_catalogo_22.py — reordena el catálogo visual al orden de RECURSOS-EDICION.md (22-10).
Lee los 3 manifiestos viejos (_CATALOGO-RECURSOS/_viejo-2026-10-13/), escribe
  _CATALOGO-RECURSOS/catalogo-22-10.json  (manifiesto)  y  analisis/_pdf-recursos-edicion.json (informe).
Luego:  python scripts/pdf/pdf_catalogo.py analisis/_pdf-recursos-edicion.json _CATALOGO-RECURSOS RECURSOS-EDICION-VISUAL.pdf
"""
import json, re
from pathlib import Path

D = Path(r"C:\Users\user\Downloads")
BASE = D / "_CATALOGO-RECURSOS"
VIEJO = BASE / "_viejo-2026-10-13"
old = {}
for f in ("texto", "movimiento", "composicion"):
    for it in json.loads((VIEJO / f"{f}.json").read_text(encoding="utf-8")):
        n = int(re.match(r"\s*(\d+)", it["seccion"]).group(1))
        old[(n, it["nombre"])] = it

SEC = {
 1: "1 · A1 · Subtítulo: animación (UNA por video)",
 2: "2 · A2 · Subtítulo: letra (varía por video)",
 3: "3 · A3 · Subtítulo: tamaño y retoques",
 4: "4 · B1 · Cartel: tamaño según los caracteres",
 5: "5 · B2 · Cartel: tipos",
 6: "6 · C · Texto eventual (énfasis puntual, sin caja)",
 7: "7 · D · Espacios: dónde va cada cosa",
 8: "8 · E · Cómo entra y sale el texto",
 9: "9 · F · Placas animadas",
 10: "10 · G · Insert",
 11: "11 · H · Elementos",
 12: "12 · I · Cuadro: apertura, transición, zoom",
 13: "13 · J · Formatos",
 14: "14 · Sonido (no visual)",
 15: "15 · K · No existe todavía",
}
out = []


def tomar(nsec, viejo, nombre=None, texto=None, sec_old=None, verificado=None):
    it = dict(old[(sec_old, viejo)])
    it["seccion"] = SEC[nsec]
    if nombre: it["nombre"] = nombre
    if texto: it["texto"] = texto
    if verificado: it["verificado"] = verificado
    out.append(it)


def nuevo(nsec, nombre, texto, img=None, fuente="catálogo 22-10", tipo="frame"):
    out.append({"seccion": SEC[nsec], "nombre": nombre, "texto": texto, "img": img, "tipo": tipo,
                "fuente": fuente, "verificado": "sí" if img else "sin muestra"})


# A1 animación
nuevo(1, "APERTURA", "La frase entra con apertura: sube, pop, fundido…")
tomar(1, "KARAOKE", sec_old=1, texto="La frase entera; la palabra que se dice se pinta de amarillo. No va en FOUNDER.")
tomar(1, "MANDARINA", sec_old=1, nombre="KARAOKE-mandarina", texto="Igual, con la palabra en naranja. No va en FOUNDER.")
for c in ("rojo", "naranja", "rosa", "azul", "amarillo", "verde"):
    tomar(1, f"KBOLD-{c}", sec_old=1, nombre=f"K-BOLD {c}", texto=f"Caja de color {c} detrás de la palabra que se dice. No va en FOUNDER.")
tomar(1, "KBOLD-pop", sec_old=1, nombre="K-BOLD pop", texto="La caja crece de golpe al decir la palabra.")
tomar(1, "REVELA", sec_old=1, texto="Las palabras aparecen cuando se dicen, con un fundido corto.")
nuevo(1, "REVELA SECO", "Igual que REVELA, pero cada palabra entra de golpe, sin fundido.")
tomar(1, "PALABRA", sec_old=1, texto="Una palabra a la vez, exacta; nunca se saltea una corta.")
nuevo(1, "POP", "Una palabra a la vez que entra con pop.")
# A2 letras
for k, n in (("MONTSERRAT", "MONTSERRAT"), ("APRETADA", "APRETADA"), ("POPPINS", "POPPINS"), ("INTER", "INTER"),
             ("ROBOTO", "ROBOTO"), ("REDHAT", "REDHAT")):
    tomar(2, k, sec_old=3, nombre=n, texto={"MONTSERRAT": "La de siempre: sans redonda.", "APRETADA": "Montserrat ExtraBold con 5 % menos de espacio entre letras.", "POPPINS": "Sans geométrica.", "INTER": "Sans limpia.", "ROBOTO": "Sans neutra.", "REDHAT": "Sans de la marca Mentra."}[k])
for k, t in (("GOTHAM", "Sans geométrica fuerte."), ("HELVETICA", "Sans clásica.")):
    nuevo(2, k, t, f"img/tipografias/{k}.jpg", "fonts/ · tarjeta de tarjetas_fuentes.py", "tira")
tomar(2, "ANTON", sec_old=3, texto="Condensada alta; sólo MAYÚS.")
tomar(2, "BEBAS", sec_old=3, texto="Condensada; sólo MAYÚS.")
tomar(2, "FJALLA (descartada)", sec_old=3, nombre="FJALLA", texto="Condensada.")
tomar(2, "PASSION ONE (descartada)", sec_old=3, nombre="PASSION", texto="Display redonda.")
tomar(2, "SERIF", sec_old=3, texto="Serif cursiva: 2.º renglón o acento.")
tomar(2, "CRIMSON (dormida)", sec_old=3, nombre="CRIMSON", texto="Serif de libro.")
tomar(2, "MONO", sec_old=3, texto="Monoespaciada (Roboto Mono / IBM Plex Mono).")
# A3 tamaño y retoques
tomar(3, "TAMAÑO", sec_old=2, nombre="SUB CHICO · SUB GRANDE", texto="Dos estándares por altura de letra: GRANDE ≈ 85 px (default) · CHICO ≈ 63 px. Uno por video; lo decide la receta.")
tomar(3, "DORADO", sec_old=2); tomar(3, "SOMBRA", sec_old=2); tomar(3, "ALTURA", sec_old=2); tomar(3, "MAYÚS", sec_old=2)
nuevo(3, "INTERLETRADO", "Espacio entre letras (0 = normal).")
# B1
nuevo(4, "TAMAÑO POR CARACTERES", "El renglón más largo ocupa el 75 % del ancho (810 px) y fija el tamaño. Máx. 15 caracteres por renglón y 3 renglones; si no entra, se reescribe más corto. Alturas medidas con Montserrat ExtraBold.",
      "img/nuevos/cartel-por-caracteres.png", "generada con imagenes_catalogo_22.py (PIL, medida)")
# B2
for k in ("NEGRA", "BLANCA", "AMARILLA", "ALERTA", "ROJA", "VERDE", "LAVANDA", "INVERTIDA"):
    tomar(5, k, sec_old=4)
nuevo(5, "SOMBRA (sin caja)", "Blanca con sombra negra difusa. El más común en las referencias.")
tomar(5, "CONTORNO", sec_old=4); tomar(5, "MAYÚSCULA", sec_old=4)
nuevo(5, "RENGLÓN", "Un renglón por vez, entra con pop o sube.")
tomar(5, "BAJADA", sec_old=4, texto="Un renglón chico debajo del cartel (variante).")
nuevo(5, "DOS LETRAS · COLOR · FLECHA", "Variantes: MAYÚS sans + 2.º renglón en serif cursiva · una palabra en el color de acento · «DÍA 1 → DÍA 30».")
# C eventual
for k in ("PREGUNTA", "REPITEN", "KEYWORD", "ATRIBUTO", "FANTASMA", "CIFRA", "ESCALONADO", "ITEMS", "ESCALERA", "CORO", "APILADA", "DETRÁS"):
    tomar(6, k, sec_old=5)
tomar(6, "LUMINA", sec_old=1); tomar(6, "HOOKPOP", sec_old=1, texto="Palabras del hook que aparecen creciendo (pop). Máx. 2 tramos.")
# D espacios
nuevo(7, "ESQUEMA DEL CUADRO", "ARRIBA: el cartel al centro del hueco. CABEZA: nada encima. ABAJO: sub e insert pegados (≈35 px). Nunca un hueco grande en el medio (mal: insert al fondo, a ~400 px del mentón).",
      "img/nuevos/espacios.png", "generada con imagenes_catalogo_22.py")
# E movimiento
for k in ("CORTE", "FUNDIDO", "SUBE", "BAJA", "POP", "DERECHA", "IZQUIERDA", "CORTINA", "DESENFOQUE", "REBOTE", "GIRO", "RESPIRA", "TIPEO", "MARCADOR"):
    tomar(8, k, sec_old=7)
# F placas
for k in ("CONTADOR", "COMPARA", "OFERTA", "TIEMPO", "TÍTULO", "PRODUCTO", "BARRAS", "CONTEO", "AZUL", "DESENFOCADO"):
    tomar(9, k, sec_old=6)
# G insert
for k in ("FULL", "SPLIT", "VENTANA", "FLOTANTE", "PIP"):
    tomar(10, k, sec_old=11)
tomar(10, "VERDE", sec_old=11, nombre="CROMA")
for k in ("ROTATIVO", "MARCO", "REDONDO", "CASCADA", "TEMARIO", "BUSCADOR", "SUBLINGUAL", "PREFIJO", "ENDCARD", "REHOOK"):
    tomar(10, k, sec_old=11)
for k, nn in (("CORTE", "ENTRA CORTE (default)"), ("LUZ", "ENTRA LUZ"), ("WHIP", "ENTRA WHIP"), ("ASIENTA", "ENTRA ASIENTA"),
              ("CORTINA", "ENTRA CORTINA"), ("POP", "ENTRA POP"), ("GOLPE", "ENTRA GOLPE")):
    tomar(10, k, sec_old=13, nombre=nn)
# H elementos
for k in ("COMENTARIO", "CARDS", "RESEÑA", "STICKER", "CHAT", "DÍA", "SEMANA", "FLECHA", "LOGO / TÍTULOS"):
    tomar(11, k, sec_old=12)
# I cuadro
for k in ("AGRESIVA", "SUAVE", "SIN"):
    tomar(12, k, sec_old=8, nombre=f"APERTURA {k}")
tomar(12, "CORTE", sec_old=9, nombre="TRANSICIÓN CORTE (default)")
tomar(12, "WHIP", sec_old=9, nombre="TRANSICIÓN WHIP")
tomar(12, "GOLPE", sec_old=9, nombre="TRANSICIÓN GOLPE")
tomar(12, "LUZ", sec_old=9, nombre="TRANSICIÓN LUZ (no se usa)", texto="Sólo por excepción (salto de plano imposible de recortar).")
for k in ("PROGRESIVO", "UNZOOM", "PUNCH", "MANTENER", "REENCUADRE", "ESCALONES", "PUSH"):
    tomar(12, k, sec_old=10, nombre=f"ZOOM {k}")
# J formatos
for k in ("TALKING", "DUALCAST", "COMENTARIO", "AUTORIDAD", "DOCTOR", "ANIMADO", "CREMA", "UNBOXING", "DIVIDIDA", "PIZARRA", "FACELESS",
          "MUDO", "CHECKLIST", "TIERLIST", "VOXPOP", "EGC", "VO", "FOUNDER", "DINÁMICO", "ROBLES", "MARCO", "ENUMERATIVO"):
    tomar(13, k, sec_old=14)

(BASE / "catalogo-22-10.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

founder = {"APERTURA": "sí", "KARAOKE": "no", "KARAOKE-mandarina": "no", "REVELA": "sí", "REVELA SECO": "sí", "PALABRA": "sí", "POP": "sí"}
inf = json.loads((VIEJO / "informe.json").read_text(encoding="utf-8"))
cfg = {
 "titulo": "Recursos de edición", "subtitulo": "Catálogo 22-10: orden A–K, con un cuadro real de cada recurso",
 "meta": "22-10-2026 · fuente: RECURSOS-EDICION.md",
 "out": str(D / "RECURSOS-EDICION-VISUAL.pdf"),
 "aviso": "<b>Cómo pedirlo:</b> CLASE + NOMBRE (+ dónde). Ej.: «subtítulo K-BOLD verde en todo el ad1» · «cartel NEGRA en el hook» · «zoom PUNCH en «tres causas»». Lo que no aclares sale con el ESTÁNDAR. "
          "<b>Tres clases de texto:</b> SUBTÍTULO = lo que se dice, un solo estilo en todo el video · CARTEL = fijo, no sigue la voz · TEXTO EVENTUAL = énfasis puntual, nunca con caja.",
 "secciones": [],
}
for n, t in SEC.items():
    filas = []
    if n == 1:
        filas = [[k, "", "FOUNDER: " + v] for k, v in founder.items()]
    s = {"tipo": "tabla", "titulo": t, "negrita_col": 0, "header": ["NOMBRE", "qué es", "estado"], "anchos": [32, 114, 28], "filas": filas}
    if n == 14:
        s["filas"] = [["WHOOSH · DING · CLICK", "Efectos cortos (sfx_presets.py).", ""], ["AMBIENTE", "Sonido propio del b-roll.", ""],
                      ["PAUSA", "Silencio marcado con un efecto.", ""], ["CAMA", "Capa continua de sonido de fondo.", ""],
                      ["MÚSICA", "Catálogo en MUSIC/_CATALOGO.md.", ""]]
    if n == 15:
        s["filas"] = [["GLITCH · KENBURNS · SLIDE · RISER · CHIP", "No existen todavía. Se piden como «armar X» (KENBURNS y SLIDE son para b-roll).", ""]]
    if n == 3:
        s["nota"] = "Con otra tipografía el tamaño se ajusta para mantener la misma altura de letra."
    if n == 4:
        s["nota"] = "Siempre centrado; para esquivar algo sólo se mueve en altura. Nunca se achica la letra."
    cfg["secciones"].append(s)
p = Path(r"C:\Users\user\Downloads\EdicionClaude\analisis\_pdf-recursos-edicion.json")
p.write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK", len(out), "filas")
