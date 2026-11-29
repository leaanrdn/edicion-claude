# FICHA de tanda: la entrada única de Cola Flow (DISEÑO, 0.7.2.35 H)

> Leandro, 23-11 («Cola Flow AUTÓNOMA», `Downloads/FORMATOS-13-2026-11-22/COLA-FLOW-AUTONOMA.md`): «Claude sólo hace al principio los guiones, los prompts de los crudos y el plan de edición, en una FICHA; Cola Flow entiende cada paso y lo hace de principio a fin».
> **Estado: sólo diseño.** Falta el compilador `scripts/flow/ficha_a_cola.py`.
> Base medida: `Downloads/FORMATOS-13-2026-11-22/_flow/cola.json`. Tiene 121 ítems (54 `imagen` y 67 `video_aroll` omni «Ingredientes») y la armó Claude a mano.

## Por qué
Hoy la tanda está repartida en cuatro lugares:
- `cola.json`, con 23 campos por ítem; muchos se repiten (`titulo`, `etiqueta`, `ren`) y otros quedan en `None`;
- los docs de producción;
- el `_PLAN-EDICION.md`;
- las órdenes sueltas al puente.

La ficha junta todo **por pieza**, con sólo lo que decide Claude. Lo demás sale de reglas fijas del compilador: ids, destinos, `depende_de` y el orden imagen → su video.

## Dónde vive
`Downloads/<TANDA>/FICHA-TANDA.md`, con un solo bloque ```` ```ficha ```` en YAML.
- `ficha_a_cola.py <TANDA>` lo valida y escribe `_flow/cola.json`. Ese es el mismo formato que ya consume `cargar_cola`, así que la extensión no cambia.
- `_flow/cola.json` pasa a ser un **derivado**: no se edita a mano.

## Formato

```ficha
tanda: FORMATOS-13-2026-11-22
resolucion: 1080p          # la bajada de video. Estándar 1080p «Reescalado» (29-11, pisa el 720p del 26-11); nunca 4K.
                           # La resolución de GENERACIÓN es cfg.resolucionMinima y no va acá.
modelo: omni               # ejemplo de FORMATOS-13 (pedido momentáneo); ESTÁNDAR = veo-lite (Veo 3.1 - Lite [Lower Priority], 24-11)
copias: 1                  # modelo que cobra (omni) = ×1 · veo-lite: a-roll ×3, b-roll ×2 (29-11, FLOW-RAPIDO §5) salvo que la ficha diga otra cosa
piezas:
  p01:
    carpeta: p01-oculia-doctor-split          # destino = Downloads/<tanda>/<carpeta>/flow/
    formato: split doctor                      # informativo (matriz de variedad)
    imagenes:
      - id: img-prod                           # id final = p01-img-prod
        ren: F13 p01 PRODUCTO                  # nombre en Flow (lo que busca la grilla y la re-subida)
        prompt: "PACKSHOT LIMPIO del producto…"
        adjuntos: []                           # archivos de Downloads/AVATARS, de _entre-cuentas o de la tanda
      - id: img-doc
        ren: F13 p01 MADRE doctor
        prompt: "…"
      - id: img-doc-prod
        ren: F13 p01 doctor con producto
        deriva_de: img-doc                     # → derivada_de: p01-img-doc (madre → derivada)
        adjuntos: [img-prod]                   # un id de la ficha = esa imagen elegida (en Flow o su copia en _flow/elegidas/)
        prompt: "Usá la imagen adjunta del doctor…"
    clips:
      - id: a1                                 # id final = p01-a1
        tipo: aroll                            # aroll | broll
        imagen: img-doc                        # → depende_de + iniciar/ingredientes (el ren de esa imagen)
        modo: Ingredientes                     # Ingredientes | Fotogramas
        modelo: omni                           # pisa el de la tanda
        dur: 9                                 # segundos
        copias: 1
        guion: "Si últimamente ves todo como detrás de un vidrio empañado…"   # lo que dice (verbatim)
        prompt: "[UGC, MALE, 43, ARGENTINIAN.] Escena: …"
        fonemas: 120                           # lo mide el compilador (fonemas.ESTANDAR); la ficha no lo escribe
    edicion:                                   # plan de edición (paso 14): lo lee el EDITOR, no Cola Flow
      ficha: guiones/H<NN>/p01/_FICHA.md       # o el bloque de DECISIONES con los números
      orden: [a1, a2, a3]                      # orden de los clips en el timeline
      notas: "split doctor arriba / producto abajo…"
```

## Del campo de la ficha al campo de `cola.json`

| ficha | cola.json | regla del compilador |
|---|---|---|
| `p01` + `imagenes[].id` | `id` = `p01-<id>` · `pieza` = `p01` | único en la tanda |
| `carpeta` | `carpeta` · `destino` = `Downloads/<tanda>/<carpeta>/flow/<id>.<png\|mp4>` | |
| `imagenes[].ren` | `ren` = `titulo` = `etiqueta` | se escribe UNA vez y no los 3 |
| `deriva_de` | `derivada_de` = `p01-<madre>` | la madre va antes en la cola |
| `adjuntos` (id de la ficha) | `adjuntos` = el `ren` de esa imagen | con esto la re-subida de B la encuentra en `_flow/elegidas/` |
| `clips[].tipo` | `tipo` = `video_aroll` / `video_broll` | |
| `clips[].imagen` | `depende_de` = [`p01-<imagen>`] · `iniciar` / `ingredientes` = su `ren` | el video nunca sale con una dependencia salteada o vieja (paso 8) |
| `modelo`, `dur`, `copias`, `modo` | mismos nombres (`dur` como «9 s») | por defecto los de la tanda |
| `guion` | `guion` | `fonemas` se calcula |
| `resolucion` | `bajarVideos: true` + el chequeo de `rebajar-1080` | |
| `edicion` | (no va a la cola) | lo lee el aviso PIEZA COMPLETA (I) |

## Lo que la ficha habilita
- **I / paso 14.**
  - Cuando todos los clips de una pieza están bajados en 1080 en su destino, el puente anota `PIEZA COMPLETA pNN · <carpeta>` en `_flow/piezas_completas.jsonl` (`autonomia_flow.py`).
  - La vigía de Claude lee ese renglón y `edicion` de la ficha, y lanza el `editor` de esa pieza. Cola Flow no edita.
- **F.** `regenerar p05` rehace las imágenes de la pieza (madre → derivada) y después sus videos. Sale directo de la ficha.
- **B.** Cada imagen elegida deja su copia en `_flow/elegidas/<id>.png`. Un `adjuntos` o un `imagen` que no está en la grilla se re-sube de ahí.

## Validaciones del compilador (rojo = no escribe `cola.json`)
- Un id repetido.
- Una `deriva_de`, `imagen` o `adjunto` que no existe.
- Un ciclo.
- Un clip sin `prompt`.
- Un `modelo` fuera de `omni` y `veo-lite`.
- Fonemas fuera de 112-119 en un bloque de 8 s. El omni de 10 s sigue su propia regla, `BLOQUES-Y-GENERACION`.
- Un adjunto de archivo fuera de la lista blanca del puente (`ruta_subible`).

## Pendiente (no se hizo en 0.7.2.35)
- `scripts/flow/ficha_a_cola.py` y su test: armar la ficha desde el `cola.json` de FORMATOS-13 y comparar ida y vuelta ítem por ítem.
- La vigía de Claude que escucha `_flow/piezas_completas.jsonl` y lanza el editor. Leandro dijo «a confirmar».
