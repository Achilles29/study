"""Enumerate small layout models; no generation of questions or options."""
import itertools,json
checks={}
checks[61]=len([p for p in itertools.combinations([1,2,4,5],2) if p not in [(1,2),(4,5)]])==4
checks[62]=not [p for p in itertools.permutations('ABC') if p.index('A')<p.index('B')<p.index('C')<p.index('A')]
checks[63]=len([(a,b) for a in [(0,i) for i in range(3)] for b in [(i,0) for i in range(3)] if a!=b])==8
v={'P':(False,True),'Q':(True,False),'R':(True,True),'S':(False,True)}
checks[64]=[k for k,p in v.items() if all(p)]==['R']
checks[65]=4+3+2+2*1+2*2-14==1
checks[66]=len([(x,y) for x in range(9) for y in range(7) if x>=1 and y>=1 and x+3<=7 and y+2<=5])==12
base=list('LTLTLT');new=base[:3]+['S']+base[3:]
checks[67]=all(a!=b for a,b in zip(new,new[1:]+new[:1])) and len(new)==7
# 2x2 grid edges identified by endpoint pairs; shared edges are counted once.
edges=set()
for x,y in itertools.product(range(2),repeat=2):
 for a,b in [((x,y),(x+1,y)),((x+1,y),(x+1,y+1)),((x+1,y+1),(x,y+1)),((x,y+1),(x,y))]:edges.add(tuple(sorted([a,b])))
checks[69]=len(edges)==12
v={'P':('large','white','A'),'Q':('small','white','A'),'R':('small','white','B'),'S':('large','green','A')}
checks[70]=[(a,b) for a,b in itertools.combinations(v,2) if v[a][0]!=v[b][0] and v[a][1:]==v[b][1:]]==[('P','Q')]
checks[71]=[p for p in itertools.permutations('ABC') if p.index('A')<p.index('B') and p[-1]!='C']==[tuple('ACB'),tuple('CAB')]
checks[73]=len([p for p in itertools.permutations(range(3)) if p[1]==1])==2
checks[75]=len([p for p in itertools.permutations('RBGKW') if p[2]=='R' and p[1]=='B' and p.index('G') not in [0,4]])==2
checks[76]=[(a,b) for a in range(1,5) for b in range(2,5) if a+b+6==10]==[(1,3),(2,2)]
checks[77]=''.join({'L':'T','T':'L','P':'P','B':'B'}[x] for x in 'LTPB'[::-1])=='BPLT'
v=[(1,2,1),(0,3,1),(1,3,0)];target=(1,3,1)
checks[78]=all(sum(a!=b for a,b in zip(p,target))==1 for p in v)
edges={(1,2),(1,4),(2,3),(3,4),(4,5)}
routes=[[1,2,3,4,5],[1,4,5],[1,2,3,5],[5,4,3,2,1]]
checks[80]=[p for p in routes if p[0]==1 and p[-1]==5 and 3 in p and all((a,b) in edges for a,b in zip(p,p[1:]))]==[routes[0]]
checks[81]=[1,2,3][::-1]==[3,2,1]
checks[82]=1+3==4
v={'P':('busy','small'),'Q':('simple','small'),'R':('simple','large')}
checks[83]=[sum(a!=b for a,b in zip(v[x],v[y])) for x,y in [('P','Q'),('Q','R'),('P','R')]]==[1,1,2]
checks[84]=(4-1,2+1)==(3,3)
checks[85]=len([p for p in itertools.product('LS',repeat=3) if p[0]!=p[-1]])==4
checks[87]=[list('LT')[::-1],list('PB')[::-1]]==[list('TL'),list('BP')]
checks[88]=len({(-1,0),(1,0),(0,-1),(0,1)})==4 and (0,0) not in {(-1,0),(1,0),(0,-1),(0,1)}
# Minimum swaps to reorder the 3-cycle [title/main/caption] => [main/caption/title] positions.
start=list('UMJ');target=list('JUM');variants=[]
for a,b in itertools.combinations(range(3),2):
 p=start[:];p[a],p[b]=p[b],p[a];variants.append(p)
p=start[:];p[0],p[2]=p[2],p[0];p[1],p[2]=p[2],p[1]
checks[89]=target not in variants and p==target
checks[90]=not [p for p in itertools.product('BK',repeat=7) if all(a!=b for a,b in zip(p,p[1:]+p[:1]))]
checks[91]=1+5==6 and 2+5==7
checks[92]=[k for k,unique,whole in [('P',False,True),('Q',True,True),('R',True,False)] if unique and whole]==['Q']
checks[94]=len([(c,l,r) for c in [3,4] for l in range(1,c) for r in range(c+1,7) if c-l>=2 and r-c>=2])==4
v={'P':('dense','original'),'Q':('sparse','original'),'R':('sparse','large')}
checks[95]=sum(a!=b for a,b in zip(v['P'],v['Q']))==1 and sum(a!=b for a,b in zip(v['P'],v['R']))==2
checks[96]=[p for p in itertools.permutations([1,2,3]) if p[0]>p[1] and p[2]!=1 and p[0]!=3]==[(2,1,3)]
checks[98]=min(n*n-4 for n in range(2,5) if (n-2)**2>=1)==5
checks[99]=[p for p in itertools.permutations('JUPQ') if p[0]=='J' and min(p.index('P'),p.index('Q'))<p.index('U')<max(p.index('P'),p.index('Q'))]==[tuple('JPUQ'),tuple('JQUP')]
assert all(checks.values()),{k:v for k,v in checks.items() if not v}
print(json.dumps({'passed':len(checks),'question_numbers':list(checks)}))
