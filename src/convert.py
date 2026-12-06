#!/usr/bin/env python3
import sys, os, glob, subprocess, json
subj, kbps = sys.argv[1], sys.argv[2]
SRC='/tmp/ltb/audio'; OUT=f'/tmp/dars/aud/{subj}'
os.makedirs(OUT, exist_ok=True)
cat=json.load(open('/tmp/ltb/content/catalog.json'))
lessons=[l['id'] for s in cat['subjects'] if s['id']==subj for l in s['lessons']]
done=skip=0
for lid in lessons:
    d=json.load(open(f'/tmp/ltb/content/lessons/{lid}.json'))
    for p in d['parts']:
        n=p['id']; aid=f'{lid}_p{n}'
        out=f'{OUT}/{aid}.ogg'
        if os.path.exists(out) and os.path.getsize(out)>1000: skip+=1; continue
        fs=sorted(glob.glob(f'{SRC}/{lid}/part{n}*.ogg'))
        if not fs: print('MISSING',lid,n); continue
        if len(fs)==1:
            cmd=['ffmpeg','-y','-v','error','-i',fs[0],'-c:a','libopus','-b:a',f'{kbps}k','-ac','1',out]
        else:
            lst=f'/tmp/dars/_lst.txt'; open(lst,'w').write(''.join(f"file '{x}'\n" for x in fs))
            cmd=['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lst,'-c:a','libopus','-b:a',f'{kbps}k','-ac','1',out]
        r=subprocess.run(cmd,capture_output=True,text=True)
        if r.returncode!=0: print('FAIL',aid,r.stderr[:150])
        else: done+=1
print(f'{subj}: converted {done}, skipped {skip}')
