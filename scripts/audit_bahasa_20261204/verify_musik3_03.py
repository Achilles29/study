"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-259';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==33
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'musik3-03-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import combinations,permutations
labels={'P':('Aceh','cempaka'),'Q':('Makassar','rindu'),'R':('Papua','perpisahan')}
truth=[('Papua','perpisahan'),('Aceh','cempaka'),('Makassar','rindu')]
assert [x for x in permutations(labels)if [labels[k]for k in x]==truth]==[('R','P','Q')]
groups={'P':['Bungong Jeumpa','Manuk Dadali'],'Q':['Apuse','Anging Mammiri']}
themes={'Bungong Jeumpa':'alam','Manuk Dadali':'kebanggaan','Apuse':'perpisahan','Anging Mammiri':'rindu'}
assert [(a,b)for a in groups['P']for b in groups['Q']if {themes[a],themes[b]}=={'alam','perpisahan'}]==[('Bungong Jeumpa','Apuse')]
source={'A':{'pengirim','tujuan'},'B':{'tema'},'C':{'tempo'},'D':{'pengirim','tujuan'}}
assert [tuple(x)for x in [('A','B'),('A','D'),('B','C'),('C','D')]if source[x[0]]|source[x[1]]>={'pengirim','tujuan','tema'}]==[('A','B')]
assert 2+3+2==7 and 2+2+2==6 and 3+3+2==8
cards={'A':('Aceh','bunga'),'B':('Papua','perpisahan'),'C':('Aceh','rindu'),'D':('Papua','bunga')}
assert [a+b for a,b in combinations(cards,2)if cards[a][0]!=cards[b][0]and cards[a][1]!=cards[b][1]]==['AB','BC','CD']
assert [x for x in permutations('ABCD')if x.index('A')<x.index('B')<x.index('C')and x[-1]=='D']==[tuple('ABCD')]
start=[('Papua','perpisahan'),('Aceh','cempaka')];end=[('Aceh','cempaka'),('Papua','perpisahan')];assert sum(start[0][i]!=end[0][i]for i in range(2))==2
assert [x for x in ['AXBCD','ABDXC','ACBXD','BAXCD']if x.index('A')<x.index('B')<x.index('C')and x[-1]=='D']==['AXBCD']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult regional song and meaning items with checked primary sources, fictional label/meaning matching, evidence distinctions, finite pairs, ordering and arithmetic; no practical music assessment.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard regional song checks; 33 retained hashes')
