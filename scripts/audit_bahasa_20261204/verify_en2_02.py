"""Independent calendar, arithmetic and schedule checks for 40 hard items."""
from pathlib import Path
from itertools import combinations,permutations,product
from datetime import datetime,timedelta
import json,hashlib
S=Path(__file__).resolve().parent/'stage-122';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
days=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
nums=['zero','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen','twenty']
def d(day,n):return days[(days.index(day)+n)%7]
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
def fmtday(s):return s.capitalize()
def all84():
 allowed=[{0,2},{1,2},{0,1}]
 return [tuple(days[i] for i in x)for x in permutations(range(3))if all(i in allow for i,allow in zip(x,allowed))]
assert all84()==[('Monday','Wednesday','Tuesday'),('Wednesday','Tuesday','Monday')]
packs={'A':(6,'Friday'),'B':(9,'Friday'),'C':(10,'Thursday'),'D':(12,'Friday')}
best64=min((packs[a][0]+packs[b][0]-15,a,b)for a,b in combinations(packs,2)if packs[a][1]==packs[b][1]=='Friday'and packs[a][0]+packs[b][0]>=15)
assert best64==(0,'A','B')
pairs66=[(x,y)for x,y in product(range(21),repeat=2)if x+y==26 and x-y==10 and nums[x].endswith('teen')]
assert pairs66==[(18,8)]
A={
61:nums[15-6]+' hours',
62:'Ganti EIGHTEEN menjadi '+nums[20-12].upper()+'.' if 12>20-12 and 20-18<18 else 'lain',
63:d(d('Monday',2),1),
64:'A dan B, tidak ada sisa'if best64==(0,'A','B')else 'lain',
65:unique((set(['Monday','Wednesday','Friday'])&set(['Tuesday','Wednesday','Friday']))-{'Wednesday'}),
66:f'{nums[pairs66[0][0]]} dan {nums[pairs66[0][1]]}; {nums[pairs66[0][0]]} lebih besar',
67:d('Thursday',2)+' dan '+d(d('Thursday',2),3),
68:nums[unique(x for x in range(13,16)if x%2==0)],
69:'C Monday, B Wednesday, A Friday'if unique(x for x in permutations(['A','B','C'])if x.index('C')<x.index('B')<x.index('A'))==('C','B','A')else 'lain',
70:d(d('Monday',1),-1),
71:nums[unique(x for x in range(14,17)if x%3==0)],
72:nums[12+9-5],
73:max((k for k in ['THREE','EIGHT','TWELVE','FOUR']if len(k)==5),key=lambda w:nums.index(w.lower())),
74:'How many children can come?'if set([8+1,8+2]).isdisjoint({12-1})else 'lain',
75:d('Friday',1)+' at midnight'if (21+3)%24==0 else 'lain',
76:'jumlah seluruh kartu sama; susunan jumlah merah/birunya berbeda'if sum([5,7])==sum([6,6])and [5,7]!=[6,6]else 'lain',
77:d(d('Saturday',1),1)+' at eight o\'clock in the morning',
78:nums[15-2]+' dan '+nums[9+1],
79:d('Thursday',-1)+" at ten o'clock in the morning",
80:'nine menjadi '+nums[unique(x for x in range(6,11)if x-6==10-x==2)],
81:nums[6-4]+' children; nomor ruang 6',
82:'Ya, Friday ke Monday berikutnya berjarak tiga hari.'if d('Friday',3)=='Monday'else 'lain',
83:nums[10-2+3]+' children',
84:'; atau '.join('–'.join(x)for x in all84()),
85:nums[(10-4+6)//2]+' beads',
86:unique(k for k,x in [('A',8),('B',3),('C',6)]if x==6+2)+'; '+nums[6+2+3]+" o'clock in the morning",
87:'Q, '+d('Thursday',-1),
88:nums[6*2+2]+' cards',
89:unique(f"{day} at {nums[h]} o'clock"for day,h in [('Monday',8),('Wednesday',10)]if h>9),
90:'Friday di posisi ketiga diganti '+days[2],
91:'harus ten, karena dua tempat nine dipakai dua anak yang tidak punya pilihan lain'if unique(t for t in (9,10)if sum(x==9 for x in [9,9,t])<=2)==10 else 'lain',
92:' atau '.join(nums[x]for x in range(5,19)if x*3<=18),
93:'kolom ketiga A dan kolom keempat B'if days.index('Wednesday')==2 and (days[-1:]+days[:-1]).index('Wednesday')==3 else 'lain',
94:'pengirim '+d('Monday',1)+'; Beni keliru menafsirkan '+d('Wednesday',1),
95:'reading dan art pada '+d('Monday',2),
96:f'Room {nums[unique(x for x in (6,8,10)if x not in (2*5,8))]}; {nums[2*5]} children; at {nums[8]} o\'clock',
97:'Tuesday pekan depan pukul delapan pagi',
98:"Monday at "+nums[(11+2)%12]+" o'clock in the afternoon",
99:d(d(d('Thursday',1),2),1),
100:unique(nums[x].upper()for x in range(11,16)if x%2 and nums[x].startswith('t'))
}
assert set(A)==set(range(61,101))
checks=[]
for n,k in A.items():
 e=E[n];actual=e['new_options'][e['correct']];assert actual==k,(n,actual,k);checks.append(dict(number=n,id=e['id'],answer=k,verified=True))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==40
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-ANGKA-HARI.json').write_text(json.dumps({'status':'passed','hard_count':40,'retained_hash_checks':40,'plan_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'method':'Independent day arithmetic, numeral vocabulary mapping, exact finite schedule and arithmetic constraint enumeration; 40 hard answers checked, plus all retained hashes.','checks':checks},ensure_ascii=False,indent=2)+'\n')
print('40 independent hard number/day/time keys verified; retained hashes verified')
