import React from "react";
import { Composition } from "remotion";
import { UgcDinamico } from "./UgcDinamico";
import type { Props } from "./tipos";

const VACIO: Props = {
  video: "",
  fps: 30,
  width: 1080,
  height: 1920,
  duracion_s: 5,
  fuentes: [],
  halo: { bord: 6, blur: 8, op: 0.8, shad: 0, shad_op: 0 },
  renglones: [],
  placas: [],
  // valores de muestra (Python siempre manda el tema real); sin amarillo: «el estándar es sin el amarillo» (03-10)
  tema: {
    acento: "#0052FF", tarjeta: "#FFFFFF", texto: "#111111", texto2: "#5B6270", borde: "#E3E8EF", ok: "#16A34A", no: "#DC2626",
    fondo_full: "claro", radio: 22, estilo: "robles",
    f: { semi: "Roboto SemiBold", bold: "Roboto ExtraBold", black: "Roboto Black", serif: "Instrument Serif", mono: "Roboto Mono Medium" },
  },
};

export const Root: React.FC = () => (
  <Composition
    id="UgcDinamico"
    component={UgcDinamico as unknown as React.FC<Record<string, unknown>>}
    defaultProps={VACIO as unknown as Record<string, unknown>}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={150}
    calculateMetadata={({ props }) => {
      const p = props as unknown as Props;
      return {
        fps: p.fps,
        width: p.width,
        height: p.height,
        durationInFrames: Math.max(1, Math.round(p.duracion_s * p.fps)),
      };
    }}
  />
);
