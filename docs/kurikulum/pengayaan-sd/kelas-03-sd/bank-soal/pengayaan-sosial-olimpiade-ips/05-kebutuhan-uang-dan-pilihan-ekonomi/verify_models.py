"""Aspek berhingga atas harga/aturan rekaan. Tidak menilai seluruh bahasa atau kalibrasi kesulitan."""
from itertools import product,combinations,permutations
from heapq import heappush,heappop
checks=[]
def ck(n,label,condition):
 assert condition,(n,label)
 checks.append((n,label))
# Units are thousands of rupiah unless a case explicitly uses units of Rp500.
packs61=[(3*p+5*q,p,q) for p,q in product(range(5),repeat=2) if 2*p+3*q<=7]
ck(61,'maximum cards after glue and reserve',max(packs61)==(11,2,1))
starts62=[(w,s) for w,s in product(range(11),repeat=2) if s>=2 and w+2>=4 and (w+2-4+1,s-2)==(3,2)]
ck(62,'reverse two opening balances and internal transfer',starts62==[(4,4)])
coins63=[(a+b+c,a,b,c) for a,b,c in product(range(3),range(4),range(5)) if 4*a+2*b+c==11]
ck(63,'exact minimum coins under stock limits',min(coins63)==(4,2,1,1))
prices64=[(p,e) for p,e in product(range(1,6),repeat=2) if 2*p+e==5 and p+2*e==4]
options64=[(p,e) for p,e in product(range(6),range(2,9)) if 2*p+e<=8]
ck(64,'recover prices then maximize pencils with eraser floor',prices64==[(2,1)] and max(p for p,e in options64)==3 and [(p,e) for p,e in options64 if p==3]==[(3,2)])
# Voucher face values are not fungible cash; check each missing source separately.
shortfalls65=[]
for missing in 'ABC':
 book_coupon=0 if missing=='A' else 5
 paper_coupon=0 if missing=='C' else 2
 cash=0 if missing=='B' else 3
 cash_needed=max(0,2-book_coupon)+max(0,3-paper_coupon)+1
 shortfalls65.append(max(0,cash_needed-cash))
ck(65,'minimum robust cash supplement with earmarked vouchers',shortfalls65==[1,2,1] and min(extra for extra in range(5) if all(extra>=need for need in shortfalls65))==2)
plans66=[(2*p+3*q+r,p,q,r) for p,q,r in product(range(6),repeat=3) if 4*p+3*q+2*r>=6 and p+2*q>=2]
ck(66,'two missing inventory types and minimum package cost',min(plans66)==(4,2,0,0))
plans67=[]
for pencils_a,eraser_a in product(range(3),(False,True)):
 pencils_b=2-pencils_a
 goods_a=pencils_a+3*eraser_a;goods_b=2*pencils_b+(not eraser_a)
 cost=goods_a+goods_b+(goods_a>0)+(goods_b>0)
 plans67.append((cost,pencils_a,eraser_a))
ck(67,'per-store delivery rather than per-item sticker prices',min(plans67)==(5,2,False))
prices68=[(a,b) for a,b in product((3,4),(1,2)) if (a==4)+(b==2)==1]
ck(68,'correlated quoted prices and guaranteed optional cards',set(prices68)=={(4,1),(3,2)} and {10-2-1-a-b for a,b in prices68}=={2})
ck(69,'refundable deposit and reserve at each purchase time',8-4-2==2 and 8-4-2-1<2 and 8-4-2+2-1==3)
# 70: meanings of household wealth and purpose fulfilment require manual reading.
settlements71=[]
for payer,receiver,amount in product(range(3),range(3),range(1,4)):
 if payer==receiver:continue
 net=[2,2,2];net[payer]+=amount;net[receiver]-=amount
 if net==[1,2,3]:settlements71.append((payer,receiver,amount))
chain71=[2,2,2]
for payer,receiver in [(1,0),(2,1)]:chain71[payer]+=1;chain71[receiver]-=1
ck(71,'one direct settlement gives agreed usage contributions',settlements71==[(2,0,1)] and chain71==[1,2,3])
def split72(stock):
 # Counts for Rp2000/Rp1000/Rp500; values below in Rp500 units.
 for a in product(*(range(v+1) for v in stock)):
  if sum(n*v for n,v in zip(a,(4,2,1)))!=5:continue
  remain=tuple(x-y for x,y in zip(stock,a))
  for b in product(*(range(v+1) for v in remain)):
   if sum(n*v for n,v in zip(b,(4,2,1)))==7:return True
 return False
ck(72,'minimum denomination exchange permits two exact envelopes',not split72((3,2,0)) and split72((3,1,2)) and not split72((2,4,0)))
receipts73=[(17,2),(17,2),(18,3)];paid73=sum(dict(receipts73).values())
ck(73,'payment ID deduplication and outstanding price',paid73==5 and 8-paid73==3 and 5-(8-paid73)==2)
flows74=[]
for p,r,qb,qa,reserve in product(range(4),range(3),range(5),range(5),range(2,5)):
 if p+qb==4 and r+qa==3 and qb+qa+reserve<=4:flows74.append((p,r,qb,qa,reserve))
ck(74,'restricted funds and flexible fund allocation',flows74==[(3,2,1,1,2)])
# Observe the next payment, choose exact change, then withstand ANY remaining order.
from functools import lru_cache
values75=(1,2,5)
@lru_cache(None)
def guarantee75(stock,remaining):
 if not any(remaining):return True
 for rem_index,paid_index in ((0,1),(1,2)):
  if not remaining[rem_index]:continue
  available=list(stock);available[paid_index]+=1;available=tuple(available)
  later=list(remaining);later[rem_index]-=1;later=tuple(later)
  successes=[]
  for returned in product(*(range(n+1) for n in available)):
   if sum(n*v for n,v in zip(returned,values75))!=values75[paid_index]-1:continue
   after=tuple(n-r for n,r in zip(available,returned))
   successes.append(guarantee75(after,later))
  if not any(successes):return False
 return True
floats75=[]
for stock in product(range(8),range(4),range(2)):
 amount=sum(n*v for n,v in zip(stock,values75))
 if amount<=7 and guarantee75(stock,(2,1)):floats75.append((amount,sum(stock),stock))
ck(75,'minimum starting float and cards under adversarial payment order',min(floats75)==(6,4,(2,2,0)) and not guarantee75((1,2,0),(2,1)) and not guarantee75((0,3,0),(2,1)) and guarantee75((3,2,0),(2,1)))
baskets76=[(p,q,2*p+q) for p,q in product(range(6),repeat=2) if p+q==5 and p+2*q==7]
ck(76,'reconstruct basket before swapping unit prices',baskets76==[(3,2,8)])
quotes77=[]
for n in range(3,11):
 goods=2*n;quotes77.append((goods+2,n,'none'))
 if goods>=6:quotes77.append((goods-1+2,n,'coupon'))
 if goods>=8:quotes77.append((goods,n,'shipping'))
ck(77,'mutually exclusive promotions and actual minimum',min(quotes77)==(7,3,'coupon'))
windows78=[{1,2},{2,3},{3,4}]
orders78=[days for n in range(1,5) for days in combinations(range(1,5),n) if all(set(days)&window for window in windows78)]
ck(78,'all minimum-cost ordering dates',min(map(len,orders78))==2 and [d for d in orders78 if len(d)==2]==[(1,3),(2,3),(2,4)])
# Identifying the cheapest choice may require less information than identifying the full world.
worlds79=((1,3),(2,2),(3,1))
policies79=[lambda a:1 if a>2 else 0,lambda a:0 if a>1 else 1,lambda a:0 if a==2 else 1,lambda a:0 if a in (1,2) else 1]
success79=[all(pair[policy(pair[0])]==min(pair) for pair in worlds79) for policy in policies79]
no_query79=[all(pair[fixed]==min(pair) for pair in worlds79) for fixed in (0,1)]
ck(79,'one threshold query suffices for optimal choice including a tie',success79==[True,False,False,True] and no_query79==[False,False] and max(1 if pair[0]==1 else 2 for pair in worlds79)==2)
def balances80(start):
 out=[start]
 for change in (-3,2,-4,1):out.append(out[-1]+change)
 return out
ck(80,'minimum opening cash from all chronological prefixes',min(s for s in range(11) if min(balances80(s))>=2)==7 and balances80(7)==[7,4,6,2,3])
ck(81,'booking payment credit is scoped to one alternative',(5-2,2+(5-2),4-(5-2))==(3,5,1) and (4,2+4,4-4)==(4,6,0))
packs82={'A':(2,2),'B':(3,2),'C':(3,4),'D':(2,3)}
counter82=[]
for a,b in combinations(packs82,2):
 qa,pa=packs82[a];qb,pb=packs82[b]
 if pa!=pb and ((qa<=qb) if pa>pb else (qb<=qa)):counter82.append((a,b))
ck(82,'all pairs refuting a strict price-quantity claim',counter82==[('A','D'),('B','C'),('B','D')])
plans83=[]
for a,b in product((None,'book','paper'),(None,'book')):
 if a is not None and a==b:continue
 discount=(2 if a else 0)+(1 if b else 0);left=6-(6-discount)
 if left>=2:plans83.append((left,a,b))
ck(83,'matching restricted coupons to maximize remaining cash',max(plans83,key=lambda p:p[0])==(3,'paper','book') and len([p for p in plans83 if p[0]==3])==1)
worlds84=[(a,b,5-a,3-b) for a,b in product(range(6),range(4)) if a+b==6]
ck(84,'total cash fixed but its owner is not identified',{a+b for _,_,a,b in worlds84}=={2} and {a for _,_,a,b in worlds84}=={0,1,2})
receipts85={'A':1,'B':2,'C':3,'D':4}
external85=[set(ss) for ss in combinations(receipts85,2) if sum(receipts85[x] for x in ss)==5]
ck(85,'cash ledger permits two different external-payment pairs',external85==[set('AD'),set('BC')] and not set.intersection(*external85))
# 86: confounding, sample scope and causal claims require manual reading.
quotes87={'A':(15+10+10,2),'B':(0+10+15,3+1),'C':(5+10+5,4),'D':(5+10+5,2+3)}
valid87={name:cost for name,(minutes,cost) in quotes87.items() if minutes<=30}
ck(87,'all cheapest offers that also meet the deadline',[name for name,cost in valid87.items() if cost==min(valid87.values())]==['B','C'] and min(valid87.values())==4)
packs88={'A':(4,3,0),'B':(3,3,1),'C':(2,1,1),'D':(1,0,3)}
plans88=[]
for n in range(5):
 for ss in combinations(packs88,n):
  cost,read,art=(sum(packs88[k][i] for k in ss) for i in range(3))
  if cost<=6:plans88.append((read,art,ss,cost))
ck(88,'lexicographic priority across all subsets',max(plans88)==(4,5,('B','C','D'),6))
reach89={(4,0)}
for _ in range(5):reach89={(a-1,b+2) for a,b in reach89 if a>0}|{(a+1,b-2) for a,b in reach89 if b>=2}
ck(89,'five reversible value-preserving exchanges',reach89=={(3,2),(1,6)} and {a+b for a,b in reach89}=={5,7} and {2*a+b for a,b in reach89}=={8})
plans90=[]
for start,seq in product(range(11),permutations('MDRB')):
 cash=start;done=set();okay=cash>=2
 for action in seq:
  if action=='R' and not set('MD')<=done:okay=False;break
  cash+={'M':-2,'D':-1,'R':3,'B':-3}[action];done.add(action)
  if cash<2:okay=False;break
 if okay:plans90.append((start,''.join(seq)))
ck(90,'reimbursement dependencies and minimum opening reserve',min(s for s,seq in plans90)==5 and {seq for s,seq in plans90 if s==5}=={'MDRB','DMRB'})
cash91=8-3+4-1;stock91=6-4+1
ck(91,'refund restores stock while reducing available cash',cash91==8 and stock91==3 and min(n for n in range(stock91+1) if cash91+n-7>=2)==1)
ck(92,'zero marginal price is conditional on grouping orders',4+2==5-1+2==6 and 4+2+1+2==9)
owned93=['book','puzzle','two_pencils','eraser'];want93=['puzzle','two_pencils','book','one_pencil']
extra93=[('one_pencil','eraser'),('book','eraser'),('one_pencil','book'),('puzzle','eraser')]
counts93=[]
for own,want in extra93:
 items=owned93+[own];wants=want93+[want]
 counts93.append(sum(all(items[perm[i]]==wants[i] for i in range(5)) for perm in permutations(range(5))))
ck(93,'five-party atomic-item barter feasibility',counts93==[1,0,0,0])
worlds94=[(gift,a,b) for gift,a,b in product((1,2),(1,2,3),(1,2,3)) if 5+gift-a-b==4]
ck(94,'a common item price across distinct cash-flow worlds',worlds94==[(1,1,1),(2,1,2),(2,2,1)] and all(1 in (a,b) for _,a,b in worlds94) and not any(3 in (a,b) for _,a,b in worlds94))
durations95=(2,2,3,3)
def makespan95(tools):
 return min(max(sum(d for d,tool in zip(durations95,allocation) if tool==i) for i in range(tools)) for allocation in product(range(tools),repeat=4))
plans95=[(2*rent+4*buy+sheets,rent,buy,sheets) for rent,buy,sheets in product(range(3),range(3),range(4)) if makespan95(2+rent+buy)<=4 and 3+3*sheets>=4]
ck(95,'minimum reusable tools then least rental and paper cost',makespan95(2)==5 and makespan95(3)==4 and min(plans95)==(3,1,0,1)) # costs in Rp500 units
# Enumerate aligned, non-overlapping 2x2 squares rather than comparing areas alone.
def squares96(width,height):
 candidates=[{(x+dx,y+dy) for dx,dy in product(range(2),repeat=2)} for x,y in product(range(width-1),range(height-1))]
 return max(n for n in range(len(candidates)+1) for ss in combinations(candidates,n) if sum(map(len,ss))==len(set().union(*ss)))
maxp96,maxq96=squares96(3,3),squares96(4,2)
plans96=[(2*p+3*q,p,q) for p,q in product(range(4),repeat=2) if p*maxp96+q*maxq96>=2]
ck(96,'usable geometric output and cheapest sheets',maxp96==1 and maxq96==2 and min(plans96)==(3,0,1))
# Units Rp500: clip1, eraser2, pencil3, book9, budget12.
clip97=1;eraser97=4*clip97//2;pencil97=3*eraser97//2;book97=3*pencil97
ck(97,'whole-basket value equivalences',eraser97==2 and pencil97==3 and book97==9 and 2*eraser97==4*clip97 and 2*pencil97==3*eraser97 and 12-book97==3)
start98=(5,1,0);target98=(2,2,2);routes98=[(0,1,1),(1,2,1),(0,2,3)]
heap98=[(0,start98,())];best98={start98:0};solution98=None
while heap98:
 cost,state,path=heappop(heap98)
 if cost!=best98[state]:continue
 if state==target98:solution98=(cost,path);break
 for u,v,fee in routes98:
  for qty in range(1,state[u]+1):
   nxt=list(state);nxt[u]-=qty;nxt[v]+=qty;nxt=tuple(nxt)
   if cost+fee<best98.get(nxt,999):best98[nxt]=cost+fee;heappush(heap98,(cost+fee,nxt,path+((u,v,qty),)))
ck(98,'least-cost transshipment respecting stock at each step',solution98==(2,((0,1,3),(1,2,2))))
net99={'A':7+2-5,'B':6-4,'C':(8+1-5)-1}
ck(99,'cash gifts, undelivered promises and purchase refunds',net99=={'A':4,'B':2,'C':3} and min(net99,key=net99.get)=='B')
plans100=[(6*p+4*q+3*r,p,q,r) for p,q,r in product(range(5),repeat=3) if 4*p+3*q+2*r-1>=4 and 6*p+4*q+3*r<=8]
ck(100,'robust usable-card guarantee before late replacement',min(plans100)==(7,0,1,1))
if __name__=='__main__':
 for n,label in checks:print(f'{n}: OK — {label}')
 print(f'{len(checks)} aspek model terbatas lulus; seluruh semantik dan kesulitan tetap dibaca manual.')
