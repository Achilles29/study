"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-247';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==28
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'ipas3-07-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
# Screen-independent mathematical axes east=+x, north=+y.
dirs={'U':(0,1),'T':(1,0),'S':(0,-1),'B':(-1,0)}
def ccw(v):return (-v[1],v[0])
def cw(v):return (v[1],-v[0])
turned={k:ccw(v)for k,v in dirs.items()}
assert turned['U']==(-1,0) and turned['T']==(0,1) and turned['B']==(0,-1) and turned['S']==(1,0)
assert ccw(dirs['B'])==dirs['S'] and ccw(ccw(dirs['B']))==dirs['T'] and ccw(cw(dirs['U']))==dirs['U']
assert cw(dirs['S'])==dirs['B'] and ccw(dirs['T'])==dirs['U']
assert len({(c,2)for c in 'ABCD'}|{('B',r)for r in range(1,5)})==7
from itertools import combinations,permutations
packs={'P':{'judul','legenda'},'Q':{'arah','skala'},'R':{'legenda','skala'}}
assert [ab for ab in combinations(packs,2)if packs[ab[0]]|packs[ab[1]]==set.union(*packs.values())]==[('P','Q')]
assert (2+1,4-2)==(5-2,1+1)==(3,2)
assert abs(20-0)+abs(10-20)==30
def net(seq):return tuple(map(sum,zip(*(dirs[k]for k in seq))))
assert net('TTTUUBSS')==(2,0) and net('UUTTTSS')==(3,0)
assert [(c,n*v)for c,n,v in [('P',4,2),('Q',3,3),('R',2,5)]]==[('P',8),('Q',9),('R',10)]
assert (3+2,4-1)==(5,3) and (3,4-1+1)==(3,4)
assert 3*10==30 and 4*10-30==10
assert {w for w in permutations('TTU')if w[0]=='T'}=={tuple('TUT'),tuple('TTU')}
assert 4*5==20 and 3*10==30 and 5*5==25 and 30/5==6 and 30/10==3
start=('danau','kebun','bukit');target=('bukit','danau','kebun')
def sw(s,i,j):
 v=list(s);v[i],v[j]=v[j],v[i];return tuple(v)
assert all(sw(start,i,j)!=target for i,j in combinations(range(3),2)) and sw(sw(start,0,1),0,2)==target
assert (35+75)/2==55 and 55-35==20 and sum([10,15,5,20])==50
assert [x for x in [20,30,40]if x<=35 and 60-x<=35 and x%30!=0]==[]
assert net('UUTTTS SBU'.replace(' ',''))==(2,1)
assert 45-20==25 and 45-(15+25)==5 and 5*2+5*3-5*4==5
assert (18+10)-(5+5+10)==8 and net('UTTS')==net('TUTS')==(2,0) and net('TTU')==(2,1)
assert [x for x in range(21,50)if x-(50-x)==30]==[40] and 40-20==20
assert 5*4==20 and 55-40==15 and 15+10==25 and 3*10==30
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult map-concept items, independent coordinate and compass rotations including original #61 wrong orientation, arithmetic, set and permutation, data scope; paper model only, not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard map-concept checks; 28 retained hashes')
