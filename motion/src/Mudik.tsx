// v02 "Mudik naik mobil, bayi dipangku aman nggak?" — 9:16 voiced short, video twin of the v3-mudik carousel. Job: save.
// Native move: a lap-held baby gets a red X stamp at 0.3 s, then the car seat swings round to face backwards.
// Sources: AAP HealthyChildren (no riding in arms, rear-facing as long as possible, back seat), The Lullaby Trust (regular breaks; 2 h is a common guide, not official).
import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate} from 'remotion';
import {C, Fonts, display, body, usePop, ease, SAFE, CX} from './kit';
import {BabyFace} from './LihatJelas';
import {FPS, fr, when, TopCaptions, Brand, Sfx, EndCard, Chip, cleanWords, INK} from './shorts';
import align from './data/v02-align.json';

const words = cleanWords(align as any, [['dua jam.', '2 jam.'], ['AAP,', 'AAP,']]);
const lastEnd = words[words.length - 1].end;
const T = {
  jangan: when(words, 'jangan'), kata: when(words, 'kata'), kursi: when(words, 'kursi'), berhenti: when(words, 'berhenti'),
  dua: when(words, '2'), keluarin: when(words, 'keluarin'), susui: when(words, 'susui'), ganti: when(words, 'ganti'),
  kalau: when(words, 'kalau'), berhenti2: when(words, 'berhenti', 17), betulin: when(words, 'betulin'),
};
const END = lastEnd + 0.35;
export const mudikDuration = () => Math.ceil((END + 2.6) * FPS);

// Side view of a car's back seat, facing right (front of the car is right).
const CarInside: React.FC<{children?: React.ReactNode}> = ({children}) => {
  const f = useCurrentFrame();
  const bump = Math.sin(f / 4) * 3;
  return (
    <div style={{position: 'absolute', left: 40, top: 560 + bump, width: 1000, height: 760}}>
      <svg width={1000} height={760} viewBox="0 0 1000 760">
        <path d="M40 700 L40 260 Q60 120 260 90 L700 90 Q860 100 960 300 L960 700 Z" fill="#9cc3e6" stroke={INK} strokeWidth={8} strokeLinejoin="round" />
        <path d="M80 300 Q100 160 270 140 L470 140 L470 300 Z" fill="#dff0fb" stroke={INK} strokeWidth={6} />
        <path d="M510 140 L690 140 Q820 150 900 300 L510 300 Z" fill="#dff0fb" stroke={INK} strokeWidth={6} />
        {/* passing trees in the window */}
        {[0, 1, 2].map((i) => { const x = 900 - ((f * 9 + i * 330) % 1000); return <g key={i}><rect x={x} y={230} width={14} height={60} fill="#8a6a4a" /><circle cx={x + 7} cy={215} r={34} fill={C.sageDeep} /></g>; })}
        {/* back seat bench */}
        <path d="M120 640 L120 380 Q120 340 160 340 L260 340 Q290 340 290 380 L290 560 L560 560 Q600 560 600 600 L600 640 Z" fill="#c9a27e" stroke={INK} strokeWidth={7} strokeLinejoin="round" />
        {/* front seat back */}
        <path d="M760 640 L740 360 Q740 320 780 320 L820 320 Q850 320 850 360 L860 640 Z" fill="#b48b67" stroke={INK} strokeWidth={7} strokeLinejoin="round" />
        <rect x={0} y={640} width={1000} height={60} fill="#5b5f6b" />
      </svg>
      {children}
    </div>
  );
};

// Rear-facing infant seat: shell opening to the left (towards the back of the car), baby inside.
const CarSeat: React.FC<{turn: number}> = ({turn}) => (
  <div style={{position: 'absolute', left: 300, top: 300, transform: `scaleX(${-1 + 2 * turn})`, transformOrigin: '200px 150px'}}>
    <svg width={400} height={300} viewBox="0 0 400 300">
      <path d="M40 260 L360 260 Q380 200 330 160 L300 40 Q290 10 250 20 L230 30 Q260 140 120 180 L60 200 Q20 220 40 260 Z" fill={C.terra} stroke={INK} strokeWidth={7} strokeLinejoin="round" />
      <path d="M40 260 L360 260" stroke={INK} strokeWidth={7} />
      <path d="M60 280 Q200 310 340 280" stroke={INK} strokeWidth={8} fill="none" />
    </svg>
    <div style={{position: 'absolute', left: 120, top: 40, transform: `scaleX(${-1 + 2 * turn}) rotate(-20deg)`}}><BabyFace size={190} happy={1.2} /></div>
  </div>
);

const SceneLap: React.FC = () => {
  const f = useCurrentFrame();
  const x = usePop(fr(0.3), 9, 220);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 260, ...display, fontSize: 128, lineHeight: 1, color: '#fff', background: C.terraDeep,
        padding: '18px 34px', borderRadius: 34, transform: `rotate(-2deg) scale(${1 + Math.sin(f / 6) * 0.012})`, boxShadow: '0 10px 0 rgba(0,0,0,.15)'}}>JANGAN<br />DIPANGKU</div>
      <CarInside>
        {/* adult arms holding baby on the bench */}
        <div style={{position: 'absolute', left: 160, top: 250}}><BabyFace size={260} look={0.4} /></div>
        <svg style={{position: 'absolute', left: 120, top: 430}} width={360} height={120} viewBox="0 0 360 120">
          <path d="M10 60 Q180 140 350 50" stroke="#F6CDBD" strokeWidth={46} fill="none" strokeLinecap="round" />
          <path d="M10 60 Q180 140 350 50" stroke={INK} strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.6} />
        </svg>
        <div style={{position: 'absolute', left: 120, top: 180, transform: `scale(${x}) rotate(-8deg)`, opacity: x > 0.05 ? 1 : 0}}>
          <svg width={380} height={380} viewBox="-100 -100 200 200"><circle r={92} fill="none" stroke="#d64532" strokeWidth={14} /><path d="M-55 -55 L55 55 M55 -55 L-55 55" stroke="#d64532" strokeWidth={22} strokeLinecap="round" /></svg>
        </div>
      </CarInside>
    </AbsoluteFill>
  );
};

const SceneSeat: React.FC = () => {
  const f = useCurrentFrame();
  const turn = ease(f, 6, 26, 0, 1);
  return (
    <AbsoluteFill>
      <CarInside><CarSeat turn={turn} /></CarInside>
      <div style={{position: 'absolute', left: 790, top: 1250, ...body, fontSize: 36, color: C.muted}}>depan →</div>
      <Chip text="← menghadap belakang" at={22} color={C.sageDeep} top={500} />
      <Chip text="kursi belakang" at={fr(T.kursi - T.kata)} color={C.terraDeep} top={1350} />
    </AbsoluteFill>
  );
};

const Clock: React.FC = () => {
  const f = useCurrentFrame();
  const a = ease(f, 4, 40, 0, 720);
  return (
    <svg width={420} height={420} viewBox="-110 -110 220 220">
      <circle r={100} fill="#fffdf9" stroke={INK} strokeWidth={8} />
      <path d={`M0 0 L0 -100 A100 100 0 ${a > 180 ? 1 : 0} 1 ${100 * Math.sin((Math.min(a, 359.9) * Math.PI) / 180)} ${-100 * Math.cos((Math.min(a, 359.9) * Math.PI) / 180)} Z`} fill={C.sun} opacity={0.6} />
      {Array.from({length: 12}, (_, i) => <line key={i} x1={0} y1={-86} x2={0} y2={-74} stroke={INK} strokeWidth={5} transform={`rotate(${i * 30})`} />)}
      <line x1={0} y1={0} x2={0} y2={-70} stroke={INK} strokeWidth={8} strokeLinecap="round" transform={`rotate(${a})`} />
      <line x1={0} y1={0} x2={0} y2={-48} stroke={C.terraDeep} strokeWidth={10} strokeLinecap="round" transform={`rotate(${a / 12})`} />
      <circle r={9} fill={INK} />
    </svg>
  );
};

const SceneStop: React.FC = () => {
  const p = usePop(0);
  const o = fr(T.berhenti);
  const items = [['Keluarin', T.keluarin, C.terra], ['Susui', T.susui, C.sageDeep], ['Ganti popok', T.ganti, '#7aa6cf']] as const;
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: CX - 210, top: 520, transform: `scale(${p})`}}><Clock /></div>
      <Chip text="± 2 jam sekali" at={fr(T.dua) - o} color={C.terraDeep} top={980} left={CX - 230} size={54} />
      {items.map(([t, s, col], i) => {
        const q = usePop(fr(s) - o);
        return <div key={t} style={{position: 'absolute', left: SAFE.left + i * 280, top: 1150, width: 250, transform: `scale(${q})`, background: '#fffdf9', border: `6px solid ${col}`,
          borderRadius: 26, padding: '22px 10px', textAlign: 'center', ...body, fontSize: 40, color: C.ink, boxShadow: '0 8px 0 rgba(74,63,53,.15)'}}>{t}</div>;
      })}
    </AbsoluteFill>
  );
};

const SceneHead: React.FC = () => {
  const f = useCurrentFrame();
  const o = fr(T.kalau);
  const drop = ease(f, 6, 18, 0, 1) * (1 - ease(f, fr(T.betulin) - o, fr(T.betulin) - o + 12, 0, 1));
  const ok = usePop(fr(T.betulin) - o + 12);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: CX - 260, top: 620, transform: `rotate(${drop * 22}deg) translateY(${drop * 50}px)`, transformOrigin: '260px 620px'}}><BabyFace size={520} look={0} happy={1 - drop * 0.8} /></div>
      <div style={{position: 'absolute', left: CX + 120, top: 560, ...display, fontSize: 120, color: '#d64532', opacity: drop}}>!</div>
      <div style={{position: 'absolute', right: 1080 - SAFE.right, top: 1260, transform: `scale(${ok}) rotate(-6deg)`, background: C.sageDeep, color: '#fff', ...display, fontSize: 64,
        padding: '16px 36px', borderRadius: 24, border: '6px solid #fffdf9', boxShadow: '0 8px 0 rgba(0,0,0,.15)'}}>✓ berhenti, betulin</div>
    </AbsoluteFill>
  );
};

export const Mudik: React.FC = () => {
  const {durationInFrames} = useVideoConfig();
  const f = useCurrentFrame();
  const s2 = fr(T.kata) - 3, s3 = fr(T.berhenti) - 3, s4 = fr(T.kalau) - 3, e = fr(END);
  const bedVol = interpolate(f, [0, 15, durationInFrames - 30, durationInFrames], [0, 0.13, 0.13, 0], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <Fonts />
      <Sequence from={0} durationInFrames={s2}><SceneLap /></Sequence>
      <Sequence from={s2} durationInFrames={s3 - s2}><SceneSeat /></Sequence>
      <Sequence from={s3} durationInFrames={s4 - s3}><SceneStop /></Sequence>
      <Sequence from={s4} durationInFrames={e - s4}><SceneHead /></Sequence>
      <Sequence from={e}><EndCard line1="Mudik bawa bayi:" line2="car seat, hadap belakang." source="Sumber: AAP HealthyChildren, The Lullaby Trust" disclaimer cta="SIMPAN BUAT MUDIK NANTI" tag="#mudikbawabayi" /></Sequence>
      {f >= s2 && f < e && <TopCaptions words={words} until={END} />}
      {f < e && <Brand />}
      <Audio src={staticFile('v02-mudik-melati.mp3')} />
      <Audio src={staticFile('v02-bed.mp3')} volume={bedVol} />
      <Sfx src="sfx-pop.mp3" at={fr(0.3)} vol={0.4} />
      <Sfx src="sfx-pop.mp3" at={s2 + 22} vol={0.3} />
      <Sfx src="sfx-tape.mp3" at={s3 + 4} vol={0.25} />
      <Sfx src="sfx-sparkle.mp3" at={fr(T.betulin) + 12} vol={0.3} />
      <Sfx src="sfx-pop.mp3" at={e + fr(0.9)} vol={0.35} />
    </AbsoluteFill>
  );
};

export const MudikCover: React.FC = () => (
  <AbsoluteFill style={{background: C.bg}}>
    <Fonts />
    <Sequence from={-fr(1.2)}><SceneLap /></Sequence>
    <Brand />
  </AbsoluteFill>
);
