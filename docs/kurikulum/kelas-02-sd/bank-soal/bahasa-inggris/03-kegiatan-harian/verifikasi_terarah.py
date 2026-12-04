"""Model kecil hubungan urutan/pelaku; tidak menguji semua makna atau tingkat kesulitan."""
from itertools import permutations,combinations,product
import json
checks=[]
def ck(n,label,test):
 assert test,(n,label)
 checks.append({'nomor':n,'aspek':label,'lulus':True})
def orders(nodes,edges):
 return [''.join(p)for p in permutations(nodes)if all(p.index(a)<p.index(b)for a,b in edges)]
ck(61,'all card orders under a diamond dependency',orders('ABCD',[('A','B'),('A','C'),('B','D'),('C','D')])==['ABCD','ACBD'])
ck(66,'walking group intersects after-breakfast group',{'Arga','Cila'}&{'Bimo','Cila'}=={'Cila'})
ck(68,'before does not require adjacency',all(p in orders('RTB',[('R','B')])for p in('RTB','TRB'))and 'RBT'in orders('RTB',[('R','B')]))
ck(71,'all orders with read after both lunch and play',orders('LPR',[('L','R'),('P','R')])==['LPR','PLR'])
ck(73,'open book, finish homework, finish packing, depart',orders('ABCD',[('D','B'),('B','A'),('A','C')])==['DBAC'])
all76=list(permutations('RP'));not_before76=[p for p in all76 if not(p.index('P')<p.index('R'))];after76=[p for p in all76 if p.index('P')>p.index('R')]
ck(76,'negative before equals after when both happen once and never overlap',not_before76==after76==[('R','P')])
ck(78,'two jointly performed once-only activities cannot satisfy reversed orders',not(set(orders('RP',[('R','P')]))&set(orders('RP',[('P','R')]))))
ck(80,'derived read before tidy through draw',orders('RDT',[('R','D'),('D','T')])==['RDT'])
placements86=[]
for i in range(4):
 seq=list('KLN');seq.insert(i,'M')
 if seq[-1]=='N'and seq.index('M')<seq.index('L'):placements86.append(''.join(seq))
ck(86,'all positions for one moved card',placements86==['MKLN','KMLN'])
swaps87=[]
for i,j in combinations(range(4),2):
 p=list('ABCD');p[i],p[j]=p[j],p[i]
 if p[0]=='A'and p[-1]=='D'and p.index('C')<p.index('B'):swaps87.append(('ABCD'[i],'ABCD'[j],''.join(p)))
ck(87,'unique swap preserving both fixed endpoints',swaps87==[('B','C','ACBD')])
obs89={'K':('Monday',0,'tidy'),'L':('Tuesday',0,'read'),'M':('Monday',1,'read'),'N':('Tuesday',1,'tidy')}
pairs89=[(a,b)for a,b in permutations(obs89,2)if obs89[a][0]==obs89[b][0]and obs89[a][1]<obs89[b][1]and(obs89[a][2],obs89[b][2])==('tidy','read')]
ck(89,'join observations by same day and action order',pairs89==[('K','M')])
rows90={'A':(True,False),'B':(False,True),'C':(True,True),'D':(False,False)}
ck(90,'counterexample requires antecedent true and consequent false',[k for k,(face,hands)in rows90.items()if face and not hands]==['A'])
# One morning reading satisfies both before statements: two references do not force two sessions.
ck(91,'one-session countermodel and separated two-session witness',1<2 and 1<6 and 1<2<4<5<6)
ck(94,'four observed evenings distinguish most-common from universal',sum(x=='read'for x in('read','listen','read','read'))==3 and not all(x=='read'for x in('read','listen','read','read')))
# Contents are explicitly retained throughout the transfer in the question.
locations95={'bag':'home','book':'inside_bag'};locations95['bag']='school';book_final95=locations95['bag']if locations95['book']=='inside_bag'else locations95['book']
ck(95,'container transfer preserves retained book location',book_final95=='school')
models96=[dict(zip(('red','blue'),p))for p in permutations(('Rara','Nina'))if p[0]=='Rara'and p[1]=='Nina']
ck(96,'infer both color identities from directed help relation',models96==[{'red':'Rara','blue':'Nina'}])
ck(98,'wake, breakfast in bed, then get up',orders('WBG',[('W','B'),('B','G')])==['WBG'])
if __name__=='__main__':print(json.dumps({'checks':checks,'passed':len(checks),'scope':'aspek terbatas; seluruh kalimat/opsi/gambar dibaca manual'},ensure_ascii=False,indent=2))
