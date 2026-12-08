import React from "react";
import { Composition } from "remotion";
import { DonoraSmogShort, DONORA_FRAMES } from "./videos/donora/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="DonoraSmogShort" component={DonoraSmogShort} durationInFrames={DONORA_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
