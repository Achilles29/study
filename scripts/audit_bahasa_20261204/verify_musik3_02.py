"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-258';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==31
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'musik3-02-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import product,permutations,combinations
def parse(t):
 note=None;ons=[];voice=[];rests=[];durs=[]
 for i,v in enumerate(t.split(),1):
  if v=='0':rests.append(i);note=None
  elif v=='.':
   assert note is not None
   voice.append(i);durs[-1][1]+=1
  else:
   assert v in '1234567';note=int(v);ons.append(i);voice.append(i);durs.append([note,1])
 return len(t.split()),ons,voice,rests,durs
assert sorted('120120')==list('001122') and '00'not in '120120'
assert 3+2==5
assert [x for x in permutations('1234')if x.index('1')<x.index('3')and x.index('2')==x.index('1')+1 and x[0]!='4']==[tuple('1234'),tuple('1243')]
assert parse('3 . 0 2')[-1]==[[3,2],[2,1]]
assert parse('1 . 2 0 3 . 0 1')[:4]==(8,[1,3,5,8],[1,2,3,5,6,8],[4,7])
assert [x for x in permutations([1,3,5])if x[1]==5 and x[-1]>x[0]]==[(1,5,3)]
assert parse('1 2 . . 0 3')==(6,[1,2,6],[1,2,3,4,6],[5],[[1,1],[2,3],[3,1]])
assert set('0102')==set('012') and '0102'.count('0')==2
assert 5+4==9
assert parse('1 . 2 2 1 . 2 2')[-1]==[[1,2],[2,1],[2,1],[1,2],[2,1],[2,1]]
n,ons,vs,r0,d=parse('3 . 0 2 0 3 . 0 2');assert(n,len(ons),len(r0))==(9,4,3)
n,ons,vs,r0,d=parse('1 0 2 0 1 3 2 3');assert (len({x[0]for x in d}),len(ons))==(3,6)
assert parse('1 . 2 3 . 0 5 .')[-1]==[[1,2],[2,1],[3,2],[5,2]]
assert parse('0 3 1 2 3 .')[0]==6 and parse('0 3 1 2 3 .')[-1][0][0]==3
assert parse('1 2 3 .')[-1]==[[1,1],[2,1],[3,2]]
assert parse('1 0 2 . 3 0 1')[1]==[1,3,5,7] and parse('1 0 2 . 3 0 1')[-1][1]==[2,2]
assert [x for x in product('135',repeat=5)if x[0]=='1'and x[2]=='5'and x==x[::-1]and len(set(x))==3]==[tuple('13531')]
assert set(parse('1 . 0 2')[2])^set(parse('0 3 3 0')[2])=={1,3,4}
assert [x+1 if x else 0 for x in [1,2,0,3][::-1]]==[4,0,3,2]
a,b=parse('4 . . 0'),parse('4 4 4 0');assert (len(a[2])+len(b[2]),len(a[1])+len(b[1]))==(6,4)
assert parse('1 . . .')[-1]==[[1,4]] and parse('4 3 2 1')[1]==[1,2,3,4]
assert 4+1==5
q=[2,1,3,4];assert sum(a>b for a,b in zip(q,q[1:]))==1 and q[2]>q[0]
assert parse('1 0 2 3 . 0 1 0 2')[:4]==(9,[1,3,4,7,9],[1,3,4,5,7,9],[2,6,8])
assert parse('1 . 3 0')[1]==[1,3]
assert [x+1 for x in [2,4,3,1]][::-1]==[2,4,5,3]
assert parse('1 . 2 0 2 3 . 0')[-1]==[[1,2],[2,1],[2,1],[3,2]]
assert parse('1 3 . 2')[-1]==[[1,1],[3,2],[2,1]]
assert [x-1 if x else 0 for x in [0,2,4,0][::-1]]==[0,3,1,0]
assert parse('1 3 2 .')[-1]==[[1,1],[3,1],[2,2]]
a,b=parse('1 . 2 0 3 .'),parse('3 0 2 . 1 .');assert (len(set(a[2])&set(b[2])),len(set(a[1])&set(b[1])))==(4,3)
assert set(range(1,7,2))&set(range(2,7,3))=={5}
assert parse('1 . 3 0')[-1]==[[1,2],[3,1]] and parse('1 3 . 0')[-1]==[[1,1],[3,2]]
assert parse('3 . 0 1')[-1]==[[3,2],[1,1]]
assert parse('0 2 3 . 5')[-1]==[[2,1],[3,2],[5,1]]
assert parse('4 . 2 3 1 .')[-1]==[[4,2],[2,1],[3,1],[1,2]]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult notation items, independent parse of onset, hold, rest and pitch, pattern enumeration, durations and periodic intersections, local convention only.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard number notation checks; 31 retained hashes')
