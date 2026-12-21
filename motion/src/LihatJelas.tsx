// v01 "Bayi bisa lihat jelas sejauh apa?" — 9:16 voiced short (video-pendek skill).
// Native move: the whole world is blurred except a sharp focus bubble at 20-25 cm.
// Sources: AOA Infant Vision (8-10 in focus, wandering eyes first 2 months, 3D at ~5 months), AAO (tracking by 3 months, colour by ~5 months).
import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate} from 'remotion';
import {C, Fonts, display, body, wordsFrom, at, usePop, ease, Word, SAFE, CX, merge} from './kit';
import align from './data/v01-align.json';

const FPS = 30;
const words: Word[] = merge(wordsFrom(align as any), [['20 sampai 25 senti', '20-25 cm'], ['dua puluh sampai dua puluh lima senti', '20-25 cm']]);
const lastEnd = words[words.length - 1].end;
export const lihatDuration = () => Math.ceil((lastEnd + 2.2) * FPS);

const T = {
  pas: at(words, 'pas'),
  dua: at(words, 'dua'),
  normal: at(words, 'normal'),
  tiga: at(words, 'umur'),
  lima: at(words, 'lima'),
  tapi: at(words, 'tapi'),
};
const fr = (s: number) => Math.round(s * FPS);
const SKIN = '#f3cba5', HAIR = '#3b2f2a', CHEEK = '#f2a38c', HIJAB = '#d98b72', HIJAB2 = '#c4735b';

// ---------- art ----------
const Room: React.FC<{gray?: number}> = ({gray = 0}) => {
  const f = useCurrentFrame();
  return (
    <svg width={1080} height={1000} viewBox="0 0 1080 1000" style={{filter: `grayscale(${gray})`}}>
      <rect width={1080} height={1000} fill="#f7e9d6" />
      <rect x={0} y={760} width={1080} height={240} fill="#ead6bd" />
      {/* window + sun */}
      <rect x={90} y={120} width={330} height={300} rx={20} fill="#9cc3e6" stroke="#fffdf9" strokeWidth={18} />
      <circle cx={330 + Math.sin(f / 40) * 6} cy={210} r={52} fill={C.sun} />
      <rect x={247} y={120} width={14} height={300} fill="#fffdf9" />
      {/* shelf with toys */}
      <rect x={600} y={330} width={400} height={20} rx={8} fill="#b9844f" />
      <rect x={630} y={250} width={80} height={80} rx={10} fill={C.terra} />
      <rect x={720} y={270} width={60} height={60} rx={8} fill={C.sage} />
      <circle cx={850} cy={285} r={45} fill={C.sun} /><path d="M805 285 Q850 250 895 285" stroke={C.terraDeep} strokeWidth={8} fill="none" />
      <rect x={920} y={240} width={50} height={90} rx={10} fill="#7aa6cf" />
      {/* hanging mobile */}
      <line x1={540} y1={0} x2={540} y2={90} stroke={C.muted} strokeWidth={4} />
      <g transform={`rotate(${Math.sin(f / 25) * 8} 540 90)`}>
        <line x1={440} y1={90} x2={640} y2={90} stroke={C.muted} strokeWidth={4} />
        {[440, 540, 640].map((x, i) => <g key={i}><line x1={x} y1={90} x2={x} y2={140 + i * 15} stroke={C.muted} strokeWidth={3} />
          <path d={`M${x} ${150 + i * 15} l10 22 24 3 -18 16 5 24 -21 -12 -21 12 5 -24 -18 -16 24 -3z`} fill={[C.sun, C.blush, C.sage][i]} /></g>)}
      </g>
      {/* plant */}
      <rect x={110} y={640} width={110} height={120} rx={14} fill={C.terraDeep} />
      {[-40, -10, 20, 45].map((a, i) => <ellipse key={i} cx={165 + a} cy={590 - (i % 2) * 40} rx={28} ry={70} fill={C.sageDeep} transform={`rotate(${a} ${165 + a} 620)`} />)}
      {/* rug */}
      <ellipse cx={600} cy={880} rx={380} ry={70} fill={C.blush} />
    </svg>
  );
};

// Kit v2 style (tools/kit.py): one dark-brown outline, egg head, far-side shade, glinting eyes, blush.
const INK = '#4A3F35', KSKIN = '#F6CDBD', KSKIN_SH = '#E9B19E', KBLUSH = '#F2A08C';
const EGG = 'M0.0,-102.0 C28.0,-102.0 67.3,-81.5 84.0,-62.0 C100.7,-42.5 102.3,-9.0 100.0,15.0 C97.7,39.0 86.7,68.2 70.0,82.0 C53.3,95.8 23.3,98.0 0.0,98.0 C-23.3,98.0 -53.3,95.8 -70.0,82.0 C-86.7,68.2 -97.7,39.0 -100.0,15.0 C-102.3,-9.0 -100.7,-42.5 -84.0,-62.0 C-67.3,-81.5 -28.0,-102.0 0.0,-102.0 Z';
const EGG_SH = 'M55.0,-70.0 C70,-50 93.8,-15.0 95.0,10.0 C96.2,35.0 71.2,67.3 62.0,80.0 C52.8,92.7 37.3,97.7 40.0,86.0 C42.7,74.3 75.5,36.0 78.0,10.0 C80.5,-16.0 66,-48 55.0,-70.0 Z';
const ONESIE = 'M0.0,80.0 C20.7,80.0 47.3,90.0 62.0,105.0 C76.7,120.0 98.3,158.3 88.0,170.0 C77.7,181.7 29.3,175.0 0.0,175.0 C-29.3,175.0 -77.7,181.7 -88.0,170.0 C-98.3,158.3 -76.7,120.0 -62.0,105.0 C-47.3,90.0 -20.7,80.0 0.0,80.0 Z';

// A baby face whose pupils can be moved: look (-1..1) and cross (0..1 makes them meet in the middle).
export const BabyFace: React.FC<{size: number; look?: number; cross?: number; happy?: number}> = ({size, look = 0, cross = 0, happy = 1}) => {
  const eye = (side: -1 | 1) => {
    const ex = side * 38, ey = 8;
    const px = ex + look * 8 - side * cross * 12;
    return (<g key={side}>
      <ellipse cx={ex} cy={ey} rx={17} ry={19} fill="#fff" stroke={INK} strokeWidth={4} />
      <ellipse cx={px} cy={ey + 2} rx={10} ry={11.5} fill={INK} />
      <circle cx={px + 3.5} cy={ey - 3} r={3.6} fill="#fff" />
      <path d={`M${ex - 12} ${ey - 30} Q${ex} ${ey - 36} ${ex + 12} ${ey - 31}`} stroke={INK} strokeWidth={4} fill="none" strokeLinecap="round" />
    </g>);
  };
  return (
    <svg width={size} height={size * 1.2} viewBox="-130 -150 260 312">
      <path d={ONESIE} fill="#E07856" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <path d="M-24 96 Q0 110 24 96" stroke={INK} strokeWidth={4} fill="none" strokeLinecap="round" />
      <ellipse cx={-98} cy={14} rx={17} ry={22} fill={KSKIN} stroke={INK} strokeWidth={5} />
      <ellipse cx={98} cy={14} rx={17} ry={22} fill={KSKIN} stroke={INK} strokeWidth={5} />
      <path d={EGG} fill={KSKIN} />
      <path d={EGG_SH} fill={KSKIN_SH} />
      <path d={EGG} fill="none" stroke={INK} strokeWidth={5} />
      <path d="M-12 -100 Q-4 -124 14 -120 Q22 -114 10 -104" stroke={INK} strokeWidth={5} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      <ellipse cx={-58} cy={40} rx={16} ry={10} fill={KBLUSH} />
      <ellipse cx={58} cy={40} rx={16} ry={10} fill={KBLUSH} />
      {eye(-1)}{eye(1)}
      <path d={`M-17 52 Q0 ${52 + 16 * happy} 17 52`} stroke={INK} strokeWidth={5} fill="none" strokeLinecap="round" />
    </svg>
  );
};

const HIJAB_P = 'M0.0,-128.0 C30.7,-128.0 73.3,-104.7 92.0,-80.0 C110.7,-55.3 111.3,-13.0 112.0,20.0 C112.7,53.0 114.7,98.0 96.0,118.0 C77.3,138.0 32.0,140.0 0.0,140.0 C-32.0,140.0 -77.3,138.0 -96.0,118.0 C-114.7,98.0 -112.7,53.0 -112.0,20.0 C-111.3,-13.0 -110.7,-55.3 -92.0,-80.0 C-73.3,-104.7 -30.7,-128.0 0.0,-128.0 Z';
const FACE_P = 'M0.0,-82.0 C22.0,-82.0 53.3,-66.0 66.0,-50.0 C78.7,-34.0 78.7,-6.7 76.0,14.0 C73.3,34.7 62.7,61.0 50.0,74.0 C37.3,87.0 16.7,92.0 0.0,92.0 C-16.7,92.0 -37.3,87.0 -50.0,74.0 C-62.7,61.0 -73.3,34.7 -76.0,14.0 C-78.7,-6.7 -78.7,-34.0 -66.0,-50.0 C-53.3,-66.0 -22.0,-82.0 0.0,-82.0 Z';

// Mama in a terracotta hijab, eyes softly closed and smiling (matches the ibu-hijab stickers).
export const MamaFace: React.FC<{size: number}> = ({size}) => (
  <svg width={size} height={size} viewBox="-130 -140 260 280">
    <path d={HIJAB_P} fill="#D46F4F" stroke={INK} strokeWidth={5} />
    <path d="M60 -96 Q98 -50 100 30 Q90 -40 50 -92 Z" fill="#BD5C3E" />
    <path d={FACE_P} fill={KSKIN} stroke={INK} strokeWidth={5} />
    <path d="M40 -70 Q72 -30 70 20 Q64 60 46 76 Q62 30 58 -10 Q54 -48 40 -70 Z" fill={KSKIN_SH} />
    <path d={FACE_P} fill="none" stroke={INK} strokeWidth={5} />
    <path d="M-46 4 Q-34 -8 -22 4" stroke={INK} strokeWidth={5} fill="none" strokeLinecap="round" />
    <path d="M22 4 Q34 -8 46 4" stroke={INK} strokeWidth={5} fill="none" strokeLinecap="round" />
    <path d="M-48 -22 Q-36 -30 -24 -24" stroke={INK} strokeWidth={4} fill="none" strokeLinecap="round" />
    <path d="M24 -24 Q36 -30 48 -22" stroke={INK} strokeWidth={4} fill="none" strokeLinecap="round" />
    <ellipse cx={-50} cy={34} rx={15} ry={9} fill={KBLUSH} />
    <ellipse cx={50} cy={34} rx={15} ry={9} fill={KBLUSH} />
    <path d="M-18 46 Q0 64 18 46" stroke={INK} strokeWidth={5} fill="none" strokeLinecap="round" />
  </svg>
);

const Chip: React.FC<{text: string; at: number; color?: string}> = ({text, at: a, color = C.sageDeep}) => {
  const p = usePop(a);
  return (<div style={{position: 'absolute', left: SAFE.left, top: 470, transform: `scale(${p})`, transformOrigin: 'left center',
    background: color, color: '#fff', ...body, fontSize: 46, padding: '14px 34px', borderRadius: 50}}>{text}</div>);
};

// Captions in the upper third (video-pendek rule): current phrase, current word highlighted.
const TopCaptions: React.FC<{until: number}> = ({until}) => {
  const f = useCurrentFrame();
  const t = f / FPS;
  if (t > until) return null;
  const groups: Word[][] = []; let g: Word[] = [];
  words.forEach((w) => { g.push(w); if (/[.,!?]$/.test(w.text) || g.length >= 4) { groups.push(g); g = []; } });
  if (g.length) groups.push(g);
  let gi = 0; groups.forEach((gr, i) => { if (t >= gr[0].start - 0.05) gi = i; });
  const gr = groups[gi];
  return (
    <div style={{position: 'absolute', left: SAFE.left, width: SAFE.right - SAFE.left, top: 240, height: 200, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center'}}>
      <div>{gr.map((w, i) => {
        const on = t >= w.start - 0.03, now = on && t < w.end + 0.08;
        return <span key={i} style={{...display, fontSize: now ? 84 : 78, color: now ? C.terraDeep : on ? C.ink : 'rgba(74,63,53,.35)',
          margin: '0 10px', display: 'inline-block', lineHeight: 1.1, transform: now ? 'translateY(-6px)' : 'none'}}>{w.text.replace(/[,.]$/, '')}</span>;
      })}</div>
    </div>
  );
};

// ---------- scenes ----------
const SceneFocus: React.FC = () => {
  const f = useCurrentFrame();
  const R = ease(f, 0, 18, 150, 230);
  const cx = 560, cy = 430;
  const mamaIn = ease(f, fr(T.pas) - 4, fr(T.pas) + 10, 0, 1);
  const tape = ease(f, 8, 28, 0, 1);
  const heart = usePop(fr(T.pas) + 14);
  return (
    <AbsoluteFill style={{top: 500, height: 1000}}>
      <div style={{position: 'absolute', inset: 0, filter: 'blur(22px)', transform: 'scale(1.06)'}}><Room /></div>
      <div style={{position: 'absolute', inset: 0, clipPath: `circle(${R}px at ${cx}px ${cy}px)`}}>
        <Room />
        <div style={{position: 'absolute', left: cx - 170, top: cy - 170 - (1 - mamaIn) * 300, opacity: mamaIn}}><MamaFace size={340} /></div>
      </div>
      <div style={{position: 'absolute', left: cx - R, top: cy - R, width: R * 2, height: R * 2, borderRadius: '50%', border: `10px dashed ${C.terra}`}} />
      {/* tape measure from baby to the bubble */}
      <div style={{position: 'absolute', left: 250, top: 720, width: 260 * tape, height: 54, background: C.sun, borderRadius: 10, transform: 'rotate(-38deg)', transformOrigin: 'left center',
        display: 'flex', alignItems: 'center', overflow: 'hidden', boxShadow: '0 6px 0 rgba(0,0,0,.12)'}}>
        {Array.from({length: 14}, (_, i) => <div key={i} style={{width: 3, height: i % 2 ? 18 : 30, background: C.ink, marginLeft: 16}} />)}
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 20, ...display, fontSize: 130, color: '#fff', background: C.terraDeep, padding: '6px 34px', borderRadius: 34,
        boxShadow: '0 10px 0 rgba(0,0,0,.15)', transform: `rotate(-3deg) scale(${1 + Math.sin(f / 6) * 0.015})`}}>20-25 cm</div>
      <div style={{position: 'absolute', left: 30, top: 640}}><BabyFace size={330} look={0.6} /></div>
      <div style={{position: 'absolute', left: cx + 120, top: cy - 230, fontSize: 90, transform: `scale(${heart})`}}>❤️</div>
    </AbsoluteFill>
  );
};

const SceneJuling: React.FC = () => {
  const f = useCurrentFrame();
  const p = usePop(0);
  const s = f / FPS;
  const cross = 0.5 + 0.5 * Math.sin(s * 5);
  const look = Math.sin(s * 3.1) * 0.7;
  const ok = usePop(fr(T.normal - T.dua));
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <Chip text="0-2 bulan" at={2} />
      <div style={{position: 'absolute', left: CX - 330, top: 600, transform: `scale(${p})`}}><BabyFace size={660} look={look} cross={cross} /></div>
      <div style={{position: 'absolute', right: 120, top: 1180, transform: `scale(${ok}) rotate(-8deg)`, background: C.sageDeep, color: '#fff', ...display, fontSize: 70,
        padding: '18px 40px', borderRadius: 24, border: '6px solid #fffdf9', boxShadow: '0 8px 0 rgba(0,0,0,.15)'}}>✓ biasanya normal</div>
    </AbsoluteFill>
  );
};

const SceneTrack: React.FC = () => {
  const f = useCurrentFrame();
  const s = f / FPS;
  const x = Math.sin(s * 2.4);
  const p = usePop(0);
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <Chip text="3 bulan" at={2} />
      <div style={{position: 'absolute', left: CX - 70 + x * 300, top: 640 + Math.abs(Math.cos(s * 2.4)) * -40, transform: `scale(${p})`}}>
        <svg width={140} height={140} viewBox="-70 -70 140 140"><circle r={60} fill={C.terra} /><path d="M-60 0 Q0 -40 60 0" stroke="#fffdf9" strokeWidth={10} fill="none" /><circle r={60} fill="none" stroke={C.terraDeep} strokeWidth={6} /></svg>
      </div>
      <div style={{position: 'absolute', left: CX - 270, top: 820}}><BabyFace size={540} look={x} /></div>
    </AbsoluteFill>
  );
};

const SceneColour: React.FC = () => {
  const f = useCurrentFrame();
  const k = ease(f, 6, 36, 0, 1);
  return (
    <AbsoluteFill style={{top: 500, height: 1000}}>
      <div style={{position: 'absolute', inset: 0, filter: `blur(${(1 - k) * 22}px)`}}><Room gray={1 - k} /></div>
      <div style={{position: 'absolute', left: SAFE.left, top: -30}}><Chip text="5 bulan" at={2} color={C.terraDeep} /></div>
      <div style={{position: 'absolute', left: 520, top: 560}}><BabyFace size={360} look={-0.4} happy={1.3} /></div>
    </AbsoluteFill>
  );
};

// TemanTumbuh mark, left, just under the scene area and above where TikTok's caption text starts on a 9:16 video.
const Brand: React.FC<{dark?: boolean}> = ({dark = false}) => (
  <div style={{position: 'absolute', left: SAFE.left, top: 1515, display: 'flex', alignItems: 'center', gap: 14}}>
    <Img src={staticFile(dark ? 'tt-primary-dark.svg' : 'tt-primary.svg')} style={{height: 84}} />
    <div style={{...body, fontSize: 40, color: dark ? '#FBF4EA' : C.ink}}>TemanTumbuh</div>
  </div>
);

const SceneEnd: React.FC = () => {
  const a = usePop(0), b = usePop(fr(1.0)), c = usePop(fr(1.6));
  return (
    <AbsoluteFill style={{background: '#2c3452'}}>
      <div style={{position: 'absolute', left: SAFE.left, right: 1080 - SAFE.right, top: 520, transform: `scale(${a})`, background: '#fbf4ea', borderRadius: 40, padding: '44px 48px'}}>
        <div style={{...display, fontSize: 76, color: C.ink, lineHeight: 1.1}}>Terus-terusan juling?</div>
        <div style={{...display, fontSize: 76, color: C.terraDeep, lineHeight: 1.1}}>Cek ke dokter.</div>
        <div style={{...body, fontSize: 32, color: C.muted, marginTop: 20}}>Sumber: AOA, American Academy of Ophthalmology</div>
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 1010, transform: `scale(${b})`, transformOrigin: 'left', background: C.terraDeep, color: '#fff', ...body, fontSize: 46, padding: '20px 40px', borderRadius: 50}}>SIMPAN BUAT CEK NANTI</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 300, transform: `scale(${a})`, transformOrigin: 'left', display: 'flex', alignItems: 'center', gap: 22}}>
        <Img src={staticFile('tt-primary-dark.svg')} style={{height: 150}} />
        <div style={{...display, fontSize: 70, color: '#FBF4EA'}}>TemanTumbuh</div>
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 1150, opacity: c, ...body, fontSize: 40, color: C.sun}}>#PatokanUmur</div>
    </AbsoluteFill>
  );
};

const Sfx: React.FC<{src: string; at: number; vol?: number}> = ({src, at: a, vol = 0.6}) =>
  <Sequence from={Math.max(0, a)} durationInFrames={60}><Audio src={staticFile(src)} volume={vol} /></Sequence>;

export const LihatJelas: React.FC = () => {
  const {durationInFrames} = useVideoConfig();
  const f = useCurrentFrame();
  const s1 = 0, s2 = fr(T.dua) - 3, s3 = fr(T.tiga) - 3, s4 = fr(T.lima) - 3, s5 = fr(T.tapi) - 3;
  const bedVol = interpolate(f, [0, 15, durationInFrames - 30, durationInFrames], [0, 0.13, 0.13, 0], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <Fonts />
      <Sequence from={s1} durationInFrames={s2 - s1}><SceneFocus /></Sequence>
      <Sequence from={s2} durationInFrames={s3 - s2}><SceneJuling /></Sequence>
      <Sequence from={s3} durationInFrames={s4 - s3}><SceneTrack /></Sequence>
      <Sequence from={s4} durationInFrames={s5 - s4}><SceneColour /></Sequence>
      <Sequence from={s5}><SceneEnd /></Sequence>
      {f < s5 && <TopCaptions until={T.tapi} />}
      {f < s5 && <Brand />}
      <Audio src={staticFile('v01-lihat-melati.mp3')} />
      <Audio src={staticFile('v01-bed.mp3')} volume={bedVol} />
      <Sfx src="sfx-focus.mp3" at={2} vol={0.35} />
      <Sfx src="sfx-tape.mp3" at={8} vol={0.3} />
      <Sfx src="sfx-pop.mp3" at={fr(T.pas) + 12} vol={0.4} />
      <Sfx src="sfx-sparkle.mp3" at={fr(T.pas) + 14} vol={0.3} />
      <Sfx src="sfx-pop.mp3" at={fr(T.normal)} vol={0.4} />
      <Sfx src="sfx-focus.mp3" at={s4 + 6} vol={0.35} />
      <Sfx src="sfx-pop.mp3" at={s5 + fr(1.0)} vol={0.4} />
    </AbsoluteFill>
  );
};

// Cover still for TikTok (cover_media_id / thumbnail): focus scene after Mama enters, with the question as headline.
export const LihatJelasCover: React.FC = () => (
  <AbsoluteFill style={{background: C.bg}}>
    <Fonts />
    <Sequence from={-fr(T.pas) - 20}><SceneFocus /></Sequence>
    <div style={{position: 'absolute', left: SAFE.left, right: 1080 - SAFE.right, top: 260, ...display, fontSize: 80, lineHeight: 1.08, color: C.ink}}>
      Bayi baru lahir lihat jelas <span style={{color: C.terraDeep}}>sejauh apa?</span>
    </div>
    <Brand />
  </AbsoluteFill>
);
