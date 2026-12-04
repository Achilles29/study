"""Pemeriksaan terarah aspek angka/hari; bukan pengganti pembacaan 100 soal."""
from itertools import product,permutations,combinations
from pathlib import Path
import json
checks=[]
def ck(n,label,test):
 assert test,(n,label)
 checks.append({'nomor':n,'aspek':label,'lulus':True})
D=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
W=dict(enumerate(['zero','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen','twenty']))
ck(61,'clock6 morning to clock3 afternoon',15-6==9)
world62=[(a,b)for a,b in product(range(1,21),repeat=2)if a+b==20 and a>b and((a==12)+(b==18))==1]
ck(62,'one corrupt label plus total and strict larger constraint',world62==[(12,8)])
ck(63,'advance two days then evaluate tomorrow',D[(0+2+1)%7]=='Thursday')
pack64={'A':(6,'Friday'),'B':(9,'Friday'),'C':(10,'Thursday'),'D':(12,'Friday')}
choices64=[(sum(pack64[x][0]for x in ss)-15,ss)for ss in combinations(pack64,2)if all(pack64[x][1]=='Friday'for x in ss)and sum(pack64[x][0]for x in ss)>=15]
ck(64,'all two-package choices, correct day and minimum surplus',min(choices64)==(0,('A','B')))
ck(65,'two availability sets minus closure',{'Monday','Wednesday','Friday'}&{'Tuesday','Wednesday','Friday'}-{'Wednesday'}=={'Friday'})
ck(66,'sum,difference and teen wording',[(a,b)for a,b in product(range(21),repeat=2)if a+b==26 and a-b==10 and W[a].endswith('teen')]==[(18,8)])
ck(67,'two consecutive offsets across week end',(D[(3+2)%7],D[(3+2+3)%7])==('Saturday','Tuesday'))
ck(68,'strict open interval and even', [n for n in range(21)if 12<n<16 and n%2==0]==[14])
ck(69,'all before-after placements',[q for q in permutations(range(3))if q[0]>q[1]and q[2]<q[1]]==[(2,1,0)])
ck(70,'inverse tomorrow after known weekday',D[(D.index('Monday')+1-1)%7]=='Monday')
ck(71,'inclusive range and three equal recipients',[n for n in range(14,17)if n%3==0]==[15])
ck(72,'unique children on two overlapping lists',12+9-5==16)
ck(73,'number word letter filter then greatest value',max(n for n in(3,8,12,4)if len(W[n])==5)==8)
ck(74,'possible participant counts never overlap',set((8+1,8+2)).isdisjoint({12-1}))
ck(75,'three hours after Friday21 rolls to Saturday00',divmod(4*24+21+3,24)==(5,0))
ck(76,'equal totals do not imply equal component counts',5+7==6+6 and (5,7)!=(6,6))
ck(77,'original tomorrow then postponed one more day',D[(5+1+1)%7]=='Monday')
ck(78,'repair swapped labels then take2 and transfer1',(15-2,9+1)==(13,10))
ck(80,'one corrupted reading restores both two-hour gaps',[(j,v)for j in range(3)for v in range(1,13)if v!=[6,9,10][j]and all(b-a==2 for a,b in zip(([6,9,10][:j]+[v]+[6,9,10][j+1:]),([6,9,10][:j]+[v]+[6,9,10][j+1:])[1:]))]==[(1,8)])
ck(81,'participant count separate from room identifier',6-4==2)
ck(84,'all valid three-activity schedules',[s for s in permutations(range(3))if s[0]in(0,2)and s[1]in(1,2)and s[2]in(0,1)]==[(0,2,1),(2,1,0)])
ck(85,'three ordered inventory operations',(10-4+6)//2==6 and (10-4+6)%2==0)
ck(86,'successive clock advances and image selection',6+2==8 and 6+2+3==11)
ck(87,'normalize today tomorrow yesterday before grouping',(1,(3-1)%7,(0+1)%7)==(1,2,1))
ck(88,'boxes/cards units plus loose cards',6*2+2==14)
ck(89,'available schedule must satisfy Dedi hour cap',[(d,h)for d,h in [(0,8),(2,10)]if h>9]==[(2,10)])
ck(90,'one differing weekday card at index2',[j for j,(a,b)in enumerate(zip(['Monday','Tuesday','Friday','Thursday','Friday','Saturday','Sunday'],D))if a!=b]==[2])
ck(91,'two constrained pupils fill early capacity',[s for s in product((9,10),repeat=3)if s[0]==s[1]==9 and s.count(9)<=2 and s.count(10)<=2]==[(9,9,10)])
ck(92,'possible participant counts with inclusive card budget',[n for n in range(1,20)if n>4 and 3*n<=18]==[5,6])
ck(93,'Wednesday in two calendar layouts',(D.index('Wednesday')+1,(['Sunday']+D[:-1]).index('Wednesday')+1)==(3,4))
ck(94,'message writing date versus reading date tomorrow',(D[1],D[3])==('Tuesday','Thursday'))
ck(95,'move reading two days, art unchanged',(D[(0+2)%7],8)==('Wednesday',8) and D[2]=='Wednesday')
ck(96,'permuted labels constrained by quantity and whole hour',[s for s in permutations((6,8,10))if s[1]==2*5 and 7<s[2]<9]==[(6,10,8)])
ck(97,'earliest noncancelled weekly recurrence',min((d,h)for d,h in [(1,8),(3,9),(8,8),(10,9)]if d>1 and d!=3)==(8,8))
ck(98,'eleven morning plus2 stays Monday afternoon',divmod(11+2,24)==(0,13))
ck(99,'yesterdayThursday then2days later then tomorrow',D[(3+1+2+1)%7]=='Monday')
ck(100,'open interval,odd and word initial',[W[n].upper()for n in range(21)if 10<n<16 and n%2 and W[n].startswith('t')]==['THIRTEEN'])
if __name__=='__main__':print(json.dumps({'checks':checks,'passed':len(checks),'scope':'aspek terbatas; semantik, opsi dan gambar ditelaah manual'},ensure_ascii=False,indent=2))
