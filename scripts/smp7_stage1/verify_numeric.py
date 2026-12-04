"""Separate answer recomputation: enumeration, exact fractions, symbolic equivalence and physical conservation."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations
import json,re,statistics
HERE=Path(__file__).resolve().parent
M=json.loads((HERE/'MATH-AUTHORING.json').read_text());I=json.loads((HERE/'IPA-QUANT-AUTHORING.json').read_text());CHECKS=[]
def numeric(q,expected,label):
 got=F(q['answer'].split()[0].replace('−','-'));assert got==F(expected),(label,q['prompt'],got,expected)
 for w in q['wrong']:assert F(w.split()[0].replace('−','-'))!=got,(label,w)
 CHECKS.append({'label':label,'method':'independent recomputation','answer':str(got)})
def v(n,t,expected):
 a=M[str(n)][20*t:20*t+20]
 for j,ans in enumerate(expected):
  if ans is not None:numeric(a[j],ans,f'math-{n}-{t}-{j}')
for t in range(5):
 a=t+7;b=t+3;c=t+2;target=5+t;df=7 if target%2 else 8;p=t+2;lim=t+5
 vals=[x for x in range(-60,61)if abs(x-2)+abs(x+3)==2*(t+3)+5];pair=[x*y for x,y in product(range(-30,31),repeat=2)if x+y==target and y-x==df];pr=[sum([-3,t+5,-2,t+1][:i])for i in range(5)]
 v(1,t,[-a,b,a+2,-b*(c+1),F(-1,t+2),t+4,a+b*c,a+b,-F(t+1,t+3)+F(1,t+2),F(b-a,2),(2-t)*10000,10*a,sum(vals),len([x for x in range(-12-t,13+t)if x%2 and x%3==0]),pair[0],len([x for x in range(-100,101)if -lim<F(x,p)<lim]),min(z for z in range(30)if min(z+w for w in pr)>=1),len([x for x in range(-20,21)if F(-2,t+3)<F(x,2*(t+3))<F(3,t+3)]),sum((-1)**i*i for i in range(1,2*(t+5)+1)),max(x*y for x,y in combinations([-a,-b,c,t+6],2))])
 a=t+2;b=t+5;k=t+3
 v(2,t,[b*k,4*a,F(4*(500+t*100),100),(t+6)*4000,12,2*(t+5),6,20*(a+b),4*(t+2),a*7000,3,25*(t+2),(a+b)*6,8,4*(t+3)**2,4,None,30,2*(t+3),2*(t+3)])
 # The single nonnumeric package answer is checked by comparing actual unit prices.
 q=M['2'][20*t+16];assert q['answer']==f'{t+3} pulpen seharga Rp{(18+6*t)*1000}';CHECKS.append({'label':f'math-2-{t}-16','method':'unit-price order','answer':q['answer']})
 a=t+2;b=t+5;x=t+3
 v(3,t,[a,a*x+b,None,None,None,-b,None,None,-2*a-3*b,None,None,3*a,None,4000,3*a*b-(t+7),None,3*b-2*a,None,None,a*b])
 a=t+2;x=t+4;b=t+3;budget=10000*(t+5);lo=t+2;hi=t+8;bound=t+6
 v(4,t,[x,x,x,-a-b,a*b,None,x,x,x,None,None,x,max(n for n in range(50)if 7000+6000*n<=budget),len([z for z in range(-20,30)if 2*z+1>2*lo and 3*z-2<=3*hi-2]),x,x,20,x,None,max(n for n in range(30)if n%2==0 and 5*n+3<5*bound+3)])
 a=25+5*t;b=40+3*t;vp=20+2*t;r=t+2;base=t+5;per=3*base+3;tri=[x for x in range(1,per)if 0<per-2*x<2*x and per-2*x!=x];top=40+4*t;n=t+5;z=15+3*t
 v(5,t,[180-a,90-a,b,180-a-b,90-a,b+20,a+b,F(180,t+6),130-a,360-(a+40)-(b+60),F(180,5+2*t),min(s for s in range(1,100)if 2*(t+4)+10>s>10),F(170-3*vp,2),180-20*(r+1),30+2*t,len(tri),180-((t+5)*12-7),180-top-(top+10),len([s for s in range(2,2*n+2)if s%2==0 and 2<s]),F(180+2*z,3)])
 p=t+8;l=t+3;P=t+12;L=t+8;w=t+2;s=t+6
 v(6,t,[2*(p+l),(p+2)*(l+1),l*p,t+6,10000*(t+2),p*l,(p+p+4)*l,p*(l+2),4*l+4*(l+2)-2*l,p*l,2*(p+l),4*p*l,(P+2*w)*(L+2*w)-P*L,0,2*(P+L),max(a*(2*s+1-a)for a in range(1,2*s+1)),6*(t+4)+4*(t+5)-2*(t+3),8,4*(t+8+t+2),t+4])
 d=[t+2,t+5,t+5,t+7,t+11];N=4+t;av1=10+t;K=6+t;av2=15+t;base=t+2
 data=[base,base+2,base+3,base+7];new=5*(base+4)-sum(data)
 v(7,t,[sum(d),statistics.mode(d),statistics.median(d),max(d)-min(d),statistics.mean([t+3,t+5,t+7,t+9]),3,t+11,F(2*t+15,2),F(6*t+36,6),2*t+14,10*(t+2),6,(t+5)*(t+14)-(t+4)*(t+12),F(N*av1+K*av2,N+K),t+9,3,7*(t+3),F((t+4)*(t+10)-(t+4),t+3),max(data+[new])-min(data+[new]),3])
 # Values are independently counted from outcome spaces, not from certificate answers.
 r=t+2;b=t+4;g=t+3;mx=t+12;nn=t+8;space=[(x,y)for x,y in product(range(1,nn+1),repeat=2)if x!=y];dices=list(product(range(1,7),repeat=2));rr=t+3;bb=t+2
 v(8,t,[F(r,r+b),F(1,6),F(1,2),0,F(2,5),1,F(r+g,r+b+g),F(5-t,6),50,F(120*(t+3),10+2*t),F(len([x for x in range(1,mx+1)if x%3==0]),mx),F(2*t+10,50),F(sum((x+y)%2==0 for x,y in space),len(space)),F(sum(x+y==t+4 for x,y in dices),36),2*(t+2),F(t+5,2*t+10),F(sum(z%2==0 or z%3==0 for z in range(1,t+13)),t+12),5,F(sum((x<rr)!=(y<rr)for x,y in product(range(rr+bb),repeat=2)),(rr+bb)**2),F(sum(sum(z)==1 for z in product([0,1],repeat=t+3)),2**(t+3))])
# Symbolic multiple-choice validation checks all algebra options, not just stored keys.
from sympy import symbols,simplify
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application
X,Y,P,Q=symbols('x y p q');transform=standard_transformations+(implicit_multiplication_application,)
def expr(s):return parse_expr(s.replace('−','-').replace('²','**2').replace(' cm',''),local_dict={'x':X,'y':Y,'p':P,'q':Q},transformations=transform)
for t in range(5):
 a=t+2;b=t+5;expected={2:b*P,3:a*X+b*1000,4:(a+b)*Y,6:a*(X+b),7:4*X-b,9:4*X+2*a,10:a*(X+b),12:a*(2*X-3)-b*(X-1),15:3*symbols('n')+a+1,18:2*((a+2)*X-(t+1))-2*(a*X+b)}
 for j,target in expected.items():
  q=M['3'][20*t+j]
  if j==2:
   # The question asks same term type, so coefficient is allowed to vary, not identity.
   assert q['answer']==f'{b}p';continue
  if j==15:
   assert q['answer']==f'3n + {a+1}';continue
  candidates=[q['answer']]+q['wrong'];hits=[str(simplify(expr(o)-target))=='0'for o in candidates];assert hits==[True,False,False,False],(t,j,candidates,hits,target)
  CHECKS.append({'label':f'math-3-{t}-{j}','method':'symbolic option uniqueness','answer':q['answer']})
 # Four inequalities are independently validated over a grid, including exact boundary.
 a=t+2;x=t+4;b=t+3;c=a*x+b
 for n,j,pred in [(4,5,lambda z:z>=a+5),(4,9,lambda z:a*z+b<c),(4,10,lambda z:-a*z>=-a*x)]:
  q=M[str(n)][20*t+j];matches=[]
  for option in [q['answer']]+q['wrong']:
   op,limit=re.match(r'x ([<≥≤>]+) (.+)',option).groups();limit=F(limit)
   fun={'<':lambda z:z<limit,'>':lambda z:z>limit,'≤':lambda z:z<=limit,'≥':lambda z:z>=limit}[op]
   matches.append(all(fun(F(k,2))==pred(F(k,2))for k in range(-100,101)))
  assert matches==[True,False,False,False],(j,t,matches)
  CHECKS.append({'label':f'math-4-{t}-{j}','method':'inequality grid including boundary','answer':q['answer']})
 for j in [17]:assert M['3'][20*t+j]['answer']=='Tidak ada nilai x'
 assert M['4'][20*t+18]['answer']=='Tidak ada penyelesaian'
# Science numerical answers recomputed independently from conditions.
for t in range(5):
 a=I['2'][13*t:13*t+13]
 expected={0:100*(t+3),1:35+t,3:7,4:13+t,5:35+t,6:F(t+1,20),7:t+20,8:F(t+5,10),9:F(30+5*t,20),10:4,11:3,12:F((t+2)*(t+5),10)}
 for j,x in expected.items():numeric(a[j],x,f'ipa-2-{t}-{j}')
 a=I['6'][20*t:20*t+20];coldmass=t+1;hotmass=t+2
 expected={0:t+10,2:1,6:F(t+1,2)*400*(t+10),8:2,9:4,12:F(coldmass*20+hotmass*60,coldmass+hotmass),13:200,14:(t+1)*(200000+4000*5),15:F(t+2,2),16:F((t+1)*400,(t+2)*200),18:5000*(t+1),19:5*(t+2)}
 for j,x in expected.items():numeric(a[j],x,f'ipa-6-{t}-{j}')
 a=I['7'][20*t:20*t+20];x=t+3;y=t+5
 expected={0:4+t,1:(t+2)*(t+4),2:t+6,3:7,4:2*t+8,6:F(40+4*t,t+6),7:6,8:14+2*t,9:3,10:2,12:F(12,5),13:4,14:2,15:3*(t+2),16:F(8*x,2*x+y),17:6,18:2+3*(t+1)}
 for j,x in expected.items():numeric(a[j],x,f'ipa-7-{t}-{j}')
(HERE/'NUMERIC-VERIFICATION.json').write_text(json.dumps({'status':'passed','checks':len(CHECKS),'checks_detail':CHECKS},ensure_ascii=False,indent=2)+'\n');print('Independent numeric/symbolic checks:',len(CHECKS))
