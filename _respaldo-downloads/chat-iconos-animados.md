# Chat — Iconos animados para video (HyperFrames / Remotion)

**Fecha:** 30 de agosto de 2026
**Deliverables generados:** `SKILL.md`, `scripts/render_icon.py`, `icons/check.py`, `icons/cruz.py`, `icons/contador.py`

---

## Turno 1

**Teofilo:**
> claude code es bastante malo para crear iconos animados para videos. quiero que busques recursos full gratuitos y utilizables. también luego, crea un documento .md para que lo conviertas en un absoluto profesional de crear iconos animados para videos.

**Claude:**

### Diagnóstico

El problema no es que Claude Code dibuje mal. Son tres cosas de proceso:

1. **Escribe la animación y nunca la ve.** Genera CSS keyframes o SMIL, no renderiza, no mira nada, y entrega algo que en la timeline aparece tieso o corrido.
2. **Entrega el formato equivocado.** Un SVG animado o un Lottie JSON no se arrastran a un editor de video; hace falta un archivo con canal alfa.
3. **Genera desde cero cuando no hace falta.** El 70% de los iconos de un ad (check, cruz, flecha, reloj) ya existen gratis y mejor animados.

### Hallazgo de licencias

**No sirven para un ad pago:** Lordicon, Flaticon animated, Icons8 animated, Storyset. Son los primeros resultados de Google y se sienten gratis, pero su tier gratuito exige un crédito visible donde corre el icono. En un ad de Meta eso significa meter "Animated icons by Lordicon.com" en la pieza o en la landing.

**Limpios, comerciales, sin atribución:**

| Fuente | Qué tiene | Licencia |
|---|---|---|
| LottieFiles (filtro `Free`) | Lo más amplio | Lottie Simple License |
| useAnimations | ~90 micro-iconos, SVG + Lottie | MIT |
| Lottieflow (Finsweet) | Loaders, menús, estados de éxito | Sin atribución (pide cuenta) |
| Loading.io | Generador de loaders a color exacto | Filtrar `LD-FREE` |
| LottieLab | Editor + templates gratis | Free tier |
| animatedicons.co | ~4000 iconos | Sin atribución |

### Dato de formato

**CapCut no soporta ProRes 4444.** Premiere y Resolve sí. Para CapCut desktop, WebM VP9 con alfa.

### Pipeline probado

Se construyó y verificó end-to-end un motor paramétrico: una función `frame(t)` que devuelve el SVG completo en ese instante, en vez de CSS keyframes. Determinista, testeable cuadro a cuadro, easing explícito.

Dos hallazgos de la prueba:

- El comando de WebM **necesita** el tag `-metadata:s:v:0 alpha_mode="1"` o el reproductor ignora el plano alfa.
- ffmpeg **no puede verificar su propio WebM con alfa** (lo decodifica opaco). La verificación va sobre el ProRes o los PNG.

### El paso que cambia todo

La hoja de contacto: `--sheet` genera una grilla de 8 cuadros que hay que **abrir y mirar**. En la primera prueba el check terminaba en el cuadro 4 de 8 y dejaba media animación muerta — eso se ve en dos segundos ahí y en ningún otro lado.

---

## Turno 2

**Teofilo:**
> lo edito con hyperframes/remotion

**Claude:**

Eso invalidó la mitad del doc anterior. Reescrito.

### El error que el doc anterior inducía

Exportar el icono a ProRes 4444 con alfa e importarlo. En HyperFrames o Remotion eso está al revés. El icono es un elemento de la composición —un `<svg>` inline o un componente React— animado por el mismo reloj que el resto de la pieza. Exportar a alfa congela resolución, color y timing, y cuesta cientos de MB por un gráfico que como SVG pesa 400 bytes.

Toda la escalera de formatos alfa bajó al Apéndice A: sirve solo para pasarle el icono a alguien que edita en Premiere o CapCut.

### La regla que reemplaza a todo eso: seekability

Los dos frameworks renderizan **buscando** el cuadro `n` en Chrome headless (`frame = floor(t * fps)`), no grabando en tiempo real.

Prohibido dentro de un icono:
- `Date.now()`, `performance.now()`, `new Date()`
- `setInterval`, `setTimeout`, bucles de `requestAnimationFrame`
- `Math.random()` sin semilla (en Remotion, `random("seed")`)
- CSS `animation:` suelta sin registrar en el adapter
- `<video>` / `<audio>` reproducidos a mano

En HyperFrames: timeline de GSAP con `paused: true` y **registrada en `window.__timelines[<composition-id>]`**. Sin eso se ve perfecta en el preview del navegador y sale congelada en el primer cuadro del render.

En Remotion: todo derivado de `useCurrentFrame()`, posicionado con `<Sequence>`, nunca con offsets calculados adentro del componente.

### Dos correcciones sobre el doc anterior

- **`pathLength="1"`** vuelve innecesario medir el largo del path. Normalizás a 1 y animás `strokeDashoffset` de 1 a 0. El consejo de "medí L con Pitágoras" quedó obsoleto.
- **Lucide es la mejor fuente**, y no aparece en ninguna lista de "iconos animados" porque son estáticos. Paths limpios, `stroke` parametrizable, MIT. El movimiento lo ponés vos, que es lo que querés cuando el icono vive en la composición.

### Ejemplo — HyperFrames

```html
<div id="stage" data-composition-id="ad" data-start="0" data-width="1080" data-height="1920">

  <video class="clip" data-start="0" data-duration="8" data-track-index="0"
         src="toma.mp4" muted playsinline></video>

  <svg id="ico-check" class="clip"
       data-start="3.2" data-duration="0.9" data-track-index="1"
       viewBox="0 0 200 200" width="260" height="260">
    <circle id="ico-disc" cx="100" cy="100" r="78" fill="#3A2A18"/>
    <path id="ico-tick" d="M64 102 L90 128 L138 74"
          fill="none" stroke="#C9A227" stroke-width="14"
          stroke-linecap="round" stroke-linejoin="round"
          pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
  </svg>

  <script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
  <script>
    const tl = gsap.timeline({ paused: true });
    tl.from("#ico-disc", { scale: 0, transformOrigin: "50% 50%",
                           duration: 0.35, ease: "back.out(1.7)" }, 3.2)
      .to("#ico-tick",   { strokeDashoffset: 0,
                           duration: 0.48, ease: "power2.out" }, 3.42);

    window.__timelines = window.__timelines || {};
    window.__timelines.ad = tl;   // sin esto el motor no puede seekear
  </script>
</div>
```

### Ejemplo — Remotion

```tsx
import {useCurrentFrame, useVideoConfig, interpolate, spring, Easing} from 'remotion';

export const CheckIcon: React.FC<{size?: number}> = ({size = 260}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const pop  = spring({frame, fps, config: {damping: 12, stiffness: 180}});
  const draw = interpolate(frame, [7, 21], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });

  return (
    <svg viewBox="0 0 200 200" width={size} height={size}>
      <circle cx="100" cy="100" r="78" fill="#3A2A18"
              style={{transform: `scale(${pop})`, transformOrigin: '100px 100px'}}/>
      <path d="M64 102 L90 128 L138 74" fill="none" stroke="#C9A227"
            strokeWidth={14} strokeLinecap="round" strokeLinejoin="round"
            pathLength={1} strokeDasharray={1} strokeDashoffset={1 - draw}/>
    </svg>
  );
};
```

### Dos cosas a chequear

**Instalar los skills oficiales de HyperFrames** antes de usar el propio:

```bash
npx skills add heygen-com/hyperframes --full-depth
```

`/hyperframes-animation` y `/hyperframes-keyframes` cubren adapters y autoría seek-safe mejor, y están mantenidos. El SKILL.md generado está escrito para complementarlos, no para duplicarlos.

**Licencias de los frameworks:**
- Remotion: gratis hasta 3 personas, después Company License (~USD 25/seat/mes, o por render si automatizás).
- HyperFrames: Apache 2.0, sin umbrales ni fees por render.

Si vas a montar una pipeline automatizada de ads, eso decide cuál conviene más que cualquier diferencia técnica.

---

## Referencias consultadas

- LottieFiles — https://lottiefiles.com/free-animations/icon
- useAnimations — https://useanimations.com
- Lottieflow — https://finsweet.com/lottieflow
- Loading.io — https://loading.io
- Lordicon, licencia free — https://lordicon.com/docs/license/free
- HyperFrames — https://github.com/heygen-com/hyperframes
- Remotion, licencia — https://www.remotion.dev/docs/license/faq
- @remotion/lottie — https://www.remotion.dev/docs/lottie
