// Props que escribe scripts/remotion/render_ugc.py (fuente única de tiempos y geometría: Python).
// Coordenadas en px del cuadro (1080x1920); tiempos en segundos del timeline de salida.

export type Anim = {
  fade_ms: number;
  op0: number;
  mov_ms: number;
  sube_px: number;
  pop_ms: number;
  pop_de: number;
  revela_ms: number;
};

export type Palabra = { texto: string; t: number };

export type Luego = { t0: number; t1: number; color?: string; op?: number };

export type Renglon = {
  texto: string;
  fuente: string; // familia registrada en `fuentes`
  fs_css: number; // font-size CSS (px) que da el mismo alto de mayúscula que el ASS
  cap_px: number;
  x: number; // ancla horizontal (según `anchor`)
  base: number; // línea de base
  anchor: "start" | "middle" | "end";
  t0: number;
  t1: number;
  color: string;
  op_final: number;
  anim: Anim;
  palabras?: Palabra[]; // entrada palabra por palabra: instante de cada palabra (mismo orden que el texto)
  luego?: Luego[];
  preset: string;
  rol: string;
  caja?: [number, number, number, number]; // tinta esperada (Python): región del filtro de sombra y del gate
  anim_ej?: boolean; // animación del EJEMPLO (base GDR 1); sin esto, la medida de videomm
  sale_s?: number; // salida animada después de t1 (sólo si hay hueco); 0 = corte seco
  sobre?: { t0: number; t1: number; color: string }[]; // sobre una placa full: otro color y sin sombra (la ref)
  marca?: "ok" | "no"; // (03-10) insignia ✓/✕ a la izquierda de la GRANDE (en `marca_caja`), entra con ella
  marca_caja?: [number, number, number, number];
  marca_color?: string;
};

export type Halo = { bord: number; blur: number; op: number; shad: number; shad_op: number; modo?: "difusa" | "trazo" };

export type Caja = [number, number, number, number]; // x0, y0, x1, y1

export type Placa = {
  id: string;
  tipo: "conteo" | "contador" | "comparacion" | "lista" | "linea_tiempo" | "producto" | "titulo" | "barras" | "karaoke";
  modo: "full" | "insert";
  t0: number;
  t1: number;
  caja: Caja; // dónde se dibuja la tarjeta (la elige Python según el espacio)
  diseno: [number, number]; // tamaño de diseño de la tarjeta; se escala para entrar en `caja`
  ritmo: { entra: number; escalon: number; cuenta: number; sale: number };
  datos: Record<string, unknown>;
  fondo: "claro" | "azul" | "video" | "ninguno"; // full: claro con grilla de puntos / azul pleno / video desenfocado
  transicion: "corte" | "barrido";
};

export type Tema = {
  acento: string;
  tarjeta: string;
  texto: string;
  texto2: string;
  borde: string;
  ok: string;
  no: string;
  fondo_full: string;
  radio: number;
  estilo: "robles" | "videomm";
  f: { semi: string; bold: string; black: string; serif: string; mono: string };
};

export type Props = {
  video: string;
  fps: number;
  width: number;
  height: number;
  duracion_s: number;
  fuentes: { family: string; archivo: string; weight?: string }[];
  halo: Halo;
  renglones: Renglon[];
  placas: Placa[];
  tema: Tema;
  final_negro_s?: number; // fundido a negro al final (la ref)
};
