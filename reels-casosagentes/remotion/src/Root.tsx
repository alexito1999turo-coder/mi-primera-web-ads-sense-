import { Composition, Still } from "remotion";
import guion from "../../guiones/la-victoria.json";
import mundo from "../../guiones/quien-firma.json";
import { Reel, Portada, type Guion } from "./Reel";
import { Mundo, PortadaMundo, type GuionMundo } from "./Mundo";

// Cada reel nuevo es un JSON en guiones/: se pasa con --props y la duración sale de él.
export const Root = () => (
  <>
    <Composition id="Reel" component={Reel} defaultProps={guion as Guion} fps={30} width={1080} height={1920} durationInFrames={675}
      calculateMetadata={({ props }) => ({ durationInFrames: Math.round(props.duracion * props.fps), fps: props.fps })} />
    <Still id="Portada" component={Portada} defaultProps={guion as Guion} width={1080} height={1920} />
    <Composition id="Mundo" component={Mundo} defaultProps={mundo as GuionMundo} fps={30} width={1080} height={1920} durationInFrames={540}
      calculateMetadata={({ props }) => ({ durationInFrames: Math.round(props.duracion * props.fps), fps: props.fps })} />
    <Still id="PortadaMundo" component={PortadaMundo} defaultProps={mundo as GuionMundo} width={1080} height={1920} />
  </>
);
