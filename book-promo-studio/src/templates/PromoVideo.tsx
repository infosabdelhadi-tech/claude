import React from 'react';
import {AbsoluteFill, Sequence, Audio, staticFile} from 'remotion';
import {PromoProps, FPS} from '../utils/types';
import {Hook} from '../scenes/Hook';
import {PageReading} from '../scenes/PageReading';
import {ProductReveal} from '../scenes/ProductReveal';
import {Subtitles} from '../components/Subtitles';

export const PromoVideo: React.FC<PromoProps> = (p) => {
  const f = (s: number) => Math.round(s * FPS);
  const items = p.reading;
  const readLen = p.revealStart - p.hookEnd;
  const slot = readLen / items.length;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Sequence from={0} durationInFrames={f(p.hookEnd)}><Hook hook={p.hook} length={p.hookEnd} /></Sequence>
      {items.map((it, i) => (
        <Sequence key={i} from={f(p.hookEnd + i * slot)} durationInFrames={f(slot)}>
          <PageReading item={it} offset={p.hookEnd + i * slot} length={slot} />
        </Sequence>
      ))}
      <Sequence from={f(p.revealStart)} durationInFrames={f(p.durationSec - p.revealStart)}>
        <ProductReveal reveal={p.reveal} length={p.durationSec - p.revealStart} />
      </Sequence>
      <Subtitles words={p.words} />
      {p.audio && <Audio src={staticFile(p.audio)} />}
    </AbsoluteFill>
  );
};
