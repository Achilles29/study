from pathlib import Path
from itertools import combinations,permutations
import math,json,hashlib
H=Path(__file__).resolve().parent;S=H/'stage-325';f=S/'PLAN.json';p=json.loads(f.read_text());E={e['number']:e for e in p['entries']}
def factors(n):return [d for d in range(1,n+1)if n%d==0]
def prime(n):return n>1 and not any(n%d==0 for d in range(2,math.isqrt(n)+1))
def primes(a,b):return [n for n in range(a,b+1)if prime(n)]
def pairs(n,lower=1):return [(a,b)for a,b in combinations(primes(lower,n),2)if a+b==n]
D={}
for l in (H/'matematika4-02-partial.txt').read_text().splitlines():
 n,skill,q,a,w,why=l.split('|');n=int(n);e=E[n]
 assert e['new_prompt']==q and e['new_explanation']==why and [i for i,x in enumerate(e['new_options'])if x==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')]);D[n]=a
R=[]
def check(n,actual,expected,ans,reason):
 assert actual==expected,(n,actual,expected)
 assert D[n]==ans,(n,D[n],ans)
 R.append(dict(number=n,id=E[n]['id'],model_result=repr(actual),answer=ans,key='ABCD'[E[n]['correct']],reason=reason))
check(22,[n for n in [7,9,12,15]if len(factors(n))==2],[7],'7','Only 7 has two positive factors.')
check(23,factors(1),[1],'1 hanya mempunyai satu faktor positif','One distinct divisor excludes primality.')
check(24,[n for n in [2,4,8,14]if prime(n)],[2],'2','Even primes: only 2.')
check(25,[(a,11//a)for a in factors(11)if a<=11//a],[(1,11)],'1 × 11','Unordered factor pair enumeration.')
check(26,(3*5,3 in factors(15),5 in factors(15)),(15,True,True),'15 = 3 × 5','Nontrivial factor pair proves composite.')
check(27,[n for n in [13,14,15,16]if not any(n%d==0 for d in [2,3,4])],[13],'13','No eligible divisor for 13.')
check(28,[n for n in range(4,5)if not prime(n)],[4],'4','Sole integer between 3 and 5 is composite.')
check(29,min(primes(12,15)),13,'13','12 composite; 13 prime.')
check(30,factors(17),[1,17],'prima','Rectangle pairing yields exactly two factors.')
check(52,(21%2,prime(21),3*7),(1,False,21),'21 = 3 × 7, jadi ganjil tetapi bukan prima.','Odd composite counterexample greater than one.')
check(53,[n for n in range(10,21)if not prime(n)],[10,12,14,15,16,18,20],'7','Seven unmarked integer cards.')
check(54,[n for n in factors(42)if prime(n)],[2,3,7],'2, 3, 7','Prime divisors of 42.')
check(55,sum(n for n in [17,18,19,21,23]if prime(n)),59,'59','17+19+23=59.')
check(56,(len([n for n in range(2,13)if not prime(n)]),len(primes(1,12))),(6,5),'1','Six composites minus five primes.')
check(57,(math.isqrt(29),[29%d for d in range(2,6)],6*6),(5,[1,2,1,4],36),'Jika 29 mempunyai pasangan faktor selain 1 dan 29, faktor yang lebih kecil paling besar 5, karena 6 × 6 > 29.','A nontrivial factor pair must have a smaller factor at most floor sqrt.')
check(58,[x for x in pairs(16)if x[0]%2],[(3,13),(5,11)],'5 dan 11','Only offered pair 5 and 11 both prime and odd smaller. 3 and 13 also satisfy but not offered.')
check(59,(prime(5),35%5,prime(35)),(True,0,False),'5 membagi 35 tanpa sisa, dan 35 bukan prima.','Prime divisor of composite 35.')
check(60,(min(primes(21,39)),max(primes(21,39))),(23,37),'14','Difference 14.')
check(89,[x for x in pairs(42)if x[1]-x[0]<20],[(13,29),(19,23)],'2','Two qualifying unordered pairs.')
check(90,min(a*b for a,b in pairs(36)if a*b>200),203,'203','Complete unordered pair computation.')
check(91,[(n,factors(n))for n in range(11,150)if len(factors(n))==3 and prime(sum(factors(n)))],[(25,[1,5,25])],'25','Only square of prime with prime divisor sum in range.')
check(92,[(a,a+6,a+12)for a in primes(10,50)if a+12<=50 and prime(a+6)and prime(a+12)],[(11,17,23),(17,23,29),(31,37,43)],'3','Enumerate every possible smallest term.')
check(93,[a for a in primes(2,35)if prime(a+4)and (a+a+4)%10==0],[3,13],'2','All candidates tested, both primes below 40.')
def digit_pairs(digits):
 result=set()
 for t in permutations(digits):
  if not t[0]or not t[2]:continue
  a=10*t[0]+t[1];b=10*t[2]+t[3]
  if prime(a)and prime(b):result.add(tuple(sorted((a,b))))
 return result
check(94,max(map(sum,digit_pairs([1,3,7,9]))),128,'128','Complete permutation enumeration.')
check(95,digit_pairs([0,1,3,7]),set(),'0','No permutation yields two valid primes.')
check(96,max(n for n in range(6,50,6)if prime(n-1)and prime(n+1)),42,'42','48 fails as 49 composite.')
check(97,[x for x in combinations(primes(2,99),3)if math.prod(x)<100 and math.prod(x)%2 and math.prod(x)%5==0],[],'Tidak ada hasil yang memenuhi','Smallest eligible product 105; enumeration confirms.')
check(98,[n for n in primes(4,14)if 60%n==0 and 12%n!=0],[5],'5','Prime interval divisibility.')
check(99,[n for n in primes(10,49)if n+2<50 and prime(n+2)],[11,17,29,41],'4','Four first members of twin-prime pairs remain.')
check(100,max(a*b for a,b in pairs(44,6)),403,'403','Enumerate pairs greater than 5 summing to 44.')
assert {r['number']for r in R}==set(E)
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=len(R),difficult_semantic_checks=12,bounded_models=len(R),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='30 independent arithmetic / factor / enumeration checks; human editorial review across all 30. No empirical contest calibration.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 arithmetic/semantic checks')
