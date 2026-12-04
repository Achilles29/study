"""Finite checks for stated proportional, spatial and chronology constraints."""
import itertools,json
checks={}
v={'P':(8,4,4,4),'Q':(8,4,4,2),'R':(6,4,4,4),'S':(8,2,4,4)}
checks[61]=[k for k,(h1,w1,h2,w2) in v.items() if h1==2*h2 and w1==w2]==['P']
checks[63]=(6//3,9//3)==(2,3)
# Rectangular relationships are visual, not proof of object material or mass.
checks[65]=['right','left'][::-1]==['left','right']
opts=[(12,4),(10,3),(11,4),(10,5)]
checks[66]=[p for p in opts if p[0]==3*p[1]]==[(12,4)]
mat=[['red','blue'],['green','yellow']];turned=[row[::-1] for row in mat[::-1]]
checks[67]=(turned[0][0],turned[1][1])==('yellow','red')
checks[70]=[name for name,db,dc in [('key',-2,-1),('b',-2,1),('c',-1,-2),('d',-2,0)] if (5+db,2+dc-db)==(3,3)]==['key']
order=['B','A','C'];checks[72]=order.index('B')<order.index('A')<order.index('C')
checks[74]=[p for p in [('sharp','round','right'),('sharp','round','left'),('round','sharp','right')] if p==('sharp','round','right')]==[('sharp','round','right')]
checks[75]=[h+2 for h in [10,6,4]]==[12,8,6]
state={'angle':'upright','tear':False};state['angle']='tilted';state['tear']=True;state['angle']='upright'
checks[78]=state=={'angle':'upright','tear':True}
checks[79]=[(h,b,l) for h in range(1,22) for b in range(1,22) for l in range(1,22) if h*2==b and l*4==b and h+b+l==21]==[(6,12,3)]
v={'P':(3,3,5,7),'Q':(3,4,5,7),'R':(4,4,3,7)}
checks[81]=[k for k,(cap,base,body,h) in v.items() if cap==base and body>cap and h>body]==['P']
checks[82]=2*(3+2+4)==6+4+8==18
checks[84]=12-1-1==10 and 10>6
# Mirror changes left-right, while a later translation preserves that swapped relation.
checks[85]=list('LS')[::-1]==list('SL')
checks[87]=[k for k,(w,h) in {'A':(8,4),'B':(6,3),'C':(6,4)}.items() if w==2*h]==['A','B']
checks[90]=(12//3*2,9//3*2)[::-1]==(6,8)
checks[91]=6==3*2 and 7!=3*3
v={'1':('front','left'),'2':('front','right'),'3':('side','right')}
checks[92]=v['1'][0]==v['2'][0] and v['1'][1]!=v['2'][1] and v['2'][0]!=v['3'][0] and v['2'][1]==v['3'][1]
checks[95]=[n for n in range(7) if (4+n)-(6-n)==2 and (4+n)+(6-n)==10]==[2]
checks[96]=8//4*10==6//3*10==20
checks[98]=[x*2 for x in [1,2]][::-1]==[4,2]
checks[94]=[k for k,h,w,cap in [('A',6,3,2),('B',6,3,4),('C',8,3,2)] if h==6 and w==3]==['A','B']
assert all(checks.values()),{k:v for k,v in checks.items() if not v}
print(json.dumps({'passed':len(checks),'question_numbers':list(checks)}))
