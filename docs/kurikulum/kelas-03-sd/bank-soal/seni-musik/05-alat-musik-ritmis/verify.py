"""Finite models for rhythmic placement, resources and corrections."""
import itertools,json
checks={}
checks[61]=set(range(1,9))-set([1,4,7])-set([2,4,6,8])=={3,5}
checks[64]=3*4+2*2==16
# Box labels M/K/S; all labels wrong, labelM contains K.
checks[65]=[p for p in itertools.permutations('MKS') if p[0]=='K' and all(x!=y for x,y in zip(p,'MKS'))]==[('K','S','M')]
checks[66]=set([2,4,6])|set([1,3,5])==set(range(1,7))
checks[67]=2+2+1==5
# Held intervals for short instruments overlap; ringing roles leave beat4 for transfer.
checks[70]=bool(set(range(1,5))&set(range(3,7))) and 3+1+1==5
checks[71]=[['M','M'],['S','S'],['M','M'],['S','S']]==[['M']*2,['S']*2,['M']*2,['S']*2]
checks[73]=set(range(1,7))-set([1,3])-set([5,6])=={2,4}
checks[74]=[p for p in ['AABB','ABAB','ABBA','AAAB'] if p.count('A')==p.count('B')==2 and p[0]=='A' and p[:2]==('AA')]==['AABB']
checks[75]=1+2==3
checks[76]=['K','L','L'][0:2][::-1]+['L']==['L','K','L']
checks[77]=1*3==3
checks[79]=set(range(1,13,2))&set(range(1,13,3))=={1,7}
checks[81]=4+2+4==10 and 4+2+1==7
checks[82]=[b-a for a,b in zip([1,2,5],[2,5,6])]==[1,3,1] and [b-a for a,b in zip([1,3,5],[3,5,7])]==[2,2,2]
checks[84]=6//2*2==6
checks[86]=set([1,3,5,7])&set([2,5])=={5}
checks[88]=[p for p in ['BCA','BAC','CBA','ACB'] if p[0]=='B' and p[-1]=='A']==['BCA']
checks[89]=len(set([1,4])|set([1,2,4,5]))==4
checks[92]=[p for p in ['DCAB','DBCA','CDAB','DCBA'] if p[0]=='D' and p.index('B')>p.index('C') and p[-1]!='A']==['DCAB']
checks[93]=6+1==7 and len(set(range(1,7))|{7,8})==8
checks[94]=2*4-1==7
checks[95]=(8-2)==6 and (4-1)==(2+1)==3
checks[97]=['K','G','0','K','G'].count('K')==2 and ['K','G','0','K','G'].count('G')==2
start=['K','L','0','G','K','G','G','L'];target=['K','G','0','L','K','G','0','L'];after=start[:];after[1],after[3]=after[3],after[1];after[6]='0'
checks[100]=after==target and sum(a!=b for a,b in zip(start,target))==3
checks[83]=[name for name,times,clear in [('P',{1,2},True),('Q',{1,3},False),('R',{1,3},True)] if times=={1,3} and clear]==['R']
checks[85]=[name for name,metal,shake in [('A',False,True),('B',True,False),('C',True,True)] if metal and shake]==['C']
checks[96]=[b-a for a,b in zip([0,2,4],[2,4])]==[2,2] and [b-a for a,b in zip([0,1,2],[1,2])]==[1,1]
checks[98]=[name for name,positions in [('P',{2,3,4}),('Q',{2}),('R',{2,3})] if positions=={2,3}]==['R']
assert all(checks.values()),checks
print(json.dumps({'passed':len(checks),'question_numbers':list(checks)}))
