// Pasta gigi bayi: pakai fluoride, kuncinya jumlah. 12.12 affiliate video #3 (fluoride kids toothpaste in the yellow basket).
// Facts: AAP healthychildren.org "Toothbrushing Tips for Young Children" and "FAQ: Fluoride and Children": start fluoride
// toothpaste when the first tooth appears; under 3 a smear the size of a grain of rice; from 3 a pea-sized amount; twice a day,
// after breakfast and before bed; soft-bristled brush; no need to rinse with water after brushing; fluoride helps prevent
// cavities and makes teeth stronger.
import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring} from 'remotion';
import {C, SAFE, CX, Fonts, display, body, wordsFrom, at, Captions, LivingBg, Progress, Img, ease, Align, Word} from './kit';
import align from './data/pasta-align.json';

const FPS = 30;
const SPEED = 1.1;
const END_HOLD = 3.4;
const words: Word[] = wordsFrom(align as Align).map((w) => ({...w, start: w.start / SPEED, end: w.end / SPEED}));
const voiceEnd = words[words.length - 1].end;
const idx = (w: string, from = 0) => {
  for (let i = from; i < words.length; i++) if (words[i].text.toLowerCase().replace(/[^a-z0-9]/g, '').startsWith(w)) return i;
  throw new Error('word not found: ' + w);
};
const iKunci = idx('kuncinya');
const T = {
  justru: at(words, 'justru') - 0.1,
  cegah: at(words, 'cegah'),
  kuat: at(words, 'kuat'),
  kunci: at(words, 'kuncinya') - 0.1,
  bawah: at(words, 'bawah'),
  beras: at(words, 'beras'),
  mulai2: words[idx('mulai', iKunci)].start,
  kacang: at(words, 'kacang'),
  sikat: at(words, 'sikat') - 0.1,
  tidur: at(words, 'tidur'),
  lembut: at(words, 'lembut'),
  kumur: at(words, 'kumur'),
  contoh: at(words, 'contoh') - 0.1,
  end: voiceEnd + END_HOLD,
};
export const pastaDuration = () => Math.ceil(T.end * FPS);
const fr = (s: number) => Math.round(s * FPS);
const pop = (f: number, fps: number, at0: number, damping = 10) => spring({frame: f - fr(at0), fps, config: {damping, stiffness: 190}});

const Tube: React.FC<{w: number; label?: string}> = ({w, label = 'FLUORIDE'}) => (
  <svg width={w} height={w * 0.42} viewBox="0 0 300 126">
    <path d="M20 20 H230 L262 44 V82 L230 106 H20 Q10 106 10 96 V30 Q10 20 20 20Z" fill="#fff" stroke={C.ink} strokeWidth="6" strokeLinejoin="round" />
    <rect x="262" y="48" width="30" height="30" rx="6" fill={C.sage} stroke={C.ink} strokeWidth="6" />
    <rect x="30" y="44" width="180" height="38" rx="10" fill={C.sageTint} />
    <text x="120" y="72" textAnchor="middle" style={{...display, fontSize: 28}} fill={C.sageDeep}>{label}</text>
  </svg>
);

const Tooth: React.FC<{w: number; shield: number}> = ({w, shield}) => (
  <svg width={w} height={w} viewBox="0 0 200 200">
    <path d="M50 40 Q100 10 150 40 Q175 60 160 110 Q150 150 140 180 Q130 195 120 170 Q110 140 100 140 Q90 140 80 170 Q70 195 60 180 Q50 150 40 110 Q25 60 50 40Z" fill="#fff" stroke={C.ink} strokeWidth="7" />
    <circle cx="80" cy="85" r="6" fill={C.ink} /><circle cx="120" cy="85" r="6" fill={C.ink} />
    <path d="M85 105 Q100 118 115 105" stroke={C.ink} strokeWidth="5" fill="none" strokeLinecap="round" />
    <g transform={`translate(150 135) scale(${shield})`}>
      <path d="M0 -38 L32 -26 Q32 14 0 38 Q-32 14 -32 -26 Z" fill={C.sage} stroke="#fff" strokeWidth="5" />
      <path d="M-12 0 L-3 10 L14 -10" stroke="#fff" strokeWidth="7" fill="none" strokeLinecap="round" strokeLinejoin="round" />
    </g>
  </svg>
);

// A toothbrush head with a dab of paste of a given size.
const Brush: React.FC<{dab: number; s: number}> = ({dab, s}) => (
  <svg width={380} height={150} viewBox="0 0 380 150" style={{transform: `scale(${s})`}}>
    <rect x="10" y="80" width="220" height="30" rx="15" fill={C.terra} />
    <rect x="200" y="70" width="160" height="50" rx="16" fill="#fff" stroke={C.ink} strokeWidth="5" />
    {[0, 1, 2, 3, 4, 5, 6].map((i) => <rect key={i} x={212 + i * 20} y={44} width={10} height={28} rx={4} fill="#cfe3f2" />)}
    <ellipse cx="282" cy={40 - dab * 0.3} rx={dab} ry={dab * 0.7} fill="#fff" stroke={C.sage} strokeWidth="4" />
  </svg>
);

const Basket: React.FC<{w: number}> = ({w}) => (
  <svg width={w} height={w * 0.8} viewBox="0 0 100 80">
    <path d="M30 26 Q50 2 70 26" stroke={C.ink} strokeWidth="6" fill="none" strokeLinecap="round" />
    <path d="M8 26 H92 L82 72 Q81 76 76 76 H24 Q19 76 18 72 Z" fill={C.sun} stroke="#c9952b" strokeWidth="5" strokeLinejoin="round" />
    <path d="M30 38 L34 66 M50 38 V66 M70 38 L66 66" stroke="#c9952b" strokeWidth="5" strokeLinecap="round" />
  </svg>
);

const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = pop(f, fps, 0.05);
  const q = pop(f, fps, 0.7, 8);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 260, width: 820, ...display, fontSize: 64, color: C.muted, opacity: a}}>Pasta gigi bayi,</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 340, width: 820, ...display, fontSize: 100, color: C.ink, lineHeight: 1.02, transform: `scale(${a})`, transformOrigin: 'left'}}>
        HARUS <span style={{color: C.terra}}>TANPA FLUORIDE?</span>
      </div>
      <div style={{position: 'absolute', left: CX - 260, top: 700, transform: `rotate(${Math.sin(f / 5) * 4}deg) scale(${a})`}}><Tube w={520} label="??" /></div>
      <div style={{position: 'absolute', left: CX + 200, top: 620, ...display, fontSize: 200, color: C.terra, transform: `scale(${q}) rotate(12deg)`}}>?</div>
    </AbsoluteFill>
  );
};

const Why: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const rel = (s: number) => s - T.justru;
  const head = pop(f, fps, 0.05);
  const tube = pop(f, fps, 0.3);
  const shield = pop(f, fps, rel(T.cegah) - 0.1, 8);
  const strong = pop(f, fps, rel(T.kuat) - 0.1);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 250, width: 820, ...display, fontSize: 70, color: C.ink, lineHeight: 1.05, transform: `scale(${head})`, transformOrigin: 'left'}}>
        Justru <span style={{color: C.sageDeep}}>pakai fluoride</span>,<br />dari gigi pertama.
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 440, background: C.ink, color: '#fff', borderRadius: 22, padding: '6px 20px', ...body, fontSize: 30, opacity: head}}>AAP</div>
      <div style={{position: 'absolute', left: SAFE.left + 10, top: 620, transform: `scale(${tube})`}}><Tube w={420} /></div>
      <div style={{position: 'absolute', left: SAFE.left + 470, top: 560}}><Tooth w={340} shield={shield} /></div>
      {f >= fr(rel(T.cegah) - 0.1) && (
        <div style={{position: 'absolute', left: SAFE.left, top: 960, width: 820, display: 'flex', gap: 18, justifyContent: 'center'}}>
          <div style={{background: C.sageTint, border: `4px solid ${C.sage}`, borderRadius: 26, padding: '14px 26px', ...display, fontSize: 42, color: C.sageDeep, transform: `scale(${shield})`}}>cegah berlubang</div>
          {f >= fr(rel(T.kuat) - 0.1) && <div style={{background: C.sageTint, border: `4px solid ${C.sage}`, borderRadius: 26, padding: '14px 26px', ...display, fontSize: 42, color: C.sageDeep, transform: `scale(${strong})`}}>gigi lebih kuat</div>}
        </div>
      )}
    </AbsoluteFill>
  );
};

const Amount: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const rel = (s: number) => s - T.kunci;
  const r1 = pop(f, fps, rel(T.bawah) - 0.1);
  const r2 = pop(f, fps, rel(T.mulai2) - 0.1);
  const dab1 = interpolate(f, [fr(rel(T.beras) - 0.4), fr(rel(T.beras) + 0.2)], [0, 9], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const dab2 = interpolate(f, [fr(rel(T.kacang) - 0.3), fr(rel(T.kacang) + 0.3)], [0, 20], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const rows = [
    {r: r1, on: f >= fr(rel(T.bawah) - 0.1), age: 'Di bawah 3 tahun', amt: 'sebutir beras', dab: dab1},
    {r: r2, on: f >= fr(rel(T.mulai2) - 0.1), age: 'Mulai 3 tahun', amt: 'sebiji kacang polong', dab: dab2},
  ];
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 250, ...display, fontSize: 72, color: C.ink, opacity: ease(f, 0, 8)}}>Kuncinya di <span style={{color: C.terra}}>jumlah</span>:</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 380, width: 820, display: 'flex', flexDirection: 'column', gap: 30}}>
        {rows.map((r, i) => r.on && (
          <div key={i} style={{background: C.card, border: `5px solid ${C.line}`, borderRadius: 30, padding: '20px 26px', transform: `translateX(${(1 - r.r) * 120}px)`, opacity: Math.min(1, r.r * 1.4)}}>
            <div style={{...body, fontSize: 38, color: C.muted}}>{r.age}</div>
            <div style={{...display, fontSize: 64, color: C.ink}}>{r.amt}</div>
            <div style={{marginTop: 4}}><Brush dab={r.dab} s={1} /></div>
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

const Routine: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const rel = (s: number) => s - T.sikat;
  const items = [
    {at: T.sikat + 0.3, label: '2 kali sehari'},
    {at: T.tidur, label: 'Terakhir sebelum tidur'},
    {at: T.lembut, label: 'Sikat yang lembut'},
    {at: T.kumur, label: 'Nggak perlu kumur air'},
  ];
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 250, ...display, fontSize: 70, color: C.ink, opacity: ease(f, 0, 8)}}>Rutinnya:</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 360, width: 820, display: 'flex', flexDirection: 'column', gap: 18}}>
        {items.map((it, i) => {
          const on = f >= fr(rel(it.at) - 0.1);
          const s = pop(f, fps, rel(it.at) - 0.1, 9);
          return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 22, background: C.card, borderRadius: 24, padding: '16px 22px', border: `5px solid ${on ? C.sage : C.line}`, opacity: on ? 1 : 0.4}}>
              <div style={{width: 76, height: 76, borderRadius: 20, border: `5px solid ${on ? C.sage : C.line}`, background: on ? C.sage : C.card, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}>
                {on && <svg width="46" height="46" viewBox="0 0 40 40" style={{transform: `scale(${s})`}}><path d="M7 21 L16 30 L33 11" stroke="#fff" strokeWidth="7" fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>}
              </div>
              <div style={{...display, fontSize: 52, color: C.ink}}>{it.label}</div>
            </div>
          );
        })}
      </div>
      <div style={{position: 'absolute', left: CX - 90, top: 900, opacity: ease(f, 10, 20)}}><Img src="tunas-hore.svg" w={180} /></div>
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
      <div style={{position: 'absolute', left: SAFE.left, top: 620, width: 820, textAlign: 'center', ...display, fontSize: 74, color: C.ink, lineHeight: 1.08, transform: `scale(${jump})`}}>
        Contoh pasta gigi anak<br />berfluoride <span style={{color: C.terra}}>di keranjang kuning</span>
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 860, width: 820, textAlign: 'center', ...body, fontSize: 36, color: C.muted, opacity: ease(f, 8, 22)}}>(link afiliasi)</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 1000, width: 820, textAlign: 'center', fontFamily: 'Nunito', fontWeight: 700, fontSize: 28, color: C.muted, opacity: ease(f, 14, 28)}}>
        Sumber: American Academy of Pediatrics (healthychildren.org).<br />Konten edukasi umum. Untuk kondisi khusus, konsultasikan dengan dokter gigi anak.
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

export const PastaFluoride: React.FC = () => {
  const total = pastaDuration();
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <Fonts />
      <LivingBg />
      <Scene from={0} to={T.justru}><Hook /></Scene>
      <Scene from={T.justru} to={T.kunci}><Why /></Scene>
      <Scene from={T.kunci} to={T.sikat}><Amount /></Scene>
      <Scene from={T.sikat} to={T.contoh}><Routine /></Scene>
      <Scene from={T.contoh} to={T.end}><Cta /></Scene>
      <Progress total={total} />
      <Captions words={words} until={voiceEnd + 0.3} />
      <Audio src={staticFile('pasta-voice.mp3')} />
      <Sequence from={fr(voiceEnd + 0.35)}><Audio src={staticFile('sting.mp3')} volume={1} /></Sequence>
      <Audio loop src={staticFile('bed.mp3')} volume={(f) => interpolate(f, [0, 15, fr(voiceEnd) - 18, fr(voiceEnd + 0.3)], [0, 0.1, 0.1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />
    </AbsoluteFill>
  );
};
