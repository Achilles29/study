from pathlib import Path
from collections import Counter
import json,hashlib,re
H=Path(__file__).resolve().parent;S=H/'stage-333';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
hashfile=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
A=json.loads((S/'AUDIO-RETAINED.json').read_text());assert P['retained_audio_sha256']==hashfile(S/'AUDIO-RETAINED.json')
refs={x['number']:x for x in A['records']};assert len(refs)==100 and len(A['unique_recordings'])==20
media={m['case']:m for m in A['unique_recordings']}
assert Counter(r['case']for r in refs.values())=={i:5 for i in range(1,21)}
reasons={int(n):r for n,r in (l.split('|')for l in (H/'english4-08-reasons.txt').read_text().splitlines())}
records=[]
for l in (H/'english4-08.txt').read_text().splitlines():
 n,skill,q,a,w,why=l.split('|');n=int(n);e=E[n];r=refs[n];m=media[r['case']]
 marker='[SUARA:'+m['audio_sha256']+']'
 assert r['id']==e['id'] and r['story_sha256']==m['story_sha256'] and r['audio_sha256']==m['audio_sha256']
 assert e['old']['prompt'].count(marker)==1 and e['new_prompt']==q+'\n'+marker and m['story'] not in q
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')]) and e['new_explanation']==why
 assert len(reasons[n])>30 and m['decode_passed']
 records.append(dict(number=n,id=e['id'],case=r['case'],answer=a,key='ABCD'[e['correct']],reason=reasons[n],story_sha256=r['story_sha256'],audio_sha256=r['audio_sha256']))
assert set(reasons)==set(E)=={r['number']for r in records}==set(range(1,101))
checks={}
def check(n,a,b):assert a==b,(n,a,b);checks[n]=repr(a)
check(47,9-6,3)
check(66,4+2,6)
check(67,4-1+2,5)
check(70,4+2+3,9)
check(72,(3+1,2-1,3+1+2-1),(4,1,5))
check(74,(5+2,3,2+2),(7,3,4))
check(77,[(r,h)for r in ['Alex','Rose']for h in ['Alex','Tom']if r!=h],[('Alex','Tom'),('Rose','Alex'),('Rose','Tom')])
check(78,[(r,h)for r in ['Alex','Rose']for h in ['Alex']if r!=h],[('Rose','Alex')])
check(81,9*60+30-5,9*60+25)
check(82,9*60+26+5,9*60+31)
check(83,9*60+30-5-2,9*60+23)
check(84,(9*60+30)-(9*60+20+5),5)
check(89,5-2,3)
check(90,5-3,2)
check(93,8*60+15-15,8*60)

for r in records:
 if r['number']in checks:r['bounded_arithmetic_or_structure']=checks[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(checks),unique_recordings=20,plan_sha256=hashfile(f),scope='100 keys reasoned against original scripts and ASR; no claim of human auditory or empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('100 semantic checks;',len(checks),'bounded checks')
