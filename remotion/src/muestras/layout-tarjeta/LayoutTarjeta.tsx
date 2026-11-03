/**
 * MUESTRA 02-11, no es regla vigente.
 *
 * «CAMBIO DE LAYOUT» (guía externa «edición 3 niveles», nivel 2/PRO) en la paleta «Lima eléctrica».
 * Renderizador PASIVO: `scripts/componer/layout_tarjeta.py` calcula TODO por cuadro (resorte, rectángulo
 * de la tarjeta, transformación del video, textos, contador, onda, brillos) y esto sólo dibuja.
 * Así los controles leen la misma coreografía que se ve.
 *
 * Capas (de atrás para adelante): fondo → PANEL (brillo, onda, textos del panel) → TARJETA (video
 * recortado con esquinas redondeadas; tapa al panel cuando vuelve a pantalla completa) → SUBTÍTULO.
 *
 * `vf` (opcional) congela el video en ese cuadro: el render de MUESTRAS DE DESENFOQUE evalúa la
 * coreografía en tiempos intermedios (f ± fracción) sin mover el a-roll (sin fantasmas de la toma).
 */
import React, { useEffect, useState } from "react";
import {
  AbsoluteFill,
  Composition,
  Freeze,
  OffthreadVideo,
  cancelRender,
  continueRender,
  delayRender,
  staticFile,
  useCurrentFrame,
} from "remotion";

type Tarjeta = { x: number; y: number; w: number; h: number; r: number; sh: number; vx: number; vy: number; vs: number };
type Parte = { t: string; v: number; px?: number; dy?: number; dx?: number };
type Texto = {
  k: "t";
  capa: "panel" | "sub";
  x: number;
  y: number;
  a: "start" | "middle" | "end";
  f: string;
  px: number;
  c: string;
  partes: Parte[];
  op: number;
  s: number;
  ox: number;
  oy: number;
  ty: number;
  nube?: number;
  tnum?: number;
  ls?: number;
};
type Onda = { k: "o"; d: string; c: string; sw: number; op: number };
type Brillo = { k: "b"; g: string; cx: number; cy: number; r: number; op: number };
type Item = Texto | Onda | Brillo;
type Cuadro = { vf?: number; c: Tarjeta; it: Item[] };
type Nube = { dil: number; s1: number; a1: number; dx: number; dy: number; s2: number; a2: number };
export type PropsLT = {
  fps: number;
  width: number;
  height: number;
  n: number;
  video: string;
  fondo: string;
  fuentes: { family: string; archivo: string }[];
  nube: Nube;
  brillos: { id: string; color: string }[];
  cuadros: Cuadro[];
};

const VACIO: PropsLT = {
  fps: 30,
  width: 1080,
  height: 1920,
  n: 1,
  video: "",
  fondo: "#101010",
  fuentes: [],
  nube: { dil: 6, s1: 7, a1: 0.85, dx: 3, dy: 3, s2: 2.5, a2: 0.6 },
  brillos: [],
  cuadros: [{ c: { x: 0, y: 0, w: 1080, h: 1920, r: 0, sh: 0, vx: 0, vy: 0, vs: 1 }, it: [] }],
};

// curva de caída de los brillos (≈ gaussiana): offset → opacidad relativa
const CAIDA: [number, number][] = [
  [0, 1],
  [0.2, 0.86],
  [0.4, 0.58],
  [0.6, 0.3],
  [0.8, 0.1],
  [1, 0],
];

const Txt: React.FC<{ t: Texto }> = ({ t }) => {
  if (t.op <= 0.001) return null;
  const tr = `translate(${t.ox} ${t.oy + t.ty}) scale(${t.s}) translate(${-t.ox} ${-t.oy})`;
  return (
    <g opacity={t.op} transform={tr} filter={t.nube ? "url(#nube)" : undefined}>
      <text
        x={t.x}
        y={t.y}
        textAnchor={t.a}
        fontFamily={t.f}
        fontSize={t.px}
        fill={t.c}
        style={{
          whiteSpace: "pre",
          fontFeatureSettings: t.tnum ? '"tnum" 1' : undefined,
          letterSpacing: t.ls ? `${t.ls}px` : undefined,
        }}
      >
        {t.partes.map((q, i) => (
          <tspan key={i} visibility={q.v ? "visible" : "hidden"} fontSize={q.px} dy={q.dy} dx={q.dx}>
            {q.t}
          </tspan>
        ))}
      </text>
    </g>
  );
};

const Fuentes: React.FC<{ fuentes: PropsLT["fuentes"] }> = ({ fuentes }) => {
  const [h] = useState(() => delayRender("fuentes layout-tarjeta"));
  useEffect(() => {
    Promise.all(
      fuentes.map((f) =>
        new FontFace(f.family, `url('${staticFile(f.archivo)}')`).load().then((ff) => {
          document.fonts.add(ff);
        }),
      ),
    )
      .then(() => document.fonts.ready)
      .then(() => continueRender(h))
      // una fuente que no carga NO se reemplaza en silencio por otra: el render se corta
      .catch((e) => cancelRender(e));
  }, [h, fuentes]);
  return null;
};

export const LayoutTarjeta: React.FC<PropsLT> = (p) => {
  const f = useCurrentFrame();
  const q = p.cuadros[Math.max(0, Math.min(f, p.cuadros.length - 1))];
  const c = q.c;
  const panel = q.it.filter((i) => i.k !== "t" || (i as Texto).capa === "panel");
  const subs = q.it.filter((i) => i.k === "t" && (i as Texto).capa === "sub") as Texto[];
  const video = p.video ? (
    <OffthreadVideo
      src={staticFile(p.video)}
      muted
      transparent
      style={{
        position: "absolute",
        left: 0,
        top: 0,
        width: p.width,
        height: p.height,
        transformOrigin: "0 0",
        transform: `translate(${c.vx - c.x}px, ${c.vy - c.y}px) scale(${c.vs})`,
      }}
    />
  ) : null;
  const n = p.nube;
  return (
    <AbsoluteFill style={{ backgroundColor: p.fondo }}>
      <Fuentes fuentes={p.fuentes} />
      <svg width={p.width} height={p.height} style={{ position: "absolute", left: 0, top: 0 }}>
        <defs>
          {p.brillos.map((b) => (
            <radialGradient key={b.id} id={b.id} cx="50%" cy="50%" r="50%">
              {CAIDA.map(([o, a]) => (
                <stop key={o} offset={o} stopColor={b.color} stopOpacity={a} />
              ))}
            </radialGradient>
          ))}
        </defs>
        {panel.map((it, i) => {
          if (it.k === "b") {
            const b = it as Brillo;
            return b.op > 0.001 ? (
              <ellipse key={i} cx={b.cx} cy={b.cy} rx={b.r} ry={b.r * 0.72} fill={`url(#${b.g})`} opacity={b.op} />
            ) : null;
          }
          if (it.k === "o") {
            const o = it as Onda;
            return o.op > 0.001 && o.d ? (
              <path
                key={i}
                d={o.d}
                stroke={o.c}
                strokeWidth={o.sw}
                fill="none"
                strokeLinecap="round"
                strokeLinejoin="round"
                opacity={o.op}
              />
            ) : null;
          }
          return <Txt key={i} t={it as Texto} />;
        })}
      </svg>
      <div
        style={{
          position: "absolute",
          left: c.x,
          top: c.y,
          width: c.w,
          height: c.h,
          borderRadius: c.r,
          overflow: "hidden",
          backgroundColor: "#000",
          boxShadow: c.sh > 0.001 ? `0 ${26 * c.sh}px ${64 * c.sh}px rgba(0,0,0,${0.62 * c.sh})` : "none",
        }}
      >
        {q.vf !== undefined ? <Freeze frame={q.vf}>{video}</Freeze> : video}
        {c.sh > 0.001 ? (
          <div
            style={{
              position: "absolute",
              left: 0,
              top: 0,
              right: 0,
              bottom: 0,
              borderRadius: c.r,
              boxShadow: `inset 0 0 0 1.5px rgba(255,255,255,${0.09 * c.sh})`,
            }}
          />
        ) : null}
      </div>
      <svg width={p.width} height={p.height} style={{ position: "absolute", left: 0, top: 0 }}>
        <defs>
          <filter id="nube" x="-30%" y="-90%" width="160%" height="280%" colorInterpolationFilters="sRGB">
            <feMorphology in="SourceAlpha" operator="dilate" radius={n.dil} result="d1" />
            <feGaussianBlur in="d1" stdDeviation={n.s1} result="b1" />
            <feOffset in="b1" dx={n.dx} dy={n.dy} result="o1" />
            <feComponentTransfer in="o1" result="n1">
              <feFuncA type="linear" slope={n.a1} />
            </feComponentTransfer>
            <feGaussianBlur in="SourceAlpha" stdDeviation={n.s2} result="b2" />
            <feOffset in="b2" dx={n.dx * 0.5} dy={n.dy * 0.5} result="o2" />
            <feComponentTransfer in="o2" result="n2">
              <feFuncA type="linear" slope={n.a2} />
            </feComponentTransfer>
            <feMerge>
              <feMergeNode in="n1" />
              <feMergeNode in="n2" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
        </defs>
        {subs.map((t, i) => (
          <Txt key={i} t={t} />
        ))}
      </svg>
    </AbsoluteFill>
  );
};

export const RootLayoutTarjeta: React.FC = () => (
  <Composition
    id="LayoutTarjeta"
    component={LayoutTarjeta as unknown as React.FC<Record<string, unknown>>}
    defaultProps={VACIO as unknown as Record<string, unknown>}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={1}
    calculateMetadata={({ props }) => {
      const p = props as unknown as PropsLT;
      return { fps: p.fps, width: p.width, height: p.height, durationInFrames: Math.max(1, p.n) };
    }}
  />
);
