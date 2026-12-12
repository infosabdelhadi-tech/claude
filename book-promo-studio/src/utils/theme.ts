import {staticFile, continueRender, delayRender} from 'remotion';
// Local fonts (no network at render time).
export const serif = 'EB Garamond Local';
const h = delayRender('fonts');
Promise.all([
  ...(['normal', 'italic'] as const).flatMap((st) => ['400', '600', '700'].map((w) =>
    new FontFace(serif, `url(${staticFile(`fonts/eb-garamond-latin-${w}-${st}.woff2`)})`, {weight: w, style: st}).load())),
]).then((fs) => { fs.forEach((f) => document.fonts.add(f)); continueRender(h); });
export const colors = {ink: '#1d1612', paper: '#f4ecdd', warm: '#e9b96e', yellow: '#ffd93b', night: '#1b1420'};
