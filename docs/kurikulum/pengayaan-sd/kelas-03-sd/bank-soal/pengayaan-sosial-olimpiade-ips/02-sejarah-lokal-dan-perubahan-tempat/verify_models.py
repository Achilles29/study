"""Model terbatas soal rekaan, bukan pembuktian seluruh semantik atau kesulitan."""
from itertools import product,permutations,combinations
from functools import lru_cache
from datetime import date,timedelta
checks=[]
def ck(n,label,ok):
 assert ok,(n,label)
 checks.append((n,label))
orders61=[''.join(p)for p in permutations('ABCD')if p.index('A')<p.index('C')and p.index('B')<p.index('C')and p.index('B')<p.index('D')]
ck(61,'all compatible event orders',set(orders61)=={'ABCD','ABDC','BACD','BADC','BDAC'})
ck(62,'two month bounds',[(b,b-2,b+1)for b in range(1,13)if b-2>=4 and b+1<=7]==[(6,4,7)])
# Claim-specific provenance. Copy edges deliberately differ between year and material.
roots63={'year':{'A':{'A'},'D':{'D'}},'roof':{'D':{'D'}}}
for claim in roots63:
 src=roots63[claim];src['B']=set(src['A']if claim=='year'else src['D']);src['C']=set(src['B']);src['E']=set(src['D'])
ck(63,'distinct firsthand roots per claim',len(set.union(*roots63['year'].values()))==2 and len(set.union(*roots63['roof'].values()))==1)
pairs64=[(r,l)for r,l in product(range(2015,2020),range(2020,2025))if l-r>=5]
ck(64,'all road/library year pairs',len(pairs64)==15 and [sum(r==y for r,l in pairs64)for y in range(2015,2020)]==[5,4,3,2,1])
def age(born,at):return at.year-born.year-((at.month,at.day)<(born.month,born.day))
ck(65,'birthday before photo and upload interval',age(date(2009,7,15),date(2018,6,30))==8 and (date(2024,6,30).year-date(2018,6,30).year)==6)
occupancy66={2010:{'Balai':'P','Toko':'Q'},2015:{'Balai':'Q','Toko':'R'}}
def at66(year):return occupancy66[max(y for y in occupancy66 if y<=year)]
ck(66,'fixed building IDs and changing functions',at66(2012)['Balai']=='P'and at66(2020)['Balai']=='Q'and at66(2010)['Toko']=='Q')
worlds67=[t for t in product((2014,2015),(2015,2016),(2016,2017))if t[0]<t[1]<t[2]and t[2]-t[0]==2 and t[2]<2017]
ck(67,'all linked year domains',worlds67==[(2014,2015,2016)])
ck(68,'first object appearance and sealed envelope',[y for y in range(2018,2025)if y>=2020 and y<=2022]==[2020,2021,2022])
start69=2018-2-1;use69=2018-2
ck(69,'building/use/ceremony and intervening photograph',(start69,use69)==(2015,2016)and use69<2017<2018)
worlds70=[t for t in product((False,True),repeat=3)if sum(not x for x in t)==1 and t[0]and not all(t)]
ck(70,'exactly one incorrect claim after date authenticated',set(worlds70)=={(True,False,True),(True,True,False)})
# 71: proposal vs execution, cause vs intention/experience: full manual source-language reading.
original72=set(range(8));new72={'n0','n1','n2'}
installed72=(original72-{0,1,2})|new72
installed72=(installed72-{'n0','n1'})|{0,1}
installed72=(installed72-{3})|{'n3'}
ck(72,'identity preserved through removal, return and later replacement',len(installed72&original72)==6 and len(installed72-original72)==2 and len(installed72)==8)
common73=set(range(2014,2022,2))&set(range(2014,2022,3));common73={y for y in common73 if y>2014}
ck(73,'explicit fictional calendars then school opening',common73=={2020}and next(iter(common73))-2==2018)
ck(74,'same reference despite differently scaled drawings',6*3==9*2 and 6==3*2 and 9==3*3)
edges75=[('B','M'),('M','L'),('L','B'),('M','J'),('J','B')]
worlds75=[]
for seq in permutations('BMLJ'):
 truth=[seq.index(a)<seq.index(b)for a,b in edges75]
 if truth.count(False)==1:worlds75.append((''.join(seq),truth.index(False)))
ck(75,'unique false chronological source and both repaired histories',set(worlds75)=={('MLJB',0),('MJLB',0)})
sets76=[set(range(2010,2014)),set(range(2012,2016)),set(range(2015,2018))]
ck(76,'distinct years and two-activity years',len(set.union(*sets76))==8 and [y for y in range(2010,2018)if sum(y in s for s in sets76)==2]==[2012,2013,2015])
old77=set('abcd');worlds77=[]
# a/b are authenticated common; d demolished. x is authenticated later-built.
for extra in (set(),{'c'}):
 newer=set('abx')|extra
 newer|={f'z{k}'for k in range(5-len(newer))}
 worlds77.append(len(old77|newer))
ck(77,'union range with verified demolition and later construction',set(worlds77)=={6,7})
coverage78={'A':(1,{'function'}),'B':(3,{'year','purpose'}),'C':(2,{'function','steps'}),'D':(1,{'year','steps'})}
plans78=[]
for n in range(1,5):
 for ss in combinations(coverage78,n):
  if set.union(*(coverage78[k][1]for k in ss))=={'year','purpose','function','steps'}:plans78.append((sum(coverage78[k][0]for k in ss),n,''.join(ss)))
ck(78,'lexicographic reading time then number of sources',min(plans78)==(5,2,'BC')and (5,3,'ABD')in plans78)
well79=2019-5;library79=well79+3;market79=library79+2
ck(79,'linked historical stages without asserting same day',(well79,library79,market79)==(2014,2017,2019))
ranges80={'A':(2010,2013),'B':(2012,2016),'C':(2014,2018),'D':(2015,2020)}
plans80=[]
for n in range(1,5):
 for ss in combinations(ranges80,n):
  if all(sum(ranges80[k][0]<=y<=ranges80[k][1]for k in ss)>=2 for y in (2013,2014,2015)):plans80.append((n,''.join(ss)))
ck(80,'minimum two-resident coverage across every candidate year',min(plans80)==(3,'ABC')and plans80==[(3,'ABC'),(4,'ABCD')])
# Residence still does not prove witnessing: manual qualifier.
# Known triple belongs to project0, other early cards initially project1,2,3.
counts81=set()
for m1,m2 in product(range(6),repeat=2):
 if m1==m2 or m1==0 or m2==0:continue
 counts81.add(len({0,1,2,3,m1,m2}))
ck(81,'minimum and maximum distinct projects with three known matching stages',min(counts81)==4 and max(counts81)==6)
ck(82,'old whole building count remains two possible values',{4-(2+side)for side in (1,3)}=={-1,1})
fixed83={'A':2010,'B':2012,'C':2014,'D':2016};repairs83=[]
for label,year in product('BC',(2011,2013,2015)):
 data=dict(fixed83);data[label]=year
 if data['A']<data['C']<data['B']<data['D']:repairs83.append((label,year))
ck(83,'all single-label repairs',set(repairs83)=={('B',2015),('C',2011)})
births84=(date(2009,8,1),date(2011,5,1),date(2012,7,1))
worlds84=[(y,tuple(age(b,date(y,6,30))for b in births84))for y in (2017,2018,2019)]
ck(84,'inverse photo year from three age floors then library opening',worlds84==[(2017,(7,6,4)),(2018,(8,7,5)),(2019,(9,8,6))]and [y+2 for y,ages in worlds84 if sum(ages)==20]==[2020])
actual85=[y for y in range(2013,2022)if y!=2017]
ck(85,'elapsed anniversary age differs from count of actual celebrations',2021-2012==9 and len(actual85)==8 and actual85[-1]==2021)
worlds86=[(a,b,c)for a,b,c in product(range(2010,2016),range(2010,2020),(2015,2016))if b==a+3 and b>2013 and b<c]
ck(86,'all bounded three-event histories',worlds86==[(2011,2014,2015),(2011,2014,2016),(2012,2015,2016)])
old87=set(range(8));mid87=set(range(6))|{8,9,10};totals87=set()
# two outsiders:7 is a returner from old87;11 never attended old87.
for retain in combinations(mid87,5):totals87.add(len((set(retain)|{7,11})&old87))
ck(87,'returner plus uncertain composition of five retained attendees',totals87=={3,4,5,6})
alias_counts88={len(set(p))for p in product(range(5),repeat=5)if all(p[i]!=p[(i+1)%5]for i in range(5))}
ck(88,'minimum physical building identities under five photograph inequalities',alias_counts88=={3,4,5})
dates89=[d for d in (date(2018,4,3),date(2018,3,4))if d>=date(2018,3,20)]
ck(89,'ambiguous date format constrained by object existence then seven days',dates89==[date(2018,4,3)]and dates89[0]+timedelta(days=7)==date(2018,4,10))
# 90: intention, superseded plan, cancellation and unidentified gathering: manual.
worlds91=[]
for year,roof,closure in product((2014,2015),('wood','tile'),(2015,2016,2017)):
 statements=[year==2014 and roof=='wood',year==2015 and closure==2016,roof=='tile'and closure==2016]
 if statements.count(False)==1:worlds91.append((year,roof,closure))
ck(91,'exactly one mistaken narrator, not one mistaken sentence',worlds91==[(2015,'tile',2016)])
# Explicit disjoint membership cells: onlyA2/onlyB4/onlyC3/AB3/AC2/BC1/ABC1.
cells92={'A':2,'B':4,'C':3,'AB':3,'AC':2,'BC':1,'ABC':1}
counts92={group:sum(n for cell,n in cells92.items()if set(group)<=set(cell))for group in ('A','B','C','AB','AC','BC','ABC')}
ck(92,'membership counts include the common triple',counts92=={'A':8,'B':9,'C':7,'AB':4,'AC':3,'BC':2,'ABC':1}and sum(cells92.values())==16)
layouts93=[''.join(p)for p in permutations('ABCD')if p.index('A')<p.index('B')and p.index('C')<p.index('D')and p[0]!='A'and p[-1]!='D']
ck(93,'all artifact layouts respecting four constraints',set(layouts93)=={'CDAB','CADB'})
# 94: faithful quotation and provenance, full manual reading.
p95=9*60+12+2;q95=9*60+13-3
ck(95,'different camera offsets reverse printed order',p95==554 and q95==550 and p95-q95==4)
worlds96=tuple(combinations(range(2015,2019),2))
def state96(world,y):return sum(t<=y for t in world)
@lru_cache(None)
def depth96(states):
 if len(states)<=1:return 0
 best=100
 for y in range(2015,2019):
  groups=[tuple(w for w in states if state96(w,y)==s)for s in range(3)];groups=[g for g in groups if g]
  if len(groups)<=1:continue
  best=min(best,1+max(depth96(g)for g in groups))
 return best
ck(96,'minimax adaptive archive inspection for two changes',depth96(worlds96)==3)
worlds97=[(a,b,c)for a,b,c in product(range(10),repeat=3)if b==a+2 and c>b and a+b+c==15]
ck(97,'all missing last-digit histories',worlds97==[(2,4,9),(3,5,7)])
oldnorth98=set(range(5));oldsouth98={5,6,7};worlds98=[]
for newnorth in combinations(range(8),4):
 nn=set(newnorth)
 if len(nn&oldsouth98)==1:worlds98.append((len(oldnorth98-nn),len(nn-oldnorth98)))
ck(98,'closed cohort: gross changed-side count differs from net regional change',set(worlds98)=={(2,1)}and {a+b for a,b in worlds98}=={3})
worlds99=[p for p in permutations(range(2014,2018))if p[0]<p[1]and p[2]not in(2014,2017)and p[3]>p[2]and ((p[0]==2014)+(p[1]==2017)==1)]
ck(99,'one true supplementary label and unresolved middle photo years',worlds99==[(2014,2015,2016,2017),(2014,2016,2015,2017)])
ck(100,'two visible object time bounds; off-frame tree gives no absence constraint',[y for y in range(2013,2021)if 2014<=y<=2017 and y>=2016 and y<=2019]==[2016,2017])
if __name__=='__main__':
 for n,label in checks:print(f'{n}: OK — {label}')
 print(f'{len(checks)} aspek berhingga lulus; semantik sumber, pertanyaan wawancara, tingkat sulit, dan klaim sebab dibaca manual.')
