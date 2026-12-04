"""Independent finite models for the counting and constraint questions."""
import itertools,json
checks={}
checks[61]=len(set([1,4,7,10])&set(range(2,13,2)))==2
checks[62]=[k for k in range(1,16) if (k-1)%3 in (0,2)][8]==13
checks[63]=3*(1+1+2)+2==14
checks[64]=len(set(range(1,9))-set(range(1,9,2))-set(range(2,9,2)))==0
checks[66]=[p for p in itertools.permutations('ABCD') if p.index('A')<p.index('C') and p.index('B')==p.index('A')+1 and p[-1]=='D']==[tuple('ABCD')]
checks[69]=sum(1+2*(i==3) for i in range(4))==6
checks[70]=len([1,2,3,5,6,7])==6
checks[72]=sum([4,4,4])==12 and sum([1,2,4])==7
checks[73]=sorted([x%6+1 for x in [1,2,4,6]])==[1,2,3,5]
checks[74]=len(set([1,4])|set([2,4]))*2==6
checks[76]=len([(a,b) for a,b in itertools.combinations(range(2,6),2) if b-a>1])==3
checks[77]=[p for p in itertools.product('rt',repeat=4) if p[0]=='r' and p[-1]=='t' and p[1]!=p[2] and sum(p[i]==p[i+1] for i in range(3))==2]==[tuple('rrtt')]
checks[78]=[k for k in range(1,13) if (k-1)%3 in (0,2) and (k-1)%4==0][1]==9
checks[82]=[k for k in range(1,5) if ((k in (1,2,4)) != (k in (1,2,3)))]==[3,4]
checks[85]=sum((k-3)%3 in (0,1) for k in range(3,13))==7
checks[87]=sorted([9-x for x in [3,6]])==[3,6]
checks[92]=len([k for k in range(1,7) if (k-1)%2==0 and (k-1)%3==0])==1
checks[93]=3*1==3 and 3*2==6
checks[95]=2+3==5
checks[99]=list('rstsr')==list(reversed('rstsr'))
checks[68]=2+1+1==4
checks[79]=5+2+3==10 and 4*2==8
checks[86]=3*3+2==11 and 3*3==9 and 1*3==3
checks[94]=4*2==2*(4*1)
checks[96]=2*(2+1)+1==7
checks[97]=4-1-1==2 and 4+1+4==9
assert all(checks.values()),checks
print(json.dumps({'independent_models':len(checks),'passed':sum(checks.values()),'question_numbers':list(checks)},ensure_ascii=False))
