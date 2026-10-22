// PLACAS (02-10, Leandro: «no cerremos remotion a lo que ya ugc-dinamico es, sino expandirlo» · «también replicar
// estilo (tipografía, animación, etc.)»): tarjetas gráficas con el lenguaje del ejemplo de Remotion (inventario Gemini
// 02-10, analisis/ref-remotion-robles/robles_inventario.json): tarjetas blancas radio ~22 con borde sutil y sombra
// elevada · sans bold (Roboto) para títulos y cifras · SERIF CURSIVA para líneas estilizadas · MONO para etiquetas ·
// cifras CROMADAS con brillo que barre · cápsula con viñeta azul · sobre AZUL pleno, sin tarjeta y en blanco.
// Python decide `caja`, `t0/t1`, `ritmo` y mide la LECTURA; acá sólo se dibuja. Estilo «videomm» = el de antes.
import React from "react";
import { Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import type { Placa as P, Tema } from "./tipos";
import { ease } from "./Renglon";

const clamp = (u: number) => Math.max(0, Math.min(1, u));
const back = (u: number) => {
  const c1 = 1.70158;
  const c3 = c1 + 1;
  const x = clamp(u);
  return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2;
};
const cubic = (u: number) => 1 - (1 - clamp(u)) ** 3;
const fmt = (n: number, dec = 0) =>
  n.toLocaleString("es-AR", { minimumFractionDigits: dec, maximumFractionDigits: dec });
// achica la letra si el texto pasa `max` caracteres (la placa nunca desborda)
const encaja = (txt: string, fs: number, max: number) => (txt.length > max ? (fs * max) / txt.length : fs);
const s = (v: unknown) => (v === undefined || v === null ? "" : String(v));

// colores y fuentes según estilo y fondo (sobre AZUL: blanco, sin tarjeta)
type Look = {
  sobreAzul: boolean;
  tx: string;
  tx2: string;
  ac: string;
  F: (k: keyof Tema["f"]) => string;
  W: (n: number) => React.CSSProperties["fontWeight"];
  tema: Tema;
};
const look = (p: P, tema: Tema): Look => {
  const sobreAzul = p.fondo === "azul";
  const robles = tema.estilo === "robles";
  return {
    sobreAzul,
    tx: sobreAzul ? "#FFFFFF" : tema.texto,
    tx2: sobreAzul ? "rgba(255,255,255,0.78)" : tema.texto2,
    ac: sobreAzul ? "#FFFFFF" : tema.acento,
    F: (k) => `'${tema.f[k]}'`,
    // las familias del estilo robles son de UN peso (instancias estáticas): pedir 800 haría negrita falsa
    W: (n) => (robles ? "normal" : n),
    tema,
  };
};

// aparición de un elemento a los `ti` s de la placa, como los textos del EJEMPLO (Gemini 24 fps, 02-10): escala
// 86 %→100 % en ~250 ms + fundido ~150 ms + desenfoque→nítido + sube 10 px. `dur` = ELEM_S de render_ugc.py.
const Aparece: React.FC<{ t: number; ti: number; dur?: number; children: React.ReactNode; style?: React.CSSProperties }> = ({
  t,
  ti,
  dur = 0.25,
  children,
  style,
}) => {
  const u = (t - ti) / dur;
  const o = ease(u * 1.7);
  const sc = 0.86 + 0.14 * cubic(u);
  const b = 6 * (1 - ease(u * 1.7));
  return (
    <div
      style={{
        ...style,
        opacity: o,
        transform: `translateY(${(1 - cubic(u)) * 10}px) scale(${sc})`,
        filter: b > 0.05 ? `blur(${b}px)` : undefined,
      }}
    >
      {children}
    </div>
  );
};

// cifra CROMADA (la ref: «cifras gigantes en acabado cromado metálico con brillo horizontal en barrido»)
const Cromado: React.FC<{ txt: string; fs: number; t: number; ti: number; L: Look; font?: string }> = ({ txt, fs, t, ti, L, font }) => {
  if (L.tema.estilo !== "robles") return <span style={{ fontFamily: L.F("black"), fontSize: fs, color: L.tx, lineHeight: 1 }}>{txt}</span>;
  const base = L.sobreAzul
    ? "linear-gradient(180deg, #FFFFFF 0%, #E9EEF5 34%, #A9B4C2 50%, #F4F7FB 64%, #C3CCD8 100%)"
    : "linear-gradient(180deg, #4B5563 0%, #111827 42%, #000000 52%, #374151 66%, #111827 100%)";
  const x = -60 + 220 * clamp((t - ti - 0.25) / 0.9); // el brillo cruza una vez después de entrar
  const brillo = `linear-gradient(105deg, transparent ${x - 12}%, rgba(255,255,255,${L.sobreAzul ? 0.95 : 0.55}) ${x}%, transparent ${x + 12}%)`;
  return (
    <span
      style={{
        fontFamily: font ?? L.F("black"),
        fontSize: fs,
        lineHeight: 1,
        backgroundImage: `${brillo}, ${base}`,
        WebkitBackgroundClip: "text",
        backgroundClip: "text",
        color: "transparent",
        filter: L.sobreAzul ? "drop-shadow(0 6px 14px rgba(0,20,80,0.45))" : "drop-shadow(0 4px 10px rgba(17,24,39,0.18))",
        letterSpacing: "-0.02em",
      }}
    >
      {txt}
    </span>
  );
};

// cápsula con viñeta (la ref: «• su nuevo mejor modelo»)
const Pildora: React.FC<{ txt: string; L: Look }> = ({ txt, L }) => (
  <div
    style={{
      display: "inline-flex",
      alignItems: "center",
      gap: 16,
      padding: "14px 30px",
      borderRadius: 999,
      background: L.sobreAzul ? "rgba(255,255,255,0.14)" : "#FFFFFF",
      border: `1.5px solid ${L.sobreAzul ? "rgba(255,255,255,0.35)" : L.tema.borde}`,
      boxShadow: L.sobreAzul ? "none" : "0 6px 16px rgba(17,24,39,0.08)",
      fontFamily: L.F("mono"),
      fontWeight: L.W(500),
      fontSize: encaja(txt, 34, 26),
      color: L.tx2,
    }}
  >
    <span style={{ width: 14, height: 14, borderRadius: 7, background: L.sobreAzul ? "#FFFFFF" : L.tema.acento }} />
    {txt}
  </div>
);

const Badge: React.FC<{ ok: boolean; L: Look; size?: number }> = ({ ok, L, size = 88 }) => (
  <div
    style={{
      width: size,
      height: size,
      borderRadius: size / 2,
      background: !ok ? L.tema.no : L.sobreAzul ? "#FFFFFF" : L.tema.estilo === "robles" ? L.tema.acento : L.tema.ok,
      color: ok && L.sobreAzul ? L.tema.acento : "#fff",
      display: "flex",
      alignItems: "center",
      justifyContent: "center",
      fontFamily: L.F("bold"),
      fontWeight: L.W(800),
      fontSize: size * 0.54,
      flexShrink: 0,
    }}
  >
    {ok ? "✓" : "✕"}
  </div>
);

type Cuerpo = React.FC<{ p: P; t: number; L: Look }>;

const Contador: Cuerpo = ({ p, t, L }) => {
  const d = p.datos;
  const n = Number(d.numero ?? 0);
  const dec = Number(d.decimales ?? 0);
  const t1 = p.ritmo.entra;
  const v = n * cubic((t - t1) / p.ritmo.cuenta);
  const num = `${s(d.prefijo)}${fmt(v, dec)}${s(d.sufijo)}`;
  const robles = L.tema.estilo === "robles";
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", height: "100%", gap: 22 }}>
      {d.pildora ? <Aparece t={t} ti={t1}><Pildora txt={s(d.pildora)} L={L} /></Aparece> : null}
      <Aparece t={t} ti={t1}>
        <div style={{ position: "relative" }}>
          {!robles && (
            <div style={{ position: "absolute", left: -18, right: -18, bottom: 18, height: "34%", background: L.tema.acento, borderRadius: 10,
              transformOrigin: "left", transform: `scaleX(${cubic((t - t1 - 0.15) / 0.45)})` }} />
          )}
          <span style={{ position: "relative" }}>
            <Cromado txt={num} fs={encaja(num, robles ? 250 : 230, 7)} t={t} ti={t1 + p.ritmo.cuenta} L={L} />
          </span>
        </div>
      </Aparece>
      <Aparece t={t} ti={t1 + p.ritmo.escalon}>
        <div style={{ fontFamily: robles ? L.F("mono") : L.F("bold"), fontWeight: L.W(700), fontSize: encaja(s(d.rotulo), robles ? 46 : 56, 24),
          color: L.tx2, textAlign: "center", letterSpacing: robles ? "0.02em" : undefined }}>
          {s(d.rotulo)}
        </div>
      </Aparece>
    </div>
  );
};

const Comparacion: Cuerpo = ({ p, t, L }) => {
  const a = (p.datos.a ?? {}) as Record<string, unknown>;
  const b = (p.datos.b ?? {}) as Record<string, unknown>;
  const ta = p.ritmo.entra;
  const tb = ta + p.ritmo.escalon;
  const tachado = cubic((t - tb) / 0.35);
  const robles = L.tema.estilo === "robles";
  const fila = (x: Record<string, unknown>, ok: boolean, ti: number, apagada: number) => (
    <Aparece t={t} ti={ti}>
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: 30,
          padding: "26px 30px",
          borderRadius: robles ? 18 : 28,
          background: ok ? (robles ? "rgba(0,82,255,0.06)" : "rgba(34,197,94,0.10)") : "rgba(17,24,39,0.04)",
          border: robles ? `1.5px solid ${ok ? "rgba(0,82,255,0.35)" : L.tema.borde}` : undefined,
          borderLeft: robles ? undefined : `12px solid ${ok ? L.tema.ok : "#C9CED6"}`,
          opacity: 1 - 0.45 * apagada,
        }}
      >
        <Badge ok={ok} L={L} />
        <div style={{ position: "relative" }}>
          <div style={{ fontFamily: L.F("bold"), fontWeight: L.W(800), fontSize: encaja(s(x.titulo), 60, 16), color: L.tx, lineHeight: 1.1 }}>
            {s(x.titulo)}
          </div>
          {x.linea ? (
            <div style={{ fontFamily: robles ? L.F("mono") : L.F("semi"), fontWeight: L.W(600), fontSize: encaja(s(x.linea), robles ? 38 : 42, 22),
              color: L.tx2, marginTop: 6 }}>{s(x.linea)}</div>
          ) : null}
          {!ok && (
            <div style={{ position: "absolute", left: 0, top: "34%", height: 7, width: `${100 * tachado}%`, background: L.tema.no, borderRadius: 4 }} />
          )}
        </div>
      </div>
    </Aparece>
  );
  return (
    <div style={{ display: "flex", flexDirection: "column", justifyContent: "center", gap: 30, height: "100%" }}>
      {fila(a, false, ta, tachado)}
      {robles && (
        <div style={{ textAlign: "center", fontFamily: L.F("serif"), fontStyle: "italic", fontSize: 54, color: L.tx2, opacity: ease((t - tb + 0.1) * 5), lineHeight: 0.6 }}>vs</div>
      )}
      {fila(b, true, tb, 0)}
    </div>
  );
};

const Lista: Cuerpo = ({ p, t, L }) => {
  const items = (p.datos.items ?? []) as unknown[];
  const titulo = s(p.datos.titulo);
  const t0 = p.ritmo.entra + (titulo ? p.ritmo.escalon : 0);
  const robles = L.tema.estilo === "robles";
  return (
    <div style={{ display: "flex", flexDirection: "column", justifyContent: "center", gap: 28, height: "100%" }}>
      {titulo && (
        <Aparece t={t} ti={p.ritmo.entra}>
          <div style={{ fontFamily: robles ? L.F("serif") : L.F("bold"), fontStyle: robles ? "italic" : undefined, fontWeight: L.W(800),
            fontSize: encaja(titulo, robles ? 66 : 56, 22), color: L.tx }}>{titulo}</div>
        </Aparece>
      )}
      {items.map((it, i) => (
        <Aparece key={i} t={t} ti={t0 + i * p.ritmo.escalon}>
          <div style={{ display: "flex", alignItems: "center", gap: 28 }}>
            <Badge ok L={L} size={74} />
            <div style={{ fontFamily: L.F("bold"), fontWeight: L.W(700), fontSize: encaja(s(it), 54, 20), color: L.tx }}>{s(it)}</div>
          </div>
        </Aparece>
      ))}
    </div>
  );
};

const LineaTiempo: Cuerpo = ({ p, t, L }) => {
  const hitos = (p.datos.hitos ?? []) as Record<string, unknown>[];
  const n = Math.max(1, hitos.length);
  const [w] = p.diseno;
  const pad = 90;
  const x = (i: number) => (n === 1 ? w / 2 : pad + ((w - 2 * pad) * i) / (n - 1));
  const tL = p.ritmo.entra;
  const avance = n === 1 ? 1 : clamp((t - tL) / (p.ritmo.escalon * (n - 1)));
  const y = 150;
  const robles = L.tema.estilo === "robles";
  const cab = x(0) + (x(n - 1) - x(0)) * avance;
  return (
    <div style={{ position: "relative", width: "100%", height: "100%" }}>
      <div style={{ position: "absolute", left: x(0), width: x(n - 1) - x(0), top: y - 5, height: 10, borderRadius: 5, background: L.sobreAzul ? "rgba(255,255,255,0.25)" : "#D9DDE3" }} />
      <div style={{ position: "absolute", left: x(0), width: cab - x(0), top: y - 5, height: 10, borderRadius: 5, background: L.ac }} />
      {robles && avance < 1 && (   // el indicador que avanza (la ref: «indicador que avanza de febrero a septiembre»)
        <div style={{ position: "absolute", left: cab - 16, top: y - 16, width: 32, height: 32, borderRadius: 16, background: L.ac,
          boxShadow: `0 0 0 10px ${L.sobreAzul ? "rgba(255,255,255,0.18)" : "rgba(0,82,255,0.15)"}` }} />
      )}
      {hitos.map((h, i) => {
        const ti = tL + (n === 1 ? 0 : (p.ritmo.escalon * (n - 1) * i) / (n - 1));
        const u = back((t - ti) / 0.3);
        return (
          <React.Fragment key={i}>
            <div
              style={{
                position: "absolute",
                left: x(i) - 30,
                top: y - 30,
                width: 60,
                height: 60,
                borderRadius: 30,
                background: t >= ti ? L.ac : L.sobreAzul ? "rgba(255,255,255,0.25)" : "#D9DDE3",
                border: `8px solid ${L.sobreAzul ? "#0052FF" : L.tema.tarjeta}`,
                boxShadow: "0 4px 14px rgba(0,0,0,.18)",
                transform: `scale(${t >= ti ? u : 0.6})`,
              }}
            />
            <Aparece t={t} ti={ti} style={{ position: "absolute", left: x(i) - 170, width: 340, top: y + 56, textAlign: "center" }}>
              <div style={{ fontFamily: L.F("bold"), fontWeight: L.W(800), fontSize: encaja(s(h.rotulo), 50, 10), color: L.tx }}>{s(h.rotulo)}</div>
              {h.sub ? (
                <div style={{ fontFamily: robles ? L.F("mono") : L.F("semi"), fontWeight: L.W(600), fontSize: encaja(s(h.sub), 32, 14), color: L.tx2, marginTop: 8 }}>{s(h.sub)}</div>
              ) : null}
            </Aparece>
          </React.Fragment>
        );
      })}
    </div>
  );
};

const Producto: Cuerpo = ({ p, t, L }) => {
  const d = p.datos;
  const ti = p.ritmo.entra;
  const robles = L.tema.estilo === "robles";
  const giro = (t - ti) * 40; // la ref: «anillo circular que gira y se expande» alrededor del logo
  const anillo = 0.85 + 0.15 * cubic((t - ti) / 0.6);
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", height: "100%", gap: 18 }}>
      <Aparece t={t} ti={ti} dur={0.4}>
        <div style={{ position: "relative", width: 460, height: 430, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <div style={{ position: "absolute", inset: 30, borderRadius: "50%", background: `radial-gradient(circle, ${L.tema.acento}44 0%, ${L.tema.acento}00 70%)` }} />
          {robles && (
            <svg width={460} height={430} style={{ position: "absolute", left: 0, top: 0, transform: `rotate(${giro}deg) scale(${anillo})` }}>
              <circle cx={230} cy={215} r={196} fill="none" stroke={L.tema.acento} strokeOpacity={0.55} strokeWidth={4} strokeDasharray="18 14" />
            </svg>
          )}
          {d.imagen ? <Img src={staticFile(s(d.imagen))} style={{ maxWidth: 400, maxHeight: 400, objectFit: "contain", position: "relative" }} /> : null}
        </div>
      </Aparece>
      <Aparece t={t} ti={ti + p.ritmo.escalon}>
        <div style={{ fontFamily: L.F("bold"), fontWeight: L.W(800), fontSize: encaja(s(d.nombre), 70, 16), color: L.tx, textAlign: "center" }}>{s(d.nombre)}</div>
      </Aparece>
      {d.linea ? (
        <Aparece t={t} ti={ti + 2 * p.ritmo.escalon}>
          {robles ? <Pildora txt={s(d.linea)} L={L} /> : (
            <div style={{ fontFamily: L.F("semi"), fontWeight: L.W(600), fontSize: encaja(s(d.linea), 42, 24), color: L.tx2, textAlign: "center" }}>{s(d.linea)}</div>
          )}
        </Aparece>
      ) : null}
    </div>
  );
};

const Titulo: Cuerpo = ({ p, t, L }) => {
  const d = p.datos;
  const ti = p.ritmo.entra;
  const tg = ti + (d.chico ? p.ritmo.escalon : 0);
  const g = s(d.grande);
  const robles = L.tema.estilo === "robles";
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", height: "100%", gap: 6 }}>
      {d.chico ? (
        <Aparece t={t} ti={ti}>
          <div style={{ fontFamily: robles ? L.F("serif") : L.F("bold"), fontStyle: robles ? "italic" : undefined, fontWeight: L.W(700),
            fontSize: encaja(s(d.chico), robles ? 72 : 52, 24), color: robles ? L.tx : L.tx2 }}>{s(d.chico)}</div>
        </Aparece>
      ) : null}
      <Aparece t={t} ti={tg}>
        <div style={{ position: "relative", lineHeight: 1.05, marginTop: 4 }}>
          {!robles && (
            <div style={{ position: "absolute", left: -14, right: -14, bottom: 10, height: "30%", background: L.tema.acento, borderRadius: 8,
              transformOrigin: "left", transform: `scaleX(${cubic((t - tg - 0.12) / 0.4)})` }} />
          )}
          <span style={{ position: "relative" }}>
            <Cromado txt={robles ? g.toLowerCase() : g} fs={encaja(g, robles ? 150 : 170, robles ? 11 : 9)} t={t} ti={tg} L={L} font={robles ? L.F("black") : undefined} />
          </span>
        </div>
      </Aparece>
      {d.pildora ? <Aparece t={t} ti={tg + p.ritmo.escalon} style={{ marginTop: 20 }}><Pildora txt={s(d.pildora)} L={L} /></Aparece> : null}
    </div>
  );
};

const Barras: Cuerpo = ({ p, t, L }) => {
  const items = (p.datos.items ?? []) as Record<string, unknown>[];
  const max = Number(p.datos.max ?? Math.max(1, ...items.map((i) => Number(i.valor ?? 0))));
  const dest = Number(p.datos.destacar ?? items.length - 1);
  const alto = 330;
  const robles = L.tema.estilo === "robles";
  return (
    <div style={{ display: "flex", alignItems: "flex-end", justifyContent: "center", gap: 46, height: "100%", paddingBottom: 10 }}>
      {items.map((it, i) => {
        const ti = p.ritmo.entra + i * p.ritmo.escalon;
        const u = cubic((t - ti) / p.ritmo.cuenta);
        const v = Number(it.valor ?? 0);
        const col = i === dest ? L.ac : L.sobreAzul ? "rgba(255,255,255,0.3)" : "#C9D2DE";
        return (
          <div key={i} style={{ display: "flex", flexDirection: "column", alignItems: "center", width: 200 }}>
            <div style={{ fontFamily: L.F("black"), fontSize: 64, color: L.tx, opacity: ease((t - ti) * 4) }}>
              {fmt(v * u)}
              {s(it.sufijo)}
            </div>
            <div style={{ width: 150, height: (alto * v * u) / max, background: col, borderRadius: robles ? "14px 14px 4px 4px" : "16px 16px 6px 6px", marginTop: 8 }} />
            <div style={{ fontFamily: robles ? L.F("mono") : L.F("bold"), fontWeight: L.W(700), fontSize: encaja(s(it.rotulo), 36, 10), color: L.tx, marginTop: 14, textAlign: "center" }}>
              {s(it.rotulo)}
            </div>
          </div>
        );
      })}
    </div>
  );
};

// KARAOKE (el ejemplo, 41-44 s: «fondo pleno azul… cada palabra se resalta en blanco brillante al compás del habla»):
// TODO el texto a la vista desde que entra, atenuado (se puede leer desde el principio) y cada palabra se ENCIENDE
// cuando la voz la dice. `_palabras` = instante de cada palabra (Python).
const Karaoke: Cuerpo = ({ p, t, L }) => {
  const txt = s(p.datos.texto);
  const pal = (p.datos._palabras ?? []) as { texto: string; t: number }[];
  const fs = encaja(txt, 88, 22);
  return (
    <Aparece t={t} ti={p.ritmo.entra} style={{ height: "100%" }}>
      <div
        style={{
          height: "100%",
          display: "flex",
          flexWrap: "wrap",
          alignContent: "center",
          justifyContent: "center",
          gap: `${fs * 0.16}px ${fs * 0.28}px`,
          fontFamily: L.F("black"),
          fontWeight: L.W(800),
          fontSize: fs,
          lineHeight: 1.05,
          textTransform: "uppercase",
          textAlign: "center",
        }}
      >
        {pal.map((w, i) => {
          const u = ease((t + p.t0 - w.t) / 0.08);
          return (
            <span key={i} style={{ color: L.tx, opacity: (L.sobreAzul ? 0.35 : 0.25) + (L.sobreAzul ? 0.65 : 0.75) * u }}>
              {w.texto}
            </span>
          );
        })}
      </div>
    </Aparece>
  );
};

// CONTEO (03-10, FOUNDER-R3-GOTAS: el conteo de gotas de la demostración; la ref: «matriz de checks que se llena»):
// cápsula chica con `total` puntos que se encienden cuando la voz dice cada número (`_ticks`, tiempos absolutos) y la
// cifra «n/total» en mono. Va como INSERT en la banda del subtítulo (Python da la caja): no tapa la demostración.
const Conteo: Cuerpo = ({ p, t, L }) => {
  const total = Number(p.datos.total ?? 15);
  const ticks = (p.datos._ticks ?? []) as { n: number; t: number }[];
  const T = t + p.t0;
  let n = 0, tn = p.t0;
  for (const k of ticks) if (T >= k.t && k.n > n) { n = k.n; tn = k.t; }
  const u = ease((T - tn) / 0.12); // cada número: la cifra hace pop y la barra avanza
  const prev = ticks.filter((k) => k.n < n).reduce((m, k) => Math.max(m, k.n), 0);
  const frac = (prev + (n - prev) * cubic((T - tn) / 0.25)) / total;
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", height: "100%", gap: 8 }}>
      <div style={{ fontFamily: L.F("mono"), fontWeight: L.W(500), fontSize: 40, lineHeight: 1, color: L.tx,
        transform: `scale(${1 + 0.18 * (1 - u)})` }}>
        <span style={{ color: L.tema.acento }}>{n}</span>
        {`/${total}`}
      </div>
      <div style={{ width: "100%", height: 8, borderRadius: 4, background: L.tema.borde, overflow: "hidden" }}>
        <div style={{ width: `${frac * 100}%`, height: "100%", background: L.tema.acento }} />
      </div>
    </div>
  );
};

const CUERPOS: Record<P["tipo"], Cuerpo> = {
  conteo: Conteo,
  karaoke: Karaoke,
  contador: Contador,
  comparacion: Comparacion,
  lista: Lista,
  linea_tiempo: LineaTiempo,
  producto: Producto,
  titulo: Titulo,
  barras: Barras,
};

export const Placa: React.FC<{ p: P; tema: Tema }> = ({ p, tema }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const T = frame / fps;
  if (T < p.t0 || T >= p.t1) return null;
  const t = T - p.t0;
  const resto = p.t1 - T;
  const [w, h] = p.diseno;
  const [x0, y0, x1, y1] = p.caja;
  const k = Math.min((x1 - x0) / w, (y1 - y0) / h);
  const L = look(p, tema);
  const robles = tema.estilo === "robles";
  const entra = cubic(t / 0.3); // la tarjeta: 94 %→100 % + fundido + desenfoque (como los textos del ejemplo)
  // salida: corte seco con el fondo (la ref); en videomm/insert, fundido corto
  const sale = robles && p.modo === "full" ? 1 : clamp(resto / p.ritmo.sale);
  const borroso = 8 * (1 - ease(t / 0.18)) + 6 * (1 - sale);
  const tarjeta = !L.sobreAzul;
  const Cuerpo = CUERPOS[p.tipo];
  return (
    <div
      style={{
        position: "absolute",
        left: (x0 + x1) / 2 - (w * k) / 2,
        top: (y0 + y1) / 2 - (h * k) / 2,
        width: w,
        height: h,
        transformOrigin: "top left",
        transform: `scale(${k * (0.94 + 0.06 * entra) * (0.96 + 0.04 * sale)})`,
        opacity: ease(t / 0.18) * sale,
        filter: borroso > 0.05 ? `blur(${borroso}px)` : undefined,
      }}
    >
      <div
        style={{
          width: w,
          height: h,
          boxSizing: "border-box",
          padding: p.tipo === "conteo" ? 14 : 48,
          borderRadius: tema.radio,
          background: tarjeta ? tema.tarjeta : "transparent",
          border: tarjeta && robles ? `1.5px solid ${tema.borde}` : undefined,
          boxShadow: !tarjeta ? "none" : robles ? "0 22px 60px rgba(17,24,39,0.14), 0 2px 8px rgba(17,24,39,0.06)" : "0 28px 80px rgba(0,0,0,.42)",
          overflow: "hidden",
        }}
      >
        <Cuerpo p={p} t={t} L={L} />
      </div>
    </div>
  );
};
