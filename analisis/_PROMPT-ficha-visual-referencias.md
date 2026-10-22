# PROMPT — ficha VISUAL de los videos de referencia de una tanda (subagente)

> Uso (2026-09-26, R66/R67): **un subagente `general-purpose` con `model: sonnet` por tanda**, en
> background y en paralelo si hay dos. Con hojas de contacto costaba ~115 k tokens y ~4 min por tanda
> de 7 videos (medido R66/R67). ⛔ 30-09: pasa a herramientas Gemini que devuelven TEXTO (método,
> paso 2) — sin medir todavía; medirlo en la próxima tanda y anotarlo acá.
> Es la versión CORTA; el análisis completo de UN video (plano a plano) es
> `analisis/_PROMPT-analisis-referencia.md`.
> Reemplazar `<TANDA>`, `<LISTA>` y `<GUION_CLIENTE>` y pegar tal cual.

---

Tarea: ficha VISUAL breve de los videos de referencia de anuncios (Mentra Labs, tinnitus) para
escribir después los prompts de imagen de una réplica. Windows, PowerShell/Bash, ffmpeg y ffprobe
disponibles. Working dir: C:\Users\user\Downloads\EdicionClaude.

Videos: C:\Users\user\Downloads\<TANDA>\_referencias\ → <LISTA>
Guión del cliente (qué dice cada uno): C:\Users\user\Downloads\<TANDA>\_referencias\<GUION_CLIENTE>

Método (barato, no te excedas) — ⛔ **los frames NO se miran con Read** (Leandro 27-09: «utiliza las
transcripciones solamente»); lo visual lo contesta Gemini y vuelve TEXTO (`PYTHONUTF8=1`):
1. ffprobe duración. Cortes con `ffmpeg -i X -vf "select='gt(scene,0.3)',showinfo" -f null -` (sólo tiempos).
2. Si existe `C:\Users\user\Downloads\<TANDA>\_referencias\_PREFLIGHT.md` (lo deja
   `scripts/verificar/preflight_referencias.py`), LEELO y no vuelvas a correr nada de esto. Si no
   existe, corré `python scripts/verificar/preflight_referencias.py C:\Users\user\Downloads\<TANDA>`, que hace,
   por video (cada uno = 1 llamada Gemini con el video entero):
   - `python scripts/verificar/planos_referencia.py <ref>` → plano a plano: quién, ¿HABLA (boca en
     sincronía) o es VO?, selfie / selfie espejo / filmado por otro / 3D / producto, mira a cámara,
     texto quemado. ⛔ **«Mira a cámara» ≠ habla** (R67-c1 y R68-c2 salieron a-roll con lipsync siendo VO).
   - `python scripts/verificar/objeto_en_mano.py <ref>` → qué tiene en la mano el que habla y desde cuándo.
   - `python scripts/verificar/inserts_referencia.py <ref> --broll` → todo lo que NO es a-roll: foto
     o video, recuadro (INSERT) o pantalla completa (B-ROLL), persona, competidor.
   Si Gemini agota la cuota (3.5-flash: 20/día) → `--modelo gemini-3.8-flash`. Hoja de contacto con
   Read SÓLO si una pregunta crítica quedó sin respuesta, y se dice cuál.
3. NO transcribas audio (el texto está en el guión del cliente).

⭐ **Cada conclusión de formato se sostiene con las SEÑALES que la dan, no con una sola.** Las cuatro
fuentes son independientes: NÚMEROS (duración, cortes por minuto) · VOZ (el guión: quién habla, ¿es
continua?) · FRAMES (quién está, dónde, boca abierta o cerrada, texto en pantalla) · DETECTORES (si los
usás). Escribí junto a cada conclusión qué señales coinciden. Si se contradicen, decí «dudoso» y por qué.
- **a-roll vs b-roll:** a-roll = alguien habla EN CUADRO. Talking-head corta poco (0-1 cortes cada 10 s);
  VO sobre b-roll corta cada 1-3 s. Si la voz es de hombre y en cuadro sólo hay una mujer, la voz es de afuera.
- **mismo personaje en distintos lugares:** misma cara/pelo/edad + cambia fondo o ropa + la voz marca
  el salto («Día 7»). La cara sola no alcanza (la IA hace caras parecidas).
- **PIP / pantalla partida:** ⛔ el detector de caras miente acá. PIP = persona que ocupa <55 % del alto,
  fija en una esquina mientras el fondo cambia.
- **tipografía:** describí forma (mayúsculas, negrita, serif o no, caja o borde, posición, color). ¿Karaoke?
  dos frames a 0,2 s con la misma frase: si cambia qué palabra está resaltada, es karaoke. El nombre
  exacto de la fuente es una HIPÓTESIS, no un dato.
- **límite del muestreo:** 12 frames en 2 min dejan huecos de 10 s: si no viste algo, decí «no en lo muestreado».

Para cada video (conciso, español rioplatense):
- duración · nº de planos · formato (talking-head / dos en cuadro / uno en cuadro + voz de afuera /
  faceless con VO / PIP / slideshow de placas) **+ las señales que lo sostienen**.
- AVATAR(es): sexo, edad aparente, rasgos, ropa, pose, si mira a cámara; quién habla. ⛔ El sexo y la
  edad que pongas acá son los del prompt (R68-c1: la ref. era mujer y se propuso hombre «por variedad»).
- CAMPOS OBLIGATORIOS (una línea cada uno, aunque sea «no»): **¿HABLA en cuadro o VO?** ·
  **¿objeto en la mano? (desde/hasta qué frase)** · **¿insert (recuadro) o es fondo?** — lo
  superpuesto NO va al prompt-avatar · **¿selfie en espejo?** · **¿cambia de fondo/lugar la misma
  persona?** (dónde se reubica y 1-3 elementos del fondo).
- ⛔ POR CADA PLANO CON PERSONA (Leandro 01-10; salen del `_PREFLIGHT.md`, una línea por plano):
  **mira a cámara sí/no · postura (sentado / de pie / acostado) · frente a qué (escritorio, mesa, mesada,
  nada) · orientación (de frente / de perfil / de espaldas — ⛔ si es DIAGONAL escribí sólo «persona no mira a
  cámara») · ÁNIMO (1-2 palabras) · TONO de la imagen (cálido/frío/apagado/b-n + la luz)**.
- ⛔ PLANOS PARECIDOS (misma persona/lugar/acción): no los des por iguales. Corré
  `python scripts/verificar/diferencia_planos.py <ref.mp4> <desde-hasta> <desde-hasta>` y escribí en cada uno
  lo que tiene y el otro no; si contesta que es el MISMO plano, decilo («una imagen, dos usos»).
- ⛔ ENDCARD (Leandro 01-10): corré `python scripts/verificar/endcard_referencia.py <ref.mp4>` y copiá el
  ESTILO (placa de diseño gráfico / foto / render), el fondo, dónde está el producto y CADA texto con su
  posición y color. «Endcard» a secas no alcanza: R68-c2 salió como foto realista y sin texto.
- LUGAR y luz (día/noche, interior), PROPS clave, lámina/pizarra detrás y qué rótulos se leen.
- ENCUADRE: distancia, altura de cámara, selfie o filmada por otro.
- B-ROLL / inserts: tipos (3D, producto, acting, selfie, placas, motion) y cuándo; recuadro o pantalla completa.
- TEXTO EN PANTALLA / subtítulos.
- CHOQUES con la casa: NOCHE o CALLE · producto de la COMPETENCIA en cuadro (marca, envase, gesto) ·
  gotas cayendo / lengua afuera · duración muy distinta de lo que cubre el guión del cliente.
Slideshow: placas en orden, qué se ve en cada una, duración.

Salida: C:\Users\user\Downloads\EdicionClaude\analisis\composicion\<TANDA>-referencias.md (un `## <video>`
por video, máx. ~25 líneas c/u). Respondé con 5-8 líneas de resumen y la ruta. No edites otro archivo.
