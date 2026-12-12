import React from 'react';
import {useCurrentFrame, useVideoConfig, interpolate, spring} from 'remotion';
import {Word, SAFE} from '../utils/types';
import {serif} from '../utils/theme';

// Groups words into short caption chunks (<= maxWords) and pops each chunk in.
export const chunkWords = (words: Word[], maxWords = 4): Word[][] => {
  const out: Word[][] = [];
  let cur: Word[] = [];
  for (const w of words) {
    cur.push(w);
    if (cur.length >= maxWords || /[.!?…]$/.test(w.text)) { out.push(cur); cur = []; }
  }
  if (cur.length) out.push(cur);
  return out;
};

export const Subtitles: React.FC<{words: Word[]; bottom?: number}> = ({words, bottom = SAFE.bottom}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const chunks = React.useMemo(() => chunkWords(words), [words]);
  const idx = chunks.findIndex((c, i) => t >= c[0].start && t < (chunks[i + 1]?.[0].start ?? c[c.length - 1].end + 0.4));
  if (idx < 0) return null;
  const chunk = chunks[idx];
  const pop = spring({frame: frame - Math.round(chunk[0].start * fps), fps, config: {damping: 14, stiffness: 180}, durationInFrames: 12});
  return (
    <div style={{position: 'absolute', left: SAFE.side, right: SAFE.side, bottom, textAlign: 'center',
      transform: `scale(${interpolate(pop, [0, 1], [0.92, 1])})`, opacity: pop}}>
      <div style={{display: 'inline-block', padding: '14px 30px 18px', borderRadius: 36, background: 'rgba(14,10,8,.62)'}}>
      {chunk.map((w, i) => {
        const active = t >= w.start && t < w.end;
        return (
          <span key={i} style={{fontFamily: serif, fontWeight: 700, fontSize: 76, lineHeight: 1.15, marginRight: 16,
            color: active ? '#ffd93b' : '#fff', textShadow: '0 4px 18px rgba(0,0,0,.85), 0 0 3px rgba(0,0,0,.9)',
            display: 'inline-block'}}>{w.text}</span>
        );
      })}
      </div>
    </div>
  );
};
