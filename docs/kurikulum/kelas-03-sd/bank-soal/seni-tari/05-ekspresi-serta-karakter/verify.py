"""Finite checks of stated rehearsal rules; not proof of interpretation or item difficulty."""
from itertools import permutations,product,combinations
from pathlib import Path
import csv,json
p=Path(__file__).parent
rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')))
checks=[]
def ck(n,result,wanted,prefix,scope):
 assert result==wanted,(n,result,wanted)
 correct=rows[n-1][rows[n-1]['kunci'].lower()]
 assert correct.startswith(prefix),(n,correct,prefix)
 checks.append({'question':n,'result':result,'scope':scope})
allowed={'M':{0,1},'N':{1,2},'O':{0,1,2}}
plans=[seq for seq in permutations('MNO') if all(i in allowed[name] for i,name in enumerate(seq)) and not any(a=='O' and b=='N' for a,b in zip(seq,seq[1:]))]
ck(63,plans,[('M','N','O'),('O','M','N')],'2','All role assignments; unavailable/forbidden immediate succession are explicit rules.')
# A result table, not a numerical claim that gaze always determines meaning.
trials={'I':(0,0,False),'II':(1,0,False),'III':(0,1,True),'IV':(1,1,True)}
minimum=min(hand+gaze for hand,gaze,success in trials.values() if success)
ck(64,[(k,h,g) for k,(h,g,success) in trials.items() if success and h+g==minimum],[('III',0,1)],'ubah arah pandang','Minimum changes conditional on recorded classifications.')
cover={'A':{'K'},'B':{'L'},'C':{'M'},'D':{'L','M'}};cost={'A':2,'B':4,'C':3,'D':6}
plans=[]
for n in range(1,5):
 for seq in combinations(cover,n):
  if set().union(*(cover[x] for x in seq))==set('KLM'):plans.append((sum(cost[x] for x in seq),seq))
ck(65,min(plans),(8,('A','D')),'A dan D','All subsets and evidence coverage supplied in statement.')
cues={'P':set('ABC'),'Q':set('AB'),'R':set('BC'),'S':set('AC')}
ck(69,[k for k,v in cues.items() if all(len(v-{lost})>=2 for lost in 'ABC')],['P'],'P saja','Each possible globally missing cue type, given minimum two survivors.')
roles={'A':(1,1,0),'B':(0,1,1),'C':(1,0,1),'D':(0,0,0)};reports=(1,1,0)
possible=[k for k,values in roles.items() if sum(a!=b for a,b in zip(values,reports))==2]
ck(70,(possible,[k for k in possible if roles[k][1]]),(['B','C','D'],['B']),'B','Three reports with exactly two errors, then independently verified return.')
tests71={'A':(True,False),'B':(False,True),'C':(True,True),'D':(False,False)}
def responses71(test):
 present,reward=tests71[test]
 return (present,reward,present and reward)
valid71=[]
for pair in combinations(tests71,2):
 signatures=[tuple(responses71(t)[role] for t in pair) for role in range(3)]
 if len(set(signatures))==3:valid71.append(''.join(pair))
ck(71,valid71,['AB'],'A dan B','All six test pairs; three explicitly specified condition rules, not real psychological inference.')
ck(72,(3+2+3,3+2+3-7),(8,1),'tambahkan 1','Sequential full durations; no overlap or partial deletion.')
valid=[]
for seq in permutations('ABC'):
 at={x:seq.index(x) for x in seq}
 truth=[at['B']<at['A'],at['A']<at['C'],at['C']<at['B'],at['B']==0]
 if sum(truth)==3:valid.append((''.join(seq),[i+1 for i,t in enumerate(truth) if not t]))
ck(73,valid,[('BAC',[3])],'B–A–C','All six orders and four chronological reports.')
starts={'P':4,'Q':5,'R':6,'S':7}
ck(74,[k for k,s in starts.items() if s>=5 and s-2<=3 and s+2+3-1<=9],['Q'],'Q saja','Arrival, waiting and full inclusive counted stages.')
clips75=('ABA','BAC','ACD');reconstruction75=[]
for length in range(3,8):
 reconstruction75=[''.join(s) for s in product('ABCD',repeat=length) if all(c in ''.join(s) for c in clips75)]
 if reconstruction75:break
ck(75,(length,reconstruction75),(5,['ABACD']),'5 kejadian','All candidate strings through minimum length; repeated A retained, exact consecutive substrings required.')
choices=[]
for r,e,l in product([('P',2),('Q',4)],[('R',3),('S',5)],[('T',2),('U',3)]):
 if r[1]+e[1]+l[1]==9 and e[1]>r[1] and l[1]<=e[1]:choices.append(r[0]+e[0]+l[0])
ck(77,choices,['PST'],'P–S–T saja','Eight duration combinations and two inter-stage comparisons.')
# Follow separate prop tokens; bowls initially distinct even when not individually named on stage.
owner={'bowlN':'N','bowlO':'O','bowlR':'R','spoon1':'O','spoon2':'O'}
for token,giver,receiver in [('spoon1','O','N'),('spoon2','O','N'),('bowlN','N','O'),('spoon1','N','O'),('spoon2','N','R')]:
 assert owner[token]==giver
 owner[token]=receiver
ck(78,(owner['bowlN'],owner['spoon1'],owner['spoon2']),('O','O','R'),'Oki menerima makanan','Ownership of filled bowl and two separate spoons, not motive inference.')
ck(80,[(a,b) for a,b in product((5,6),(6,7)) if max(a+1,b+1)<=8 and abs(a-b)<=1],[(5,6),(6,6),(6,7)],'3','Two full-count responses and wait bound; three of four choices.')
eligible={'N':{0,1},'O':{1,2},'R':{2,3},'M':{0,3}}
alloc=[s for s in permutations('NORM') if all(i in eligible[k] for i,k in enumerate(s))]
ck(81,len(alloc),2,'2','All24 bijections of actors to four roles.')
versions82={'P':(False,True,False),'Q':(True,True,True),'R':(True,False,False),'S':(True,True,False)}
ck(82,[k for k,v in versions82.items() if all(v)],['Q'],'Q saja','Two separately visible channels and fixed shared slow tempo, supplied design descriptors.')
first=tuple('RPY');valid=[]
for second in permutations('RPY'):
 if any(a==b for a,b in zip(first,second)):continue
 for third in permutations('RPY'):
  if all(len({a,b,c})==3 for a,b,c in zip(first,second,third)):valid.append((second,third))
ck(83,len(valid),2,'2','Each scene a permutation; each child eventually all three different states.')
binary={'P':(1,1),'Q':(1,0),'R':(0,1),'S':(0,0)}
ck(84,[a+b for a,b in combinations(binary,2) if all(x!=y for x,y in zip(binary[a],binary[b]))],['PS','QR'],'P dengan S','Two pairwise-opposite cues survive either single event-type deletion.')
body=set(range(8));context=set(range(5))|{8,9};universe=set(range(12))
ck(87,(len(universe-(body&context)),len(universe-body)+len(universe-context),len(universe-(body|context))),(7,9,2),'7 anak','Distinct learners vs aspect tasks and overlap, compatible with8/7/5counts.')
ck(90,2+3+2,7,'Tidak','Critical path determined by mandatory causal sequence, despite different actors.')
def follow(transfers):
 holder='O';receivers=[]
 for giver,receiver in transfers:
  if holder!=giver:return False
  holder=receiver;receivers.append(receiver)
 return receivers[0]=='N' and holder=='M'
plans=[ [('O','N'),('N','O'),('O','M')], [('O','N'),('R','O'),('R','M')], [('O','R'),('R','O'),('O','M')], [('O','N'),('M','O'),('O','M')]]
ck(91,[i+1 for i,s in enumerate(plans) if follow(s)],[1],'ganti Rafi→Oki menjadi Nia→Oki','Prop continuity plus fixed first/final recipients, all four proposed changes.')
cover={'A':{'intro'},'B':{'intro'},'C':{'accept'},'D':{'joint'}};cost={'A':2,'B':3,'C':2,'D':4};plans=[]
for n in range(1,5):
 for seq in combinations(cover,n):
  if set().union(*(cover[x] for x in seq))=={'intro','accept','joint'}:plans.append((sum(cost[x] for x in seq),seq))
ck(92,min(plans),(8,('A','C','D')),'A–C–D','Complete evidence plus shortest sum, with hard deadline checked in text.')
counter={'P':{1},'Q':{2},'R':set(),'S':set()}
ck(94,[a+b for a,b in combinations(counter,2) if counter[a]|counter[b]=={1,2}],['PQ'],'P dan Q','Coverage of two concrete counterexamples, their semantics assessed manually.')
seqs=[('R',)+middle+('Y',) for middle in product('RPY',repeat=3) if all(a!=b for a,b in zip(('R',)+middle,middle+('Y',))) and 'P'in middle]
ck(95,[''.join(x) for x in seqs],['RPRPY','RPYRY','RPYPY','RYRPY','RYPRY'],'5','All27 middle triples, fixed ends, neighbor and inclusion conditions.')
known={'N':(1,2,3,4),'M':(1,3,4,5),'R':(3,4,6,5)}
base=sum(g<approach for g,approach,consent,helped in known.values())+sum(consent<helped for g,approach,consent,helped in known.values())
ck(96,(base,[permit for permit in (4,7) if base+int(2<1)+int(permit<6)==6]),(5,[4]),'izin Oki pada 4','Six correct temporal relations force the hidden consent time.')
orders=[]
for seq in permutations('ABCDE'):
 pos={x:seq.index(x) for x in seq}
 if pos['A']<pos['D'] and pos['B']<pos['D'] and pos['C']<pos['E'] and pos['D']<pos['E']:orders.append(''.join(seq))
ck(97,len(orders),8,'8','All120 story-clip orders filtered by four explicit precedence relations.')
ck(99,set(product([0,1],repeat=2))-{(1,1),(1,0),(0,1)},{(0,0)},'Mira tidak mengembalikan','Fourth distinct binary combination; completeness supplied by scenario.')
cover={'A':set('TR'),'B':set('RS'),'C':set('TS'),'D':set('T')};cost={'A':2,'B':3,'C':3,'D':1}
plans=[(cost[a]+cost[b],a+b) for a,b in combinations(cover,2) if cover[a]|cover[b]==set('TRS')]
minimum=min(b for b in range(10) if sum(c<=b for c,pair in plans)>=2)
ck(100,(minimum,[pair for c,pair in plans if c<=minimum]),(5,['AB','AC','BD']),'5 kupon','At least two distinct complete alternatives; budget threshold rather than one cheapest pair.')
print(json.dumps({'models':len(checks),'questions':[x['question'] for x in checks],'passed':len(checks),'scope':'Finite stated constraints; no empirical calibration or proof of performance interpretation.'},ensure_ascii=False))
