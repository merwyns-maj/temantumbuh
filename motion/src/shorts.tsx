// Shared pieces for the Dec 2026 video twins (v02 mudik, v03 lingkar kepala, v04 Hari Ibu).
// Same look as v01 LihatJelas: kit v2 faces, Fredoka/Nunito, captions in the upper third, navy end card.
import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {C, SAFE, display, body, Img, usePop, Word} from './kit';

export const FPS = 30;
export const fr = (s: number) => Math.round(s * FPS);
export const INK = '#4A3F35', KSKIN = '#F6CDBD', KSKIN_SH = '#E9B19E', KBLUSH = '#F2A08C';
export const NAVY = '#2c3452';

// Start of the first word beginning with w (letters/digits only), searching from time `after`.
export function when(words: Word[], w: string, after = 0): number {
  const n = (s: string) => s.toLowerCase().replace(/[^a-z0-9]/g, '');
  for (const x of words) if (x.start >= after - 0.01 && n(x.text).startsWith(n(w))) return x.start;
  throw new Error('word not found: ' + w);
}

// Captions in the upper third: current phrase, current word highlighted.
export const TopCaptions: React.FC<{words: Word[]; until: number; dark?: boolean}> = ({words, until, dark = false}) => {
  const f = useCurrentFrame();
  const t = f / FPS;
  if (t > until) return null;
  const groups: Word[][] = []; let g: Word[] = [];
  words.forEach((w) => { g.push(w); if (/[.,!?:]$/.test(w.text) || g.length >= 4) { groups.push(g); g = []; } });
  if (g.length) groups.push(g);
  let gi = 0; groups.forEach((gr, i) => { if (t >= gr[0].start - 0.05) gi = i; });
  const gr = groups[gi];
  return (
    <div style={{position: 'absolute', left: SAFE.left, width: SAFE.right - SAFE.left, top: 250, height: 190, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center'}}>
      <div>{gr.map((w, i) => {
        const on = t >= w.start - 0.03, now = on && t < w.end + 0.08;
        const base = dark ? '#FBF4EA' : C.ink;
        return <span key={i} style={{...display, fontSize: now ? 80 : 74, color: now ? C.terraDeep : on ? base : 'rgba(74,63,53,.35)',
          margin: '0 10px', display: 'inline-block', lineHeight: 1.1, transform: now ? 'translateY(-6px)' : 'none'}}>{w.text.replace(/[,.:]$/, '')}</span>;
      })}</div>
    </div>
  );
};

export const Brand: React.FC = () => (
  <div style={{position: 'absolute', left: SAFE.left, top: 1515, display: 'flex', alignItems: 'center', gap: 14}}>
    <Img src="tt-primary.svg" w={84} />
    <div style={{...body, fontSize: 40, color: C.ink}}>TemanTumbuh</div>
  </div>
);

export const Sfx: React.FC<{src: string; at: number; vol?: number}> = ({src, at: a, vol = 0.35}) =>
  <Sequence from={Math.max(0, a)} durationInFrames={60}><Audio src={staticFile(src)} volume={vol} /></Sequence>;

export const Chip: React.FC<{text: string; at: number; color?: string; top?: number; left?: number; size?: number}> =
  ({text, at: a, color = C.sageDeep, top = 470, left = SAFE.left, size = 46}) => {
    const p = usePop(a);
    return (<div style={{position: 'absolute', left, top, transform: `scale(${p})`, transformOrigin: 'left center',
      background: color, color: '#fff', ...body, fontSize: size, padding: '14px 34px', borderRadius: 50, whiteSpace: 'nowrap'}}>{text}</div>);
  };

// Navy end card: verdict, source, CTA pill matching the post's job, series tag.
export const EndCard: React.FC<{line1: string; line2: string; source?: string; cta: string; tag: string; disclaimer?: boolean}> =
  ({line1, line2, source, cta, tag, disclaimer = false}) => {
    const a = usePop(0), b = usePop(fr(0.9)), c = usePop(fr(1.5));
    return (
      <AbsoluteFill style={{background: NAVY}}>
        <div style={{position: 'absolute', left: SAFE.left, top: 300, transform: `scale(${a})`, transformOrigin: 'left', display: 'flex', alignItems: 'center', gap: 22}}>
          <Img src="tt-primary-dark.svg" w={150} />
          <div style={{...display, fontSize: 70, color: '#FBF4EA'}}>TemanTumbuh</div>
        </div>
        <div style={{position: 'absolute', left: SAFE.left, right: 1080 - SAFE.right, top: 520, transform: `scale(${a})`, background: '#fbf4ea', borderRadius: 40, padding: '44px 48px'}}>
          <div style={{...display, fontSize: 74, color: C.ink, lineHeight: 1.1}}>{line1}</div>
          <div style={{...display, fontSize: 74, color: C.terraDeep, lineHeight: 1.1}}>{line2}</div>
          {source && <div style={{...body, fontSize: 30, color: C.muted, marginTop: 20}}>{source}</div>}
          {disclaimer && <div style={{...body, fontWeight: 700, fontSize: 26, color: C.muted, marginTop: 8}}>Konten edukasi umum. Untuk kondisi khusus, konsultasikan dengan dokter anak.</div>}
        </div>
        <div style={{position: 'absolute', left: SAFE.left, top: 1060, transform: `scale(${b})`, transformOrigin: 'left', background: C.terraDeep, color: '#fff', ...body, fontSize: 46, padding: '20px 40px', borderRadius: 50}}>{cta}</div>
        <div style={{position: 'absolute', left: SAFE.left, top: 1200, opacity: c, ...body, fontSize: 40, color: C.sun}}>{tag}</div>
      </AbsoluteFill>
    );
  };

// Kit v2 dad: egg head, short dark hair, light stubble, glasses-free. Used laughing at himself, never as the butt of mom's joke.
const EGG = 'M0.0,-102.0 C28.0,-102.0 67.3,-81.5 84.0,-62.0 C100.7,-42.5 102.3,-9.0 100.0,15.0 C97.7,39.0 86.7,68.2 70.0,82.0 C53.3,95.8 23.3,98.0 0.0,98.0 C-23.3,98.0 -53.3,95.8 -70.0,82.0 C-86.7,68.2 -97.7,39.0 -100.0,15.0 C-102.3,-9.0 -100.7,-42.5 -84.0,-62.0 C-67.3,-81.5 -28.0,-102.0 0.0,-102.0 Z';
const EGG_SH = 'M55.0,-70.0 C70,-50 93.8,-15.0 95.0,10.0 C96.2,35.0 71.2,67.3 62.0,80.0 C52.8,92.7 37.3,97.7 40.0,86.0 C42.7,74.3 75.5,36.0 78.0,10.0 C80.5,-16.0 66,-48 55.0,-70.0 Z';
export const PapaFace: React.FC<{size: number; grin?: number}> = ({size, grin = 1}) => (
  <svg width={size} height={size * 1.15} viewBox="-130 -140 260 300">
    <path d="M-95 160 Q-90 100 0 96 Q90 100 95 160 Z" fill="#7FA98F" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <ellipse cx={-98} cy={14} rx={17} ry={22} fill={KSKIN} stroke={INK} strokeWidth={5} />
    <ellipse cx={98} cy={14} rx={17} ry={22} fill={KSKIN} stroke={INK} strokeWidth={5} />
    <path d={EGG} fill={KSKIN} />
    <path d={EGG_SH} fill={KSKIN_SH} />
    <path d="M-98 -20 Q-104 -96 -30 -108 Q40 -118 92 -70 Q104 -40 98 -18 Q80 -60 20 -66 Q-40 -70 -80 -40 Z" fill="#3B2F2A" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <path d={EGG} fill="none" stroke={INK} strokeWidth={5} />
    {[-1, 1].map((s) => <g key={s}>
      <ellipse cx={s * 38} cy={10} rx={10} ry={12} fill={INK} />
      <circle cx={s * 38 + 3.5} cy={5} r={3.4} fill="#fff" />
      <path d={`M${s * 38 - 16} -18 Q${s * 38} -26 ${s * 38 + 16} -18`} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />
    </g>)}
    <ellipse cx={-60} cy={42} rx={15} ry={9} fill={KBLUSH} />
    <ellipse cx={60} cy={42} rx={15} ry={9} fill={KBLUSH} />
    <path d={`M-24 50 Q0 ${50 + 26 * grin} 24 50 Z`} fill="#fff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
  </svg>
);

// ElevenLabs alignment includes audio tags like "[laughs softly]"; blank them out (with their spaces) before splitting into words.
import {Align, wordsFrom} from './kit';
export function cleanWords(a: Align, rules: [string, string][] = []) {
  const chars = [...a.characters];
  let inTag = false;
  for (let i = 0; i < chars.length; i++) {
    if (chars[i] === '[') inTag = true;
    const was = inTag;
    if (chars[i] === ']') inTag = false;
    if (was) chars[i] = ' ';
  }
  const w = wordsFrom({...a, characters: chars});
  return rules.length ? merge(w, rules) : w;
}
import {merge} from './kit';
