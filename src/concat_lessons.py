#!/usr/bin/env python3
# Concat original bot oggs per lesson (lossless copy) + compute part offsets (seconds)
import json, glob, os, subprocess
OUT='/tmp/dars/site/audio'
cat=json.load(open('/tmp/ltb/content/catalog.json'))
offsets={}
def dur(f):
    return float(subprocess.check_output(['ffprobe','-v','quiet','-show_entries','format=duration','-of','csv=p=0',f]))
for s in cat['subjects']:
    for l in s['lessons']:
        lid=l['id']
        d=json.load(open(f"/tmp/ltb/content/{l['file']}"))
        offs={}; t=0.0
        for p in d['parts']:
            offs[str(p['id'])]=round(t,3)
            for f in sorted(glob.glob(f"/tmp/ltb/audio/{lid}/part{p['id']}*.ogg")):
                t+=dur(f)
        offsets[lid]=offs
        out=f'{OUT}/{lid}.ogg'
        if os.path.exists(out): continue
        fs=sorted(glob.glob(f'/tmp/ltb/audio/{lid}/part*.ogg'), key=lambda x:[int(n) for n in __import__('re').findall(r'\d+',x)])
        lst='/tmp/dars/_cl.txt'; open(lst,'w').write(''.join(f"file '{x}'\n" for x in fs))
        r=subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lst,'-c','copy',out],capture_output=True,text=True)
        if r.returncode!=0: print('FAIL',lid,r.stderr[:200])
json.dump(offsets,open('/tmp/dars/site/offsets.json','w'))
print('done', len(os.listdir(OUT)),'lesson files')
