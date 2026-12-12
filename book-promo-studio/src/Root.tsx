import React from 'react';
import {Composition} from 'remotion';
import {PromoVideo} from './templates/PromoVideo';
import {PromoProps, FPS, W, H} from './utils/types';

const demo: PromoProps = {
  variant: 'A', durationSec: 24, hookEnd: 4, revealStart: 16,
  hook: {lines: ['Il avait encore', 'des choses à te dire.']},
  reading: [], reveal: {cover: 'books/de-la-haut-chien/assets/cover-front.jpg', message: '', cta: ''}, words: [],
};

export const Root: React.FC = () => (
  <Composition id="PromoVideo" component={PromoVideo as React.FC<any>} width={W} height={H} fps={FPS}
    durationInFrames={demo.durationSec * FPS} defaultProps={demo}
    calculateMetadata={({props}) => ({durationInFrames: Math.round((props as PromoProps).durationSec * FPS)})} />
);
