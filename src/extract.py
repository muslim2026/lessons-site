#!/usr/bin/env python3
# Extract per-subject data from lessons-teaching-bot content
import json, html as H, os

LTB='/tmp/ltb'
cat=json.load(open(f'{LTB}/content/catalog.json'))
TEACHER={'sarf':'د. الفقار','logic':'د. الفرجي','arud':'د. الزماني','crit':'د. ايكيدر','moroc':'د. شهيد','tafsir':'د. الطبراني','fr':'مجموعة pr lakhmour'}
NAME={'sarf':'قضايا صرفية','logic':'المنطق','arud':'العروض وبلاغة الإيقاع','crit':'مناهج النقد الأدبي','moroc':'الأدب المغربي','tafsir':'التفسير اللغوي','fr':'اللغة الفرنسية'}

def esc(s): return H.escape(s,quote=False)

os.makedirs('/tmp/dars/data',exist_ok=True)
for s in cat['subjects']:
    sid=s['id']
    lessons=[]
    for l in s['lessons']:
        d=json.load(open(f"{LTB}/content/{l['file']}"))
        parts=[]
        for p in d['parts']:
            paras=[x.strip() for x in p['paragraphs'] if x.strip()]
            parts.append({'n':p['id'],'title':p['title'],'paras':paras,'quiz':p.get('quiz') or [],'aid':f"{l['id']}_p{p['id']}"})
        lessons.append({'id':l['id'],'n':l['n'],'title':l['title'],'intro':(d.get('intro') or '').strip(),'source':(d.get('source') or '').strip(),'parts':parts})
    fin=json.load(open(f'{LTB}/content/finals/{sid}.json'))
    out={'id':sid,'name':NAME[sid],'teacher':TEACHER[sid],'short':s.get('short',''),'lessons':lessons,'finals':fin}
    json.dump(out,open(f'/tmp/dars/data/{sid}.json','w'),ensure_ascii=False)
    nq=sum(len(p['quiz']) for l in lessons for p in l['parts'])
    nf=len(fin.get('lessons',{}))+len(fin.get('axes',{}))+ (1 if fin.get('subjects') else 0)
    axes=fin.get('axes') if isinstance(fin.get('axes'),list) else list((fin.get('axes') or {}).values())
    nfq=sum(len(v.get('questions',[])) for v in fin.get('lessons',{}).values())+sum(len(v.get('questions',[])) for v in axes)+sum(len(v.get('questions',[])) for v in (fin.get('subjects') or {}).values())
    print(sid, len(lessons),'lessons', sum(len(l['parts']) for l in lessons),'parts', nq,'part-q', nf,'final sets', nfq,'final-q')
