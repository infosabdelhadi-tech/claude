import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring} from 'remotion';
import {PromoProps, SAFE} from '../utils/types';
import {serif, colors} from '../utils/theme';

export const ProductReveal: React.FC<{reveal: PromoProps['reveal']; length: number}> = ({reveal, length}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const s = spring({frame, fps, config: {damping: 18, stiffness: 90}});
  const drift = interpolate(frame, [0, length * fps], [0, 1]);
  const cw = 470, ch = cw * 1.5448;
  const fade = (a: number) => interpolate(frame, [a * fps, a * fps + 14], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 35%,#5a4430,#1b1420 80%)', alignItems: 'center'}}>
      <div style={{position: 'absolute', top: SAFE.top + 20, width: cw, height: ch,
        transform: `perspective(1800px) rotateY(${interpolate(drift, [0, 1], [-9, 5])}deg) scale(${0.86 + 0.14 * s + drift * 0.05})`,
        opacity: s, boxShadow: '0 50px 80px rgba(0,0,0,.7), 18px 30px 60px rgba(0,0,0,.5)'}}>
        <Img src={staticFile(reveal.cover)} style={{width: '100%', height: '100%'}} />
        <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(115deg,rgba(255,255,255,.18),transparent 35%)'}} />
      </div>
      <div style={{position: 'absolute', top: SAFE.top + 20 + ch + 50, left: SAFE.side, right: SAFE.side, textAlign: 'center'}}>
        <div style={{fontFamily: serif, fontStyle: 'italic', fontSize: 52, color: '#fff', opacity: fade(0.6)}}>{reveal.message}</div>
        <div style={{display: 'inline-block', marginTop: 34, padding: '16px 40px', borderRadius: 60, background: colors.yellow,
          fontFamily: serif, fontWeight: 700, fontSize: 48, color: colors.ink, opacity: fade(2.5)}}>{reveal.cta}</div>
      </div>
    </AbsoluteFill>
  );
};
