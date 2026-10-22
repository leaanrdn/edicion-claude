// ugc-dinámico con Remotion (02-10). Capas: video (av_nosubs) → fondo de la placa full → placas → renglones →
// fundido a negro final. Fondos de placa como el ejemplo (inventario Gemini 02-10): CLARO (blanco → #F0F4F8 con
// grilla de puntos) · AZUL pleno (#0052FF, con viñeta) · VIDEO desenfocado (el estilo videomm). Entrada y salida de la
// placa = CORTE seco (la ref: «corte directo o barrido rápido» ~100 ms) o `barrido`.
import React, { useEffect, useState } from "react";
import { AbsoluteFill, OffthreadVideo, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Placa } from "./Placas";
import { Renglon } from "./Renglon";
import type { Placa as PlacaT, Props } from "./tipos";

const FUNDIDO_S = 0.25; // entrada/salida del desenfoque del fondo en las placas full sobre VIDEO
const BARRIDO_S = 0.1;

const useFuentes = (fuentes: Props["fuentes"]) => {
  const [h] = useState(() => delayRender("fuentes"));
  useEffect(() => {
    Promise.all(
      fuentes.map((f) =>
        new FontFace(f.family, `url('${staticFile(f.archivo)}')`, { weight: f.weight ?? "normal" }).load().then((ff) => {
          document.fonts.add(ff);
        }),
      ),
    )
      .then(() => continueRender(h))
      .catch((e) => {
        console.error("fuente que no carga", e);
        continueRender(h);
      });
  }, [fuentes, h]);
};

const Fondo: React.FC<{ p: PlacaT; t: number; acento: string }> = ({ p, t, acento }) => {
  const { width } = useVideoConfig();
  const x = p.transicion === "barrido" ? width * (1 - Math.min(1, (t - p.t0) / BARRIDO_S)) : 0;
  const estilo: React.CSSProperties =
    p.fondo === "azul"
      ? { background: `radial-gradient(120% 80% at 50% 40%, ${acento} 0%, ${acento} 45%, #0036A8 100%)` }
      : {
          backgroundColor: "#F3F6FA",
          backgroundImage:
            "radial-gradient(rgba(17,24,39,0.10) 1.6px, transparent 1.8px), linear-gradient(180deg, #FFFFFF 0%, #F0F4F8 100%)",
          backgroundSize: "36px 36px, 100% 100%",
        };
  return <AbsoluteFill style={{ ...estilo, transform: `translateX(${x}px)` }} />;
};

export const UgcDinamico: React.FC<Props> = (p) => {
  useFuentes(p.fuentes);
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  let desenfoque = 0;
  for (const pl of p.placas) {
    if (pl.modo !== "full" || pl.fondo !== "video") continue;
    const u = Math.min((t - pl.t0) / FUNDIDO_S, (pl.t1 - t) / FUNDIDO_S);
    desenfoque = Math.max(desenfoque, Math.max(0, Math.min(1, u)));
  }
  const fondo = p.placas.find((pl) => pl.modo === "full" && (pl.fondo === "claro" || pl.fondo === "azul") && t >= pl.t0 && t < pl.t1);
  const fin = p.final_negro_s ?? 0;
  const negro = fin > 0 ? Math.max(0, Math.min(1, (t - (p.duracion_s - fin)) / fin)) : 0;
  return (
    // sin video = la CAPA con alfa que ffmpeg compone sobre av_nosubs (render_ugc.py): fondo transparente
    <AbsoluteFill style={{ backgroundColor: p.video ? "#000" : "transparent" }}>
      {p.video ? (
        <OffthreadVideo
          src={staticFile(p.video)}
          muted
          style={{
            width: "100%",
            height: "100%",
            filter: desenfoque > 0 ? `blur(${28 * desenfoque}px) brightness(${1 - 0.5 * desenfoque})` : undefined,
            transform: desenfoque > 0 ? `scale(${1 + 0.06 * desenfoque})` : undefined,
          }}
        />
      ) : null}
      {fondo ? <Fondo p={fondo} t={t} acento={p.tema.acento} /> : null}
      {p.placas.map((pl) => (
        <Placa key={pl.id} p={pl} tema={p.tema} />
      ))}
      {p.renglones.map((r, i) =>
        t >= r.t0 && t < r.t1 + (r.sale_s ?? 0) ? <Renglon key={i} r={r} halo={p.halo} idx={i} /> : null,
      )}
      {negro > 0 ? <AbsoluteFill style={{ backgroundColor: "#000", opacity: negro }} /> : null}
    </AbsoluteFill>
  );
};
