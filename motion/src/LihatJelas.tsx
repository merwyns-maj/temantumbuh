// v01 "Bayi bisa lihat jelas sejauh apa?" — 9:16 voiced short (video-pendek skill).
// Native move: the whole world is blurred except a sharp focus bubble at 20-25 cm.
// Sources: AOA Infant Vision (8-10 in focus, wandering eyes first 2 months, 3D at ~5 months), AAO (tracking by 3 months, colour by ~5 months).
import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate} from 'remotion';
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

// A baby face whose pupils can be moved: dx (-1..1 each eye) and cross (0..1 makes them meet in the middle).
const BabyFace: React.FC<{size: number; look?: number; cross?: number; happy?: number}> = ({size, look = 0, cross = 0, happy = 1}) => {
  const r = 100;
  const eye = (side: -1 | 1) => {
    const ex = side * 36, ey = -5;
    const px = ex + look * 10 - side * cross * 16;
    return (<g key={side}>
      <ellipse cx={ex} cy={ey} rx={17} ry={19} fill="#fff" />
      <circle cx={px} cy={ey + 2} r={11} fill={HAIR} />
      <circle cx={px + 4} cy={ey - 3} r={4} fill="#fff" />
    </g>);
  };
  return (
    <svg width={size} height={size * 1.2} viewBox="-130 -150 260 312">
      <rect x={-70} y={90} width={140} height={80} rx={40} fill={C.sun} />
      <circle cx={0} cy={0} r={r} fill={SKIN} />
      <path d={`M-95 -25 Q-90 -105 0 -102 Q90 -105 95 -25 Q50 -60 0 -55 Q-50 -65 -95 -25Z`} fill={HAIR} />
      <path d="M-5 -100 Q20 -135 35 -115" stroke={HAIR} strokeWidth={12} fill="none" strokeLinecap="round" />
      <ellipse cx={-55} cy={32} rx={16} ry={10} fill={CHEEK} opacity={0.6} />
      <ellipse cx={55} cy={32} rx={16} ry={10} fill={CHEEK} opacity={0.6} />
      {eye(-1)}{eye(1)}
      <path d={`M-18 45 Q0 ${45 + 18 * happy} 18 45`} stroke={C.terraDeep} strokeWidth={7} fill="none" strokeLinecap="round" />
    </svg>
  );
};

const MamaFace: React.FC<{size: number}> = ({size}) => (
  <svg width={size} height={size} viewBox="-130 -130 260 260">
    <circle cx={0} cy={0} r={118} fill={HIJAB} />
    <ellipse cx={0} cy={8} rx={86} ry={92} fill={SKIN} />
    <path d="M-88 -10 Q-80 -95 0 -92 Q80 -95 88 -10 Q60 -70 0 -72 Q-60 -70 -88 -10Z" fill={HIJAB2} />
    <path d="M-48 0 Q-36 -12 -24 0" stroke={HAIR} strokeWidth={7} fill="none" strokeLinecap="round" />
    <path d="M24 0 Q36 -12 48 0" stroke={HAIR} strokeWidth={7} fill="none" strokeLinecap="round" />
    <ellipse cx={-52} cy={30} rx={15} ry={9} fill={CHEEK} opacity={0.6} />
    <ellipse cx={52} cy={30} rx={15} ry={9} fill={CHEEK} opacity={0.6} />
    <path d="M-20 42 Q0 62 20 42" stroke={C.terraDeep} strokeWidth={7} fill="none" strokeLinecap="round" />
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
      <div style={{position: 'absolute', left: SAFE.left, top: 1150, opacity: c, ...body, fontSize: 40, color: C.sun}}>#PatokanUmur · TemanTumbuh</div>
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
  </AbsoluteFill>
);
