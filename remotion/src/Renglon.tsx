// Un renglón de un preset de texto (presets_texto.py), con la MISMA geometría que el ASS. Dos animaciones:
//  · medida (videomm, presets de oportunidad GDR 2/3): fade desde op0 · sube con ease-out · pop desde el centro ·
//    revelado de arriba hacia abajo · cambios `luego` — los parámetros del ASS.
//  · EJEMPLO (02-10, base GDR 1; Leandro: «los textos y subtítulos del video también tienen sus animaciones»),
//    medida en analisis/ref-remotion-robles (OCR 30 fps + Gemini 24 fps):
//      chico  → palabra por palabra: cada una entra con fundido ~80 ms y SUBE ~10 % de su alto (frenado largo)
//      GRANDE → desenfocada→nítida + fundido ~100 ms + pop 106 %→100 % + sube ~10 % de su alto (frenado largo)
//      salida → si hay hueco después (`sale_s`): fundido + desenfoque + 97 % + sigue subiendo; si no, corte seco
// La línea de base es exacta: <text y=base> de SVG; cada palabra se corre con `dy` (acumulativo) de su tspan.
import React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import type { Halo, Renglon as R } from "./tipos";

const clamp = (u: number) => Math.max(0, Math.min(1, u));
// ease-out cuadrática, idéntica a presets_texto._ease (57 % / 84 % a 1/3 y 2/3)
export const ease = (u: number) => 1 - (1 - clamp(u)) ** 2;
const cubic = (u: number) => 1 - (1 - clamp(u)) ** 3; // frenado largo (el ejemplo: casi todo en ~150 ms, cola ~0,5 s)

// los números del ejemplo (analisis/UGC-DINAMICO-REMOTION.md § Animaciones)
const EJ = {
  palabra: { fade_s: 0.08, sube: 0.1, sube_s: 0.3 },
  grande: { fade_s: 0.1, blur_px: 6, blur_s: 0.12, pop_de: 1.06, pop_s: 0.25, sube: 0.1, sube_s: 0.45 },
  salida: { blur_px: 4, escala: 0.97, sube: 0.04 },
};

const hex = (c: string) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
const mezcla = (a: string, b: string, u: number) => {
  const [x, y] = [hex(a), hex(b)];
  return "#" + x.map((v, i) => Math.round(v + (y[i] - v) * u).toString(16).padStart(2, "0")).join("");
};

export const Renglon: React.FC<{ r: R; halo: Halo; idx: number }> = ({ r, halo, idx }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  const sale = r.sale_s ?? 0;
  if (t < r.t0 || t >= r.t1 + sale) return null;
  const s = t - r.t0;
  const ms = s * 1000;
  const a = r.anim;
  const grande = r.rol !== "chico" && !r.palabras && r.anim_ej;

  let op: number, dy: number, sc: number, blur = 0;
  if (r.anim_ej) {
    if (grande) {
      op = ease(s / EJ.grande.fade_s);
      blur = EJ.grande.blur_px * (1 - ease(s / EJ.grande.blur_s));
      sc = EJ.grande.pop_de + (1 - EJ.grande.pop_de) * cubic(s / EJ.grande.pop_s);
      dy = EJ.grande.sube * r.cap_px * (1 - cubic(s / EJ.grande.sube_s));
    } else if (r.palabras) {
      op = 1; sc = 1; dy = 0; // cada palabra trae lo suyo (abajo)
    } else {
      op = ease(s / EJ.palabra.fade_s); sc = 1;
      dy = EJ.palabra.sube * r.cap_px * (1 - cubic(s / EJ.palabra.sube_s));
    }
  } else {
    op = a.fade_ms > 0 && a.op0 < 1 ? a.op0 + (1 - a.op0) * ease(ms / a.fade_ms) : 1;
    dy = a.mov_ms > 0 && a.sube_px ? a.sube_px * (1 - ease(ms / a.mov_ms)) : 0;
    sc = a.pop_ms > 0 && a.pop_de !== 1 ? a.pop_de + (1 - a.pop_de) * ease(ms / a.pop_ms) : 1;
  }
  if (t >= r.t1 && sale > 0) {
    const u = clamp((t - r.t1) / sale);
    op *= 1 - u; blur = Math.max(blur, EJ.salida.blur_px * u);
    sc *= 1 - (1 - EJ.salida.escala) * u; dy -= EJ.salida.sube * r.cap_px * u;
  }
  op *= r.op_final;

  let color = r.color;
  for (const l of r.luego ?? []) {
    if (t < l.t0) continue;
    const u = l.t1 > l.t0 ? clamp((t - l.t0) / (l.t1 - l.t0)) : 1;
    if (l.color) color = mezcla(color, l.color, u);
    if (l.op !== undefined) op = op + (l.op - op) * u;
  }
  // sobre una placa a pantalla completa (la ref): otro color y sin sombra, con un fundido de 80 ms
  let sinSombra = 0;
  for (const w of r.sobre ?? []) {
    const u = Math.min(clamp((t - w.t0) / 0.08), clamp((w.t1 - t) / 0.08));
    if (u > 0) { color = mezcla(color, w.color, u); sinSombra = Math.max(sinSombra, u); }
  }

  const cy = r.base - r.cap_px / 2; // el pop crece desde el centro del renglón (como la referencia)
  const tr = `translate(0 ${dy}) translate(${r.x} ${cy}) scale(${sc}) translate(${-r.x} ${-cy})`;

  // revelado de ARRIBA hacia ABAJO (presets_texto: rv_y0 / rv_y1) — sólo en la animación medida
  const rv0 = r.base - 1.24 * r.cap_px - 14;
  const rv1 = r.base + 0.32 * r.cap_px + 14;
  const clipY = !r.anim_ej && a.revela_ms > 0 ? rv0 + (rv1 - rv0) * ease(ms / a.revela_ms) : null;

  // palabra por palabra: opacidad y subida de CADA palabra desde su instante
  const tokens = r.texto.split(" ");
  const est = tokens.map((_, i) => {
    const p = r.palabras?.[i];
    if (!p) return { o: 1, off: 0 };
    const u = t - p.t;
    if (r.anim_ej) return { o: ease(u / EJ.palabra.fade_s), off: EJ.palabra.sube * r.cap_px * (1 - cubic(u / EJ.palabra.sube_s)) };
    return { o: ease(u / 0.09), off: 0 };
  });
  const tspans = (conTrazo: boolean) =>
    tokens.map((w, i) => (
      <tspan
        key={i}
        dy={est[i].off - (i > 0 ? est[i - 1].off : 0)}
        fillOpacity={est[i].o}
        strokeOpacity={conTrazo ? est[i].o : undefined}
      >
        {i < tokens.length - 1 ? w + " " : w}
      </tspan>
    ));

  const comun = {
    x: r.x,
    y: r.base,
    textAnchor: r.anchor,
    fontFamily: `'${r.fuente}'`,
    fontSize: r.fs_css,
    // sin kerning, como libass (que sólo kernea con «Kerning: yes») y como el ancho que midió presets_texto:
    // con kerning «DIFICULTAD» (Bebas) salía ~1 % más angosta que el ASS (piloto 02-10)
    style: { whiteSpace: "pre" as const, fontKerning: "none" as const, fontFeatureSettings: '"kern" 0' },
  };
  const id = `r${idx}`;
  const sombraDifusa = halo.modo === "difusa" && !!r.caja;
  return (
    <svg width={width} height={height} style={{ position: "absolute", left: 0, top: 0 }}>
      <defs>
        {sombraDifusa ? (
          // sombra = silueta de la letra EXPANDIDA `bord` px y desenfocada, × op: la MISMA operación que emula
          // render_ugc.escalera_sombra para elegir la fuerza (02-10: con trazo SVG + desenfoque, a 8 px quedaba 57/255
          // contra ~128 emulado y el contraste real no llegaba)
          <filter id={`${id}h`} filterUnits="userSpaceOnUse" x={r.caja[0] - 90} y={r.caja[1] - 90}
            width={r.caja[2] - r.caja[0] + 180} height={r.caja[3] - r.caja[1] + 180}>
            <feMorphology in="SourceAlpha" operator="dilate" radius={halo.bord} result="d" />
            <feGaussianBlur in="d" stdDeviation={halo.blur * 0.55} result="b" />
            <feComponentTransfer in="b">
              <feFuncA type="linear" slope={halo.op} />
            </feComponentTransfer>
          </filter>
        ) : (
          <filter id={`${id}h`} x="-20%" y="-50%" width="140%" height="200%">
            <feGaussianBlur stdDeviation={halo.blur * 0.55} />
          </filter>
        )}
        {blur > 0.05 && (
          <filter id={`${id}b`} x="-10%" y="-60%" width="120%" height="220%">
            <feGaussianBlur stdDeviation={blur} />
          </filter>
        )}
        {clipY !== null && (
          <clipPath id={`${id}c`}>
            <rect x={0} y={rv0} width={width} height={Math.max(0, clipY - rv0)} />
          </clipPath>
        )}
      </defs>
      <g filter={blur > 0.05 ? `url(#${id}b)` : undefined}>
        <g transform={tr} opacity={op} clipPath={clipY !== null ? `url(#${id}c)` : undefined}>
          {halo.shad > 0 && halo.shad_op > 0 && (
            <text {...comun} transform={`translate(${halo.shad} ${halo.shad})`} fill="#000" opacity={halo.shad_op * (1 - sinSombra)} filter={`url(#${id}h)`}>
              {tspans(false)}
            </text>
          )}
          {sombraDifusa ? (
            <text {...comun} fill="#000" opacity={1 - sinSombra} filter={`url(#${id}h)`}>
              {tspans(false)}
            </text>
          ) : (
            <text
              {...comun}
              fill="#000"
              stroke="#000"
              strokeWidth={halo.bord * 2}
              strokeLinejoin="round"
              opacity={halo.op * (1 - sinSombra)}
              filter={`url(#${id}h)`}
            >
              {tspans(true)}
            </text>
          )}
          <text {...comun} fill={color}>
            {tspans(false)}
          </text>
          {r.marca && r.marca_caja && (() => {
            // (03-10) insignia ✓/✕ de la ref («badges»): círculo + trazo (no glifo de fuente), dentro del mismo grupo
            // que la GRANDE → entra con su pop/desenfoque; sobre una placa no va (ya está la tarjeta)
            const [bx0, by0, bx1, by1] = r.marca_caja;
            const R = (bx1 - bx0) / 2, ccx = (bx0 + bx1) / 2, ccy = (by0 + by1) / 2, k = R * 0.42;
            const d = r.marca === "ok"
              ? `M ${ccx - k} ${ccy + k * 0.05} L ${ccx - k * 0.25} ${ccy + k * 0.75} L ${ccx + k} ${ccy - k * 0.7}`
              : `M ${ccx - k * 0.8} ${ccy - k * 0.8} L ${ccx + k * 0.8} ${ccy + k * 0.8} M ${ccx + k * 0.8} ${ccy - k * 0.8} L ${ccx - k * 0.8} ${ccy + k * 0.8}`;
            return (
              <g opacity={1 - sinSombra}>
                <circle cx={ccx} cy={ccy} r={R} fill={r.marca_color ?? (r.marca === "ok" ? "#0052FF" : "#DC2626")} />
                <path d={d} stroke="#FFFFFF" strokeWidth={R * 0.2} strokeLinecap="round" strokeLinejoin="round" fill="none" />
              </g>
            );
          })()}
        </g>
      </g>
    </svg>
  );
};
