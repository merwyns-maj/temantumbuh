// v03 "Lingkar kepala bayi normal berapa?" — 9:16 voiced short, video twin of the p02-lingkar-kepala carousel. Job: save.
// Native move: a tape measure wraps the baby's head and the number counts 34 -> 46 cm; then a growth line follows the band on a KMS-style chart.
// Sources: WHO Child Growth Standards (2006) head circumference medians, Kemenkes Buku KIA (chart).
import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate} from 'remotion';
import {C, Fonts, display, body, usePop, ease, SAFE, CX} from './kit';
import {BabyFace} from './LihatJelas';
import {FPS, fr, when, TopCaptions, Brand, Sfx, EndCard, Chip, cleanWords, INK} from './shorts';
import align from './data/v03-align.json';

const words = cleanWords(align as any, [
  ['sebelas senti', '11 cm'], ['tiga puluh empat', '34'], ['empat puluh lima sampai empat puluh enam', '45-46'],
  ['satu tahun.', '1 tahun.'], ['dua senti.', '2 cm.'],
]);
const lastEnd = words[words.length - 1].end;
const T = {
  dari: when(words, 'dari'), w45: when(words, '45'), tahun2: when(words, 'tahun', 9.5), dua: when(words, '2'),
  angka: when(words, 'angkanya'), garis: when(words, 'garisnya'), keluar: when(words, 'keluar'), mendatar: when(words, 'mendatar'), tanya: when(words, 'tanya'),
};
const END = lastEnd + 0.35;
export const lingkarDuration = () => Math.ceil((END + 2.6) * FPS);

const SceneTape: React.FC = () => {
  const f = useCurrentFrame();
  const wrap = ease(f, 2, 20, 0, 1);
  const n = Math.round(ease(f, 4, 80, 34, 45));
  const grow = ease(f, 4, 80, 0.86, 1.06);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 250}}>
        <div style={{...display, fontSize: 84, lineHeight: 1.05, color: C.ink}}>Lingkar kepala <span style={{color: C.terraDeep}}>normal berapa?</span></div>
        <div style={{...display, fontSize: 150, lineHeight: 1, color: C.terraDeep, marginTop: 6}}>+11 <span style={{fontSize: 80, color: C.ink}}>cm di tahun pertama</span></div>
      </div>
      <div style={{position: 'absolute', left: CX - 300, top: 640, transform: `scale(${grow})`, transformOrigin: '300px 420px'}}>
        <BabyFace size={600} look={Math.sin(f / 20) * 0.4} happy={1.2} />
        {/* tape band across brows and above ears */}
        <div style={{position: 'absolute', left: 60, top: 190, width: 480 * wrap, height: 58, background: C.sun, borderRadius: 14, border: `4px solid ${INK}`, overflow: 'hidden', display: 'flex', alignItems: 'center'}}>
          {Array.from({length: 26}, (_, i) => <div key={i} style={{width: 3, height: i % 2 ? 18 : 32, background: INK, marginLeft: 15, flex: 'none'}} />)}
        </div>
      </div>
      <div style={{position: 'absolute', right: 1080 - SAFE.right, top: 1260, background: '#fffdf9', border: `6px solid ${C.terra}`, borderRadius: 30, padding: '10px 34px',
        ...display, fontSize: 96, color: C.ink, boxShadow: '0 8px 0 rgba(74,63,53,.15)'}}>{n} cm</div>
    </AbsoluteFill>
  );
};

const SceneBars: React.FC = () => {
  const o = fr(T.tahun2);
  const bars = [['lahir', 34, C.blush, 0], ['1 thn', 45.5, C.terra, 4], ['2 thn', 47.5, C.sageDeep, fr(T.dua) - o]] as const;
  const badge = usePop(fr(T.dua) - o + 6);
  return (
    <AbsoluteFill>
      {bars.map(([lab, v, col, d], i) => {
        const p = ease(useCurrentFrame(), d as number, (d as number) + 16, 0, 1);
        const h = v * 13 * p;
        return (<div key={lab}>
          <div style={{position: 'absolute', left: SAFE.left + 30 + i * 270, top: 1300 - h, width: 220, height: h, background: col, borderRadius: '24px 24px 0 0', border: `5px solid ${INK}`}} />
          <div style={{position: 'absolute', left: SAFE.left + 30 + i * 270, width: 220, top: 1300 - h - 90, textAlign: 'center', ...display, fontSize: 64, color: C.ink, opacity: p}}>{i === 1 ? '45-46' : i === 2 ? '47-48' : '34'}</div>
          <div style={{position: 'absolute', left: SAFE.left + 30 + i * 270, width: 220, top: 1320, textAlign: 'center', ...body, fontSize: 44, color: C.muted}}>{lab}</div>
        </div>);
      })}
      <div style={{position: 'absolute', left: SAFE.left + 300, top: 470, transform: `scale(${badge}) rotate(-6deg)`, background: C.sageDeep, color: '#fff', ...display, fontSize: 70, padding: '12px 30px', borderRadius: 24}}>+2 cm</div>
    </AbsoluteFill>
  );
};

const SceneChart: React.FC = () => {
  const f = useCurrentFrame();
  const o = fr(T.angka);
  const draw = ease(f, 4, fr(T.garis) - o + 20, 0, 1);
  const bad = ease(f, fr(T.keluar) - o, fr(T.keluar) - o + 14, 0, 1);
  const flat = ease(f, fr(T.mendatar) - o, fr(T.mendatar) - o + 14, 0, 1);
  const W = 820, H = 620, x0 = SAFE.left, y0 = 580;
  const curve = (t: number, off: number) => H - (Math.log1p(t * 6) / Math.log1p(6)) * (H - 120) - off; // fast first year, slow second
  const band = (off: number) => Array.from({length: 41}, (_, i) => `${(i / 40) * W},${curve(i / 40, off)}`).join(' ');
  const pts = Array.from({length: 41}, (_, i) => i / 40).filter((t) => t <= draw).map((t) => {
    let y = curve(t, 0);
    if (t > 0.55) y = y - bad * (t - 0.55) * 380 + flat * 0;
    return `${t * W},${y}`;
  }).join(' ');
  const flatPts = flat > 0 ? Array.from({length: 21}, (_, i) => 0.55 + (i / 20) * 0.45 * flat).map((t) => `${t * W},${curve(0.55, 0)}`).join(' ') : '';
  return (
    <AbsoluteFill>
      <svg style={{position: 'absolute', left: x0, top: y0}} width={W} height={H + 60} viewBox={`0 0 ${W} ${H + 60}`}>
        <rect x={0} y={0} width={W} height={H} rx={24} fill="#fffdf9" stroke={C.line} strokeWidth={4} />
        <polygon points={`${band(70)} ${band(-70).split(' ').reverse().join(' ')}`} fill={C.sageTint} />
        <polyline points={band(70)} fill="none" stroke={C.sageDeep} strokeWidth={4} strokeDasharray="12 10" />
        <polyline points={band(-70)} fill="none" stroke={C.sageDeep} strokeWidth={4} strokeDasharray="12 10" />
        <polyline points={pts} fill="none" stroke={bad > 0.3 ? '#d64532' : C.terraDeep} strokeWidth={12} strokeLinecap="round" strokeLinejoin="round" />
        {flatPts && <polyline points={flatPts} fill="none" stroke="#d64532" strokeWidth={12} strokeLinecap="round" strokeDasharray="4 18" />}
        <text x={20} y={H + 46} style={{...body, fontSize: 34, fill: C.muted} as any}>0</text>
        <text x={W / 2 - 40} y={H + 46} style={{...body, fontSize: 34, fill: C.muted} as any}>1 thn</text>
        <text x={W - 110} y={H + 46} style={{...body, fontSize: 34, fill: C.muted} as any}>2 thn</text>
      </svg>
      <Chip text="buku KIA" at={fr(T.garis) - o} color={C.sageDeep} top={490} />
      <Chip text="keluar batas / mendatar?" at={fr(T.keluar) - o + 6} color="#d64532" top={1290} size={44} />
    </AbsoluteFill>
  );
};

export const LingkarKepala: React.FC = () => {
  const {durationInFrames} = useVideoConfig();
  const f = useCurrentFrame();
  const s2 = fr(T.tahun2) - 3, s3 = fr(T.angka) - 3, e = fr(END);
  const bedVol = interpolate(f, [0, 15, durationInFrames - 30, durationInFrames], [0, 0.13, 0.13, 0], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <Fonts />
      <Sequence from={0} durationInFrames={s2}><SceneTape /></Sequence>
      <Sequence from={s2} durationInFrames={s3 - s2}><SceneBars /></Sequence>
      <Sequence from={s3} durationInFrames={e - s3}><SceneChart /></Sequence>
      <Sequence from={e}><EndCard line1="Garisnya keluar batas?" line2="Tanya dokter anak." source="Sumber: WHO Child Growth Standards (2006), median. Anak perempuan sedikit lebih kecil. Kemenkes (Buku KIA)" disclaimer cta="SIMPAN BUAT KONTROL" tag="#PatokanUmur" /></Sequence>
      {f >= s2 && f < e && <TopCaptions words={words} until={END} />}
      {f < e && <Brand />}
      <Audio src={staticFile('v03-lingkar-melati.mp3')} />
      <Audio src={staticFile('v01-bed.mp3')} volume={bedVol} loop />
      <Sfx src="sfx-tape.mp3" at={2} vol={0.3} />
      <Sfx src="sfx-pop.mp3" at={fr(T.w45) + 10} vol={0.35} />
      <Sfx src="sfx-pop.mp3" at={fr(T.dua) + 6} vol={0.35} />
      <Sfx src="sfx-pop.mp3" at={fr(T.keluar) + 6} vol={0.3} />
      <Sfx src="sfx-pop.mp3" at={e + fr(0.9)} vol={0.35} />
    </AbsoluteFill>
  );
};

export const LingkarKepalaCover: React.FC = () => (
  <AbsoluteFill style={{background: C.bg}}>
    <Fonts />
    <Sequence from={-fr(T.w45) - 14}><SceneTape /></Sequence>
    <Brand />
  </AbsoluteFill>
);
