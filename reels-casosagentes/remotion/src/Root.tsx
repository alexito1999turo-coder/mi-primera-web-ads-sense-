import { Composition, Still } from "remotion";
import guion from "../../guiones/la-victoria.json";
import { Reel, Portada, type Guion } from "./Reel";

// Cada reel nuevo es un JSON en guiones/: se pasa con --props y la duración sale de él.
export const Root = () => (
  <>
    <Composition id="Reel" component={Reel} defaultProps={guion as Guion} fps={30} width={1080} height={1920} durationInFrames={645}
      calculateMetadata={({ props }) => ({ durationInFrames: Math.round(props.duracion * props.fps), fps: props.fps })} />
    <Still id="Portada" component={Portada} defaultProps={guion as Guion} width={1080} height={1920} />
  </>
);
