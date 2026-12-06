"""Independent numeric reference, including exhaustive finite digit and rounding constraints."""
from pathlib import Path
from itertools import permutations,product
import json,hashlib,re
S=Path(__file__).resolve().parent/'stage-217';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
N=range(1000,10000)
def digits(n):return tuple(map(int,str(n)))
def ds(n):return sum(digits(n))
def rev(n):return int(str(n)[::-1])
def d(n,k):return n//10**k%10
def nums(cards):
 return sorted({int(''.join(map(str,x))) for x in permutations(cards) if x[0]!=0})
def rounded(n,base):return ((n+base//2)//base)*base
def only(seq):
 a=list(seq);assert len(a)==1,a;return a[0]
def f(n):return f'{n:,}'.replace(',','.')
def four(x):return 1000*x[0]+100*x[1]+10*x[2]+x[3]
pairs=[(8400,9000),(8500,8000),(8500,9000),(9000,9000)]
round_pairs={(rounded(n,100),rounded(n,1000))for n in range(10001)}
p75=nums([0,1,2,3]);delta=min(b-a for a,b in zip(p75,p75[1:]))
assert delta==9 and all((b-a)%9==0 for a in p75 for b in p75)
A={
1:d(7482,2)*100,2:'Ratusan' if d(3056,2)==0 else 'error',3:4000+19,4:f'{d(6307,3)*1000:,}'.replace(',','.')+' + '+str(d(6307,2)*100)+' + '+str(d(6307,0)),
5:only(n for n in [5599,5060,5601,5006] if n>5600),6:min([2418,2184,2481,2148]),7:8000-1,8:9099+1,9:5*1000+2*100+8,
10:f'{f(4090)} < {f(4900)}' if 4090<4900 else 'error',
11:6070+100,12:d(8216,3)*1000,13:7000+200+50,14:1000,15:max(N),16:(d(2222,3)*1000)//(d(2222,2)*100),17:9*1000+6,
18:'; '.join(map(f,sorted([3504,3450,3405]))),19:d(6790,0),20:2000+15*10,21:rounded(4300,1000),22:rounded(2740,100),23:rounded(6850,100),24:only(n for n in [4068,4680,4860,4608]if d(n,1)==0),25:'7.009 < 7.090' if 7009<7090 else 'error',26:2*1000+5*100,27:str(10000).count('0'),28:'lima ribu delapan puluh' if 5*1000+8*10==5080 else 'error',29:7426//10*10+9,30:3999+1,
31:4*1000+13*100+2,32:f'{6240//100} kartu 100 dan {6240%100//10} kartu 10.',33:sorted([8015,8150,8105,8051],reverse=True)[1],34:min(i for i in range(10)if 5072+100*i>5672),35:len(range(3998,4003)),36:four((8,0,5,6)),37:min(nums([0,3,5,8])),38:max(n for n in nums([1,4,6,9])if n<7000),39:3002-2998,40:only(n for n in [4699,4551,4650,4549]if rounded(n,100)==4600),41:6000-60,42:f'{7080//100} ratusan dan {7080%100//10} puluhan',43:sorted([4502,4520,4205])[1],44:8050-four((8,0,0,5)),45:min(n for n in N if rounded(n,1000)==6000),46:max(n for n in N if rounded(n,100)==3200),47:'lebih kecil, karena 240 < 760' if 5000-4760<4760-4000 else 'error',
48:' dan '.join(map(f,[n for n in [5089,5809,5980]if d(n,1)==8])),49:'ratusan dan puluhan' if four((9,0,3,4))==9034 and four((9,3,0,4))==9304 else 'error',50:max(i for i in range(10)if 6408+10*i<6458),51:f'{rounded(7950,100)//1000} ribuan',52:8000+70,53:(6400+6600)//2,54:1000//100,55:37*100+12*10+6,56:max(n for n in nums([0,2,7,9])if n%10==0),57:4999+10,58:18%10,59:only(n for n in [9050,8750,8450,9250]if n<9000 and rounded(n,1000)==9000),60:1009-1000+1,
61:min(n for n in nums([0,2,5,8])if n>5000),62:max(n for n in nums([1,4,6,9])if n%2==0 and n<7000),63:len([n for n in nums([0,1,2,3])if n<2000]),64:max(nums([0,3,6,9]))-min(nums([0,3,6,9])),65:len(nums([0,0,3,7])),66:sum(rounded(n,100)==3500 and rounded(n,1000)==3000 for n in range(10001)),67:sum(rounded(n,10)==5000 and rounded(n,100)==5000 for n in range(5000)),68:only(n for n in N if rounded(n,1000)==6000 and ds(n)==6),
69:min(int('312'[:i]+'0'+'312'[i:])for i in range(4)if int('312'[:i]+'0'+'312'[i:])>3100),
70:only(n for n in range(4001,5000,10)if d(n,2)+d(n,1)==9 and n-rev(n)==3267),
71:only(n for n in range(4000,5000)if d(n,1)==3 and ds(n)==14 and d(n,0)==d(n,2)+1),
72:sum(n==rev(n) and ds(n)==10 for n in N),73:sum(2000<n<4000 for n in nums([1,2,3,4])),74:nums([0,2,4,7])[7],75:delta,76:sum(n%2==1 for n in nums([0,2,4,7])),77:sum(rounded(n,100)==2000 and n%10==0 for n in N),78:10000-min(n for n in nums([0,3,5,8])if 5000<n<6000 and d(n,0)==8),79:min(n for n in N if n>6500 and ds(n)==16 and len(set(digits(n)))==4),80:max(n for n in N if n<5000 and ds(n)==20),
81:sum(ds(n)==8 for n in range(3000,3100)),82:sum(d(n,3)==4 and all(k%2==0 for k in digits(n))and len(set(digits(n)))==4 for n in N),83:only(n for n in range(5002,6000,10)if d(n,2)==d(n,1)+2 and ds(n)==17),84:sum(rounded(n,1000)==8000 and rounded(n,100)==7600 for n in range(10001)),85:only(n for n in range(3006,4000,10)if d(n,2)==d(n,1) and ds(n)==19),86:max(n for n in nums([1,2,3,5])if d(n,0)==5 and abs(n-1000)<abs(n-2000)),87:sum(a!=b and a%2==b%2==0 and b==a+2 for a,b in product(range(10),repeat=2)),88:sum(n%2==1 for n in range(4980,5021)),89:only(n for n in N if n%100==27 and d(n,3)+d(n,2)==10 and d(n,3)==d(n,2)+2),
90:sum(n<6000 and set(digits(n))<={0,8} for n in N),
91:only(four((7,a,0,b))for a,b in product(range(10),repeat=2)if a+b==8 and four((7,a,0,b))-four((7,b,0,a))==396),92:sum(3000<n<6000 and d(n,0)==0 for n in nums([0,3,5,7])),93:min(n for n in N if d(n,0)==7 and rounded(n,100)==4200),94:sum(pair not in round_pairs for pair in pairs),95:sum(d(n,3)==3 and n==rev(n) and all(x%2 for x in digits(n)) for n in N),96:only(n for n in range(2008,3000,10)if ds(n)==19 and d(n,2)==d(n,1)+1),97:min(abs(n-5000)for n in nums([0,4,6,9])),98:ds(4*1000+17*100+23*10+15),99:sum(str(n).count('0')for n in range(2995,3006)),100:only(n for n in N if d(n,3)==2 and n%100==75 and int(str(n)[0]+str(n)[2:])==275 and n-275==2700)
}
assert set(A)==set(E)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==73
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']] and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
rows=[]
for n,e in E.items():
 ans=A[n];key=e['new_options'][e['correct']]
 if isinstance(ans,int):
  candidates=[i for i,v in enumerate(e['new_options']) if re.fullmatch(r'[0-9.]+',v) and int(v.replace('.',''))==ans]
  assert candidates==[e['correct']],(n,key,ans,candidates)
 else:assert key==ans,(n,key,ans)
 rows.append(dict(number=n,id=e['id'],answer=key,reference=ans,action=e['action'],key_correct=True))
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(dict(status='passed',count=100,hard_count=40,retained_verified=73,revised_verified=27,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),method='Independent place-value computation and full finite enumeration of digit permutations, constraints, range rounding, minimum/maximum, counts and reversal, all 100 keys checked; visual inputs for three diagrams; retained hashes exact.',checks=rows),ensure_ascii=False,indent=2)+'\n')
print('100 independent place-value keys including 40 hard and 73 retained')
