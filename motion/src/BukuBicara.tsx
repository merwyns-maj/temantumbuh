// Biar cepat ngomong: tiup peluit atau baca buku? 12.12 affiliate video #2 (board book in the yellow basket).
// Facts: ASHA evidence-based systematic review (McCauley, Strand et al. 2009): evidence for nonspeech oral motor exercises
// to improve speech is equivocal, exploratory. AAP healthychildren.org "How to share books with your baby": read from birth,
// sturdy board books, name and point to pictures, a few minutes at a time, mouthing books is normal. IDAI red flags: not
// pointing at 12 months, no meaningful word at 16 months.
import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring} from 'remotion';
import {C, SAFE, CX, Fonts, display, body, wordsFrom, at, Captions, LivingBg, Progress, Img, ease, Align, Word} from './kit';
import align from './data/buku-align.json';

const FPS = 30;
const SPEED = 1.1;
const END_HOLD = 3.4;
const words: Word[] = wordsFrom(align as Align).map((w) => ({...w, start: w.start / SPEED, end: w.end / SPEED}));
const voiceEnd = words[words.length - 1].end;
const T = {
  ternyata: at(words, 'ternyata') - 0.1,
  asha: at(words, 'asha'),
  beneran: at(words, 'beneran') - 0.25,
  ngobrol: at(words, 'ngobrol'),
  baca: at(words, 'baca'),
  tunjuk: at(words, 'tunjuk'),
  ini: at(words, 'ini'),
  cukup: at(words, 'cukup'),
  gigit: at(words, 'digigit'),
  kalau: at(words, 'kalau') - 0.1,
  enam: at(words, 'atau'),
  contoh: at(words, 'contoh') - 0.1,
  end: voiceEnd + END_HOLD,
};
export const bukuDuration = () => Math.ceil(T.end * FPS);
const fr = (s: number) => Math.round(s * FPS);
const pop = (f: number, fps: number, at0: number, damping = 10) => spring({frame: f - fr(at0), fps, config: {damping, stiffness: 190}});

const Tick: React.FC<{on: boolean; s: number}> = ({on, s}) => (
  <div style={{width: 76, height: 76, borderRadius: 20, border: `5px solid ${on ? C.sage : C.line}`, background: on ? C.sage : C.card,
    display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}>
    {on && <svg width="46" height="46" viewBox="0 0 40 40" style={{transform: `scale(${s})`}}><path d="M7 21 L16 30 L33 11" stroke="#fff" strokeWidth="7" fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>}
  </div>
);

const Basket: React.FC<{w: number}> = ({w}) => (
  <svg width={w} height={w * 0.8} viewBox="0 0 100 80">
    <path d="M30 26 Q50 2 70 26" stroke={C.ink} strokeWidth="6" fill="none" strokeLinecap="round" />
    <path d="M8 26 H92 L82 72 Q81 76 76 76 H24 Q19 76 18 72 Z" fill={C.sun} stroke="#c9952b" strokeWidth="5" strokeLinejoin="round" />
    <path d="M30 38 L34 66 M50 38 V66 M70 38 L66 66" stroke="#c9952b" strokeWidth="5" strokeLinecap="round" />
  </svg>
);

const Whistle: React.FC<{w: number; crossed: number}> = ({w, crossed}) => (
  <svg width={w} height={w * 0.7} viewBox="0 0 200 140">
    <rect x="18" y="52" width="92" height="34" rx="12" fill={'#9fc7e6'} stroke={C.ink} strokeWidth="6" />
    <circle cx="130" cy="78" r="44" fill={'#9fc7e6'} stroke={C.ink} strokeWidth="6" />
    <rect x="96" y="40" width="34" height="18" rx="5" fill={C.ink} />
    <circle cx="138" cy="78" r="12" fill={C.card} />
    <path d="M8 40 q10 -10 0 -20 M-2 62 q12 -2 6 -16" stroke={C.muted} strokeWidth="4" fill="none" strokeLinecap="round" opacity={1 - crossed} />
    <g opacity={crossed}>
      <path d={`M30 18 L${30 + 150 * crossed} ${18 + 110 * crossed}`} stroke={C.terra} strokeWidth="14" strokeLinecap="round" />
    </g>
  </svg>
);

// An open board book with a red ball; the bubble appears on "Ini bola".
const Book: React.FC<{open: number; bubble: number; chew: number}> = ({open, bubble, chew}) => (
  <svg width={520} height={360} viewBox="0 0 520 360">
    <g transform={`translate(260 200)`}>
      <rect x={-240} y={-130} width={480} height={250} rx={26} fill={C.terra} />
      <g transform={`scale(${0.2 + 0.8 * open} 1)`}>
        <rect x={-228} y={-120} width={226} height={230} rx={18} fill="#fffaf2" stroke={C.line} strokeWidth={5} />
        <rect x={2} y={-120} width={226} height={230} rx={18} fill="#fffaf2" stroke={C.line} strokeWidth={5} />
        <circle cx={-115} cy={0} r={62} fill="#e0604a" />
        <path d="M-170 -10 Q-115 30 -60 -10" stroke="#fff" strokeWidth={8} fill="none" />
        <text x={115} y={18} textAnchor="middle" style={{...display, fontSize: 54}} fill={C.ink}>bola</text>
      </g>
      <path d={`M${-226 + chew * 6} 106 q8 10 16 0 q8 10 16 0`} stroke={C.ink} strokeWidth={4} fill="none" opacity={chew} />
    </g>
    <g transform={`translate(390 50) scale(${bubble})`}>
      <rect x={-110} y={-40} width={220} height={78} rx={39} fill={C.sun} />
      <path d="M-40 34 L-60 64 L-10 36 Z" fill={C.sun} />
      <text y={14} textAnchor="middle" style={{...display, fontSize: 40}} fill={C.ink}>Ini bola!</text>
    </g>
  </svg>
);

const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = pop(f, fps, 0.05);
  const wob = Math.sin(f / 4) * 6;
  const q = pop(f, fps, 0.6, 8);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 250, width: 820, ...display, fontSize: 64, color: C.muted, opacity: a}}>Biar cepat ngomong,</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 330, width: 820, ...display, fontSize: 98, color: C.ink, lineHeight: 1.02, transform: `scale(${a})`, transformOrigin: 'left'}}>
        PERLU LATIHAN <span style={{color: C.terra}}>TIUP PELUIT?</span>
      </div>
      <div style={{position: 'absolute', left: CX - 230, top: 640, transform: `rotate(${wob}deg) scale(${a})`}}><Whistle w={460} crossed={0} /></div>
      <div style={{position: 'absolute', left: CX + 170, top: 600, ...display, fontSize: 200, color: C.terra, transform: `scale(${q}) rotate(12deg)`}}>?</div>
    </AbsoluteFill>
  );
};

const Evidence: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const rel = (s: number) => s - T.ternyata;
  const cross = ease(f, 4, 18);
  const card = pop(f, fps, rel(T.asha) - 0.6);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: CX - 210, top: 300}}><Whistle w={420} crossed={cross} /></div>
      <div style={{position: 'absolute', left: SAFE.left, top: 640, width: 820, background: C.card, borderRadius: 32, border: `5px solid ${C.line}`, padding: '30px 34px',
        transform: `translateY(${(1 - card) * 60}px)`, opacity: card}}>
        <div style={{...body, fontSize: 40, color: C.muted}}>Bukti latihan tiup-tiupan buat bantu bicara:</div>
        <div style={{...display, fontSize: 92, color: C.terra, lineHeight: 1.1}}>masih lemah</div>
        <div style={{display: 'inline-block', marginTop: 12, background: C.ink, color: '#fff', borderRadius: 22, padding: '6px 20px', ...body, fontSize: 30}}>ASHA, tinjauan bukti 2009</div>
      </div>
    </AbsoluteFill>
  );
};

const Helps: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const rel = (s: number) => s - T.beneran;
  const items = [
    {at: T.ngobrol, label: 'Ajak ngobrol'},
    {at: T.baca, label: 'Baca buku bareng'},
    {at: T.tunjuk, label: 'Tunjuk gambar, sebut namanya'},
  ];
  const open = ease(f, fr(rel(T.baca)) - 6, fr(rel(T.baca)) + 10);
  const bubble = pop(f, fps, rel(T.ini) - 0.1, 8);
  const chew = ease(f, fr(rel(T.gigit)) - 4, fr(rel(T.gigit)) + 6) * (0.6 + 0.4 * Math.abs(Math.sin(f / 3)));
  const cukup = pop(f, fps, rel(T.cukup) - 0.1);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 240, ...display, fontSize: 66, color: C.ink, opacity: ease(f, 0, 8)}}>Yang beneran bantu:</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 340, width: 820, display: 'flex', flexDirection: 'column', gap: 16}}>
        {items.map((it, i) => {
          const on = f >= fr(rel(it.at) - 0.1);
          const s = pop(f, fps, rel(it.at) - 0.1, 9);
          return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 22, background: C.card, borderRadius: 24, padding: '14px 22px',
              border: `5px solid ${on ? C.sage : C.line}`, opacity: on ? 1 : 0.4}}>
              <Tick on={on} s={s} />
              <div style={{...display, fontSize: 50, color: C.ink}}>{it.label}</div>
            </div>
          );
        })}
      </div>
      <div style={{position: 'absolute', left: CX - 260, top: 760, opacity: open, transform: 'scale(1.12)', transformOrigin: 'center top'}}><Book open={open} bubble={bubble} chew={chew} /></div>
      {f >= fr(rel(T.cukup) - 0.1) && (
        <div style={{position: 'absolute', left: SAFE.left, top: 1180, width: 820, display: 'flex', gap: 16, justifyContent: 'center', opacity: cukup}}>
          <div style={{background: C.sageTint, border: `4px solid ${C.sage}`, borderRadius: 24, padding: '10px 22px', ...body, fontSize: 34, color: C.sageDeep}}>beberapa menit cukup</div>
          {f >= fr(rel(T.gigit) - 0.1) && <div style={{background: C.sageTint, border: `4px solid ${C.sage}`, borderRadius: 24, padding: '10px 22px', ...body, fontSize: 34, color: C.sageDeep}}>digigit? wajar</div>}
        </div>
      )}
    </AbsoluteFill>
  );
};

const Flags: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const rel = (s: number) => s - T.kalau;
  const rows = [
    {at: T.kalau + 0.2, k: '12 bulan', v: 'belum nunjuk'},
    {at: T.enam, k: '16 bulan', v: 'belum ada 1 kata'},
  ];
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 280, display: 'flex', alignItems: 'center', gap: 24, opacity: ease(f, 0, 8)}}>
        <Img src="tunas-mikir.svg" w={150} />
        <div style={{...display, fontSize: 62, color: C.ink, lineHeight: 1.05}}>Cek ke dokter anak<br />kalau:</div>
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 520, width: 820, display: 'flex', flexDirection: 'column', gap: 20}}>
        {rows.map((r, i) => {
          const s = pop(f, fps, rel(r.at) - 0.1);
          if (f < fr(rel(r.at) - 0.1)) return null;
          return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 24, background: C.card, borderRadius: 28, padding: '22px 28px', border: `5px solid ${C.terra}`,
              transform: `translateX(${(1 - s) * 120}px)`, opacity: Math.min(1, s * 1.4)}}>
              <div style={{...display, fontSize: 56, color: C.terra, width: 260}}>{r.k}</div>
              <div style={{...display, fontSize: 52, color: C.ink}}>{r.v}</div>
            </div>
          );
        })}
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 860, ...body, fontSize: 32, color: C.muted, opacity: ease(f, 10, 20)}}>Patokan IDAI</div>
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
      <div style={{position: 'absolute', left: SAFE.left, top: 620, width: 820, textAlign: 'center', ...display, fontSize: 78, color: C.ink, lineHeight: 1.08, transform: `scale(${jump})`}}>
        Contoh buku tebalnya<br /><span style={{color: C.terra}}>di keranjang kuning</span>
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 860, width: 820, textAlign: 'center', ...body, fontSize: 36, color: C.muted, opacity: ease(f, 8, 22)}}>(link afiliasi)</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 1000, width: 820, textAlign: 'center', fontFamily: 'Nunito', fontWeight: 700, fontSize: 28, color: C.muted, opacity: ease(f, 14, 28)}}>
        Sumber: ASHA (McCauley dkk., 2009), AAP (healthychildren.org), IDAI.<br />Konten edukasi umum. Untuk kondisi khusus, konsultasikan dengan dokter anak.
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

export const BukuBicara: React.FC = () => {
  const total = bukuDuration();
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <Fonts />
      <LivingBg />
      <Scene from={0} to={T.ternyata}><Hook /></Scene>
      <Scene from={T.ternyata} to={T.beneran}><Evidence /></Scene>
      <Scene from={T.beneran} to={T.kalau}><Helps /></Scene>
      <Scene from={T.kalau} to={T.contoh}><Flags /></Scene>
      <Scene from={T.contoh} to={T.end}><Cta /></Scene>
      <Progress total={total} />
      <Captions words={words} until={voiceEnd + 0.3} />
      <Audio src={staticFile('buku-voice.mp3')} />
      <Sequence from={fr(voiceEnd + 0.35)}><Audio src={staticFile('sting.mp3')} volume={1} /></Sequence>
      <Audio loop src={staticFile('bed.mp3')} volume={(f) => interpolate(f, [0, 15, fr(voiceEnd) - 18, fr(voiceEnd + 0.3)], [0, 0.1, 0.1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />
    </AbsoluteFill>
  );
};
