import type { CSSProperties, ReactNode } from "react";
import { AbsoluteFill, Audio, Easing, Freeze, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import type guionEjemplo from "../../guiones/la-victoria.json";

export type Guion = typeof guionEjemplo;

const PAPEL = "#f3f1ec", TINTA = "#101014", VIOLETA = "#6d28d9", LILA = "#a78bfa";
const SANS = "Instrument Sans", MONO = "Geist Mono";

if (typeof document !== "undefined") {
  const h = delayRender("fuentes");
  Promise.all([
    new FontFace(SANS, `url(${staticFile("instrument-sans-latin.woff2")})`, { weight: "400 700" }).load(),
    new FontFace(MONO, `url(${staticFile("geist-mono-latin.woff2")})`, { weight: "400 700" }).load(),
  ]).then((fs) => { fs.forEach((f) => document.fonts.add(f)); continueRender(h); });
}

const L = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
/** Segundos dentro de la escena actual. */
const useT = () => useCurrentFrame() / useVideoConfig().fps;
/** Muelle que arranca en el segundo t. */
const useMuelle = (t: number, damping = 13, stiffness = 190) => {
  const f = useCurrentFrame(), { fps } = useVideoConfig();
  return spring({ frame: f - Math.round(t * fps), fps, config: { damping, stiffness, mass: 0.7 } });
};

const Rejilla = ({ color }: { color: string }) => (
  <AbsoluteFill style={{ opacity: 0.07, backgroundImage: `linear-gradient(${color} 1px,transparent 1px),linear-gradient(90deg,${color} 1px,transparent 1px)`, backgroundSize: "120px 120px", backgroundPosition: "0 -1px" }} />
);
const Marca = ({ texto }: { texto: string }) => (
  <div style={{ position: "absolute", left: 80, top: 236, display: "flex", alignItems: "center", gap: 20, font: `500 27px "${MONO}"`, letterSpacing: ".06em", whiteSpace: "nowrap" }}>
    <b style={{ display: "grid", placeItems: "center", width: 58, height: 58, border: "3px solid currentColor", fontSize: 25, letterSpacing: 0, boxSizing: "border-box" }}>CA</b>{texto}
  </div>
);
const Linea = ({ y, size, peso = 500, t = -1, color, children, estilo }: { y: number; size: number; peso?: number; t?: number; color?: string; children: ReactNode; estilo?: CSSProperties }) => {
  const m = useMuelle(t);
  return <div style={{ position: "absolute", left: 80, top: y, whiteSpace: "nowrap", fontFamily: SANS, fontWeight: peso, fontSize: size, lineHeight: 0.95, letterSpacing: peso > 600 ? "-.06em" : "-.05em", wordSpacing: ".09em", color, opacity: t < 0 ? 1 : interpolate(m, [0, 0.35], [0, 1], L), transform: t < 0 ? undefined : `translateY(${(1 - m) * size * 0.7}px)`, ...estilo }}>{children}</div>;
};
/** Revela la escena abriendo un disco violeta desde un punto: enlaza con los discos de HyperFrames. */
const Disco = ({ x, y, dur = 0.3, children }: { x: number; y: number; dur?: number; children: ReactNode }) => {
  const t = useT(), r = (d: number) => interpolate(t, [d, d + dur], [0, 2100], { ...L, easing: Easing.in(Easing.quad) });
  return <>
    <AbsoluteFill style={{ background: VIOLETA, clipPath: `circle(${r(0) + 420}px at ${x}px ${y}px)` }} />
    <AbsoluteFill style={{ clipPath: `circle(${r(0.1)}px at ${x}px ${y}px)` }}>{children}</AbsoluteFill>
  </>;
};

const COLS = 18, PASO = 49;
/** Un punto por reserva. Se encienden exactamente `tope`, con p de 0 a 1; el resto, apagados. */
const Puntos = ({ total, visibles, tope = 0, p = 0, on, off }: { total: number; visibles: number; tope?: number; p?: number; on: string; off: string }) => (
  <svg width={COLS * PASO} height={Math.ceil(total / COLS) * PASO} style={{ position: "absolute", left: 84, top: 848 }}>
    {Array.from({ length: total }, (_, i) => {
      const s = Math.min(1, Math.max(0, visibles - i) / 9), e = i < tope ? Math.min(1, Math.max(0, p * (tope + 6) - i) / 6) : 0;
      const pop = 1 + 0.45 * Math.sin(Math.PI * e);
      return <circle key={i} cx={(i % COLS) * PASO + 24} cy={Math.floor(i / COLS) * PASO + 24} r={(s > 0 ? 5 + 12 * s : 5) * pop} fill={e > 0 ? on : off} opacity={s > 0 ? 1 : 0.25} />;
    })}
  </svg>
);

const Total = ({ g }: { g: Guion }) => {
  const t = useT(), x = g.textos.total, p = interpolate(t, [0.35, 2.8], [0, 1], { ...L, easing: Easing.inOut(Easing.quad) });
  return <Disco x={420} y={760}>
    <AbsoluteFill style={{ background: PAPEL, color: TINTA }}>
      <Rejilla color={TINTA} /><Marca texto={x.periodo} />
      <Linea y={348} size={88} t={0.12}>{x.lugar}</Linea>
      <Linea y={452} size={290} peso={700} t={0.3} color={VIOLETA} estilo={{ fontVariantNumeric: "tabular-nums", left: 68 }}>{Math.round(p * g.datos.total)}</Linea>
      <Linea y={730} size={84} t={2.7}>{x.que}</Linea>
      <Puntos total={g.datos.total} visibles={p * (g.datos.total + 9)} on={VIOLETA} off={TINTA} />
    </AbsoluteFill>
  </Disco>;
};

const Cerrado = ({ g }: { g: Guion }) => {
  const t = useT(), x = g.textos.cerrado, { total, destacado } = g.datos;
  const noche = interpolate(t, [0, 0.26], [100, 0], { ...L, easing: Easing.inOut(Easing.cubic) });
  const p = interpolate(t, [0.05, 0.85], [0, 1], { ...L, easing: Easing.out(Easing.cubic) });
  const golpe = 1 + 0.07 * Math.sin(Math.PI * interpolate(t, [0.8, 1.05], [0, 1], L));
  return <AbsoluteFill>
    <AbsoluteFill style={{ background: PAPEL }}><Rejilla color={TINTA} /><Puntos total={total} visibles={total + 9} on={LILA} off={TINTA} /></AbsoluteFill>
    <AbsoluteFill style={{ background: TINTA, color: PAPEL, clipPath: `inset(${noche}% 0 0 0)` }}>
      <Rejilla color={PAPEL} /><Marca texto={g.textos.total.periodo} />
      <Linea y={312} size={310} peso={700} color={LILA} estilo={{ left: 62, fontVariantNumeric: "tabular-nums", transform: `scale(${golpe})`, transformOrigin: "0 50%" }}>{Math.round(p * destacado)}</Linea>
      <Linea y={606} size={84} t={1.15}>{x.que}</Linea>
      <Linea y={688} size={130} peso={700} t={1.85}>{x.fuerte}</Linea>
      <Puntos total={total} visibles={total + 9} tope={destacado} p={p} on={LILA} off="#34343e" />
    </AbsoluteFill>
  </AbsoluteFill>;
};

const Ojo = ({ g }: { g: Guion }) => {
  const x = g.textos.ojo, t = useT();
  return <AbsoluteFill style={{ clipPath: `circle(${interpolate(t, [0, 0.24], [400, 2100], { ...L, easing: Easing.in(Easing.quad) })}px at 460px 1230px)` }}>
    <AbsoluteFill style={{ background: VIOLETA, color: "#fff" }}>
      <Rejilla color="#fff" />
      <Linea y={330} size={330} peso={700} t={0.04} estilo={{ left: 66 }}>{x.a}</Linea>
      <Linea y={760} size={130} t={0.62}>{x.b}</Linea>
      <Linea y={895} size={164} peso={700} t={1.3}>{x.c}</Linea>
      <Linea y={1120} size={56} peso={600} t={1.7} estilo={{ background: TINTA, padding: "26px 34px", borderRadius: 24, letterSpacing: "-.03em" }}>{x.matiz}</Linea>
      <div style={{ position: "absolute", left: 80, top: 1320, width: 800, font: `500 30px/1.45 "${MONO}"`, opacity: interpolate(t, [0.3, 0.5], [0, 0.92], L) }}>{x.fuente}</div>
    </AbsoluteFill>
  </AbsoluteFill>;
};

const Perdida = ({ i, t }: { i: number; t: number }) => {
  const m = useMuelle(t, 15);
  return <div style={{ position: "absolute", left: 80, top: 960 + i * 132, width: 780, height: 112, borderRadius: 26, background: "#24242c", display: "flex", alignItems: "center", gap: 28, padding: "0 32px", boxSizing: "border-box", opacity: m, transform: `translateX(${(1 - m) * 500}px)`, fontFamily: SANS, fontWeight: 600, fontSize: 44, letterSpacing: "-.03em", color: PAPEL }}>
    <svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke={LILA} strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M4 7l8 7 8-7M4 7h6M4 7v6" /></svg>
    Llamada perdida
  </div>;
};
const Pregunta = ({ g }: { g: Guion }) => {
  const x = g.textos.pregunta, t = useT(), cta = useMuelle(2.5, 14);
  const sube = interpolate(t, [0, 0.22], [100, 0], { ...L, easing: Easing.inOut(Easing.cubic) });
  return <AbsoluteFill style={{ background: TINTA, color: PAPEL, clipPath: `inset(${sube}% 0 0 0)` }}>
    <Rejilla color={PAPEL} /><Marca texto="@casosagentes" />
    <Linea y={360} size={104} t={0.5}>{x.a}</Linea>
    <Linea y={465} size={180} peso={700} t={1.2}>{x.b}</Linea>
    <Linea y={640} size={236} peso={700} t={1.62} color={LILA} estilo={{ left: 70 }}>{x.c}</Linea>
    {[0.12, 0.75, 1.4].map((s, i) => <Perdida key={i} i={i} t={s} />)}
    <div style={{ position: "absolute", left: 80, top: 1376, height: 120, padding: "0 40px", display: "flex", alignItems: "center", borderRadius: 60, background: PAPEL, color: TINTA, fontFamily: SANS, fontWeight: 700, fontSize: 46, letterSpacing: "-.035em", whiteSpace: "nowrap", opacity: Math.min(1, cta * 2), transform: `scale(${0.7 + 0.3 * cta})`, transformOrigin: "0 50%" }}>{x.cta} →</div>
  </AbsoluteFill>;
};

export const Reel = (g: Guion) => {
  const { fps } = useVideoConfig(), e = g.escenas, f = (s: number) => Math.round(s * fps);
  const S = (id: keyof Guion["escenas"], hasta: number, hijo: ReactNode) => <Sequence key={id} name={id} from={f(e[id])} durationInFrames={f(hasta) - f(e[id])}>{hijo}</Sequence>;
  const clip = (n: string) => <OffthreadVideo muted src={staticFile(`hf-${n}.mp4`)} />;
  const cola = 0.4; // la escena saliente sigue debajo mientras se abre la siguiente
  return <AbsoluteFill style={{ background: TINTA }}>
    <Sequence from={f(e.total) - 1} durationInFrames={f(cola)}><Congelado n="gancho" s={e.total - e.gancho} /></Sequence>
    {S("gancho", e.total, clip("gancho"))}
    {S("total", e.cerrado, <Total g={g} />)}
    {S("cerrado", e.llamada, <Cerrado g={g} />)}
    <Sequence from={f(e.ojo) - 1} durationInFrames={f(cola)}><Congelado n="llamada" s={e.ojo - e.llamada} /></Sequence>
    {S("llamada", e.ojo, clip("llamada"))}
    <Sequence from={f(e.pregunta)} durationInFrames={f(cola)}><AbsoluteFill style={{ background: VIOLETA }} /></Sequence>
    {S("ojo", e.pregunta, <Ojo g={g} />)}
    {S("pregunta", g.duracion, <Pregunta g={g} />)}
    <Audio src={staticFile("mezcla.wav")} />
  </AbsoluteFill>;
};
/** Último fotograma de una escena de HyperFrames, para que el corte no deje hueco. */
const Congelado = ({ n, s }: { n: string; s: number }) => {
  const { fps } = useVideoConfig();
  return <Freeze frame={Math.round(s * fps) - 1}><OffthreadVideo muted src={staticFile(`hf-${n}.mp4`)} /></Freeze>;
};

export const Portada = (g: Guion) => (
  <AbsoluteFill style={{ background: TINTA, color: PAPEL }}>
    <Rejilla color={PAPEL} /><Marca texto={`CASO REAL · ${g.textos.sector}`} />
    <Linea y={400} size={430} peso={700} color={LILA} estilo={{ left: 56 }}>{g.datos.destacado}</Linea>
    <Linea y={800} size={112}>reservas con</Linea>
    <Linea y={910} size={112}>el restaurante</Linea>
    <Linea y={1015} size={236} peso={700} estilo={{ left: 70 }}>cerrado.</Linea>
    <div style={{ position: "absolute", left: 400, top: 1310, width: 640, height: 640, borderRadius: "50%", background: VIOLETA }} />
    <Img src={staticFile("telefono.png")} style={{ position: "absolute", left: 330, top: 1290, width: 700 }} />
  </AbsoluteFill>
);
