# Plantilla — análisis COMPLETO de un video contra su referencia (va a SUBAGENTE)

Leandro, 2026-09-23: *«los análisis completo de un video que sea hecho en subagente»*.
Medido sobre R64-c1: **~156 k tokens del subagente · 7 herramientas · 2 imágenes · 2 min 12 s ·
≈1 % de la ventana de 5 h y <1 % de la semana**. En la sesión principal (contexto >150 k) el
mismo trabajo cuesta ~10× por re-lectura. Se lanza con `Agent` (general-purpose) y se reemplaza
lo que va entre `<…>`. Lo que vuelve es SÓLO la tabla; el resultado se asienta en
`analisis/<TANDA>-BROLL-Y-ENCUADRE.md`.

---

Tarea: AUDITAR la pieza <TANDA>-<cN> contra su video de referencia, en COMPOSICIÓN + B-ROLL, y
devolver SOLO una tabla de diferencias. No edites ningún video ni ningún job. No escribas
archivos salvo temporales en tu propio directorio temporal.

Archivos (Windows, usar Bash con rutas /c/Users/...):
- Referencia: <ruta del video de referencia>
- Entregable nuestro: "/c/Users/user/Downloads/FINAL CLAUDE/<TANDA>-<cN>.mp4" (si no existe: sólo la referencia)
- Proyecto de edición: /c/Users/user/Downloads/<TANDA>/<cN>/ (edit/job.json: takes, inserts; edit/timeline.json: out0/out1)
- Plan de b-roll existente: analisis/<doc>.md, sección de la pieza (leé sólo esa sección con grep -n).
  La sección «R64 · c2» trae la tabla de COMPOSICIÓN que es el formato a replicar.

Qué medir en la REFERENCIA y en NUESTRO entregable, por separado:
1. Capas de composición: PIPs/esquinas con otra persona · marco/fondo decorativo · carteles
   quemados (posición y texto) · cuándo aparece y desaparece cada uno (en segundos).
2. B-roll: cantidad de tramos y tiempos (para el nuestro, job.json + timeline.json). Clasificar
   por CONTENIDO (distancia al plano típico del a-roll), no emparejando cortes.
3. Encuadre del talking-head · props en mano · escenas de a-roll distintas. ⛔ Props en mano: medirlos
   PRIMERO con `python scripts/verificar/objeto_en_mano.py <video>` (Gemini, 1 llamada, sin frames)
   y reportar el segundo + la FRASE donde el objeto aparece y donde lo suelta (van al prompt del
   avatar por bloque, reglas/PROMPTS-E-IMAGENES.md).

MÉTODO — el costo importa:
- Medir con Python+numpy sobre frames crudos (ffmpeg fps=4, rawvideo rgb24) y estadísticas por
  ZONA (color medio vs 1er frame, fracción de blancos para carteles).
- Imágenes: MÁXIMO 2 (hojas `select=…,scale=240:-1,tile=6x2 -vsync 0`). NO drawtext (segfault
  por fontconfig). Los tiempos salen de la medición numérica, no de la hoja.
- Rutas con «…»/unicode: copiar a temporal ASCII antes de ffmpeg.

DEVOLVÉ (en español, conciso): A) composición de la referencia (capa | dónde | cuándo | qué es)
· B) diferencias nuestro vs referencia, con el dato medido · C) b-roll: tramos de la referencia
vs inserts nuestros y cuáles del plan faltan · D) imágenes miradas y llamadas hechas. Lo que no
se pueda medir con confianza: «no confirmado».
