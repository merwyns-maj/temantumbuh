// Madu, telur, kacang: kapan boleh. Voiced motion video (week 6, Test F video arm, feeding pair).
// Facts: AAP healthychildren.org (no benefit to delaying allergens; peanut never whole), CDPH infant botulism (no honey < 12 months).
// No formula, bottles or teats anywhere (PP 28/2024).
import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring} from 'remotion';
import {C, SAFE, CX, Fonts, display, body, wordsFrom, merge, at, Captions, LivingBg, Progress, Img, ease, Align, Word} from './kit';
import align from './data/alergi-align.json';

const FPS = 30;
const SPEED = 1.1; // alergi-voice.mp3 is the take sped up with ffmpeg atempo=1.1
const END_HOLD = 3.4;
const words: Word[] = merge(wordsFrom(align as Align).map((w) => ({...w, start: w.start / SPEED, end: w.end / SPEED})), [
  ['enam bulan', '6 bulan'],
  ['satu tahun', '1 tahun'],
]);
const voiceEnd = words[words.length - 1].end;
const iJadi = words.findIndex((w) => w.text.toLowerCase().startsWith('jadi'));
const T = {
  hook: 0,
  aap: at(words, 'jadi') - 0.1,
  dari: at(words, 'telur', iJadi) - 0.1,
  selai: at(words, 'kacangnya') - 0.1,
  madu: at(words, 'yang') - 0.1,
  stop: at(words, 'muncul') - 0.1,
  simpan: at(words, 'simpan') - 0.1,
  end: voiceEnd + END_HOLD,
};
export const alergiDuration = () => Math.ceil(T.end * FPS);
const fr = (s: number) => Math.round(s * FPS);
const usePop = (d = 0, damping = 10, stiffness = 170) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  return spring({frame: f - d, fps, config: {damping, stiffness}});
};

// ---------- props (drawn here, flat) ----------
const Egg: React.FC<{w: number; cracked?: boolean}> = ({w}) => (
  <svg width={w} height={w * 1.25} viewBox="0 0 100 125">
    <ellipse cx="50" cy="70" rx="42" ry="52" fill="#f3dcbc" stroke={C.ink} strokeWidth="5" />
    <ellipse cx="34" cy="48" rx="9" ry="14" fill="#fff" opacity=".9" />
  </svg>
);
const Peanut: React.FC<{w: number}> = ({w}) => (
  <svg width={w} height={w * 0.6} viewBox="0 0 100 60">
    <path d="M14 30 Q14 6 36 8 Q50 10 50 22 Q50 10 64 8 Q86 6 86 30 Q86 54 64 52 Q50 50 50 38 Q50 50 36 52 Q14 54 14 30Z" fill="#d9a874" stroke={C.ink} strokeWidth="4" />
    {[28, 40, 60, 72].map((x) => <circle key={x} cx={x} cy={30} r="2.6" fill="#b9844f" />)}
  </svg>
);
const Jar: React.FC<{w: number; label: string; fill: string; lid?: string}> = ({w, label, fill, lid = C.terra}) => (
  <svg width={w} height={w * 1.15} viewBox="0 0 100 115">
    <rect x="18" y="6" width="64" height="18" rx="6" fill={lid} />
    <rect x="12" y="22" width="76" height="88" rx="16" fill={fill} stroke={C.ink} strokeWidth="5" />
    <rect x="22" y="52" width="56" height="30" rx="8" fill="#fff" />
    <text x="50" y="73" textAnchor="middle" style={{...body, fontSize: 17}} fill={C.ink}>{label}</text>
  </svg>
);
const Spoon: React.FC<{w: number; dollop: string}> = ({w, dollop}) => (
  <svg width={w} height={w * 0.4} viewBox="0 0 200 80">
    <rect x="90" y="34" width="106" height="14" rx="7" fill="#c9b8a6" />
    <ellipse cx="54" cy="40" rx="50" ry="30" fill="#e3d6c6" stroke={C.ink} strokeWidth="4" />
    <ellipse cx="54" cy="36" rx="34" ry="16" fill={dollop} />
  </svg>
);
const Cross: React.FC<{size: number; p: number}> = ({size, p}) => (
  <svg width={size} height={size} viewBox="0 0 100 100" style={{position: 'absolute', left: 0, top: 0}}>
    <path d={`M12 12 L${12 + 76 * p} ${12 + 76 * p}`} stroke={C.terra} strokeWidth="14" strokeLinecap="round" />
    <path d={`M88 12 L${88 - 76 * p} ${12 + 76 * p}`} stroke={C.terra} strokeWidth="14" strokeLinecap="round" />
  </svg>
);
const Check: React.FC<{size: number; p: number}> = ({size, p}) => (
  <svg width={size} height={size} viewBox="0 0 100 100">
    <circle cx="50" cy="50" r={46 * p} fill={C.sage} />
    <path d="M28 52 L44 68 L74 36" stroke="#fff" strokeWidth="12" fill="none" strokeLinecap="round" strokeLinejoin="round" opacity={p} />
  </svg>
);
const Stamp: React.FC<{text: string; p: number; col?: string; rot?: number; size?: number}> = ({text, p, col = C.sageDeep, rot = -8, size = 92}) => (
  <div style={{...display, fontSize: size, color: '#fff', background: col, padding: '8px 32px', borderRadius: 28, display: 'inline-block',
    transform: `rotate(${rot}deg) scale(${p})`, boxShadow: '0 10px 0 rgba(74,63,53,.18)', whiteSpace: 'nowrap'}}>{text}</div>
);

// ---------- scenes ----------
const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const a = usePop(0), b = usePop(10), egg = usePop(4, 8), clock = usePop(14);
  const xs = ease(f, 18, 30);
  const stamp = usePop(36, 7, 220);
  const wob = Math.sin(f / 5) * 5;
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 270, width: 820}}>
        <div style={{...display, fontSize: 104, color: C.ink, lineHeight: 1.02, transform: `scale(${a})`, transformOrigin: 'left'}}>TELUR DITUNDA</div>
        <div style={{...display, fontSize: 84, color: C.ink, lineHeight: 1.1, opacity: b, transform: `translateY(${(1 - b) * 60}px)`}}>biar nggak alergi?</div>
      </div>
      <div style={{position: 'absolute', left: 150, top: 560, transform: `scale(${egg}) rotate(${wob}deg)`}}><Egg w={230} /></div>
      <div style={{position: 'absolute', left: 430, top: 620, transform: `scale(${clock})`}}>
        <div style={{position: 'relative', width: 200, height: 200}}>
          <svg width="200" height="200" viewBox="0 0 200 200">
            <rect x="20" y="30" width="160" height="150" rx="20" fill={C.card} stroke={C.ink} strokeWidth="7" />
            <rect x="20" y="30" width="160" height="44" rx="20" fill={C.terra} />
            <text x="100" y="140" textAnchor="middle" style={{...display, fontSize: 56}} fill={C.ink}>nanti</text>
          </svg>
          <div style={{position: 'absolute', left: 20, top: 20}}><Cross size={170} p={xs} /></div>
        </div>
      </div>
      <div style={{position: 'absolute', left: 110, top: 900}}><Stamp text="JUSTRU JANGAN!" p={stamp} col={C.terra} /></div>
      <div style={{position: 'absolute', left: 690, top: 600, transform: `translateY(${(1 - usePop(24)) * 300}px) rotate(${Math.sin(f / 6) * 6}deg)`}}>
        <Img src="tunas-kaget.svg" w={180} />
      </div>
    </AbsoluteFill>
  );
};

const Aap: React.FC = () => {
  const f = useCurrentFrame();
  const card = usePop(0, 12);
  const months = ['6', '7', '8', '9', '10', '11', '12'];
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 260, transform: `scale(${card})`, transformOrigin: 'left',
        background: C.ink, color: '#fff', ...body, fontSize: 40, padding: '14px 28px', borderRadius: 24}}>Dokter anak Amerika (AAP):</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 350, width: 820, ...display, fontSize: 70, color: C.ink, lineHeight: 1.1, opacity: ease(f, 6, 16)}}>
        Nunda makanan pemicu alergi<br /><span style={{color: C.terra}}>nggak ada manfaatnya.</span>
      </div>
      <div style={{position: 'absolute', left: 100, top: 760, width: 800, display: 'flex', gap: 14}}>
        {months.map((m, i) => {
          const s = usePop(20 + i * 4, 11);
          const crossed = ease(f, 50, 62);
          return (
            <div key={m} style={{position: 'relative', width: 100, height: 120, transform: `scale(${s * (i === 0 ? 1 + 0.12 * crossed : 1)})`, opacity: i === 0 ? 1 : 1 - 0.65 * crossed}}>
              <div style={{width: 100, height: 120, borderRadius: 18, background: i === 0 ? C.sageTint : C.card, border: `5px solid ${i === 0 && crossed > 0.5 ? C.sage : C.line}`, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center'}}>
                <div style={{...display, fontSize: 48, color: C.ink}}>{m}</div>
                <div style={{...body, fontSize: 20, color: C.muted}}>bln</div>
              </div>
              {i === 0 && <div style={{position: 'absolute', right: -24, top: -24}}><Check size={52} p={crossed} /></div>}
            </div>
          );
        })}
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 940, width: 820, ...body, fontSize: 44, color: C.sageDeep, opacity: ease(f, 70, 85)}}>
        Mulai aja dari awal MPASI.
      </div>
    </AbsoluteFill>
  );
};

const Dari: React.FC = () => {
  const f = useCurrentFrame();
  const chip = usePop(0, 12);
  const egg = usePop(6, 8), nut = usePop(12, 8);
  const days = ['S', 'S', 'R', 'K', 'J', 'S', 'M'];
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 260, transform: `translateX(${(1 - chip) * -600}px)`,
        background: C.sageTint, color: C.sageDeep, ...body, fontSize: 44, padding: '14px 30px', borderRadius: 40}}>DARI AWAL MPASI: 6 BULAN</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 360, ...display, fontSize: 80, color: C.ink, opacity: ease(f, 4, 14)}}>Telur & kacang boleh!</div>
      <div style={{position: 'absolute', left: 150, top: 500, transform: `scale(${egg}) rotate(${Math.sin(f / 7) * 5}deg)`}}><Egg w={200} /></div>
      <div style={{position: 'absolute', left: 430, top: 560, transform: `scale(${nut}) rotate(${Math.cos(f / 7) * 6}deg)`}}><Jar w={200} label="selai" fill="#d9a874" /></div>
      <div style={{position: 'absolute', left: 700, top: 520}}><Check size={150} p={usePop(26, 9)} /></div>
      <div style={{position: 'absolute', left: SAFE.left, top: 860, ...body, fontSize: 44, color: C.ink, opacity: ease(f, 40, 52)}}>Sedikit dulu, terus rutin:</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 940, display: 'flex', gap: 16}}>
        {days.map((d, i) => {
          const on = ease(f, 55 + i * 5, 62 + i * 5);
          return (
            <div key={i} style={{width: 92, height: 92, borderRadius: 46, background: on > 0.5 ? C.sun : C.card, border: `5px solid ${on > 0.5 ? C.sun : C.line}`,
              display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${0.85 + 0.15 * on})`, ...display, fontSize: 40, color: C.ink}}>{d}</div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

const Selai: React.FC = () => {
  const f = useCurrentFrame();
  const l = usePop(4, 10), r = usePop(26, 10);
  const xp = ease(f, 14, 26);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 270, width: 820, ...display, fontSize: 84, color: C.ink, lineHeight: 1.1, opacity: ease(f, 0, 10)}}>
        Kacang: <span style={{color: C.terra}}>jangan utuh</span>
      </div>
      <div style={{position: 'absolute', left: 120, top: 480, width: 320, height: 320, borderRadius: 40, background: C.card, border: `5px solid ${C.line}`, transform: `scale(${l})`}}>
        <div style={{position: 'absolute', left: 30, top: 70}}>
          <Peanut w={130} /><div style={{marginLeft: 120, marginTop: -40}}><Peanut w={120} /></div>
        </div>
        <div style={{position: 'absolute', left: 60, top: 60}}><Cross size={200} p={xp} /></div>
        <div style={{position: 'absolute', bottom: 18, width: '100%', textAlign: 'center', ...body, fontSize: 34, color: C.terra}}>bisa tersedak</div>
      </div>
      <div style={{position: 'absolute', left: 500, top: 480, width: 360, height: 320, borderRadius: 40, background: C.sageTint, border: `5px solid ${C.sage}`, transform: `scale(${r})`}}>
        <div style={{position: 'absolute', left: 50, top: 100, transform: `rotate(${Math.sin(f / 8) * 4}deg)`}}><Spoon w={260} dollop="#c98b5a" /></div>
        <div style={{position: 'absolute', right: 20, top: 18}}><Check size={80} p={r} /></div>
        <div style={{position: 'absolute', bottom: 18, width: '100%', textAlign: 'center', ...body, fontSize: 34, color: C.sageDeep}}>selai, dicampur makanan</div>
      </div>
    </AbsoluteFill>
  );
};

const Madu: React.FC = () => {
  const f = useCurrentFrame();
  const jar = usePop(4, 8);
  const ring = ease(f, 20, 90);
  const r = 150, circ = 2 * Math.PI * r;
  const mo = Math.min(12, Math.round(ring * 12));
  const lock = usePop(30, 7, 220);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 260, ...body, fontSize: 44, color: C.muted, opacity: ease(f, 0, 10)}}>Yang harus nunggu cuma satu:</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 320, ...display, fontSize: 120, color: C.terra, transform: `scale(${usePop(2, 8)})`, transformOrigin: 'left'}}>MADU</div>
      <svg style={{position: 'absolute', left: 120, top: 480}} width="360" height="360" viewBox="0 0 360 360">
        <circle cx="180" cy="180" r={r} fill="none" stroke={C.line} strokeWidth="26" />
        <circle cx="180" cy="180" r={r} fill="none" stroke={C.sun} strokeWidth="26" strokeLinecap="round" strokeDasharray={`${circ * ring} ${circ}`} transform="rotate(-90 180 180)" />
      </svg>
      <div style={{position: 'absolute', left: 205, top: 560, transform: `scale(${jar}) rotate(${Math.sin(f / 9) * 4}deg)`}}><Jar w={190} label="madu" fill={C.sun} lid={C.sageDeep} /></div>
      <div style={{position: 'absolute', left: 340, top: 520, transform: `scale(${lock})`}}>
        <svg width="90" height="100" viewBox="0 0 90 100"><path d="M22 44 V30 Q22 8 45 8 Q68 8 68 30 V44" stroke={C.ink} strokeWidth="10" fill="none" /><rect x="10" y="42" width="70" height="54" rx="12" fill={C.terra} /></svg>
      </div>
      <div style={{position: 'absolute', left: 520, top: 560}}>
        <div style={{...display, fontSize: 160, color: C.ink, lineHeight: 1}}>{mo}</div>
        <div style={{...display, fontSize: 56, color: C.ink}}>bulan dulu</div>
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 900, width: 820, ...body, fontSize: 40, color: C.ink, opacity: ease(f, 70, 85)}}>
        Dicampur ke makanan juga jangan.<br /><span style={{color: C.muted, fontSize: 34}}>Risikonya botulisme pada bayi.</span>
      </div>
    </AbsoluteFill>
  );
};

const Stop: React.FC = () => {
  const f = useCurrentFrame();
  const items = ['ruam', 'muntah', 'diare'];
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, top: 280, ...display, fontSize: 84, color: C.ink, opacity: ease(f, 0, 10)}}>Muncul reaksi?</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 420, display: 'flex', gap: 22}}>
        {items.map((t, i) => (
          <div key={t} style={{transform: `scale(${usePop(6 + i * 6, 9)})`, background: C.blush, color: C.terraDeep, ...body, fontSize: 46, padding: '16px 30px', borderRadius: 40}}>{t}</div>
        ))}
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 620}}><Stamp text="STOP, TANYA DOKTER" p={usePop(26, 7, 220)} col={C.terra} rot={-4} size={74} /></div>
      <div style={{position: 'absolute', left: 660, top: 820, transform: `scale(${usePop(30)})`}}><Img src="tunas-mikir.svg" w={170} /></div>
    </AbsoluteFill>
  );
};

const Cta: React.FC = () => {
  const f = useCurrentFrame();
  const jump = usePop(0, 6, 160);
  const pulse = 1 + Math.sin(f / 4) * 0.05;
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: CX - 140, top: 290 - Math.abs(Math.sin(f / 7)) * 40, transform: `scale(${jump})`}}><Img src="tunas-hore.svg" w={280} /></div>
      <div style={{position: 'absolute', left: SAFE.left, top: 660, width: 820, textAlign: 'center', ...display, fontSize: 124, color: C.terra, transform: `scale(${jump * pulse})`}}>SIMPAN YA!</div>
      <div style={{position: 'absolute', left: SAFE.left, top: 850, width: 820, textAlign: 'center', ...body, fontSize: 38, color: C.ink, opacity: ease(f, 8, 22)}}>
        Eksim berat atau pernah alergi makanan?<br />Tanya dokter anak dulu sebelum mulai.
      </div>
      <div style={{position: 'absolute', left: SAFE.left, top: 1080, width: 820, textAlign: 'center', fontFamily: 'Nunito', fontWeight: 700, fontSize: 28, color: C.muted, opacity: ease(f, 14, 28)}}>
        Sumber: AAP (healthychildren.org), California Dept. of Public Health (botulisme bayi).<br />Konten edukasi umum. Untuk kondisi khusus, konsultasikan dengan dokter anak.
      </div>
    </AbsoluteFill>
  );
};

const Scene: React.FC<{from: number; to: number; children: React.ReactNode}> = ({from, to, children}) => {
  const len = fr(to) - fr(from);
  return <Sequence from={fr(from)} durationInFrames={len}><IO len={len}>{children}</IO></Sequence>;
};
const IO: React.FC<{len: number; children: React.ReactNode}> = ({len, children}) => {
  const f = useCurrentFrame();
  const out = interpolate(f, [len - 6, len], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const inn = interpolate(f, [0, 6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{opacity: Math.min(out, inn), transform: `scale(${0.96 + 0.04 * inn + (1 - out) * 0.06})`}}>{children}</AbsoluteFill>;
};

export const AlergiMpasi: React.FC = () => {
  const total = alergiDuration();
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <Fonts />
      <LivingBg />
      <Scene from={T.hook} to={T.aap}><Hook /></Scene>
      <Scene from={T.aap} to={T.dari}><Aap /></Scene>
      <Scene from={T.dari} to={T.selai}><Dari /></Scene>
      <Scene from={T.selai} to={T.madu}><Selai /></Scene>
      <Scene from={T.madu} to={T.stop}><Madu /></Scene>
      <Scene from={T.stop} to={T.simpan}><Stop /></Scene>
      <Scene from={T.simpan} to={T.end}><Cta /></Scene>
      <Progress total={total} />
      <Captions words={words} until={voiceEnd + 0.3} />
      <Audio src={staticFile('alergi-voice.mp3')} />
      <Sequence from={fr(voiceEnd + 0.35)}><Audio src={staticFile('sting.mp3')} volume={1} /></Sequence>
      <Audio loop src={staticFile('bed.mp3')} volume={(f) => interpolate(f, [0, 15, fr(voiceEnd) - 18, fr(voiceEnd + 0.3)], [0, 0.1, 0.1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />
    </AbsoluteFill>
  );
};
