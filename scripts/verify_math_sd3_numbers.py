import csv,pathlib,itertools,json,hashlib,collections
p=pathlib.Path('/www/wwwroot/study/docs/kurikulum/kelas-03-sd/bank-soal/matematika/01-bilangan-cacah-sampai-10-000/impor.csv');rows=list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')));answers=[int(r[r['kunci'].lower()].replace('.','')) for r in rows[60:]]
def digits(n):return [int(c) for c in str(n)]
def candidates(cards):return [n for n in range(1000,10000) if sorted(str(n))==sorted(cards)]
def rnd(n,k):return (n//k+(n%k>=k/2))*k
solutions=[]
solutions.append(min(n for n in candidates('0258') if n>5000))
solutions.append(max(n for n in candidates('1469') if n<7000 and n%2==0))
solutions.append(len([n for n in candidates('0123') if n<2000]))
a=candidates('0369');solutions.append(a[-1]-a[0])
solutions.append(len(candidates('0037')))
solutions.append(sum(rnd(n,100)==3500 and rnd(n,1000)==3000 for n in range(10001)))
solutions.append(sum(rnd(n,10)==5000 and rnd(n,100)==5000 for n in range(5000)))
a=[n for n in range(1000,10000) if rnd(n,1000)==6000 and sum(digits(n))==6];assert len(a)==1;solutions.append(a[0])
a=[]
for n in range(1000,10000):
 s=str(n)
 for i,c in enumerate(s):
  if c=='0' and s[:i]+s[i+1:]=='312' and n>3100:a.append(n)
solutions.append(min(a))
a=[]
for n in range(4000,5000):
 a0,b,c,d=digits(n)
 if d==1 and b+c==9 and n-int(str(n)[::-1])==3267:a.append(n)
assert len(a)==1;solutions.append(a[0])
a=[n for n in range(4000,5000) if digits(n)[2]==3 and sum(digits(n))==14 and digits(n)[3]==digits(n)[1]+1];assert len(a)==1;solutions.append(a[0])
solutions.append(sum(str(n)==str(n)[::-1] and sum(digits(n))==10 for n in range(1000,10000)))
solutions.append(sum(2000<n<4000 for n in candidates('1234')))
solutions.append(candidates('0247')[7])
a=candidates('0123');solutions.append(min(b-a for a,b in zip(a,a[1:])))
solutions.append(sum(n%2==1 for n in candidates('0247')))
solutions.append(sum(rnd(n,100)==2000 and n%10==0 for n in range(1000,10000)))
solutions.append(10000-min(n for n in candidates('0358') if 5000<n<6000 and n%10==8))
solutions.append(min(n for n in range(6501,10000) if sum(digits(n))==16 and len(set(str(n)))==4))
solutions.append(max(n for n in range(1000,5000) if sum(digits(n))==20))
solutions.append(sum(str(n).startswith('30') and sum(digits(n))==8 for n in range(1000,10000)))
solutions.append(sum(str(n).startswith('4') and all(d%2==0 for d in digits(n)) and len(set(str(n)))==4 for n in range(1000,10000)))
a=[n for n in range(5000,6000) if n%10==2 and digits(n)[1]==digits(n)[2]+2 and sum(digits(n))==17];assert len(a)==1;solutions.append(a[0])
solutions.append(sum(rnd(n,1000)==8000 and rnd(n,100)==7600 for n in range(10001)))
a=[n for n in range(3000,4000) if digits(n)[1]==digits(n)[2] and n%10==6 and sum(digits(n))==19];assert len(a)==1;solutions.append(a[0])
solutions.append(max(n for n in candidates('1235') if n%10==5 and abs(n-1000)<abs(n-2000)))
solutions.append(sum(n//10%10==0 and n%10==n//100%10+2 and n%2==0 and n//100%10%2==0 for n in range(2000,3000)))
solutions.append(sum(n%2==1 for n in range(4980,5021)))
a=[n for n in range(1000,10000) if n%100==27 and sum(digits(n)[:2])==10 and digits(n)[0]-digits(n)[1]==2];assert len(a)==1;solutions.append(a[0])
solutions.append(sum(set(str(n))<=set('08') for n in range(1000,6000)))
a=[n for n in range(7000,8000) if n//10%10==0 and digits(n)[1]+digits(n)[3]==8 and n-int(str(n)[0]+str(n)[3]+str(n)[2]+str(n)[1])==396];assert len(a)==1;solutions.append(a[0])
solutions.append(sum(3000<n<6000 and n%10==0 for n in candidates('0357')))
solutions.append(min(n for n in range(1000,10000) if rnd(n,100)==4200 and n%10==7))
solutions.append(sum(not any(rnd(n,100)==a and rnd(n,1000)==b for n in range(10001)) for a,b in [(8400,9000),(8500,8000),(8500,9000),(9000,9000)]))
solutions.append(sum(all(d%2==1 for d in digits(n)) and str(n)==str(n)[::-1] for n in range(3000,4000)))
a=[n for n in range(2000,3000) if n%10==8 and digits(n)[1]==digits(n)[2]+1 and sum(digits(n))==19];assert len(a)==1;solutions.append(a[0])
solutions.append(min(abs(n-5000) for n in candidates('0469')))
n=4000+1700+230+15;solutions.append(sum(digits(n)))
solutions.append(sum(str(n).count('0') for n in range(2995,3006)))
a=[n for n in range(2000,3000) if n%100==75 and n-275==2700];assert len(a)==1;solutions.append(a[0])
assert len(solutions)==40
assert solutions==answers,[(i+61,a,s) for i,(a,s) in enumerate(zip(answers,solutions)) if a!=s]
# Numeric options must represent four distinct values.
for i,r in enumerate(rows,1):
 options=[r[c] for c in 'abcd']
 if all(x.replace('.','').isdigit() for x in options):assert len({int(x.replace('.','')) for x in options})==4,i
assert collections.Counter(r['kunci'] for r in rows)==dict.fromkeys('ABCD',25)
print(json.dumps({'independently_recomputed_hard_answers':40,'key_mismatches':0,'duplicate_numeric_options':0,'key_distribution':dict(collections.Counter(r['kunci'] for r in rows))}))
