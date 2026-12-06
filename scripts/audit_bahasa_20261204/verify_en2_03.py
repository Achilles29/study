"""Enumerate temporal and logical constraints for selected hard routine items."""
from itertools import product,permutations,combinations
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-123';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def orders(items,rules):
 return [x for x in permutations(items)if all(x.index(a)<x.index(b)for a,b in rules)]
def key(n):return E[n]['new_options'][E[n]['correct']]
def fmt(rs,sep='; '):return sep.join('–'.join(r)for r in rs)
a=orders('ABCD',[('A','B'),('A','C'),('B','D'),('C','D')])
assert a==[tuple('ABCD'),tuple('ACBD')]
b=orders(['read','tidy','draw'],[('read','draw')])
assert set(b)=={('read','tidy','draw'),('tidy','read','draw'),('read','draw','tidy')}
assert orders(['lunch','play','read'],[('lunch','read'),('play','read')])==[('lunch','play','read'),('play','lunch','read')]
assert orders('DBAC',[('D','B'),('B','A'),('A','C')])==[tuple('DBAC')]
assert not orders(['read','play'],[('read','play'),('play','read')])
assert orders(['read','draw','tidy'],[('read','draw'),('draw','tidy')])==[('read','draw','tidy')]
assert set(orders('KLMN',[('K','L'),('M','L'),('K','N'),('L','N'),('M','N')]))=={tuple('MKLN'),tuple('KMLN')}
swap=[]
for i,j in combinations(range(4),2):
 a=list('ABCD');a[i],a[j]=a[j],a[i]
 if a[0]=='A'and a[-1]=='D'and a.index('C')<a.index('B'):swap.append(('ABCD'[i],'ABCD'[j],a))
assert swap==[('B','C',list('ACBD'))]
A={
61:fmt(orders('ABCD',[('A','B'),('A','C'),('B','D'),('C','D')]),' dan '),
66:next(k for k in ['Arga','Cila']if k in ['Bimo','Cila']),
68:'read–tidy–draw; tidy–read–draw; read–draw–tidy',
71:'lunch–play–read atau play–lunch–read',
73:fmt(orders('DBAC',[('D','B'),('B','A'),('A','C')])),
76:'keduanya cocok dengan membaca lebih dulu lalu bermain',
78:'tidak; urutan bersama harus memilih membaca lebih dulu atau bermain lebih dulu, sehingga satu keinginan perlu diubah',
80:'I read before I tidy my desk.',
85:'keadaan tidak hujan pada pilihan itu; membaca di rumah bukan pilihan yang dijalankan',
86:'sebelum K atau di antara K dan L',
87:'B dengan C; A–C–B–D',
89:'K dan M',
90:next(k for k,face,hands in [('A',True,False),('B',False,True),('C',True,True),('D',False,False)]if face and not hands),
94:'I usually read. One night I listened to Dad\'s story.',
}
assert sum(x=='read'for x in ['read','listen','read','read'])==3
assert all(key(n)==v for n,v in A.items()),[(n,key(n),v)for n,v in A.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==44
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-URUTAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(A),retained_hash_checks=44,method='Finite order permutations, counterexamples, conflicting constraints, truth values and documented reading; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in A.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(A),'selected hard reasoning checks;44 retained hashes')
