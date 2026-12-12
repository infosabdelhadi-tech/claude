import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig, interpolate, Easing} from 'remotion';
import {PageHighlight, W, H} from '../utils/types';
import {colors} from '../utils/theme';

// Page photographed like a physical sheet: warm light, vignette, slow push-in toward the highlighted line.
export const PageReading: React.FC<{item: PageHighlight; offset: number; length: number}> = ({item, offset, length}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps + offset;               // offset = scene start in global seconds
  const pageW = W * 0.97, pageH = pageW * 1.5455; // 396x612 pt aspect
  const rect = item.rects[0];
  const cy = ((item.rects[0].y0 + item.rects[item.rects.length - 1].y1) / 2) * pageH;
  const unionW = Math.max(...item.rects.map((r) => r.x1)) - Math.min(...item.rects.map((r) => r.x0));
  const base = Math.min(1.6, Math.max(1.1, (0.9 * W) / (unionW * pageW))); // short passages get a closer shot
  const zoom = interpolate(frame, [0, length * fps], [base, base + 0.12], {easing: Easing.inOut(Easing.cubic)});
  const ty = Math.min(0, Math.max(H - pageH * zoom, H / 2 - cy * zoom)); // centre highlight, never show the desk
  const cx = ((Math.min(...item.rects.map((r) => r.x0)) + Math.max(...item.rects.map((r) => r.x1))) / 2) * pageW * zoom;
  const tx = Math.min(0, Math.max(W - pageW * zoom, W / 2 - cx)); // centre highlight horizontally, never show the desk
  const drift = Math.sin(frame / 55) * 6;
  return (
    <AbsoluteFill style={{background: 'radial-gradient(circle at 30% 20%,#6b4a2e,#2a1a10 75%)'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: pageW, height: pageH,
        transform: `translate(${tx + drift}px,${ty}px) scale(${zoom}) rotate(-0.6deg)`, transformOrigin: '0 0',
        boxShadow: '0 40px 90px rgba(0,0,0,.65)', background: colors.paper}}>
        <Img src={staticFile(item.page)} style={{width: '100%', height: '100%', mixBlendMode: 'multiply'}} />
        {item.rects.map((r, i) => {
          const n = item.rects.length, span = Math.max(item.end - item.start, 0.1) / n;
          const p = interpolate(t, [item.start + i * span, item.start + (i + 1) * span], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
          return <div key={i} style={{position: 'absolute', left: `${r.x0 * 100 - 0.4}%`, top: `${r.y0 * 100 + 0.3}%`,
            width: `${(r.x1 - r.x0) * 100 * p + 0.8}%`, height: `${(r.y1 - r.y0) * 100 - 0.2}%`, opacity: p > 0 ? 1 : 0,
            background: 'rgba(255,217,59,.55)', mixBlendMode: 'multiply', borderRadius: 4}} />;
        })}
      </div>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%,rgba(255,200,120,.12),rgba(0,0,0,.55) 100%)'}} />
    </AbsoluteFill>
  );
};
