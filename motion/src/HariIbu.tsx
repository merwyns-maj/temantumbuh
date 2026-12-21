// v04 "Hari Ibu: kerja ibu yang nggak kelihatan" — 9:16 voiced short, video twin of the v3-ibu carousel. Job: send.
// Native move: faint dashed cards (the invisible work) float round Mama's head, turn solid one by one as the voice names them,
// then Papa takes one card to his side and it gets a tick.
import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate} from 'remotion';
import {C, Fonts, display, body, usePop, ease, SAFE, CX} from './kit';
import {MamaFace} from './LihatJelas';
import {FPS, fr, when, TopCaptions, Brand, Sfx, EndCard, PapaFace, cleanWords} from './shorts';
import align from './data/v04-align.json';

const words = cleanWords(align as any);
const lastEnd = words[words.length - 1].end;
const T = {
  stok: when(words, 'stok'), jadwal: when(words, 'jadwal'), baju: when(words, 'baju'), menu: when(words, 'menu'),
  pak: when(words, 'pak'), ambil: when(words, 'ambil'), pegang: when(words, 'pegang'), tanpa: when(words, 'tanpa'),
};
const END = lastEnd + 0.35;
export const ibuDuration = () => Math.ceil((END + 2.6) * FPS);

const CARDS = [
  {text: 'Stok popok', key: 'stok', x: 80, y: 600, rot: -6, col: C.terra},
  {text: 'Jadwal imunisasi', key: 'jadwal', x: 470, y: 585, rot: 5, col: C.sageDeep},
  {text: 'Baju kekecilan', key: 'baju', x: 60, y: 725, rot: 4, col: '#7aa6cf'},
  {text: 'Menu seminggu', key: 'menu', x: 500, y: 735, rot: -5, col: C.ibuInk},
] as const;

const Card: React.FC<{c: typeof CARDS[number]; solidAt: number; takeAt?: number}> = ({c, solidAt, takeAt}) => {
  const f = useCurrentFrame();
  const s = f / FPS;
  const solid = ease(f, solidAt, solidAt + 8, 0, 1);
  const pop = 1 + 0.18 * Math.sin(Math.min(1, Math.max(0, (f - solidAt) / 8)) * Math.PI);
  const take = takeAt === undefined ? 0 : ease(f, takeAt, takeAt + 18, 0, 1);
  const bob = Math.sin(s * 2 + c.x) * 10;
  const x = c.x + take * (370 - c.x), y = c.y + bob * (1 - take) + take * (1350 - c.y);
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `rotate(${c.rot * (1 - take)}deg) scale(${pop})`,
      background: solid > 0.5 ? '#fffdf9' : 'transparent', border: `6px ${solid > 0.5 ? 'solid' : 'dashed'} ${solid > 0.5 ? c.col : 'rgba(115,57,95,.35)'}`,
      borderRadius: 26, padding: '18px 28px', boxShadow: solid > 0.5 ? '0 8px 0 rgba(74,63,53,.15)' : 'none', display: 'flex', alignItems: 'center', gap: 14}}>
      <div style={{width: 26, height: 26, borderRadius: 13, background: solid > 0.5 ? c.col : 'rgba(115,57,95,.25)'}} />
      <div style={{...body, fontSize: 42, color: solid > 0.5 ? C.ink : 'rgba(115,57,95,.4)', whiteSpace: 'nowrap'}}>{c.text}</div>
      {takeAt !== undefined && <div style={{...display, fontSize: 54, color: C.sageDeep, opacity: ease(f, takeAt + 18, takeAt + 26), marginLeft: 6}}>✓</div>}
    </div>
  );
};

const SceneMama: React.FC = () => {
  const f = useCurrentFrame();
  const s = f / FPS;
  const papaIn = ease(f, fr(T.pak) - 4, fr(T.pak) + 12, 0, 1);
  const mamaX = CX - 250 - papaIn * 190;
  return (
    <AbsoluteFill>
      {/* headline on screen from frame 0: the answer */}
      <div style={{position: 'absolute', left: SAFE.left, top: 250, opacity: f < fr(T.stok) - 2 ? 1 : 0}}>
        <div style={{display: 'inline-block', background: C.ibuInk, color: '#fff', ...body, fontSize: 40, padding: '10px 28px', borderRadius: 40}}>HARI IBU</div>
        <div style={{...display, fontSize: 92, lineHeight: 1.05, color: C.ink, marginTop: 18}}>Kerja ibu yang <span style={{color: C.ibuInk}}>nggak kelihatan</span></div>
      </div>
      <div style={{position: 'absolute', left: mamaX, top: 860 + Math.sin(s * 1.6) * 8}}><MamaFace size={500} /></div>
      <div style={{position: 'absolute', left: CX + 40 + (1 - papaIn) * 600, top: 880}}><PapaFace size={400} grin={1.1} /></div>
      {CARDS.map((c, i) => <Card key={i} c={c} solidAt={fr(T[c.key])} takeAt={c.key === 'jadwal' ? fr(T.ambil) + 4 : undefined} />)}
    </AbsoluteFill>
  );
};

export const HariIbu: React.FC = () => {
  const {durationInFrames} = useVideoConfig();
  const f = useCurrentFrame();
  const e = fr(END);
  const bedVol = interpolate(f, [0, 15, durationInFrames - 30, durationInFrames], [0, 0.14, 0.14, 0], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: C.ibuBg}}>
      <Fonts />
      <Sequence from={0} durationInFrames={e}><SceneMama /></Sequence>
      <Sequence from={e}><EndCard line1="Hadiah Hari Ibu:" line2="pegang satu urusan." cta="KIRIM KE SUAMI" tag="#HariIbu" /></Sequence>
      {f >= fr(T.stok) - 2 && f < e && <TopCaptions words={words} until={END} />}
      {f < e && <Brand />}
      <Audio src={staticFile('v04-ibu-melati.mp3')} />
      <Audio src={staticFile('v04-bed.mp3')} volume={bedVol} />
      {(['stok', 'jadwal', 'baju', 'menu'] as const).map((k) => <Sfx key={k} src="sfx-pop.mp3" at={fr(T[k])} vol={0.35} />)}
      <Sfx src="sfx-sparkle.mp3" at={fr(T.ambil) + 22} vol={0.3} />
      <Sfx src="sfx-pop.mp3" at={e + fr(0.9)} vol={0.35} />
    </AbsoluteFill>
  );
};

export const HariIbuCover: React.FC = () => (
  <AbsoluteFill style={{background: C.ibuBg}}>
    <Fonts />
    <Sequence from={-fr(T.menu) - 12}><SceneMama /></Sequence>
    <div style={{position: 'absolute', left: SAFE.left, right: 1080 - SAFE.right, top: 260, ...display, fontSize: 92, lineHeight: 1.05, color: C.ink}}>
      Kerja ibu yang <span style={{color: C.ibuInk}}>nggak kelihatan</span>
    </div>
    <Brand />
  </AbsoluteFill>
);
