import csv,itertools,json,pathlib,collections
p=pathlib.Path('/www/wwwroot/study/docs/kurikulum/kelas-03-sd/bank-soal/matematika/02-operasi-bilangan-cacah/impor.csv');r=list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')));actual=[int(x[x['kunci'].lower()]) for x in r[60:]]
def find(f,lo=0,hi=1000):
 a=[n for n in range(lo,hi+1) if f(n)];assert len(a)==1,a;return a[0]
e=[]
e.append(find(lambda a:a-18==246-a+18))
e.append(find(lambda b:b+6-9==24))
e.append(find(lambda b:9*b+6*(6-b)==45,0,6))
e.append(find(lambda x:54+x-(86-x)==12,0,86))
e.append(600-(600-410)-(600-375))
values=[]
for commands in itertools.permutations('ams'):
 n=7
 for c in commands:n=n+3 if c=='a' else n*2 if c=='m' else n-4
 values.append(n)
e.append(max(values)-min(values))
e.append(find(lambda n:(n-8)*3+6==75,8))
e.append(find(lambda box:2*box-7==19)*4)
e.append(find(lambda a:a-25==180-a-35))
e.append(find(lambda n:9*n+2==10*n-7))
e.append(find(lambda a:a>96-a and a-12==96-a+8))
pairs={}
for perm in itertools.permutations([7,11,15,19,23,27]):
 groups=tuple(tuple(sorted(perm[i:i+2])) for i in [0,2,4])
 if all(sum(g)==34 for g in groups):pairs[groups]=1
e.append(len(pairs))
e.append(sum(sum(seq)==16 for seq in itertools.product([3,5],repeat=4)))
e.append(max([40-7+5,40+7-12,40+12-5])-min([40-7+5,40+7-12,40+12-5]))
e.append(find(lambda w:w*4-(10-w)==25,0,10))
e.append(find(lambda n:n%7==0 and n%9==0,51,99))
e.append(max((10*a+b)-(10*c+d) for a,b,c,d in itertools.permutations([1,2,3,4])))
e.append(min((10*a+b)+(10*c+d) for a,b,c,d in itertools.permutations([2,3,5,8])))
e.append(find(lambda big:big*6+(6-big)*4==32,0,6))
e.append(find(lambda n:(n+15)*2==3*n-8))
e.append(min(n for n in range(1001) if n*4+8>(n+7)*3))
e.append(8*7-(8*5+2))
e.append(sum((500+10*d+2)-(200+10*d+5)==297 for d in range(10)))
a=find(lambda n:n-(150-n)==48);e.append(a-15)
e.append(find(lambda n:n+(n+1)+(n+2)==sum(range(1,13))-51)+1)
a=[x+y for x in range(12) for y in range(8) if 5*x+8*y==56];e.append(max(a)-min(a))
w=find(lambda w:6*w+2*2==28,0,6);e.append(8-2-w)
e.append(24+22-40)
e.append(find(lambda b:8*b+4*(5-b)==32,0,5))
e.append(sum(n//7==8 and n%7!=0 for n in range(100)))
e.append(81-(69-28))
e.append(max(a*b+c for a,b,c in itertools.permutations([3,6,9])))
e.append(find(lambda d:95//d==10 and 95%d==5,2,9))
e.append(find(lambda n:n%2==0 and n//2+4-7==18))
e.append(sum(n-sum(map(int,str(n)))==63 and n%2==0 for n in range(10,100)))
e.append(sum(a*b==24 for a,b in itertools.combinations([2,3,4,6,8,12],2)))
e.append(sum(40<n*3+7<60 for n in range(100)))
target=sum([10,14,18,22])//4;e.append(sum(max(0,target-n) for n in [10,14,18,22]))
e.append(sum(n for n in range(1,21) if n%2))
base=sum([27,18,15])-8*7;e.append(min(base+9*a+13*b-14 for a in range(3) for b in range(3) if a+b<=2 and base+9*a+13*b>=14))
assert len(e)==40
assert actual==e,[(i+61,x,y) for i,(x,y) in enumerate(zip(actual,e)) if x!=y]
assert collections.Counter(x['kunci'] for x in r)==dict.fromkeys('ABCD',25)
for i,x in enumerate(r,1):assert len(set(x[k] for k in 'abcd'))==4,i
print(json.dumps({'hard_answers_independently_checked':40,'mismatches':0,'key_distribution':dict(collections.Counter(x['kunci'] for x in r))}))
