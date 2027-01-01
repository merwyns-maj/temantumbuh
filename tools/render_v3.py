"""Render a design-v3 post spec to 1080x1440 PNGs (desain-v3 skill).

Usage: python tools/render_v3.py posts/<slug>.json [out_dir]

Colours come from design/tokens.json (light theme), fonts from fonts/. Each slide is
built as HTML from the spec and screenshotted with Playwright, so nothing is hand-drawn.

Spec: "design": "v3", "slides": [...] with these types:
  cover_v3  {ground, question, big, big_unit, lines[], accent (index into lines), art, pill?, series_no}
  ruler     {title, accent, from, to, unit, bands:[{from,to,label,sub,tone}], pins:[{at,label,sub}], note, source}  5 bands use a compact row
  bars      {title, min, max, bars:[{age,label,value,tone}], limit?:{value,label}, note?, source?}
  split     {title, left:{label,items[]}, right:{label,items[]}, note?}
  close_v3  {next, question, source, pill, disclaimer: true}
  game      {level, title, say, trains?, art_path, art_h?, ground?}  play it on the slide; Tunas says the exact line
  sheet     {title, how, art_path, art_h?}      white page that also works as a screenshot or print
  chat      {title, bubbles:[{who: kamu|anak, text, tag?}], note?}
  asks      {title, rows:[{age, how, say, tone, art_path?}], note?, source?}
  panels    {title, rows:[{art_path, head, verdict, tone, line}], note?, source?}  picture + verdict per row (boleh / hindari)
  close_v3 also takes answers:{label, art_path} (game answers above the next-post line)
Grounds: malam | sun | blush | krem.  Tones: sage | terra | sun | sky.
Text never goes in the bottom 120 px; the brand line sits just above it.
"""
import html, json, os, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TOK = {t['name']: t['value']['light'] for t in json.load(open(ROOT / 'design/tokens.json'))['color']['tokens']}


def tok(name):
    v = TOK[name]
    while v.startswith('{'):
        v = TOK[v.strip('{}')]
    return v


GROUNDS = {  # ground, main ink, accent ink, card
    'malam': (tok('night'), tok('surface-100'), tok('sun'), tok('surface-100')),
    'sun': ('#f7d37a', tok('ink'), tok('terra-ink'), tok('surface-card')),
    'blush': (tok('blush'), tok('ink'), tok('terra-ink'), tok('surface-card')),
    'krem': (tok('surface-100'), tok('ink'), tok('terra-deep'), tok('surface-card')),
}
TONES = {'sage': (tok('sage'), tok('sage-ink')), 'terra': (tok('terra'), tok('terra-ink')),
         'sun': (tok('sun'), tok('seri-mpasi-ink')), 'sky': ('#9cc3e6', '#2f5677')}
E = html.escape

CSS = f"""
@font-face{{font-family:Fredoka;src:url({(ROOT/'fonts/fredoka-latin-600-normal.woff').as_uri()})}}
@font-face{{font-family:Nunito;font-weight:700;src:url({(ROOT/'fonts/nunito-latin-700-normal.woff').as_uri()})}}
@font-face{{font-family:Nunito;font-weight:800;src:url({(ROOT/'fonts/nunito-latin-800-normal.woff').as_uri()})}}
*{{box-sizing:border-box;margin:0}} body{{margin:0}}
.s{{width:1080px;height:1440px;position:relative;overflow:hidden;font-family:Nunito}}
.brand{{position:absolute;left:72px;bottom:58px;font:800 30px Nunito;display:flex;gap:12px;align-items:center}}
.brand img{{height:58px}}
.no{{position:absolute;right:72px;bottom:72px;font:800 26px Nunito;opacity:.75}}
.pg{{position:absolute;right:72px;top:96px;font:800 26px Nunito;color:{tok('ink-muted')}}}
h2{{font:600 72px/1.1 Fredoka;color:{tok('ink')}}} h2 em{{font-style:normal;color:{tok('terra-deep')}}}
.note{{background:{tok('sage-tint')};color:{tok('sage-ink')};border-radius:32px;padding:28px 36px;font:700 36px/1.35 Nunito}}
.src{{font:700 24px/1.35 Nunito;color:{tok('ink-muted')}}}
"""


def brand(dark=False):
    logo = ROOT / ('design/svg/tt-primary-dark.svg' if dark else 'design/svg/tt-primary.svg')
    ink = '#FBF4EA' if dark else tok('ink')
    return f'<div class="brand" style="color:{ink}"><img src="{logo.as_uri()}"><span>TemanTumbuh</span></div>'


def cover(sl):
    g, ink, acc, card = GROUNDS[sl.get('ground', 'malam')]
    lines = ''.join(f'<div style="color:{acc if i == sl.get("accent") else ink}">{E(l)}</div>' for i, l in enumerate(sl['lines']))
    art = ((ROOT / sl['art_path']) if sl.get('art_path') else (ROOT / 'design/svg/food' / f"{sl['art']}.svg")).as_uri()
    imgcss = 'width:100%;height:100%;object-fit:cover' if sl.get('art_path') else 'max-width:96%;max-height:92%'
    chip = f'<div style="position:absolute;left:72px;top:96px;border:3px solid {acc};color:{acc};font:800 28px Nunito;padding:8px 22px;border-radius:30px;letter-spacing:1px">{E(sl["chip"])}</div>' if sl.get('chip') else ''
    q = f'<div style="position:absolute;left:72px;right:72px;top:110px;font:600 58px/1.15 Fredoka;color:{acc}">{E(sl["question"])}</div>' if sl.get('question') else ''
    sub = f'<div style="position:absolute;left:72px;right:72px;top:{sl.get("sub_top", 700)}px;font:600 56px Fredoka;color:{acc}">{E(sl["sub"])}</div>' if sl.get('sub') else ''
    pill = f'<div style="position:absolute;right:200px;top:800px;background:{tok("terra-deep")};color:#fff;font:800 32px Nunito;padding:14px 28px;border-radius:40px;transform:rotate(3deg)">{E(sl["pill"])}</div>' if sl.get('pill') else ''
    if sl.get('qfirst'):
        qlines = ''.join(f'<div style="color:{acc if i == sl.get("accent") else ink}">{E(l)}</div>' for i, l in enumerate(sl['lines']))
        bigblk = (f'<div style="font:600 {sl.get("big_size", 200)}px/1 Fredoka;letter-spacing:-4px;margin-top:18px;color:{acc}">{E(sl["big"])}<span style="font-size:80px;letter-spacing:0;color:{ink}"> {E(sl.get("big_unit",""))}</span></div>') if sl.get('big') else ''
        return f"""<div class="s" style="background:{g};color:{ink}">
{chip}<div style="position:absolute;right:72px;top:104px;font:800 28px Nunito;opacity:.8">{E(sl.get('series_no',''))}</div>
<div style="position:absolute;left:72px;right:72px;top:170px">
<div style="font:600 {sl.get('q_size', 96)}px/1.05 Fredoka">{qlines}</div>{bigblk}
<div style="font:600 52px Fredoka;color:{acc};margin-top:18px">{E(sl.get('sub',''))}</div></div>
<div style="position:absolute;left:72px;right:190px;top:{sl.get('art_top', 820)}px;bottom:150px;background:{card};border-radius:48px;display:flex;align-items:center;justify-content:center;overflow:hidden"><img src="{art}" style="{imgcss}"></div>
{brand(dark=sl.get('ground','malam') == 'malam')}</div>"""
    return f"""<div class="s" style="background:{g};color:{ink}">
{chip}{q}<div style="position:absolute;right:72px;top:104px;font:800 28px Nunito;opacity:.8">{E(sl.get('series_no',''))}</div>
<div style="position:absolute;left:60px;top:{sl.get('big_top', 170)}px;font:600 260px/1 Fredoka;letter-spacing:-6px">{E(sl['big'])}<span style="font-size:110px;letter-spacing:0;color:{acc}"> {E(sl.get('big_unit',''))}</span></div>
<div style="position:absolute;left:72px;top:{sl.get('lines_top', 440)}px;font:600 104px/1.02 Fredoka">{lines}</div>{sub}
<div style="position:absolute;left:72px;right:190px;top:820px;height:450px;background:{card};border-radius:48px;display:flex;align-items:center;justify-content:center;overflow:hidden"><img src="{art}" style="{imgcss}"></div>
{pill}{brand(dark=sl.get('ground','malam') == 'malam')}</div>"""


def ruler(sl, n, total):
    W, L = 936, 72
    span = sl['to'] - sl['from']
    x = lambda v: (v - sl['from']) / span * W
    bands = ''
    five = len(sl["bands"]) >= 5
    row = 190 if len(sl["bands"]) <= 3 else 126 if five else 172   # more bands: tighter rows so ticks and source still fit
    for i, b in enumerate(sl['bands']):
        fill, ink = TONES[b.get('tone', 'sage')]
        y = 330 + i * row
        tx = min(L + x(b["from"]), 1080 - 72 - 560)
        if five:  # label and range on one line above a slimmer bar
            bands += (f'<div style="position:absolute;left:{L + x(b["from"])}px;width:{max(x(b["to"]) - x(b["from"]), 70)}px;top:{y + 56}px;height:42px;background:{fill};border-radius:18px"></div>'
                      f'<div style="position:absolute;left:{tx}px;top:{y}px;white-space:nowrap;font:800 36px/1.3 Nunito;color:{ink}">{E(b["label"])} <span style="font:600 42px Fredoka;color:{tok("ink")}">{E(b["sub"])}</span></div>')
            continue
        bands += (f'<div style="position:absolute;left:{L + x(b["from"])}px;width:{max(x(b["to"]) - x(b["from"]), 70)}px;top:{y + row - 70}px;height:56px;background:{fill};border-radius:22px"></div>'
                  f'<div style="position:absolute;left:{tx}px;top:{y}px;width:{1080 - 72 - tx}px;font:800 36px/1.2 Nunito;color:{ink}">{E(b["label"])}'
                  f'<div style="font:600 46px Fredoka;color:{tok("ink")}">{E(b["sub"])}</div></div>')
    axis_y = 330 + len(sl['bands']) * row + 30
    ticks = ''.join(f'<div style="position:absolute;left:{L + x(v) - 3}px;top:{axis_y - 14}px;width:6px;height:40px;background:{tok("ink")};border-radius:3px"></div>'
                    f'<div style="position:absolute;left:{L + x(v)}px;top:{axis_y + 34}px;transform:translateX(-50%);font:600 40px Fredoka;color:{tok("ink")}">{v}</div>'
                    for v in sl.get('ticks', []))
    pins = ''.join(f'<div style="position:absolute;left:{L + x(p["at"]) - 2}px;top:{axis_y + 76}px;width:4px;height:{36 + k * 130}px;background:{tok("terra-deep")}"></div>'
                   f'<div style="position:absolute;left:{L + x(p["at"])}px;top:{axis_y + 110 + k * 130}px;transform:translateX(-{50 if 0.15 < x(p["at"])/W < 0.7 else (8 if x(p["at"])/W <= 0.15 else 100)}%);background:{tok("surface-card")};border:4px solid {tok("ink")};border-radius:28px;padding:14px 22px;font:800 30px/1.25 Nunito;text-align:center;white-space:nowrap">'
                   f'<span style="font:600 44px Fredoka;color:{tok("terra-deep")}">{E(p["label"])}</span><br>{E(p["sub"])}</div>' for k, p in enumerate(sl.get('pins', [])))
    note = f'<div class="note" style="position:absolute;left:72px;right:72px;top:{axis_y + 140}px">{E(sl["note"])}</div>' if sl.get('note') and not sl.get('pins') else ''
    title = E(sl['title']).replace(E(sl.get('accent', '\0')), f'<em>{E(sl.get("accent", ""))}</em>')
    return f"""<div class="s" style="background:{tok('surface-100')}">
<div class="pg">{n}/{total}</div>
<h2 style="position:absolute;left:72px;right:140px;top:110px">{title}</h2>
<div style="position:absolute;left:{L}px;width:{W}px;top:{axis_y}px;height:12px;background:{tok('line')};border-radius:6px"></div>
<div style="position:absolute;left:72px;top:{axis_y + 84}px;font:700 26px Nunito;color:{tok('ink-muted')}">{E(sl['unit'])}</div>
{bands}{ticks}{pins}{note}
<div class="src" style="position:absolute;left:72px;right:72px;top:{1252 if note else 1190}px">{E(sl.get('source',''))}</div>
{brand()}</div>"""


def split(sl, n, total):
    def col(side, bg, ink, icon):
        items = ''.join(f'<li style="margin:0 0 22px 0">{E(i)}</li>' for i in side['items'])
        return (f'<div style="flex:1;background:{bg};border-radius:36px;padding:34px 30px">'
                f'<div style="font:600 46px Fredoka;color:{ink};margin-bottom:22px">{icon} {E(side["label"])}</div>'
                f'<ul style="padding-left:30px;font:700 34px/1.3 Nunito;color:{tok("ink")}">{items}</ul></div>')
    note = f'<div class="note" style="position:absolute;left:72px;right:72px;top:1130px">{E(sl["note"])}</div>' if sl.get('note') else ''
    return f"""<div class="s" style="background:{tok('surface-100')}">
<div class="pg">{n}/{total}</div>
<h2 style="position:absolute;left:72px;right:140px;top:110px">{E(sl['title'])}</h2>
<div style="position:absolute;left:72px;right:72px;top:300px;display:flex;gap:28px">
{col(sl['left'], tok('sage-tint'), tok('sage-ink'), '✓')}{col(sl['right'], *((TONES['sky'][0], tok('ink'), '→') if sl['right'].get('kind') == 'tips' else (tok('blush'), tok('terra-ink'), '!')))}</div>
{note}{brand()}</div>"""


def close(sl, n, total):
    disc = 'Konten edukasi umum. Untuk kondisi khusus, konsultasikan dengan dokter anak.' if sl.get('disclaimer') else ''
    mascot = (ROOT / 'design/svg/tt-avatar.svg').as_uri()
    if sl.get('answers') or sl.get('ask'):
        a = sl.get('answers')
        top = (f'<div style="position:absolute;left:72px;top:90px;font:600 60px Fredoka">{E(a["label"])}</div>'
               f'<img src="{(ROOT / a["art_path"]).as_uri()}" style="position:absolute;left:72px;width:936px;top:180px;border-radius:36px">') if a else (
               f'<img src="{mascot}" style="position:absolute;left:72px;top:90px;height:130px">'
               f'<div style="position:absolute;left:72px;right:180px;top:250px;font:600 84px/1.1 Fredoka">{E(sl["ask"])}</div>')
        return f"""<div class="s" style="background:{tok('night')};color:{tok('surface-100')}">
<div class="pg" style="color:{tok('dot-inactive')}">{n}/{total}</div>{top}
<div style="position:absolute;left:72px;top:590px;background:{tok('terra-deep')};color:#fff;font:800 44px Nunito;padding:24px 46px;border-radius:50px">{E(sl['pill'])}</div>
<div style="position:absolute;left:72px;right:180px;top:740px;border-top:4px dashed {tok('dot-inactive')};padding-top:36px">
<div style="font:800 32px Nunito;color:{tok('sun')};letter-spacing:2px">{E(sl.get('when', 'SERI BERIKUTNYA'))}</div>
<div style="font:600 66px/1.1 Fredoka;margin-top:14px">{E(sl['next'])}</div></div>
<div style="position:absolute;left:72px;right:180px;top:1080px;font:700 26px/1.4 Nunito;color:{tok('dot-inactive')}">{E(sl['source'])}<br>{disc}</div>
{brand(dark=True)}</div>"""
    return f"""<div class="s" style="background:{tok('night')};color:{tok('surface-100')}">
<div class="pg" style="color:{tok('dot-inactive')}">{n}/{total}</div>
<img src="{mascot}" style="position:absolute;left:72px;top:120px;height:130px">
<div style="position:absolute;left:72px;top:300px;background:{tok('terra-deep')};color:#fff;font:800 44px Nunito;padding:26px 48px;border-radius:50px">{E(sl['pill'])}</div>
<div style="position:absolute;left:72px;right:72px;top:500px;border-top:4px dashed {tok('dot-inactive')};padding-top:50px">
<div style="font:800 32px Nunito;color:{tok('sun')};letter-spacing:2px">{E(sl.get('when', 'SERI BERIKUTNYA'))}</div>
<div style="font:600 80px/1.1 Fredoka;margin-top:20px">{E(sl['next'])}</div></div>
<div style="position:absolute;left:72px;right:72px;top:1010px;font:700 26px/1.4 Nunito;color:{tok('dot-inactive')}">{E(sl['source'])}<br>{disc}</div>
{brand(dark=True)}</div>"""


def cards(sl, n, total):
    items = ''
    for c in sl['cards']:
        tone_bg, tone_ink = {'sage': (tok('sage-tint'), tok('sage-ink')), 'terra': (tok('blush'), tok('terra-ink')), 'sun': ('#fbeac0', tok('seri-mpasi-ink'))}[c.get('tone', 'sage')]
        if c.get('dot'):  # a coloured circle (e.g. the BPOM medicine marks) beside the text
            items += (f'<div style="background:{tone_bg};border-radius:32px;padding:30px;display:flex;gap:30px;align-items:center">'
                      f'<div style="flex:0 0 150px;height:150px;border-radius:75px;background:{c["dot"]};border:8px solid #1d1d1d;font:800 100px/134px Nunito;color:#1d1d1d;text-align:center">{E(c.get("dot_text", ""))}</div>'
                      f'<div><div style="font:600 54px/1.1 Fredoka;color:{tone_ink}">{E(c["head"])}</div><div style="font:700 34px/1.3 Nunito;color:{tok("ink")};margin-top:8px">{E(c["line"])}</div></div></div>')
            continue
        pad, hs = (22, 52) if sl.get('compact') else (30, 64)
        items += (f'<div style="background:{tone_bg};border-radius:32px;padding:{pad}px 30px;display:flex;flex-direction:column;gap:10px">'
                  f'<div style="font:600 {hs}px Fredoka;color:{tone_ink};line-height:1">{E((c.get("icon", "") + " " + c["head"]).strip())}</div>'
                  f'<div style="font:700 34px/1.3 Nunito;color:{tok("ink")}">{E(c["line"])}</div></div>')
    cols = sl.get('cols', 2)
    note = f'<div class="note" style="position:absolute;left:72px;right:72px;top:{sl.get("note_top",1050)}px">{E(sl["note"])}</div>' if sl.get('note') else ''
    src = f'<div class="src" style="position:absolute;left:72px;right:72px;top:1240px">{E(sl["source"])}</div>' if sl.get('source') else ''
    return f"""<div class="s" style="background:{tok('surface-100')}">
<div class="pg">{n}/{total}</div>
<h2 style="position:absolute;left:72px;right:140px;top:110px">{E(sl['title'])}</h2>
<div style="position:absolute;left:72px;right:72px;top:{sl.get('top', 330)}px;display:grid;grid-template-columns:repeat({cols},1fr);gap:24px">{items}</div>
{note}{src}{brand()}</div>"""


def steps(sl, n, total):
    rows = ''
    for i, st in enumerate(sl['steps'], 1):
        col = [tok('terra-deep'), tok('sage-ink'), tok('night'), tok('terra')][(i - 1) % 4]
        if st.get('art_path'):  # a small picture per step instead of a number
            rows += (f'<div style="display:flex;gap:30px;align-items:center;margin-bottom:22px">'
                     f'<img src="{(ROOT / st["art_path"]).as_uri()}" style="flex:0 0 164px;width:164px;height:164px;border-radius:82px">'
                     f'<div><div style="font:600 52px/1.1 Fredoka;color:{tok("ink")}">{E(st["head"])}</div>'
                     f'<div style="font:700 34px/1.3 Nunito;color:{tok("ink-muted")};margin-top:4px">{E(st["line"])}</div></div></div>')
            continue
        rows += (f'<div style="display:flex;gap:28px;align-items:flex-start;margin-bottom:30px">'
                 f'<div style="flex:0 0 96px;height:96px;border-radius:48px;background:{col};color:#fff;font:600 56px/96px Fredoka;text-align:center">{i}</div>'
                 f'<div><div style="font:600 54px/1.1 Fredoka;color:{tok("ink")}">{E(st["head"])}</div>'
                 f'<div style="font:700 34px/1.3 Nunito;color:{tok("ink-muted")};margin-top:6px">{E(st["line"])}</div></div></div>')
    note = f'<div class="note" style="position:absolute;left:72px;right:{sl.get("right", 72)}px;top:1110px">{E(sl["note"])}</div>' if sl.get('note') else ''
    return f"""<div class="s" style="background:{tok('surface-100')}">
<div class="pg">{n}/{total}</div>
<h2 style="position:absolute;left:72px;right:140px;top:110px">{E(sl['title'])}</h2>
<div style="position:absolute;left:72px;right:{sl.get("right", 72)}px;top:320px">{rows}</div>
{note}{brand()}</div>"""


def bars(sl, n, total):
    lo, hi = sl['min'], sl['max']
    H = 560
    cols = ''
    for b in sl['bars']:
        h = (b['value'] - lo) / (hi - lo) * H
        cols += (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:{H + 120}px">'
                 f'<div style="font:600 44px Fredoka;color:{tok("terra-deep")};margin-bottom:10px">{E(b["label"])}</div>'
                 f'<div style="width:100%;height:{h}px;background:{TONES[b.get("tone", "sage")][0]};border-radius:24px 24px 8px 8px"></div>'
                 f'<div style="font:600 40px/1.1 Fredoka;color:{tok("ink")};margin-top:14px;height:96px;text-align:center">{E(b["age"])}</div></div>')
    note = f'<div class="note" style="position:absolute;left:72px;right:{sl.get("right", 72)}px;top:1070px">{E(sl["note"])}</div>' if sl.get('note') else ''
    lim = ''
    if sl.get('limit'):  # dashed line across the bars at a safe limit
        y = 330 + 120 + H - 110 - (sl['limit']['value'] - lo) / (hi - lo) * H
        lim = (f'<div style="position:absolute;left:60px;right:{sl.get("right", 72) - 12}px;top:{y - 3}px;border-top:6px dashed {tok("terra-deep")}"></div>'
               f'<div style="position:absolute;left:60px;top:{y - 62}px;background:{tok("terra-deep")};color:#fff;font:800 30px Nunito;padding:6px 20px;border-radius:24px">{E(sl["limit"]["label"])}</div>')
    return f"""<div class="s" style="background:{tok('surface-100')}">
<div class="pg">{n}/{total}</div>
<h2 style="position:absolute;left:72px;right:140px;top:110px">{E(sl['title'])}</h2>
<div style="position:absolute;left:72px;right:{sl.get("right", 72)}px;top:330px;display:flex;gap:22px;align-items:flex-end">{cols}</div>
{lim}{note}<div class="src" style="position:absolute;left:72px;right:{sl.get("right", 72)}px;top:1240px">{E(sl.get('source',''))}</div>
{brand()}</div>"""


def artslide(sl, n, total):
    art = ((ROOT / sl['art_path']) if sl.get('art_path') else (ROOT / 'design/svg/food' / f"{sl['art']}.svg")).as_uri()
    note = f'<div class="note" style="position:absolute;left:72px;right:{sl.get("note_right", 72)}px;top:{sl.get("note_top", 940)}px">{E(sl["note"])}</div>' if sl.get('note') else ''
    src = f'<div class="src" style="position:absolute;left:72px;right:72px;top:1240px">{E(sl["source"])}</div>' if sl.get('source') else ''
    labels = ''.join(f'<div style="position:absolute;left:{60 + k * 480}px;width:480px;top:{sl.get("labels_top", 860)}px;text-align:center;font:600 46px Fredoka;color:{tok("terra-deep")}">{E(t)}</div>' for k, t in enumerate(sl.get('labels', [])))
    return f"""<div class="s" style="background:{tok('surface-100')}">
<div class="pg">{n}/{total}</div>
<h2 style="position:absolute;left:72px;right:140px;top:110px">{E(sl['title'])}</h2>
<img src="{art}" style="position:absolute;left:60px;width:960px;top:320px">{labels}
{note}{src}{brand()}</div>"""


def tunas_say(text, top, mood='halo', label='BILANG GINI'):
    img = (ROOT / f'design/svg/tunas/tunas-{mood}.svg').as_uri()
    return (f'<div style="position:absolute;left:72px;right:190px;top:{top}px;display:flex;gap:22px;align-items:center">'
            f'<img src="{img}" style="height:170px;flex:0 0 auto">'
            f'<div style="flex:1;background:{tok("surface-card")};border:4px solid {tok("ink")};border-radius:34px;padding:20px 28px">'
            f'<div style="font:800 26px Nunito;color:{tok("terra-deep")};letter-spacing:1px">{E(label)}</div>'
            f'<div style="font:600 44px/1.15 Fredoka;color:{tok("ink")}">{E(text)}</div></div></div>')


def game(sl, n, total):
    g = GROUNDS[sl.get('ground', 'krem')][0]
    trains = f'<div class="src" style="position:absolute;left:72px;right:190px;top:1258px;font-size:28px;color:{tok("ink")}">{E(sl["trains"])}</div>' if sl.get('trains') else ''
    return f"""<div class="s" style="background:{g}">
<div class="pg" style="color:{tok('ink')}">{n}/{total}</div>
<div style="position:absolute;left:72px;top:84px;background:{tok('night')};color:#fff;font:800 32px Nunito;padding:12px 28px;border-radius:34px">{E(sl['level'])}</div>
<h2 style="position:absolute;left:72px;right:72px;top:166px">{E(sl['title'])}</h2>
<div style="position:absolute;left:72px;right:190px;top:{sl.get('art_top', 335)}px;height:{sl.get('art_h', 720)}px;background:{tok('surface-card')};border-radius:48px;overflow:hidden"><img src="{(ROOT / sl['art_path']).as_uri()}" style="width:100%;height:100%;object-fit:contain"></div>
{tunas_say(sl['say'], sl.get('say_top', 1072), sl.get('mood', 'halo'))}{trains}{brand()}</div>"""


def worksheet(sl, n, total):
    return f"""<div class="s" style="background:#fff">
<div class="pg">{n}/{total}</div>
<h2 style="position:absolute;left:72px;right:140px;top:84px">{E(sl['title'])}</h2>
<div style="position:absolute;left:72px;right:140px;top:172px;font:700 34px Nunito;color:{tok('ink-muted')}">{E(sl['how'])}</div>
<img src="{(ROOT / sl['art_path']).as_uri()}" style="position:absolute;left:72px;top:240px;height:{sl.get('art_h', 1060)}px">
{brand()}</div>"""


def chat(sl, n, total):
    out = ''
    for b in sl['bubbles']:
        me = b['who'] == 'kamu'
        tag = f'<div style="font:800 28px Nunito;color:{tok("terra-deep")};margin-bottom:6px">{E(b["tag"])}</div>' if b.get('tag') else ''
        out += (f'<div style="align-self:{"flex-start" if me else "flex-end"};max-width:760px">{tag}'
                f'<div style="background:{tok("surface-card") if me else tok("sun")};border:4px solid {tok("ink")};border-radius:36px;padding:22px 32px;font:600 46px/1.2 Fredoka;color:{tok("ink")}">{E(b["text"])}</div></div>')
    note = f'<div class="note" style="position:absolute;left:72px;right:72px;top:1130px">{E(sl["note"])}</div>' if sl.get('note') else ''
    return f"""<div class="s" style="background:{tok('surface-100')}">
<div class="pg">{n}/{total}</div>
<h2 style="position:absolute;left:72px;right:140px;top:110px">{E(sl['title'])}</h2>
<div style="position:absolute;left:72px;right:190px;top:310px;display:flex;flex-direction:column;gap:26px">{out}</div>
{note}{brand()}</div>"""


def asks(sl, n, total):
    rows = ''
    for r in sl['rows']:
        fill, ink = TONES[r.get('tone', 'sage')]
        pic = f'<img src="{(ROOT / r["art_path"]).as_uri()}" style="margin-left:auto;align-self:center;width:180px;height:180px;flex:0 0 auto">' if r.get('art_path') else ''
        rows += (f'<div style="display:flex;min-height:220px;border-radius:36px;overflow:hidden;background:{tok("surface-card")}">'
                 f'<div style="flex:0 0 150px;background:{fill};display:flex;flex-direction:column;align-items:center;justify-content:center;color:{tok("ink")}">'
                 f'<div style="font:600 100px/1 Fredoka">{E(r["age"])}</div><div style="font:800 32px Nunito">tahun</div></div>'
                 f'<div style="padding:26px 8px 26px 28px;align-self:center"><div style="font:800 34px Nunito;color:{ink}">{E(r["how"])}</div>'
                 f'<div style="font:600 {46 if r.get("art_path") else 56}px/1.15 Fredoka;color:{tok("ink")};margin-top:8px">{E(r["say"])}</div></div>{pic}</div>')
    note = f'<div class="note" style="position:absolute;left:72px;right:72px;top:{sl.get("note_top", 1070)}px">{E(sl["note"])}</div>' if sl.get('note') else ''
    return f"""<div class="s" style="background:{tok('surface-100')}">
<div class="pg">{n}/{total}</div>
<h2 style="position:absolute;left:72px;right:140px;top:110px">{E(sl['title'])}</h2>
<div style="position:absolute;left:72px;right:180px;top:310px;display:flex;flex-direction:column;gap:26px">{rows}</div>
{note}<div class="src" style="position:absolute;left:72px;right:190px;top:1220px">{E(sl.get('source', ''))}</div>{brand()}</div>"""


def panels(sl, n, total):
    rows = ''
    for r in sl['rows']:
        bg, ink = {'sage': (tok('sage-tint'), tok('sage-ink')), 'terra': (tok('blush'), tok('terra-ink')), 'sun': ('#fbeac0', tok('seri-mpasi-ink'))}[r.get('tone', 'sage')]
        rows += (f'<div style="display:flex;height:270px;border-radius:36px;overflow:hidden;background:{bg}">'
                 f'<img src="{(ROOT / r["art_path"]).as_uri()}" style="width:270px;height:270px;flex:0 0 auto">'
                 f'<div style="padding:0 28px;align-self:center"><div style="font:800 32px Nunito;color:{tok("ink")}">{E(r["head"])}</div>'
                 f'<div style="font:600 56px/1.1 Fredoka;color:{ink};margin:2px 0 6px">{E(r["verdict"])}</div>'
                 f'<div style="font:700 32px/1.25 Nunito;color:{tok("ink")}">{E(r["line"])}</div></div></div>')
    note = f'<div class="note" style="position:absolute;left:72px;right:72px;top:{sl.get("note_top", 1130)}px">{E(sl["note"])}</div>' if sl.get('note') else ''
    return f"""<div class="s" style="background:{tok('surface-100')}">
<div class="pg">{n}/{total}</div>
<h2 style="position:absolute;left:72px;right:140px;top:110px">{E(sl['title'])}</h2>
<div style="position:absolute;left:72px;right:72px;top:{sl.get('top', 240)}px;display:flex;flex-direction:column;gap:24px">{rows}</div>
{note}<div class="src" style="position:absolute;left:72px;right:190px;top:1235px">{E(sl.get('source', ''))}</div>{brand()}</div>"""


def dayplan(sl, n, total):
    """A day by the clock, one column per age. Cells: ASI, makan, camilan or empty."""
    kinds = {'ASI': (TONES['sky'][0], tok('ink')), 'makan': (tok('terra-deep'), '#fff'), 'camilan': (tok('sun'), tok('ink'))}
    cell = 'flex:1;height:66px;border-radius:20px;font:800 34px/66px Nunito;text-align:center'
    rows = ('<div style="display:flex;gap:14px;margin-bottom:12px"><div style="flex:0 0 150px"></div>'
            + ''.join(f'<div style="flex:1;text-align:center;font:600 40px Fredoka;color:{tok("ink")}">{E(a)}</div>' for a in sl['ages']) + '</div>')
    for r in sl['rows']:
        cells = ''
        for k in r['do']:
            bg, ink = kinds.get(k, (tok('surface-card'), tok('ink-muted')))
            cells += f'<div style="{cell};background:{bg};color:{ink}">{E(k)}</div>'
        rows += (f'<div style="display:flex;gap:14px;margin-bottom:10px"><div style="flex:0 0 150px;font:600 42px/66px Fredoka;color:{tok("ink")}">{E(r["at"])}</div>{cells}</div>')
    note = f'<div class="note" style="position:absolute;left:72px;right:72px;top:{sl.get("note_top", 1130)}px">{E(sl["note"])}</div>' if sl.get('note') else ''
    return f"""<div class="s" style="background:{tok('surface-100')}">
<div class="pg">{n}/{total}</div>
<h2 style="position:absolute;left:72px;right:140px;top:100px">{E(sl['title'])}</h2>
<div style="position:absolute;left:72px;right:72px;top:205px">{rows}</div>
{note}<div class="src" style="position:absolute;left:72px;right:190px;top:1240px">{E(sl.get('source', ''))}</div>{brand()}</div>"""


def stack(sl, n, total):
    """Two shares of a whole per age, stacked in one column each."""
    H = 600
    (la, ta), (lb, tb) = sl['parts']
    cols = ''
    for b in sl['bars']:
        a = b['share']
        seg = lambda v, tone, r: (f'<div style="height:{v / 100 * H}px;background:{TONES[tone][0]};border-radius:{r};display:flex;align-items:center;justify-content:center;font:600 64px Fredoka;color:{tok("ink")}">{v}%</div>')
        cols += (f'<div style="flex:1">{seg(100 - a, tb, "28px 28px 0 0")}{seg(a, ta, "0 0 28px 28px")}'
                 f'<div style="font:600 42px/1.1 Fredoka;color:{tok("ink")};margin-top:18px;text-align:center">{E(b["age"])}</div></div>')
    key = ''.join(f'<div style="display:flex;align-items:center;gap:16px;font:800 38px Nunito;color:{tok("ink")}"><div style="width:44px;height:44px;border-radius:14px;background:{TONES[t][0]}"></div>{E(l)}</div>' for l, t in ((lb, tb), (la, ta)))
    note = f'<div class="note" style="position:absolute;left:72px;right:72px;top:{sl.get("note_top", 1090)}px">{E(sl["note"])}</div>' if sl.get('note') else ''
    return f"""<div class="s" style="background:{tok('surface-100')}">
<div class="pg">{n}/{total}</div>
<h2 style="position:absolute;left:72px;right:140px;top:110px">{E(sl['title'])}</h2>
<div style="position:absolute;left:72px;top:285px;display:flex;gap:54px">{key}</div>
<div style="position:absolute;left:72px;right:72px;top:375px;display:flex;gap:26px">{cols}</div>
{note}<div class="src" style="position:absolute;left:72px;right:190px;top:1240px">{E(sl.get('source', ''))}</div>{brand()}</div>"""


def main(spec_path, out_dir=None):
    spec = json.load(open(spec_path))
    slug = Path(spec_path).stem
    out = Path(out_dir or ROOT / 'out' / slug).resolve(); out.mkdir(parents=True, exist_ok=True)
    slides = spec['slides']; total = len(slides); pages = []
    for i, sl in enumerate(slides, 1):
        t = sl['type']
        body = {'cover_v3': lambda: cover(sl), 'ruler': lambda: ruler(sl, i, total), 'split': lambda: split(sl, i, total), 'cards': lambda: cards(sl, i, total), 'steps': lambda: steps(sl, i, total), 'bars': lambda: bars(sl, i, total), 'close_v3': lambda: close(sl, i, total), 'art': lambda: artslide(sl, i, total), 'game': lambda: game(sl, i, total), 'sheet': lambda: worksheet(sl, i, total), 'chat': lambda: chat(sl, i, total), 'asks': lambda: asks(sl, i, total), 'panels': lambda: panels(sl, i, total), 'dayplan': lambda: dayplan(sl, i, total), 'stack': lambda: stack(sl, i, total)}[t]()
        pages.append(body)
    from playwright.sync_api import sync_playwright
    paths = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1440})
        for i, body in enumerate(pages, 1):
            f = out / f'_slide-{i}.html'
            f.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{body}')
            pg.goto(f.as_uri()); pg.wait_for_timeout(300)
            path = out / f'slide-{i}.png'; pg.screenshot(path=str(path)); f.unlink(); paths.append(path)
            Image.open(path).convert('RGB').save(path.with_suffix('.jpg'), quality=92)  # upload copy, always fresh
        b.close()
    ims = [Image.open(x).resize((360, 480)) for x in paths]
    sheet = Image.new('RGB', (len(ims) * 380 + 20, 520), '#e9e3da')
    for i, im in enumerate(ims): sheet.paste(im, (20 + i * 380, 20))
    sheet.save(out / 'contact-sheet.png')
    print('\n'.join(str(x) for x in paths))


if __name__ == '__main__':
    main(*sys.argv[1:])
