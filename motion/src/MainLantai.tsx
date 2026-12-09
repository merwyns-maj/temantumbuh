// Main di lantai, bukan di kasur: 12.12 affiliate video #1 (playmat in the yellow basket).
// Facts: WHO 2019 (<1 yr: floor-based play several times a day), Royal Children's Hospital Melbourne (a mat/surface that
// isn't too soft, silky or slippery; easier when baby takes weight through elbows; always supervise), HSE Ireland
// (babies can fall when they first roll; never leave a baby alone on a raised surface).
import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring} from 'remotion';
import {C, SAFE, CX, Fonts, display, body, wordsFrom, at, Captions, LivingBg, Progress, Img, ease, Align, Word} from './kit';
import align from './data/lantai-align.json';

const FPS = 30;
const SPEED = 1.1;
const END_HOLD = 3.4;
const words: Word[] = wordsFrom(align as Align).map((w) => ({...w, start: w.start / SPEED, end: w.end / SPEED}));
const voiceEnd = words[words.length - 1].end;
const idx = (w: string, from = 0) => {
  for (let i = from; i < words.length; i++) if (words[i].text.toLowerCase().replace(/[^a-z0-9]/g, '').startsWith(w)) return i;
  throw new Error('word not found: ' + w);
};
const iKenapa = idx('kenapa');
const iPilih = idx('pilih');
const T = {
  pindah: at(words, 'pindahin'),
  kenapa: at(words, 'kenapa') - 0.1,
  siku: at(words, 'siku'),
  pinggir: at(words, 'pinggiran'),
  guling: at(words, 'guling'),
  jatuh: at(words, 'jatuh'),
  lantai2: at(words, 'lantai', iKenapa),
  pilih: at(words, 'pilih') - 0.1,
  empuk: at(words, 'empuk', iPilih),
  licin: at(words, 'licin'),
  bersih: at(words, 'dibersihin'),
  sni: at(words, 'sni'),
  karpet: at(words, 'karpet'),
  temen: at(words, 'tetap'),
  contoh: at(words, 'contoh') - 0.1,
  end: voiceEnd + END_HOLD,
};
export const lantaiDuration = () => Math.ceil(T.end * FPS);
const fr = (s: number) => Math.round(s * FPS);
const pop = (f: number, fps: number, at0: number, damping = 10) => spring({frame: f - fr(at0), fps, config: {damping, stiffness: 190}});

const Badge: React.FC<{ok: boolean; s: number; size?: number}> = ({ok, s, size = 96}) => (
  <div style={{width: size, height: size, borderRadius: size / 2, background: ok ? C.sage : C.terra, transform: `scale(${s})`,
    display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 8px 0 rgba(74,63,53,.15)'}}>
    <svg width={size * 0.55} height={size * 0.55} viewBox="0 0 40 40">
      {ok ? <path d="M7 21 L16 30 L33 11" stroke="#fff" strokeWidth="7" fill="none" strokeLinecap="round" strokeLinejoin="round" />
        : <path d="M9 9 L31 31 M31 9 L9 31" stroke="#fff" strokeWidth="7" strokeLinecap="round" />}
    </svg>
  </div>
);

const Basket: React.FC<{w: number}> = ({w}) => (
  <svg width={w} height={w * 0.8} viewBox="0 0 100 80">
    <path d="M30 26 Q50 2 70 26" stroke={C.ink} strokeWidth="6" fill="none" strokeLinecap="round" />
    <path d="M8 26 H92 L82 72 Q81 76 76 76 H24 Q19 76 18 72 Z" fill={C.sun} stroke="#c9952b" strokeWidth="5" strokeLinejoin="round" />
    <path d="M30 38 L34 66 M50 38 V66 M70 38 L66 66" stroke="#c9952b" strokeWidth="5" strokeLinecap="round" />
  </svg>
);


// Animated stage for the "Kenapa?" scene: baby wobbles and sinks on a soft bed, rolls to the edge (stops there,
// no fall shown), then pushes up steady on a firm mat.
const SKIN = '#f3cba5', HAIR = '#3b2f2a', CHEEK = '#f2a38c';
const BabyFig: React.FC<{lift: number; mood: 'meh' | 'happy'; armBend: number}> = ({lift, mood, armBend}) => (
  <g>
    <path d="M-70 -14 L-122 -8" stroke={SKIN} strokeWidth="22" strokeLinecap="round" />
    <ellipse cx={-20} cy={-30} rx={70} ry={30} fill={C.sun} />
    <path d={`M40 ${-40 - lift * 0.3} L${62 + armBend} -6`} stroke={SKIN} strokeWidth="20" strokeLinecap="round" />
    <g transform={`translate(70 ${-82 - lift})`}>
      <circle r={32} fill={SKIN} />
      <path d="M-19 -24 Q0 -43 16 -26 Q5 -30 -19 -24Z" fill={HAIR} />
      <circle cx={-11} cy={0} r={3.6} fill={C.ink} /><circle cx={11} cy={0} r={3.6} fill={C.ink} />
      {mood === 'happy'
        ? <path d="M-8 11 Q0 19 8 11" stroke={C.ink} strokeWidth="4" fill="none" strokeLinecap="round" />
        : <path d="M-7 16 Q0 10 7 16" stroke={C.ink} strokeWidth="4" fill="none" strokeLinecap="round" />}
      <circle cx={-20} cy={10} r={5} fill={CHEEK} opacity=".7" /><circle cx={20} cy={10} r={5} fill={CHEEK} opacity=".7" />
    </g>
  </g>
);

const Stage: React.FC<{t: number}> = ({t}) => {
  const W = 820, H = 420;
  const onFloor = interpolate(t, [T.lantai2 - 0.15, T.lantai2 + 0.35], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  // bed phase
  const rollP = interpolate(t, [T.guling - 0.2, T.jatuh], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const atEdge = t >= T.jatuh - 0.05;
  const bx = 300 + rollP * 290;
  const wobble = rollP > 0 ? 0 : Math.sin(t * 7) * 5;
  const sink = rollP > 0 ? 14 : 30 + Math.sin(t * 9) * 9;
  const lift = rollP > 0 ? 6 : 12 + Math.max(0, Math.sin(t * 2.4)) * 16 - Math.max(0, Math.sin(t * 2.4 + 1.3)) * 10;
  const rollRot = rollP * 360 + (atEdge ? Math.sin(t * 14) * 9 : wobble);
  const surfY = 258;
  const dipPath = (cx: number) => `M60 ${surfY} Q${cx - 120} ${surfY} ${cx - 60} ${surfY + sink * 0.7} Q${cx} ${surfY + sink * 1.15} ${cx + 60} ${surfY + sink * 0.7} Q${cx + 120} ${surfY} 650 ${surfY}`;
  const warn = interpolate(t, [T.jatuh - 0.1, T.jatuh + 0.25], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  // floor phase
  const bob = Math.sin(t * 3) * 2;
  const floorLift = 26 + Math.sin(t * 1.6) * 3;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <g opacity={1 - onFloor}>
        <rect x={56} y={surfY - 8} width={598} height={112} rx={30} fill="#fff" stroke={C.line} strokeWidth={6} />
        <path d={dipPath(bx)} stroke={C.line} strokeWidth={6} fill="none" />
        <rect x={56} y={surfY + 104} width={598} height={26} rx={10} fill="#d9a46b" />
        <ellipse cx={120} cy={surfY - 22} rx={58} ry={26} fill={C.blush} />
        <path d={`M652 ${surfY + 30} L652 ${H}`} stroke={C.terra} strokeWidth={5} strokeDasharray="10 9" opacity={0.4 + 0.6 * warn} />
        <g transform={`translate(${bx} ${surfY + sink * 0.9}) rotate(${rollRot} -10 -40)`}>
          <BabyFig lift={lift} mood="meh" armBend={rollP > 0 ? 0 : Math.sin(t * 9) * 8} />
        </g>
        <path d={`${dipPath(bx)} L650 ${surfY + 100} L60 ${surfY + 100} Z`} fill="#fff" />
        <path d={dipPath(bx)} stroke={C.line} strokeWidth={6} fill="none" />
        {rollP === 0 && [0, 1].map((k) => (
          <path key={k} d={`M${bx + 40 + k * 26} ${surfY + 34} q6 -8 12 0 t12 0`} stroke={C.terra} strokeWidth={4} fill="none" opacity={0.5 + 0.5 * Math.abs(Math.sin(t * 9 + k))} />
        ))}
        <g transform={`translate(720 ${surfY - 40}) scale(${warn})`}>
          <circle r={40} fill={C.terra} />
          <text y={18} textAnchor="middle" style={{...display, fontSize: 56}} fill="#fff">!</text>
        </g>
        <g transform="translate(40 30)">
          <rect width={250} height={58} rx={29} fill={C.terra} />
          <text x={125} y={40} textAnchor="middle" style={{...display, fontSize: 34}} fill="#fff">kasur empuk</text>
        </g>
      </g>
      <g opacity={onFloor}>
        <rect x={60} y={300} width={700} height={70} rx={16} fill="#f0e2cf" />
        {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={70 + i * 115} y={290} width={108} height={22} rx={8} fill={[C.sageTint, C.sun, C.blush, '#cfe3f2', C.sageTint, C.sun][i]} />)}
        <ellipse cx={410} cy={300} rx={150} ry={12} fill={C.ink} opacity={0.08} />
        <g transform={`translate(420 ${290 + bob * 0.3})`}>
          <BabyFig lift={floorLift} mood="happy" armBend={0} />
        </g>
        {[0, 1, 2].map((k) => (
          <path key={k} d={`M${560 + k * 28} ${160 + k * 6} l10 -16`} stroke={C.sage} strokeWidth={6} strokeLinecap="round" opacity={0.5 + 0.5 * Math.abs(Math.sin(t * 4 + k))} />
        ))}
        <g transform="translate(40 30)">
          <rect width={260} height={58} rx={29} fill={C.sage} />
          <text x={130} y={40} textAnchor="middle" style={{...display, fontSize: 34}} fill="#fff">lantai + alas</text>
        </g>
      </g>
    </svg>
  );
};

// Hook: "Main di kasur?" crossed out, then "Pindahin ke lantai."
const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = pop(f, fps, 0.05);
  const strike = ease(f, fr(T.pindah) - 8, fr(T.pindah) + 4);
  const b = pop(f, fps, T.pindah);
  const art = spring({frame: f - 6, fps, config: {damping: 12}});
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 260, width: 820}}>
        <div style={{position: 'relative', display: 'inline-block', ...display, fontSize: 104, color: C.ink, lineHeight: 1.02, transform: `scale(${a})`, transformOrigin: 'left'}}>
          MAIN DI KASUR?
          <div style={{position: 'absolute', left: 0, top: '52%', height: 12, borderRadius: 6, background: C.terra, width: `${strike * 100}%`}} />
        </div>
        <div style={{...display, fontSize: 84, color: C.ink, lineHeight: 1.1, marginTop: 18, opacity: b, transform: `translateY(${(1 - b) * 40}px)`}}>
          Pindahin ke <span style={{color: C.terra}}>LANTAI.</span>
        </div>
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 640, transform: `scale(${0.9 + 0.1 * art})`, opacity: art}}>
        <Img src="hero-aff1210-lantai.svg" w={820} />
      </div>
    </AbsoluteFill>
  );
};

// Why: bed side vs floor side, three reasons pop in with the voice.
const Why: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t0 = T.kenapa;
  const rel = (s: number) => s - t0;
  const rows = [
    {at: T.siku, ok: false, title: 'Kasur empuk', sub: 'susah nopang pakai siku'},
    {at: T.pinggir, ok: false, title: 'Ada pinggiran', sub: 'bisa tiba-tiba guling, terus jatuh'},
    {at: T.lantai2, ok: true, title: 'Lantai', sub: 'ruang geraknya luas'},
  ];
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 250, ...display, fontSize: 70, color: C.ink}}>Kenapa?</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 360, width: 820, height: 420, overflow: 'hidden', borderRadius: 32, background: C.card, border: `5px solid ${C.line}`}}>
        <Stage t={t0 + f / fps} />
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 820, width: 820, display: 'flex', flexDirection: 'column', gap: 18}}>
        {rows.map((r, i) => {
          const s = pop(f, fps, rel(r.at) - 0.15);
          if (f < fr(rel(r.at) - 0.15)) return <div key={i} style={{height: 140}} />;
          return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 26, background: r.ok ? C.sageTint : C.card, borderRadius: 28, padding: '20px 26px',
              border: `5px solid ${r.ok ? C.sage : C.line}`, transform: `translateX(${(1 - s) * 120}px)`, opacity: Math.min(1, s * 1.4)}}>
              <Badge ok={r.ok} s={s} size={88} />
              <div>
                <div style={{...display, fontSize: 54, color: C.ink, lineHeight: 1.05}}>{r.title}</div>
                <div style={{...body, fontSize: 36, color: C.muted}}>{r.sub}</div>
              </div>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// Checklist: what a good mat looks like, ticking as each item is said.
const Check: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const rel = (s: number) => s - T.pilih;
  const items = [
    {at: T.empuk, label: 'Nggak terlalu empuk'},
    {at: T.licin, label: 'Nggak licin'},
    {at: T.bersih, label: 'Gampang dibersihin'},
    {at: T.sni, label: 'Ada label SNI'},
  ];
  const tikar = pop(f, fps, rel(T.karpet) - 0.1);
  const temen = pop(f, fps, rel(T.temen) - 0.1);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 250, ...display, fontSize: 70, color: C.ink, opacity: ease(f, 0, 8)}}>Pilih alas yang:</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 370, width: 820, display: 'flex', flexDirection: 'column', gap: 20}}>
        {items.map((it, i) => {
          const on = f >= fr(rel(it.at) - 0.1);
          const s = pop(f, fps, rel(it.at) - 0.1, 9);
          return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 24, background: C.card, borderRadius: 26, padding: '18px 24px',
              border: `5px solid ${on ? C.sage : C.line}`, opacity: on ? 1 : 0.45}}>
              <div style={{width: 76, height: 76, borderRadius: 20, border: `5px solid ${on ? C.sage : C.line}`, background: on ? C.sage : C.card,
                display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
                {on && <svg width="46" height="46" viewBox="0 0 40 40" style={{transform: `scale(${s})`}}><path d="M7 21 L16 30 L33 11" stroke="#fff" strokeWidth="7" fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>}
              </div>
              <div style={{...display, fontSize: 56, color: C.ink}}>{it.label}</div>
            </div>
          );
        })}
      </div>
      {f >= fr(rel(T.karpet) - 0.1) && (
        <div style={{position: 'absolute', left: SAFE.left, top: 1000, width: 820, background: C.sageTint, border: `5px solid ${C.sage}`, borderRadius: 28, padding: '22px 28px',
          transform: `scale(${0.9 + 0.1 * tikar})`, opacity: tikar, ...body, fontSize: 42, color: C.sageDeep}}>
          Karpet atau tikar bersih juga bisa. Nggak harus beli.
        </div>
      )}
      {f >= fr(rel(T.temen) - 0.1) && (
        <div style={{position: 'absolute', left: SAFE.left, top: 1150, width: 820, display: 'flex', alignItems: 'center', gap: 22, opacity: temen,
          transform: `translateY(${(1 - temen) * 30}px)`}}>
          <Img src="tunas-sayang.svg" w={130} />
          <div style={{...display, fontSize: 50, color: C.terra}}>Tetap ditemenin, ya.</div>
        </div>
      )}
    </AbsoluteFill>
  );
};

const Cta: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const jump = spring({frame: f, fps, config: {damping: 6, stiffness: 160}});
  const bob = Math.abs(Math.sin(f / 7)) * 30;
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: CX - 150, top: 300 - bob, transform: `scale(${jump}) rotate(${Math.sin(f / 5) * 5}deg)`}}><Basket w={300} /></div>
      <div style={{position: 'absolute', left: SAFE.left, top: 620, width: 820, textAlign: 'center', ...display, fontSize: 82, color: C.ink, lineHeight: 1.08, transform: `scale(${jump})`}}>
        Contoh playmatnya<br /><span style={{color: C.terra}}>di keranjang kuning</span>
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 860, width: 820, textAlign: 'center', ...body, fontSize: 36, color: C.muted, opacity: ease(f, 8, 22)}}>
        (link afiliasi)
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 1000, width: 820, textAlign: 'center', fontFamily: 'Nunito', fontWeight: 700, fontSize: 28, color: C.muted, opacity: ease(f, 14, 28)}}>
        Sumber: WHO (2019), Royal Children's Hospital Melbourne, HSE Irlandia.<br />Konten edukasi umum. Untuk kondisi khusus, konsultasikan dengan dokter anak.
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

export const MainLantai: React.FC = () => {
  const total = lantaiDuration();
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <Fonts />
      <LivingBg />
      <Scene from={0} to={T.kenapa}><Hook /></Scene>
      <Scene from={T.kenapa} to={T.pilih}><Why /></Scene>
      <Scene from={T.pilih} to={T.contoh}><Check /></Scene>
      <Scene from={T.contoh} to={T.end}><Cta /></Scene>
      <Progress total={total} />
      <Captions words={words} until={voiceEnd + 0.3} />
      <Audio src={staticFile('lantai-voice.mp3')} />
      <Sequence from={fr(voiceEnd + 0.35)}><Audio src={staticFile('sting.mp3')} volume={1} /></Sequence>
      <Audio loop src={staticFile('bed.mp3')} volume={(f) => interpolate(f, [0, 15, fr(voiceEnd) - 18, fr(voiceEnd + 0.3)], [0, 0.1, 0.1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />
    </AbsoluteFill>
  );
};
