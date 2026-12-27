import { AbsoluteFill, Audio, Img, OffthreadVideo, staticFile } from "remotion";
import { Linea, Marca, ajusta } from "./Reel";

/** Reel con mundo propio: la imagen es una composición única de HyperFrames (hyperframes/m-<id>.html). */
export type GuionMundo = {
  id: string; fps: number; duracion: number; sector: string;
  mundo: { bg: string; tinta: string; acento: string; grande: string; a: string; b: string; c: string; img: (string | number)[] };
};
export const Mundo = (g: GuionMundo) => (
  <AbsoluteFill style={{ background: g.mundo.bg }}>
    <OffthreadVideo muted src={staticFile(`${g.id}-mundo.mp4`)} />
    <Audio src={staticFile(`${g.id}-mezcla.wav`)} />
  </AbsoluteFill>
);
export const PortadaMundo = (g: GuionMundo) => {
  const m = g.mundo, [n, x, y, w] = m.img;
  return <AbsoluteFill style={{ background: m.bg, color: m.tinta }}>
    <Img src={staticFile(`m/${n}.png`)} style={{ position: "absolute", left: Number(x), top: Number(y), width: Number(w), maxWidth: "none" }} />
    <Marca texto={g.sector.startsWith("=") ? g.sector.slice(1) : `CASO REAL · ${g.sector}`} />
    <Linea y={400} size={ajusta(m.grande, 430, 900)} peso={700} color={m.acento} estilo={{ left: 62 }}>{m.grande}</Linea>
    <Linea y={800} size={ajusta(m.a, 112, 880, 500)}>{m.a}</Linea>
    <Linea y={910} size={ajusta(m.b, 112, 880, 500)}>{m.b}</Linea>
    <Linea y={1015} size={ajusta(m.c, 236)} peso={700} estilo={{ left: 70 }}>{m.c}</Linea>
  </AbsoluteFill>;
};
