#!/usr/bin/env python3
# Build index.html — the public one-file site (all 7 subjects, streaming audio, public footer)
import json, html as H, os

SIDS = ['sarf','logic','arud','moroc','crit','fr','tafsir']
DS = {sid: json.load(open(f'/tmp/dars/data/{sid}.json', encoding='utf-8')) for sid in SIDS}
STYLE = open('/tmp/priv/style.css', encoding='utf-8').read()
APPJS = open('/tmp/dars/app.js', encoding='utf-8').read()
FONTS = open('/tmp/crash/fonts/fonts.css', encoding='utf-8').read()
DURS = json.load(open('/tmp/dars/durs.json'))
OFFS = json.load(open('/tmp/dars/site/offsets.json'))
OUT = '/tmp/dars/site/index.html'
os.makedirs('/tmp/dars/site', exist_ok=True)

ATTR = 'بُنيت مادة المنطق من أوراق مصوَّرة لمحاضرات طلبة، واعتُمد في تنظيم المحاضرات وتقويمها ملفُّ الطالب الدغور (١–٩).'

I_PLAY = '<svg class="i-play" viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>'
I_PAUSE = '<svg class="i-pause" viewBox="0 0 24 24"><path d="M6 5h4v14H6zM14 5h4v14h-4z"/></svg>'
def ic(paths): return '<svg class="ic" viewBox="0 0 24 24">' + paths + '</svg>'
IC = {
 'moon': ic('<path d="M21 12.8A9 9 0 1 1 11.2 3 7 7 0 0 0 21 12.8z"/>'),
 'live': ic('<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9.5v5l4.5-2.5z"/>'),
 'list': ic('<path d="M8 6h13M8 12h13M8 18h13M3.5 6h.01M3.5 12h.01M3.5 18h.01"/>'),
 'quiz': ic('<path d="M9 11l2 2 4-4"/><rect x="4" y="3" width="16" height="18" rx="3"/>'),
 'home': ic('<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h5v-6h4v6h5V9.5"/>'),
 'next': ic('<path d="M14 6l-6 6 6 6"/>'),
 'prev': ic('<path d="M10 6l6 6-6 6"/>'),
 'exit': ic('<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><path d="M16 17l5-5-5-5M21 12H9"/>'),
 'close': ic('<path d="M6 6l12 12M18 6L6 18"/>'),
 'b10': '<svg viewBox="0 0 24 24" style="width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round"><path d="M11 5 7 9H4v6h3l4 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/></svg>',
 'f10': '<svg viewBox="0 0 24 24" style="width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round"><path d="M13 5l4 4h3v6h-3l-4 4z"/><path d="M8.5 8.5a5 5 0 0 0 0 7"/></svg>',
 'sec': ic('<path d="M4 5h16v4H4zM4 15h16v4H4z"/>'),
 'aud': ic('<path d="M11 5 7 9H4v6h3l4 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18 6a9 9 0 0 1 0 12"/>'),
 'moonc': '<svg viewBox="0 0 24 24"><path d="M21 12.8A9 9 0 1 1 11.2 3 7 7 0 0 0 21 12.8z"/></svg>',
 'book': ic('<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>'),
}
def esc(s): return H.escape(s, quote=True)
def fmt_dur(sec):
    h = int(sec//3600); m = int(round((sec-h*3600)/60))
    return f'{h} سا {m} د' if h else f'{m} دقيقة'
def pl_btn(aid, label):
    return f'<button class="pl" type="button" data-aid="{aid}" aria-label="{label}">{I_PLAY}{I_PAUSE}</button>'
def qz_of(qid, title, questions):
    out = []
    for item in questions:
        a = item['answer']
        w = {str(a): item.get('explain','')}
        out.append({'q': item['q'], 'o': item['options'], 'a': a, 'w': w})
    return (qid, {'title': title, 'q': out})

EXTRA_CSS = """
.finsec{margin-top:34px}
.finsec .fhead{display:flex;align-items:center;gap:10px;margin:8px 2px 4px}
.finsec .fhead h2{font-family:var(--f-tx);font-size:22px;margin:0}
.finsec .fnote{color:var(--ink2);font-size:13.5px;margin:2px 2px 10px}
.fincard{display:flex;align-items:center;gap:12px;width:100%;text-align:start;background:var(--card);border:1.5px solid var(--line2);border-radius:var(--r);padding:14px 16px;margin:8px 0;box-shadow:var(--sh);transition:transform .14s ease,border-color .2s}
.fincard:hover{border-color:var(--ac)}
.fincard:active{transform:scale(.985)}
.fincard .fic{flex:none;width:42px;height:42px;border-radius:12px;background:var(--acsoft);display:flex;align-items:center;justify-content:center;color:var(--ac2)}
.fincard .ft{flex:1;min-width:0}
.fincard .ft b{display:block;font-size:15px}
.fincard .ft small{color:var(--ink2);font-size:12.5px}
.fincard.big{background:var(--ac);border-color:var(--ac);color:#fff}
.fincard.big .fic{background:rgba(255,255,255,.16);color:#fff}
.fincard.big .ft small{color:rgba(255,255,255,.85)}
.lessnav{display:flex;gap:10px;margin:22px 0 4px}
.lessnav button{flex:1;display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;border-radius:12px;border:1.5px solid var(--line2);background:var(--card);font-weight:700;font-size:13.5px;transition:transform .15s}
.lessnav button:active{transform:scale(.96)}
.lessnav button:disabled{opacity:.35;pointer-events:none}
.qzbtn.fin{background:var(--card);color:var(--ac2);border:1.5px solid var(--ac)}
.qzbtn.fin svg.ic{stroke:var(--ac2)}
.srcnote{font-size:12px;color:var(--ink2);margin-top:8px;line-height:1.8}
@keyframes vin{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.view.on{animation:vin .26s ease both}
@keyframes lvin{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.lvgo{animation:lvin .24s ease both}
.attrnote{margin:12px auto 0;max-width:640px;font-size:13px;line-height:1.9;color:var(--ink2);background:var(--acsoft);border:1.5px solid var(--line2);border-radius:12px;padding:10px 14px}
.mathead .attrnote{margin:10px 0 0;text-align:start}
.idxrow{display:flex;flex-wrap:wrap;gap:7px;justify-content:center;margin:16px 0 4px}
.idxrow b{align-self:center;font-size:13px;color:var(--ink2);margin-inline-end:2px}
.idxrow .idx{min-width:38px;height:38px;padding:0 8px;border-radius:10px;border:1.5px solid var(--line2);background:var(--card);color:var(--ac2);font-weight:800;font-size:13.5px;display:inline-flex;align-items:center;justify-content:center;transition:transform .14s,border-color .2s}
.idxrow .idx:hover{border-color:var(--ac)}
.idxrow .idx:active{transform:scale(.93)}
.subjblock{margin-top:40px}
.subjhead{display:flex;align-items:center;gap:10px;margin:8px 2px 4px}
.subjhead h2{font-family:var(--f-tx);font-size:24px;margin:0}
.subjhead .stchr{color:var(--ink2);font-size:13px}
.subjgrid{display:grid;gap:10px}
@media(min-width:640px){.subjgrid{grid-template-columns:1fr 1fr}}
.lcard{display:flex;align-items:center;gap:12px;width:100%;text-align:start;background:var(--card);border:1.5px solid var(--line2);border-radius:var(--r);padding:13px 15px;box-shadow:var(--sh);transition:transform .14s ease,border-color .2s}
.lcard:hover{border-color:var(--ac)}
.lcard:active{transform:scale(.985)}
.lcard .ln{flex:none;width:38px;height:38px;border-radius:11px;background:var(--acsoft);color:var(--ac2);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:15px}
.lcard .lt{flex:1;min-width:0}
.lcard .lt b{display:block;font-size:14.5px;line-height:1.5}
.lcard .lt small{color:var(--ink2);font-size:12px}
"""

P = []
P.append(f'''<!DOCTYPE html>
<html lang="ar" dir="rtl" data-theme="day">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>منصة الدروس</title>
<style>
{FONTS}
</style>
<style>
{STYLE}
{EXTRA_CSS}
</style>
</head>
<body class="acc-sarf">

<header class="topbar">
  <button class="brand" data-go="home" aria-label="القائمة الرئيسية"><span class="dot"></span><span>منصة الدروس</span></button>
  <div class="spacer"></div>
  <button class="tbtn" id="liveToggle" type="button">{IC['live']}<span>الوضع الحي</span></button>
  <button class="iconbtn" id="themeBtn" type="button" aria-label="الوضع الليلي">{IC['moon']}</button>
</header>

<main>''')

# ---------- home ----------
aidmap = {}
decks = {}
quizzes = {}
stream_map = {}
deck_order = []

tot_l = tot_p = tot_q = 0
tot_sec = 0.0
subj_blocks = []
for sid in SIDS:
    D = DS[sid]
    lessons = D['lessons']
    nparts = sum(len(l['parts']) for l in lessons)
    nq = sum(len(p['quiz']) for l in lessons for p in l['parts'])
    sec_ = sum(DURS.get(p['aid'], 0) for l in lessons for p in l['parts'])
    tot_l += len(lessons); tot_p += nparts; tot_q += nq; tot_sec += sec_
    fin = D['finals']
    axes = fin['axes'] if isinstance(fin['axes'], list) else list(fin['axes'].values())
    subj_fin = (fin.get('subjects') or {}).get(sid)
    lc = []
    for l in lessons:
        lid = l['id']
        deck_order.append(lid)
        lsec = sum(DURS.get(p['aid'],0) for p in l['parts'])
        lc.append(f'''
      <button class="lcard acc-{sid}" data-go="{lid}" type="button">
        <span class="ln">{l['n']}</span>
        <span class="lt"><b>{esc(l['title'])}</b><small>{len(l['parts'])} أجزاء · {fmt_dur(lsec)} · {len(l['parts'])*3} أسئلة</small></span>
      </button>''')
    fcs = ''
    if subj_fin:
        fcs += f'''
    <button class="fincard big acc-{sid}" type="button" data-qz="fin_s_{sid}">
      <span class="fic">{IC['quiz']}</span>
      <span class="ft"><b>{esc(subj_fin['title'])}</b><small>{len(subj_fin['questions'])} سؤالًا شاملًا في المادة كلها</small></span>
    </button>'''
    for ax in axes:
        fcs += f'''
    <button class="fincard acc-{sid}" type="button" data-qz="fin_a_{ax['id']}">
      <span class="fic">{IC['quiz']}</span>
      <span class="ft"><b>{esc(ax['title'])}</b><small>{len(ax['questions'])} سؤالًا</small></span>
    </button>'''
    attr = f'<div class="attrnote" style="text-align:start;max-width:none">{ATTR}</div>' if sid == 'logic' else ''
    subj_blocks.append(f'''
  <div class="subjblock" id="subj-{sid}">
    <div class="subjhead acc-{sid}"><span class="moon" style="color:var(--ac2)">{IC['book']}</span><h2>{D['name']}</h2><span class="stchr">{D['teacher']}</span></div>
    {attr}
    <div class="subjgrid">{''.join(lc)}
    </div>
    <div class="finsec">
      <div class="fhead acc-{sid}"><span class="moon" style="color:var(--ac2)">{IC['quiz']}</span><h2>اختبارات المادة</h2></div>
      {fcs}
    </div>
  </div>''')

P.append(f'''
<section class="view" id="view-home">
  <div class="wrap">
    <div class="hero">
      <span class="kick">منصة الدروس</span>
      <h1>المواد السبع كاملة</h1>
      <p>دروس المواد السبع نصًّا وصوتًا مع اختبارات تفاعلية، في موقع واحد.</p>
      <div class="meta" style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:14px">
        <span class="chip">{IC['book']}{tot_l} درسًا</span>
        <span class="chip">{IC['sec']}{tot_p} جزءًا</span>
        <span class="chip">{IC['aud']}{fmt_dur(tot_sec)} من الشرح الصوتي</span>
        <span class="chip">{IC['quiz']}{tot_q} سؤالًا + الاختبارات النهائية</span>
      </div>
      <div class="attrnote">يعمل الصوت هنا بالبث: يُحمَّل كل مقطع عند تشغيله فقط، فلا يستهلك الموقع باقتك إلا بما تسمعه فعلًا.</div>
    </div>
    {''.join(subj_blocks)}
    <div class="foot"><div class="cred">
      أُنجزت هذه المنصة باستعمال عدة أدوات للذكاء الاصطناعي.
      <br>الغرض الوحيد من هذا الموقع تبسيط المواد للطلبة مع اقتراب الامتحانات، وهو لا يغني عن محاضرات الأساتذة لمن فاتته، ففي أوراق الأساتذة الأصلية فوائد قد تفوت هنا، مع خالص التحية والاحترام لجهود أساتذتنا طيلة السنة.
    </div></div>
  </div>
</section>''')

# ---------- lesson views (all subjects) ----------
for sid in SIDS:
    D = DS[sid]
    lessons = D['lessons']
    fin = D['finals']
    axes = fin['axes'] if isinstance(fin['axes'], list) else list(fin['axes'].values())
    subj_fin = (fin.get('subjects') or {}).get(sid)
    for li, l in enumerate(lessons):
        lid = l['id']
        secs_html = []
        deck_items = []
        if l['intro']:
            el = f'sec-{lid}-intro'
            secs_html.append(f'''
      <section class="sec" id="{el}" data-n="تمهيد" data-t="تمهيد الدرس" data-sheet="1">
        <div class="card"><p>{esc(l["intro"])}</p></div>
      </section>''')
            deck_items.append({'el': el, 'title': 'تمهيد الدرس', 'aid': None})
        for p in l['parts']:
            el = f"sec-{lid}-{p['n']}"
            aid = p['aid']
            aidmap[aid] = {'t': p['title'], 's': D['name'] + ' — الدرس ' + str(l['n'])}
            stream_map[aid] = {'f': lid + '.ogg', 'off': OFFS[lid].get(str(p['n']), 0)}
            paras = ''.join(f'<p>{esc(x)}</p>' for x in p['paras'])
            qid = f"qz_{lid}_p{p['n']}"
            if p['quiz']:
                k, v = qz_of(qid, f"الدرس {l['n']} — {p['title']}", p['quiz'])
                quizzes[k] = v
            qz = f'<button class="qzbtn" type="button" data-qz="{qid}">{IC["quiz"]}<span>اختبر نفسك ({len(p["quiz"])} أسئلة)</span></button>' if p['quiz'] else ''
            secs_html.append(f'''
      <section class="sec" id="{el}" data-n="{p['n']}" data-t="{esc(p['title'])}" data-sheet="1">
        <div class="sechead"><span class="snum">{p['n']}</span><h2>{esc(p['title'])}</h2>{pl_btn(aid, 'استمع إلى هذا الجزء')}</div>
        <div class="card">{paras}</div>
        {qz}
      </section>''')
            deck_items.append({'el': el, 'title': p['title'], 'aid': aid})
        lfin = (fin.get('lessons') or {}).get(lid)
        finbtn = ''
        if lfin:
            k, v = qz_of(f'fin_l_{lid}', lfin['title'], lfin['questions'])
            quizzes[k] = v
            finbtn = f'<button class="qzbtn fin" type="button" data-qz="fin_l_{lid}">{IC["quiz"]}<span>{esc(lfin["title"])} ({len(lfin["questions"])} سؤالًا)</span></button>'
        decks[lid] = {'name': D['name'] + ' — الدرس ' + str(l['n']) + ': ' + l['title'], 'teacher': D['name'], 'acc': sid, 'items': deck_items}
        pk = ''.join(f'<button class="pk" type="button" data-scroll="sec-{lid}-{p["n"]}">{p["n"]}</button>' for p in l['parts'])
        prevb = f'<button type="button" data-go="{lessons[li-1]["id"]}">{IC["prev"]}<span>الدرس السابق</span></button>' if li > 0 else '<button type="button" disabled><span></span></button>'
        nextb = f'<button type="button" data-go="{lessons[li+1]["id"]}"><span>الدرس التالي</span>{IC["next"]}</button>' if li < len(lessons)-1 else '<button type="button" disabled><span></span></button>'
        srcnote = f'<div class="srcnote">المصدر: {esc(l["source"])}</div>' if l['source'] else ''
        attr = '<div class="attrnote">' + ATTR + '</div>' if sid == 'logic' else ''
        P.append(f'''
<section class="view matview acc-{sid}" id="mat-{lid}">
  <div class="wrap">
    <div class="mathead">
      <div class="kick2"><span class="dot"></span><span>{D['name']} · {D['teacher']}</span></div>
      <h1>الدرس {l['n']}: {esc(l['title'])}</h1>
      {srcnote}
      {attr}
      <div class="picker">{pk}</div>
    </div>
    <div class="secsheet-bar"><button type="button" data-mat="{lid}"><span class="num"></span><span class="crumb"></span>{IC['list']}</button></div>
    {''.join(secs_html)}
    {finbtn}
    <div class="lessnav">{prevb}{nextb}</div>
    <div class="backrow"><button type="button" data-go="home">{IC['home']}<span>القائمة الرئيسية</span></button></div>
  </div>
</section>''')
    for ax in axes:
        k, v = qz_of(f"fin_a_{ax['id']}", ax['title'], ax['questions'])
        quizzes[k] = v
    if subj_fin:
        k, v = qz_of(f'fin_s_{sid}', subj_fin['title'], subj_fin['questions'])
        quizzes[k] = v

P.append('</main>')

P.append(f'''
<div class="live" id="live" aria-hidden="true">
  <div class="stage">
    <div class="lvcard">
      <div class="lvhead">
        <div class="lvmeta" id="lvMeta"><span class="dot" id="lvDot"></span><span id="lvMat"></span><span class="cnt" id="lvCount"></span></div>
        <div class="lvtitle"><h2 id="lvTitle"></h2><button class="pl" id="lvPlay" type="button" aria-label="استمع">{I_PLAY}{I_PAUSE}</button></div>
      </div>
      <div class="lvbody" id="lvbody"></div>
    </div>
  </div>
  <div class="lvnav">
    <button class="nv-next" type="button">{IC['next']}<span>التالي</span></button>
    <button class="nv-exit" type="button">{IC['exit']}<span>الدرس</span></button>
    <button class="nv-prev" type="button"><span>السابق</span>{IC['prev']}</button>
  </div>
</div>

<div class="scrim" id="scrim"></div>
<aside class="drawer" id="drawer" aria-label="قائمة الدروس">
  <div class="dhead">{IC['list']}<span>الدروس</span></div>
  <div class="dlist" id="dList"></div>
  <div class="dfoot"><button id="dHome" type="button">{IC['home']}<span>القائمة الرئيسية</span></button></div>
</aside>
<div class="sheet" id="sheet">
  <div class="shhead"><span class="grab"></span>{IC['list']}<span>أجزاء الدرس</span></div>
  <div class="shlist" id="sheetList"></div>
</div>

<div class="dock">
  <div class="pbar" id="pbar">
    <div class="prow">
      <button class="pbtn main" id="pToggle" type="button" aria-label="تشغيل/إيقاف"></button>
      <div class="ptitle"><span id="pTitle"></span><small id="pSub"></small></div>
      <button class="pbtn" id="pBack" type="button" aria-label="رجوع 10 ثوان">{IC['b10']}</button>
      <button class="pbtn" id="pFwd" type="button" aria-label="تقديم 10 ثوان">{IC['f10']}</button>
      <button class="pbtn txt" id="pSpeed" type="button">1x</button>
      <button class="pbtn" id="pClose" type="button" aria-label="إغلاق">{IC['close']}</button>
    </div>
    <div class="seekrow">
      <time id="pCur">0:00</time>
      <div class="seek" id="pSeek"><div class="rail"></div><div class="fill" id="pFill"></div><div class="knob" id="pKnob"></div></div>
      <time id="pDur">0:00</time>
    </div>
  </div>
</div>

<div class="qwrap" id="qwrap">
  <div class="qmodal" role="dialog" aria-modal="true">
    <div class="qhead"><b id="qTitle"></b><span class="qprog" id="qProg"></span><button class="pbtn" id="qClose" type="button" aria-label="إغلاق">{IC['close']}</button></div>
    <div class="qbody" id="qBody"></div>
    <div class="qfoot"><button class="qprimary" id="qNext" type="button">التالي</button></div>
  </div>
</div>

<div class="toast" id="toast"><span></span></div>
''')

first_lid = deck_order[0]
P.append('<script>var SITE_STREAM=' + json.dumps({'base':'audio/','map':stream_map}, ensure_ascii=False) + ';</script>')
P.append('<script>var DARSP="dars-pages-";var DECK_ACC="sarf";var FIRST_DECK="' + first_lid + '";var AIDMAP=' + json.dumps(aidmap, ensure_ascii=False) + ';var DECKS=' + json.dumps(decks, ensure_ascii=False) + ';var QUIZZES=' + json.dumps(quizzes, ensure_ascii=False) + ';</script>')
P.append('<script>' + APPJS + '</script>')
P.append('<script>window.DECK_ORDER.push.apply(window.DECK_ORDER,' + json.dumps(deck_order) + ');</script>')
P.append('</body></html>')

with open(OUT, 'w', encoding='utf-8') as f:
    for p in P:
        f.write(p)
print('written', OUT, round(os.path.getsize(OUT)/1e6, 2), 'MB')
