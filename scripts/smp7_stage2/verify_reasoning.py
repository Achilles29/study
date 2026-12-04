"""Separate arithmetic/constraint checks bound to actual authored answers."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import json,math
from build import merged
HERE=Path(__file__).resolve().parent
checks=[]
def check(label,condition,calculation):
 assert condition,(label,calculation)
 checks.append({'check':label,'calculation':json.loads(json.dumps(calculation,default=str)),'status':'passed'})
def answer(s,n,no,fragment):
 q=merged(s,n)[no-1];assert 'existing'not in q
 check(f'{s}/{n}/{no}: answer binding',fragment in q['answer'],q['answer'])
 return q
def clock(m):return f'{m//60}.{m%60:02d}'
# English: elapsed times and conjunctions, rather than interpreting a habit as a promise.
finish=2*60+15+30;stop=finish+10
check('library duty and bus margin',finish==165 and stop==175 and 180-stop==5,{'finish':clock(finish),'stop':clock(stop),'margin_minutes':180-stop})
answer('bahasa-inggris',2,66,'At '+clock(finish));answer('bahasa-inggris',2,67,'At '+clock(stop))
check('Mina replacement keeps three sessions',len({'Monday','Wednesday','Friday'}-{'Wednesday'}|{'Thursday'})*20==60,'3 × 20 = 60 minutes')
answer('bahasa-inggris',2,77,'Sixty minutes')
arrive=7*60+12+5;check('canteen closed but club not started',7*60+12>7*60+10 and arrive<7*60+20,{'arrival':clock(arrive)})
answer('bahasa-inggris',2,82,'7.17')
filter_days=[['Monday','Tuesday','Wednesday','Thursday','Friday'][i]for i in range(0,5,2)]
answer('bahasa-inggris',2,91,', '.join(filter_days))
planned=[20,40,40,20];rehearsal=[40,40,40,20]
check('presentation before/after rehearsal',sum(planned)==120 and sum(rehearsal)==140,{'planned_seconds':sum(planned),'rehearsal_seconds':sum(rehearsal)})
answer('bahasa-inggris',8,66,'Two minutes twenty seconds')
# Geography: centimetres, kilometres, longitude, latitude, density, aggregate symbols.
km=Fraction(3*100000,100000);b_cm=Fraction(km*100000,50000)
check('scale conversion',km==3 and b_cm==6,{'km':str(km),'B_cm':str(b_cm)})
answer('ips',2,61,f'{km} km');answer('ips',2,62,f'{b_cm} cm')
routes={'A':(600,False,True),'B':(900,True,True),'C':(750,True,False)}
valid=[k for k,(length,open_,accessible)in routes.items()if open_ and accessible]
check('route criteria together',valid==['B'],valid);answer('ips',2,71,'B.')
P=(-7,110);Q=(-7,112);R=(-5,110)
check('coordinate comparisons',Q[1]>P[1]and Q[0]==P[0]and R[0]>P[0]and R[1]==P[1],{'P':P,'Q':Q,'R':R})
answer('ips',2,81,'Timur');answer('ips',2,82,'utara');answer('ips',2,83,'P dan R')
check('permitted maritime route',18>12,'permitted 18 km, geometric shortest 12 km');answer('ips',2,86,'18 km')
densityA=Fraction(2000,10);densityB=Fraction(3000,30)
check('population versus mean density',densityA==200 and densityB==100 and 3000>2000,{'A_people_per_km2':str(densityA),'B_people_per_km2':str(densityB)})
answer('ips',2,96,'A.');answer('ips',2,97,'Enam');check('dot symbol count',3000//500==6,'3000 / 500 = 6')
# Opportunity cost uses the highest ranked unchosen alternative, not their sum.
ranking={'sepeda':3,'rak':2,'film':1};chosen=max(ranking,key=ranking.get)
next_best=max((x for x in ranking if x!=chosen),key=ranking.get)
check('opportunity cost ranking',chosen=='sepeda'and next_best=='rak',ranking)
answer('ips',3,34,'menata rak')
ranking['film']=Fraction(5,2)
check('opportunity cost changes with ranking',max((x for x in ranking if x!=chosen),key=ranking.get)=='film',{k:str(v)for k,v in ranking.items()})
answer('ips',3,65,'menonton film')
check('loan covers original need but not extended need',7>=5 and 7<10,{'loan_days':7,'original_need':5,'extended_need':10})
answer('ips',3,37,'B,');answer('ips',3,69,'perpanjangan')
need=15*2;check('card material constraint',need==30 and need>20,{'required_sheets':need,'stock':20});answer('ips',3,77,'belum cukup')
unitA=Fraction(20000,5);unitB=Fraction(35000,10)
check('unit price differs from affordable package',unitB<unitA and 20000<=25000<35000,{'unit_A':str(unitA),'unit_B':str(unitB),'remaining_A':25000-20000})
answer('ips',3,49,'B.');answer('ips',3,50,'A.')
a=2+1;b=1+3+1
check('supply chain sequential durations',a==3 and b==5 and b-3==2,{'A_days':a,'B_days':b,'B_without_wait':b-3})
answer('ips',4,71,'tiga hari dibanding lima');answer('ips',4,74,'dua hari')
# Fictional class voting rules: attendance and strictly more than half are separate tests.
check('quorum and majority are distinct',6>=6 and not (3>Fraction(6,2)),{'present':6,'quorum':6,'A':3,'B':2,'abstain':1})
answer('pendidikan-pancasila',5,61,'Ya, enam');answer('pendidikan-pancasila',5,62,'Belum')
for present in (6,7,8):
 threshold=present//2+1
 for votes in range(present+1):
  check(f'strict majority {votes}/{present}',(votes>=threshold)==(2*votes>present),{'votes':votes,'present':present,'minimum_yes':threshold})
plans={'A':(80000,False,None),'B':(95000,True,True),'C':(60000,True,False)}
valid=[k for k,(cost,room,access)in plans.items()if cost<=100000 and room and access]
check('meeting proposal constraints',valid==['B'],valid);answer('pendidikan-pancasila',5,66,'B.')
devices=6;members=12;duration=10;slots=math.ceil(members/devices)
check('equitable device shifts',slots==2 and slots*duration==20 and 30-slots*duration==10,{'shifts':slots,'elapsed':slots*duration,'remaining':30-slots*duration})
answer('pendidikan-pancasila',7,46,'dua giliran');answer('pendidikan-pancasila',7,48,'sepuluh menit')
check('two minute device handover remains feasible',6*2==12 and 12+10==22 and 22<=30,'0–10; 12–22, six members per shift')
answer('pendidikan-pancasila',7,83,'12–22')
# Project statistics: population/sample, ratio/total, feasibility/price.
check('morning survey fraction',Fraction(14,20)==Fraction(7,10),'14/20 = 70% of sampled morning respondents only')
answer('ips',8,61,'14 dari 20 responden pagi')
plans={'A':(150000,False,None),'B':(190000,True,True),'C':(120000,True,False)}
valid=[k for k,(cost,manager,information)in plans.items()if cost<=200000 and manager and information]
check('waste project conjunction',valid==['B'],valid);answer('ips',8,71,'B.')
pre=Fraction(1000,100);post=Fraction(800,80)
check('water totals versus per visitor',pre==post==10 and Fraction(1000-800,1000)==Fraction(1,5),{'before_litres_per_visitor':str(pre),'after':str(post),'total_drop':'20%'})
answer('ips',8,76,'masing-masing 10 liter')
# History verified against the official sources recorded in RESEARCH.json.
dates=[(1945,6,1),(1945,6,22),(1945,8,18)]
check('three-stage history chronology',dates==sorted(dates)and (1945,8,17)<dates[-1],dates)
answer('pendidikan-pancasila',1,1,'Sukarno');answer('pendidikan-pancasila',1,2,'Panitia Sembilan');answer('pendidikan-pancasila',1,3,'18 Agustus 1945')
report={'status':'passed','checks':len(checks),'scope':'Independent computations and explicit answer bindings for selected numeric/constraint/history cases; not a proof of all semantic answers.','details':checks}
(HERE/'REASONING-VERIFICATION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('Reasoning checks passed:',len(checks))
