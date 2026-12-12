import React from 'react';
import {AbsoluteFill, Img, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig, interpolate} from 'remotion';
import {PromoProps, SAFE} from '../utils/types';
import {serif, colors} from '../utils/theme';

export const Hook: React.FC<{hook: PromoProps['hook']; length: number}> = ({hook, length}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const isVideo = !!hook.background && /\.(mp4|mov|webm)$/i.test(hook.background);
  const zoom = isVideo ? 1 : interpolate(frame, [0, length * fps], [1.04, 1.16]);
  return (
    <AbsoluteFill style={{background: colors.night}}>
      {hook.background && (
        <AbsoluteFill style={{transform: `scale(${zoom})`}}>
          {hook.fit === 'blur' ? (
            <>
              <Img src={staticFile(hook.background)} style={{position: 'absolute', inset: -80, width: 'calc(100% + 160px)', height: 'calc(100% + 160px)', objectFit: 'cover', filter: 'blur(40px) brightness(.65)'}} />
              <Img src={staticFile(hook.background)} style={{position: 'absolute', left: 0, top: 170, width: '100%', objectFit: 'cover', boxShadow: '0 30px 80px rgba(0,0,0,.6)'}} />
            </>
          ) : /\.(mp4|mov|webm)$/i.test(hook.background)
            ? <OffthreadVideo src={staticFile(hook.background)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
            : <Img src={staticFile(hook.background)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />}
        </AbsoluteFill>
      )}
      <AbsoluteFill style={{background: 'linear-gradient(180deg,rgba(0,0,0,.35),rgba(0,0,0,.15) 40%,rgba(0,0,0,.6))'}} />
      <AbsoluteFill style={{justifyContent: 'center', padding: `${SAFE.top}px ${SAFE.side}px ${SAFE.bottom}px`}}>
        {hook.lines.map((l, i) => {
          const o = interpolate(frame, [i * 0.9 * fps, i * 0.9 * fps + 10], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
          return <div key={i} style={{fontFamily: serif, fontStyle: 'italic', fontWeight: 600, fontSize: 96, lineHeight: 1.15,
            color: '#fff', textAlign: 'center', opacity: o, transform: `translateY(${(1 - o) * 24}px)`, marginBottom: 28,
            textShadow: '0 4px 22px rgba(0,0,0,.8)'}}>{l}</div>;
        })}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
