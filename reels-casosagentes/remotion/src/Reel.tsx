import type { CSSProperties, ReactNode } from "react";
import { AbsoluteFill, Audio, Easing, Freeze, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import type guionEjemplo from "../../guiones/la-victoria.json";

type Ejemplo = typeof guionEjemplo;
/** `contraste` y `como` solo existen en los casos largos; los cortos van de `dato` a `ojo`. */
export type Guion = Omit<Ejemplo, "escenas" | "dato" | "contraste" | "como"> & {
  escenas: { gancho: number; dato: number; ojo: number; reto: number; contraste?: number; como?: number };
  dato: Ejemplo["dato"] & { tope?: number; sufijo?: string; objeto?: string };
  contraste?: Ejemplo["contraste"]; como?: Ejemplo["como"];
};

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
export const Marca = ({ texto }: { texto: string }) => (
  <div style={{ position: "absolute", left: 80, top: 236, display: "flex", alignItems: "center", gap: 20, font: `500 27px "${MONO}"`, letterSpacing: ".06em", whiteSpace: "nowrap" }}>
    <b style={{ display: "grid", placeItems: "center", width: 58, height: 58, border: "3px solid currentColor", fontSize: 25, letterSpacing: 0, boxSizing: "border-box" }}>CA</b>{texto}
  </div>
);
export const Linea = ({ y, size, peso = 500, t = -1, color, children, estilo }: { y: number; size: number; peso?: number; t?: number; color?: string; children: ReactNode; estilo?: CSSProperties }) => {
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

/** Ancho real del texto, para que las palabras gigantes llenen siempre la misma caja. */
export const ajusta = (texto: string, max: number, ancho = 880, peso = 700) => {
  if (typeof document === "undefined") return max;
  const c = document.createElement("canvas").getContext("2d")!;
  c.font = `${peso} 100px "${SANS}"`; c.letterSpacing = peso > 600 ? "-6px" : "-4.5px";
  return Math.min(max, Math.floor((100 * ancho) / c.measureText(texto).width));
};

/** Lado de cada celda: llena el ancho sin pasarse de alto. */
const tam = ({ dato: { total, columnas } }: Guion) => Math.min(882 / columnas, 740 / Math.ceil(total / columnas), total >= 40 ? 100 : 200);
/** Un punto por unidad. Se encienden exactamente `tope`, con p de 0 a 1; el resto, apagados. */
const Puntos = ({ g, visibles, tope = 0, p = 0, on, off }: { g: Guion; visibles: number; tope?: number; p?: number; on: string; off: string }) => {
  const { total, columnas: cols } = g.dato, paso = tam(g), R = paso * 0.35;
  return <svg width={cols * paso} height={Math.ceil(total / cols) * paso} style={{ position: "absolute", left: 80, top: 848, overflow: "visible" }}>
    {Array.from({ length: total }, (_, i) => {
      const s = Math.min(1, Math.max(0, visibles - i) / (total / 30)), e = i < tope ? Math.min(1, Math.max(0, p * (tope + 6) - i) / 6) : 0;
      const pop = 1 + 0.45 * Math.sin(Math.PI * e);
      return <circle key={i} cx={(i % cols) * paso + paso / 2} cy={Math.floor(i / cols) * paso + paso / 2} r={R * (s > 0 ? 0.3 + 0.7 * s : 0.3) * pop} fill={e > 0 ? on : off} opacity={s > 0 ? 1 : 0.25} />;
    })}
  </svg>;
};
const Leyenda = ({ g }: { g: Guion }) => {
  const { total, columnas } = g.dato, alto = Math.ceil(total / columnas) * tam(g);
  return <div style={{ position: "absolute", left: 90, top: 862 + alto, font: `500 28px "${MONO}"`, opacity: 0.7, whiteSpace: "nowrap" }}>{g.dato.leyenda}</div>;
};

const Dato = ({ g }: { g: Guion }) => {
  const t = useT(), d = g.dato, [ta, t0, t1, tc] = d.t;
  const p = interpolate(t, [t0, t1], [0, 1], { ...L, easing: d.tipo === "hora" ? Easing.linear : Easing.inOut(Easing.quad) });
  const min = Math.round((p * 480) / 10) * 10, hora = `${String(9 + Math.floor(min / 60)).padStart(2, "0")}:${String(min % 60).padStart(2, "0")}`;
  const cuantos = d.tipo === "vacia" ? 1 - p : p, cifra = d.tipo === "hora" ? (t < t1 ? hora : d.final) : `${Math.round(cuantos * (d.tope ?? d.total))}${d.sufijo ?? ""}`;
  const sale = useMuelle(0.3, 14), golpe = useMuelle(t1, 9, 260), esc = t < t1 ? 1 : 1.25 - 0.25 * golpe;
  return <Disco x={540} y={1280}>
    <AbsoluteFill style={{ background: PAPEL, color: TINTA }}>
      <Rejilla color={TINTA} /><Marca texto={d.marca} />
      <Linea y={348} size={ajusta(d.a, 88, 880, 500)} t={ta}>{d.a}</Linea>
      <Linea y={452} size={ajusta(d.final, 290)} peso={700} t={d.tipo === "vacia" ? 0.3 : t0 - 0.05} color={VIOLETA} estilo={{ fontVariantNumeric: "tabular-nums", left: 68 }}><span style={{ display: "inline-block", transform: `scale(${esc})`, transformOrigin: "0 60%" }}>{cifra}</span></Linea>
      <Linea y={730} size={ajusta(d.c, 84, 880, 500)} t={tc}>{d.c}</Linea>
      {d.tope ? <Puntos g={g} visibles={d.total * 2} tope={d.tope} p={p} on={VIOLETA} off="#d3d0da" /> : <Puntos g={g} visibles={cuantos * d.total * (1 + 1 / 30)} on={VIOLETA} off={TINTA} />}<Leyenda g={g} />
      {d.objeto && <div style={{ position: "absolute", inset: 0, transform: `translateY(${110 + (1 - sale) * 260}px) scale(.74)`, transformOrigin: "540px 1280px" }}>
        <div style={{ position: "absolute", left: 110, top: 850, width: 860, height: 860, borderRadius: "50%", background: VIOLETA }} /><Objeto n={d.objeto} />
      </div>}
    </AbsoluteFill>
  </Disco>;
};

const Contraste = ({ g }: { g: Guion }) => {
  const t = useT(), x = g.contraste!, [t1, tb, tc] = x.t, num = /^\d+$/.test(x.grande);
  const noche = interpolate(t, [0, 0.26], [100, 0], { ...L, easing: Easing.inOut(Easing.cubic) });
  const p = interpolate(t, [0.05, t1], [0, 1], { ...L, easing: Easing.out(Easing.cubic) });
  const golpe = 1 + 0.07 * Math.sin(Math.PI * interpolate(t, [t1 - 0.05, t1 + 0.2], [0, 1], L));
  const lleno = g.dato.total * 2;
  return <AbsoluteFill>
    <AbsoluteFill style={{ background: PAPEL }}><Rejilla color={TINTA} /><Puntos g={g} visibles={lleno} on={LILA} off={TINTA} /></AbsoluteFill>
    <AbsoluteFill style={{ background: TINTA, color: PAPEL, clipPath: `inset(${noche}% 0 0 0)` }}>
      <Rejilla color={PAPEL} /><Marca texto={g.dato.marca} />
      <Linea y={312} size={ajusta(x.grande, 310)} peso={700} color={LILA} estilo={{ left: 66, fontVariantNumeric: "tabular-nums", transform: `scale(${golpe})`, transformOrigin: "0 50%" }}>{num ? Math.round(p * Number(x.grande)) : x.grande}</Linea>
      <Linea y={606} size={84} t={tb}>{x.b}</Linea>
      <Linea y={688} size={130} peso={700} t={tc}>{x.c}</Linea>
      <Puntos g={g} visibles={lleno} tope={x.destacado} p={p} on={LILA} off="#34343e" /><Leyenda g={g} />
    </AbsoluteFill>
  </AbsoluteFill>;
};

const Ojo = ({ g }: { g: Guion }) => {
  const x = g.ojo, t = useT(), [ta, tb, tm] = x.t;
  return <AbsoluteFill style={{ clipPath: `circle(${interpolate(t, [0, 0.24], [400, 2100], { ...L, easing: Easing.in(Easing.quad) })}px at 500px 1230px)` }}>
    <AbsoluteFill style={{ background: VIOLETA, color: "#fff" }}>
      <Rejilla color="#fff" />
      <Linea y={330} size={330} peso={700} t={0.04} estilo={{ left: 66 }}>Ojo:</Linea>
      <Linea y={760} size={ajusta(x.a, 116, 880, 500)} t={ta}>{x.a}</Linea>
      <Linea y={885} size={ajusta(x.b, 190)} peso={700} t={tb}>{x.b}</Linea>
      <Linea y={1130} size={56} peso={600} t={tm} estilo={{ background: TINTA, padding: "26px 34px", borderRadius: 24, letterSpacing: "-.03em" }}>{x.matiz}</Linea>
      <div style={{ position: "absolute", left: 80, top: 1320, width: 800, font: `500 30px/1.45 "${MONO}"`, opacity: interpolate(t, [0.3, 0.5], [0, 0.92], L) }}>{x.fuente}</div>
    </AbsoluteFill>
  </AbsoluteFill>;
};

/** «CASO REAL · SECTOR», salvo que el sector empiece por «=»: entonces va tal cual. */
const rotulo = ({ sector: s }: Guion) => (s.startsWith("=") ? s.slice(1) : `CASO REAL · ${s}`);

/** Mismos tamaños que en hyperframes/assets/comun.js, para que el objeto no salte entre escenas. */
const OBJETOS: Record<string, { w: number; x: number; y: number }> = { telefono: { w: 900, x: -460, y: -455 }, reloj: { w: 640, x: -320, y: -470 }, ordenador: { w: 900, x: -450, y: -380 }, libreta: { w: 980, x: -490, y: -330 }, mesa: { w: 920, x: -460, y: -320 } };
const Objeto = ({ n, giro = 0, minuto = 60, escala = 1 }: { n: string; giro?: number; minuto?: number; escala?: number }) => {
  const o = OBJETOS[n], r = o.w * 0.4;
  return <div style={{ position: "absolute", left: 540, top: 1280, width: 0, height: 0, transform: `rotate(${giro}deg) scale(${escala})` }}>
    <Img src={staticFile(`${n}.png`)} style={{ position: "absolute", width: o.w, maxWidth: "none", left: o.x, top: o.y }} />
    {n === "reloj" && <svg style={{ position: "absolute", left: o.x + o.w * 0.488 - r, top: o.y + o.w * 0.777 - r }} width={2 * r} height={2 * r} viewBox={`${-r} ${-r} ${2 * r} ${2 * r}`}>
      {Array.from({ length: 12 }, (_, i) => <rect key={i} x={-5} y={-r * 0.93} width={10} height={i % 3 ? 22 : 44} rx={4} fill={TINTA} transform={`rotate(${i * 30})`} />)}
      <rect x={-11} y={-r * 0.55} width={22} height={r * 0.62} rx={11} fill={TINTA} transform={`rotate(${270 + minuto / 12})`} />
      <rect x={-7} y={-r * 0.84} width={14} height={r * 0.94} rx={7} fill={VIOLETA} transform={`rotate(${minuto})`} /><circle r={19} fill={VIOLETA} />
    </svg>}
  </div>;
};
const BUCLE = 0.32;
/** Cierre: reto en dos golpes y vuelta al primer fotograma, para que el reel se repita sin corte. */
const Reto = ({ g }: { g: Guion }) => {
  const x = g.reto, t = useT(), [ta, tb, tc, tg, tp] = x.t, fin = g.duracion - g.escenas.reto;
  const sube = interpolate(t, [0, 0.22], [100, 0], { ...L, easing: Easing.inOut(Easing.cubic) });
  const flip = interpolate(t, [tg - 0.14, tg + 0.08], [430, 2100], { ...L, easing: Easing.in(Easing.quad) });
  const cta = useMuelle(tp, 14), g1 = useMuelle(tg, 11, 240), objeto = useMuelle(0.08, 13);
  const timbra = (a: number, b: number) => t > a && t < b ? 4 * Math.sin(t * 62) : 0;
  const giro = timbra(tc, tc + 0.45) + timbra(tp + 0.15, tp + 0.6), s1 = ajusta(x.g1, 270), s2 = ajusta(x.g2, 270);
  const cierra = interpolate(t, [fin - BUCLE, fin - 0.02], [2100, 430], { ...L, easing: Easing.out(Easing.cubic) });
  const vuelve = t >= fin - BUCLE;
  const escena = <AbsoluteFill style={{ background: TINTA, color: PAPEL, clipPath: `inset(${sube}% 0 0 0)` }}>
    <Rejilla color={PAPEL} /><Marca texto="@casosagentes" />
    <Linea y={336} size={ajusta(x.a, 112, 880, 500)} t={ta}>{x.a}</Linea>
    <Linea y={446} size={ajusta(x.b, 112, 880, 500)} t={tb}>{x.b}</Linea>
    <Linea y={562} size={ajusta(x.c, 200)} peso={700} t={tc} color={LILA} estilo={{ left: 74 }}>{x.c}</Linea>
    <div style={{ position: "absolute", left: 110, top: 850, width: 860, height: 860, borderRadius: "50%", background: VIOLETA, transform: `scale(${0.7 + 0.3 * objeto})` }} />
    <AbsoluteFill style={{ background: VIOLETA, color: "#fff", clipPath: t < tg - 0.14 ? "circle(0px)" : `circle(${flip}px at 540px 1280px)` }}>
      <Rejilla color="#fff" /><Marca texto="@casosagentes" />
      <Linea y={336} size={s1} peso={700} estilo={{ left: 72, transform: `scale(${1.1 - 0.1 * g1})`, transformOrigin: "0 50%" }}>{x.g1}</Linea>
      <Linea y={336 + s1 * 0.98} size={s2} peso={700} t={tg + (x.g2.length > 12 ? tp - tg - 0.12 : 0.22)} estilo={{ left: 74 }}>{x.g2}</Linea>
      <div style={{ position: "absolute", left: 110, top: 850, width: 860, height: 860, borderRadius: "50%", background: PAPEL }} />
    </AbsoluteFill>
    <Objeto n={x.objeto} giro={giro} escala={0.8 + 0.2 * objeto} />
    <div style={{ position: "absolute", left: 80, top: 1390, height: 128, padding: "0 46px", display: "flex", alignItems: "center", borderRadius: 64, background: LILA, color: TINTA, fontFamily: SANS, fontWeight: 700, fontSize: 56, letterSpacing: "-.035em", whiteSpace: "nowrap", opacity: Math.min(1, cta * 2), transform: `scale(${0.7 + 0.3 * cta})`, transformOrigin: "0 50%" }}>{x.cta}</div>
  </AbsoluteFill>;
  if (!vuelve) return escena;
  // el violeta se encoge hasta ser el disco del gancho, ya sobre su primer fotograma
  const { a1, a2 } = g.gancho, entra = interpolate(t, [fin - BUCLE + 0.06, fin - 0.04], [-420, 0], { ...L, easing: Easing.out(Easing.cubic) });
  return <AbsoluteFill style={{ background: PAPEL, color: TINTA }}>
    <Rejilla color={TINTA} />
    <AbsoluteFill style={{ background: VIOLETA, clipPath: `circle(${cierra}px at 540px 1280px)` }} />
    {t > fin - 0.1 && <Marca texto={rotulo(g)} />}
    <Linea y={336} size={ajusta(a1, 130, 880, 500)} estilo={{ transform: `translateY(${entra}px)` }}>{a1}</Linea>
    <Linea y={462} size={ajusta(a2, 300)} peso={700} estilo={{ transform: `translateY(${entra}px)`, letterSpacing: "-.065em" }}>{a2}</Linea>
    <Objeto n={g.gancho.objeto} minuto={0} />
  </AbsoluteFill>;
};

export const Reel = (g: Guion) => {
  const { fps } = useVideoConfig(), e = g.escenas, f = (s: number) => Math.round(s * fps);
  const S = (id: keyof Guion["escenas"], hasta: number, hijo: ReactNode) => <Sequence key={id} name={id} from={f(e[id]!)} durationInFrames={f(hasta) - f(e[id]!)}>{hijo}</Sequence>;
  const clip = (n: string) => <OffthreadVideo muted src={staticFile(`${g.id}-${n}.mp4`)} />;
  const cola = 0.4; // la escena saliente sigue debajo mientras se abre la siguiente
  return <AbsoluteFill style={{ background: TINTA }}>
    <Sequence from={f(e.dato) - 1} durationInFrames={f(cola)}><Congelado src={`${g.id}-gancho.mp4`} s={e.dato - e.gancho} /></Sequence>
    {S("gancho", e.dato, clip("gancho"))}
    {e.contraste === undefined || e.como === undefined ? <>
      <Sequence from={f(e.ojo) - 1} durationInFrames={f(cola)}><AbsoluteFill style={{ background: PAPEL }} /></Sequence>
      {S("dato", e.ojo, <Dato g={g} />)}
    </> : <>
      {S("dato", e.contraste, <Dato g={g} />)}
      {S("contraste", e.como, <Contraste g={g} />)}
      <Sequence from={f(e.ojo) - 1} durationInFrames={f(cola)}><Congelado src={`${g.id}-como.mp4`} s={e.ojo - e.como} /></Sequence>
      {S("como", e.ojo, clip("como"))}
    </>}
    <Sequence from={f(e.reto)} durationInFrames={f(cola)}><AbsoluteFill style={{ background: VIOLETA }} /></Sequence>
    {S("ojo", e.reto, <Ojo g={g} />)}
    {S("reto", g.duracion, <Reto g={g} />)}
    <Audio src={staticFile(`${g.id}-mezcla.wav`)} />
  </AbsoluteFill>;
};
/** Último fotograma de una escena de HyperFrames, para que el corte no deje hueco. */
const Congelado = ({ src, s }: { src: string; s: number }) => {
  const { fps } = useVideoConfig();
  return <Freeze frame={Math.round(s * fps) - 1}><OffthreadVideo muted src={staticFile(src)} /></Freeze>;
};

export const Portada = (g: Guion) => {
  const x = g.portada;
  return <AbsoluteFill style={{ background: TINTA, color: PAPEL }}>
    <Rejilla color={PAPEL} /><Marca texto={rotulo(g)} />
    <Linea y={400} size={ajusta(x.grande, 430, 900)} peso={700} color={LILA} estilo={{ left: 62 }}>{x.grande}</Linea>
    <Linea y={800} size={ajusta(x.a, 112, 880, 500)}>{x.a}</Linea>
    <Linea y={910} size={ajusta(x.b, 112, 880, 500)}>{x.b}</Linea>
    <Linea y={1015} size={ajusta(x.c, 236)} peso={700} estilo={{ left: 70 }}>{x.c}</Linea>
    <div style={{ position: "absolute", left: 400, top: 1310, width: 640, height: 640, borderRadius: "50%", background: VIOLETA }} />
    <div style={{ position: "absolute", inset: 0, transform: "translate(180px,400px) scale(.8)", transformOrigin: "540px 1280px" }}><Objeto n={x.objeto} /></div>
  </AbsoluteFill>;
};
