export type Rect = {x0: number; y0: number; x1: number; y1: number}; // normalised 0..1 of the page
export type Word = {text: string; start: number; end: number};       // seconds

export type PageHighlight = {
  page: string;      // path under public/, e.g. books/slug/pages/page-012.png
  rects: Rect[];     // from scripts/pdf_extract.py find (exact PDF coordinates)
  passage: string;   // exact source text (verified by QC)
  start: number;     // seconds: highlight sweep begins
  end: number;
  focus?: number;    // 0..1 vertical focus point for the camera
};

export type PromoProps = {
  variant: 'A' | 'B' | 'C' | 'D' | 'E';
  durationSec: number;
  hookEnd: number;        // end of Scene A
  revealStart: number;    // start of Scene C
  hook: {lines: string[]; background?: string; fit?: 'cover' | 'blur'}; // blur = whole image over a blurred copy (non-9:16 sources) // background: image under public/
  reading: PageHighlight[];
  reveal: {cover: string; message: string; cta: string};
  words: Word[];          // narration word timing -> animated subtitles
  audio?: string;         // narration file under public/
  musicVolume?: number;
};

export const FPS = 30;
export const W = 1080;
export const H = 1920;
// Platform-safe area (TikTok/Reels UI overlays): keep text inside.
export const SAFE = {top: 220, bottom: 460, side: 72};
