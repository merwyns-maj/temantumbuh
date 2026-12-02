// Urutan gigi susu: short voiced motion video (week 6, Test F video arm, milestones pair).
// Facts: ADA MouthHealthy primary tooth eruption chart (lower central 6-10 mo, other incisors 8-16, first molars 13-19,
// canines 16-23, second molars 23-33). Molars come in before canines.
import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring} from 'remotion';
import {C, SAFE, CX, Fonts, display, body, wordsFrom, merge, at, Captions, LivingBg, Progress, Img, ease, Align, Word} from './kit';
import align from './data/gigi-align.json';

const FPS = 30;
const SPEED = 1.2;
const END_HOLD = 3.2;
const words: Word[] = merge(wordsFrom(align as Align).map((w) => ({...w, start: w.start / SPEED, end: w.end / SPEED})), [
  ['enam sampai sepuluh bulan', '6-10 bulan'],
  ['tiga tahun', '3 tahun'],
]);
const voiceEnd = words[words.length - 1].end;
const iUrut = words.findIndex((w) => w.text.toLowerCase().startsWith('urutan'));
const iHabis = words.findIndex((w) => w.text.toLowerCase().startsWith('habis'));
const T = {
  urut: at(words, 'urutannya') - 0.1,
  s1: at(words, 'seri', iUrut),
  s2: at(words, 'terus'),
  s3: at(words, 'geraham', iHabis),
  s4: at(words, 'baru'),
  s5: at(words, 'terakhir'),
  range: at(words, 'agak'),
  simpan: at(words, 'simpan') - 0.1,
  end: voiceEnd + END_HOLD,
};
export const gigiDuration = () => Math.ceil(T.end * FPS);
const fr = (s: number) => Math.round(s * FPS);

// Tooth types along each arch, from one side to the other.
type Kind = 'M2' | 'M1' | 'C' | 'L' | 'I';
const ARCH: Kind[] = ['M2', 'M1', 'C', 'L', 'I', 'I', 'L', 'C', 'M1', 'M2'];
const STEP_OF = (k: Kind, upper: boolean): number => {
  if (k === 'I') return upper ? 2 : 1;
  if (k === 'L') return 2;
  if (k === 'M1') return 3;
  if (k === 'C') return 4;
  return 5;
};
const STEPS = [
  {n: 1, label: 'Gigi seri bawah', age: '6-10 bulan', col: C.sage},
  {n: 2, label: 'Gigi seri lainnya', age: '8-16 bulan', col: C.sageDeep},
  {n: 3, label: 'Geraham pertama', age: '13-19 bulan', col: C.sun},
  {n: 4, label: 'Taring', age: '16-23 bulan', col: C.terra},
  {n: 5, label: 'Geraham belakang', age: '23-33 bulan', col: '#9b7ac9'},
];
const stepStart = (n: number) => [T.s1, T.s2, T.s3, T.s4, T.s5][n - 1];

const Jaw: React.FC<{cx: number; cy: number; scale: number; stepNow: number; hookMode?: boolean; offset?: number}> = ({cx, cy, scale, stepNow, hookMode, offset = 0}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const rx = 250, ry = 170, gap = 34;
  const teeth: React.ReactNode[] = [];
  [true, false].forEach((upper) => {
    ARCH.forEach((k, i) => {
      const th = Math.PI * (0.06 + 0.88 * (i / (ARCH.length - 1)));
      const x = cx - rx * Math.cos(th) * scale;
      const y = upper ? cy - gap * scale - ry * Math.sin(th) * scale * 0.9 : cy + gap * scale + ry * Math.sin(th) * scale * 0.9;
      const st = STEP_OF(k, upper);
      const w = (k === 'M1' || k === 'M2' ? 64 : k === 'C' ? 46 : 42) * scale;
      const h = (k === 'M1' || k === 'M2' ? 58 : 66) * scale;
      let shown = 0, hi = false;
      if (hookMode) {
        shown = 0.35;
        if (k === 'M1') { shown = spring({frame: f - 20, fps, config: {damping: 8}}); hi = true; }
        if (k === 'C') { shown = spring({frame: f - 40, fps, config: {damping: 8}}); hi = true; }
      } else if (st <= stepNow) {
        shown = spring({frame: f + fr(offset) - fr(stepStart(st)) - i * 2, fps, config: {damping: 9, stiffness: 200}});
        hi = st === stepNow;
      }
      const stepCol = STEPS[st - 1].col;
      const rot = (upper ? 1 : -1) * (th * 180 / Math.PI - 90) * -1;
      teeth.push(
        <g key={`${upper}-${i}`} transform={`translate(${x} ${y}) rotate(${rot}) scale(${0.4 + 0.6 * shown})`} opacity={shown < 0.05 ? 0.18 : Math.max(0.18, shown)}>
          <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={k === 'C' ? 18 * scale : 14 * scale}
            fill={shown < 0.5 && !hookMode ? C.line : '#fff'} stroke={hi ? stepCol : C.ink} strokeWidth={hi ? 7 : 4} />
          {hi && <circle cx={0} cy={0} r={9 * scale} fill={stepCol} />}
        </g>,
      );
    });
  });
  return (
    <svg width="1080" height="1920" viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      {[true, false].map((upper) => {
        const pts = Array.from({length: 21}, (_, j) => {
          const th = Math.PI * (0.06 + 0.88 * (j / 20));
          const x = cx - rx * Math.cos(th) * scale;
          const y = upper ? cy - gap * scale - ry * Math.sin(th) * scale * 0.9 : cy + gap * scale + ry * Math.sin(th) * scale * 0.9;
          return `${j === 0 ? 'M' : 'L'}${x.toFixed(1)} ${y.toFixed(1)}`;
        }).join(' ');
        return <path key={String(upper)} d={pts} stroke={C.blush} strokeWidth={96 * scale} strokeLinecap="round" fill="none" opacity=".75" />;
      })}
      <text x={cx} y={cy - 6} textAnchor="middle" style={{...body, fontSize: 26}} fill={C.muted}>atas</text>
      <text x={cx} y={cy + 30} textAnchor="middle" style={{...body, fontSize: 26}} fill={C.muted}>bawah</text>
      {teeth}
    </svg>
  );
};

const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = (d: number) => spring({frame: f - d, fps, config: {damping: 9, stiffness: 180}});
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 270, width: 820}}>
        <div style={{...display, fontSize: 108, color: C.ink, lineHeight: 1.02, transform: `scale(${p(0)})`, transformOrigin: 'left'}}>GERAHAM</div>
        <div style={{...display, fontSize: 108, color: C.terra, lineHeight: 1.02, transform: `scale(${p(8)})`, transformOrigin: 'left'}}>DULUAN,</div>
        <div style={{...display, fontSize: 80, color: C.ink, lineHeight: 1.1, opacity: p(16)}}>baru taring!</div>
      </div>
      <Jaw cx={490} cy={900} scale={1.15} stepNow={0} hookMode />
      <div style={{position: 'absolute', left: 120, top: 760, transform: `scale(${p(22)})`, ...display, fontSize: 40, color: '#fff', background: C.sun, borderRadius: 30, padding: '4px 18px'}}>1</div>
      <div style={{position: 'absolute', left: 230, top: 680, transform: `scale(${p(42)})`, ...display, fontSize: 40, color: '#fff', background: C.terra, borderRadius: 30, padding: '4px 18px'}}>2</div>
      <div style={{position: 'absolute', left: 720, top: 1100, transform: `translateY(${(1 - p(30)) * 300}px) rotate(${Math.sin(f / 6) * 6}deg)`}}><Img src="tunas-kaget.svg" w={170} /></div>
    </AbsoluteFill>
  );
};

const Order: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = T.urut + f / fps;
  let stepNow = 0;
  STEPS.forEach((s) => { if (t >= stepStart(s.n) - 0.05) stepNow = s.n; });
  const cur = STEPS[Math.max(0, stepNow - 1)];
  const chipIn = spring({frame: f - fr(stepStart(Math.max(1, stepNow)) - T.urut), fps, config: {damping: 10, stiffness: 200}});
  const showRange = t >= T.range;
  const rangeIn = spring({frame: f - fr(T.range - T.urut), fps, config: {damping: 10}});
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 250, ...body, fontSize: 40, color: C.muted}}>Urutan gigi susu</div>
      {stepNow > 0 && !showRange && (
        <div style={{position: 'absolute', left: SAFE.left, top: 310, transform: `scale(${0.85 + 0.15 * chipIn})`, transformOrigin: 'left', display: 'flex', alignItems: 'center', gap: 20}}>
          <div style={{width: 96, height: 96, borderRadius: 48, background: cur.col, color: '#fff', ...display, fontSize: 60, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{cur.n}</div>
          <div>
            <div style={{...display, fontSize: 66, color: C.ink, lineHeight: 1}}>{cur.label}</div>
            <div style={{...display, fontSize: 52, color: cur.col === C.sun ? '#c9952b' : cur.col}}>{cur.age}</div>
          </div>
        </div>
      )}
      {showRange && (
        <div style={{position: 'absolute', left: SAFE.left, top: 300, width: 820, transform: `scale(${rangeIn})`, transformOrigin: 'left', ...display, fontSize: 64, color: C.ink, lineHeight: 1.1}}>
          Rentangnya lebar.<br /><span style={{color: C.sageDeep}}>Agak telat masih normal.</span>
        </div>
      )}
      <Jaw cx={490} cy={830} scale={1.25} stepNow={stepNow} offset={T.urut} />
      <div style={{position: 'absolute', left: SAFE.left, top: 1185, width: 820, display: 'flex', gap: 12, justifyContent: 'center'}}>
        {STEPS.map((s) => (
          <div key={s.n} style={{width: 54, height: 54, borderRadius: 27, background: s.n <= stepNow ? s.col : C.card, border: `4px solid ${s.n <= stepNow ? s.col : C.line}`,
            color: s.n <= stepNow ? '#fff' : C.muted, ...display, fontSize: 30, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{s.n}</div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

const Cta: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const jump = spring({frame: f, fps, config: {damping: 6, stiffness: 160}});
  const pulse = 1 + Math.sin(f / 4) * 0.05;
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: CX - 140, top: 290 - Math.abs(Math.sin(f / 7)) * 40, transform: `scale(${jump})`}}><Img src="tunas-hore.svg" w={280} /></div>
      <div style={{position: 'absolute', left: SAFE.left, top: 660, width: 820, textAlign: 'center', ...display, fontSize: 124, color: C.terra, transform: `scale(${jump * pulse})`}}>SIMPAN YA!</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 850, width: 820, textAlign: 'center', ...body, fontSize: 38, color: C.ink, opacity: ease(f, 8, 22)}}>
        Ke dokter gigi pertama kali:<br />sebelum ulang tahun pertama.
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 1040, width: 820, textAlign: 'center', fontFamily: 'Nunito', fontWeight: 700, fontSize: 28, color: C.muted, opacity: ease(f, 14, 28)}}>
        Sumber: American Dental Association (MouthHealthy), AAP.<br />Konten edukasi umum. Untuk kondisi khusus, konsultasikan dengan dokter.
      </div>
    </AbsoluteFill>
  );
};

const IO: React.FC<{len: number; children: React.ReactNode}> = ({len, children}) => {
  const f = useCurrentFrame();
  const out = interpolate(f, [len - 6, len], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const inn = interpolate(f, [0, 6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{opacity: Math.min(out, inn)}}>{children}</AbsoluteFill>;
};
const Scene: React.FC<{from: number; to: number; children: React.ReactNode}> = ({from, to, children}) => {
  const len = fr(to) - fr(from);
  return <Sequence from={fr(from)} durationInFrames={len}><IO len={len}>{children}</IO></Sequence>;
};

export const GigiUrutan: React.FC = () => {
  const total = gigiDuration();
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <Fonts />
      <LivingBg />
      <Scene from={0} to={T.urut}><Hook /></Scene>
      <Scene from={T.urut} to={T.simpan}><Order /></Scene>
      <Scene from={T.simpan} to={T.end}><Cta /></Scene>
      <Progress total={total} />
      <Captions words={words} until={voiceEnd + 0.3} />
      <Audio src={staticFile('gigi-voice.mp3')} />
      <Sequence from={fr(voiceEnd + 0.35)}><Audio src={staticFile('sting.mp3')} volume={1} /></Sequence>
      <Audio loop src={staticFile('bed.mp3')} volume={(f) => interpolate(f, [0, 15, fr(voiceEnd) - 18, fr(voiceEnd + 0.3)], [0, 0.1, 0.1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />
    </AbsoluteFill>
  );
};
