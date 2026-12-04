"""Independent finite search/trace, rational arithmetic, geometry and equilibrium checks."""
from core import *
from fractions import Fraction as F
from itertools import permutations
from collections import Counter
import re,ast,operator

def paths(c):
 edges=c['edges'];nodes=set(x for a,b,w in edges for x in[a,b]);start,end=c['start'],c['end'];out=[]
 def walk(node,seen,weights):
  if node==end:out.append((seen,weights));return
  for a,b,w in edges:
   if a==node and b not in seen:walk(b,seen+[b],weights+[F(w)])
 walk(start,[start],[]);return out

def binary(data,target):
 lo,hi=0,len(data)-1;calls=0
 while lo<=hi:
  mid=(lo+hi)//2;calls+=1
  if data[mid]==target:return calls
  if data[mid]<target:lo=mid+1
  else:hi=mid-1
 return calls

def solve(c):
 k=c['kind'];f=lambda x:F(c[x])
 if k=='sheet_formula':
  grid=c['grid'];formula=c['formula']
  if (m:=re.fullmatch(r'(SUM|AVERAGE)\(([A-Z])(\d+):([A-Z])(\d+)\)',formula)):
   vals=[F(grid[chr(col)+str(row)])for col in range(ord(m[2]),ord(m[4])+1)for row in range(int(m[3]),int(m[5])+1)]
   return sum(vals)if m[1]=='SUM'else sum(vals)/len(vals)
  def walk(node):
   if isinstance(node,ast.Expression):return walk(node.body)
   if isinstance(node,ast.Name):return F(grid[node.id])
   if isinstance(node,ast.Constant):return F(node.value)
   if isinstance(node,ast.BinOp):return {ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv}[type(node.op)](walk(node.left),walk(node.right))
   raise AssertionError(ast.dump(node))
  return walk(ast.parse(formula,mode='eval'))
 if k=='mean_nonempty':
  vals=[F(x)for x in c['data']if x is not None];return sum(vals)/len(vals)
 if k=='filtered_sum':return sum(F(v)for key,v in c['rows']if key==c['key'])
 if k=='count_ge':return sum(x>=c['limit']for x in c['data'])
 if k=='weighted_sum':return sum(F(q)*F(p)for q,p in zip(c['quantities'],c['prices']))
 if k=='weighted_mean':return sum(F(n)*F(m)for n,m in zip(c['counts'],c['means']))/sum(c['counts'])
 if k=='sort_column_mismatch':return sum(x!=y for x,y in zip(c['scores'],sorted(c['scores'])))
 if k=='multi_filter_sum':return sum(row[-1]for row in c['rows']if row[:-1]==c['criteria'])
 if k=='zero_to_blank_mean_change':
  vals=list(map(F,c['data']));after=[x for x in vals if x!=0];return sum(after)/len(after)-sum(vals)/len(vals)
 if k=='list_index':return c['data'][c['index']]
 if k=='reaction_mass':return sum(c['reactants'])-c['leftover']
 if k=='limiting_ab':
  a,b=c['a2'],c['b2'];product=0
  while a>0 and b>0:a-=1;b-=1;product+=2
  return product
 if k=='equilibrium':return next(F(p)for p in range(1000)if c['d0']-c['dcoef']*p==c['s0']+c['scoef']*p)
 if k=='equilibrium_shift':return F(c['shift'],c['dcoef']+c['scoef'])
 if k=='conditional_numbers':
  space=[x for x in range(1,c['maximum']+1)if x%c['condition_mod']==0];return F(sum(x%c['target_mod']==0 for x in space),len(space))
 if k=='conditional_balls':
  from itertools import combinations
  pairs=list(combinations(['R']*c['red']+['B']*c['blue'],2));space=[p for p in pairs if 'R'in p];return F(sum(p==('R','R')for p in space),len(space))
 if k=='conditional_dice':
  space=[(a,b)for a in range(1,7)for b in range(1,7)if a+b==c['total']];return F(sum(a==c['first']for a,b in space),len(space))
 if k=='conditional_clubs':return F(c['both'],c['bonly']+c['both'])
 if k=='similar_side':return f('side')*f('image')/f('original')
 if k=='similar_area':return f('area')*f('ratio')**2
 if k in ['identity','length','unique_count','even_count','sum','min','max']:
  if k=='identity':return f('a')
  d=c['data'];return {'length':lambda:len(d),'unique_count':lambda:len(set(d)),'even_count':lambda:sum(x%2==0 for x in d),'sum':lambda:sum(map(F,d)),'min':lambda:min(d),'max':lambda:max(d)}[k]()
 if k=='mul':return f('a')*f('b')
 if k=='add':return f('a')+f('b')
 if k=='sub':return f('a')-f('b')
 if k=='division':return f('a')/f('b')
 if k=='affine':return f('a')*f('x')+f('b')
 if k=='clamp':return min(f('x'),f('cap'))
 if k=='minmaxsum':return min(c['data'])+max(c['data'])
 if k=='triangular':return sum(range(1,c['n']+1))
 if k=='append_calls':
  d=c['initial'].copy();out=0
  for x in c['adds']:d.append(x);out+=len(d)
  return out
 if k=='recurrence_add':
  out=c['base']
  for _ in range(c['n']):out+=c['step']
  return out
 if k=='mean_reset_error':
  d=c['data'];correct=sum(map(F,d))/len(d);wrong=0
  for x in d:wrong=0;wrong+=x
  return correct-F(wrong,len(d))
 if k=='mutate_first':
  d=c['data'].copy()
  for _ in range(c['calls']):d[0]+=c['delta']
  return sum(d)
 if k=='rejected_range':return sum(not c['low']<=x<=c['high']for x in range(c['testlow'],c['testhigh']+1))
 if k=='binary_calls':
  def calls(n):return 1 if n==0 else 1+calls(n-1)+calls(n-1)
  return calls(c['n'])
 if k=='linear':return next(i+1 for i,x in enumerate(c['data'])if x==c['target'])
 if k=='linear_sorted':return next((i+1 for i,x in enumerate(c['data'])if F(x)>=f('target')),len(c['data']))
 if k=='bubble_pass':
  d=c['data'].copy();count=0
  for i in range(len(d)-1):
   if d[i]>d[i+1]:d[i],d[i+1]=d[i+1],d[i];count+=1
  return count
 if k=='greater_count':return sum(x>c['target']for x in c['data'])
 if k=='binary':return binary(c['data'],c['target'])
 if k=='inversions':
  # Count minimum adjacent swaps through insertion sorting, independently of pair formula.
  d=c['data'].copy();swaps=0
  for i in range(1,len(d)):
   j=i
   while j>0 and d[j]<d[j-1]:d[j],d[j-1]=d[j-1],d[j];swaps+=1;j-=1
  return swaps
 if k=='first_index':return c['data'].index(c['target'])
 if k=='binary_max':return max(binary(list(range(c['size'])),target)for target in range(c['size']))
 if k=='search_cost':return next(q for q in range(1,10000)if c['sort']+q*c['binary']<q*c['linear'])
 if k in ['shortest','discount_path','limited_path','visit_path']:
  p=paths(c)
  if k=='shortest':return min(sum(w)for ns,w in p)
  if k=='limited_path':return min(sum(w)for ns,w in p if len(w)<=c['max_edges'])
  if k=='visit_path':return min(sum(w)for ns,w in p if c['via']in ns)
  return min(sum(w)-max(w)/2 for ns,w in p)
 if k=='parallel_capacity':return sum(min(p)for p in c['paths'])
 if k=='while_add':
  x=c['start']
  while x<c['limit']:x+=c['step']
  return x
 if k=='queue_step':return max(0,c['initial']-c['served'])+c['arrivals']
 if k=='reflect':
  x=c['start'];direction=1
  for _ in range(c['steps']):
   x+=direction
   if x in [0,c['maximum']]:direction*=-1
  return x
 if k=='integer_inequality':
  op=(lambda x:x<=c['limit'])if c['op']=='<='else(lambda x:x<c['limit'])
  return max(x for x in range(-10000,10001)if op(c['a']*x+c['b']))
 if k=='floor':return f('a')//f('b')
 if k=='max_product':return max(x*(c['sum']-x)for x in range(1,c['sum']))
 if k=='interval_count':return sum(c['a']*x>=c['lower']and c['b']*x<c['upper']for x in range(-1000,1001))
 if k=='min_square_sum':
  # Complete-square lower bound, confirm feasible equality point exactly.
  x=F(c['sum'],2);y=c['sum']-x;assert x==y;return x*x+y*y
 if k=='pigeonhole':return c['colors']*(c['target']-1)+1
 if k=='triple_product':return max(x*y*z for x in range(1,c['sum'])for y in range(1,c['sum'])for z in range(1,c['sum'])if x+y+z==c['sum'])
 if k=='pressure':return f('force')/f('area')
 if k=='hydrostatic':return f('rho')*f('g')*f('h')
 if k=='pressure_force':return f('pressure')*f('area')
 if k=='pressure_area':return f('force')/f('pressure')
 if k=='depth':return f('pressure')/f('rho')/f('g')
 if k=='hydraulic':return f('force')/f('small')*f('large')
 if k=='buoyancy':return f('rho')*f('g')*f('volume')
 if k=='absolute_pressure':return f('surface')+f('rho')*f('g')*f('h')
 if k=='pressure_difference':return f('force')/f('area2')-f('force')/f('area1')
 if k=='equal_columns':return f('rho1')*f('h1')/f('rho2')
 if k=='layer_pressure':return sum(F(r)*F(h)*f('g')for r,h in c['layers'])
 if k=='lower_piston_force':return(f('pressure')+f('rho')*f('g')*f('h'))*f('area')
 if k=='floating_volume':return f('bodyrho')*f('volume')/f('fluidrho')
 if k=='held_submerged':return abs(f('rho')*f('volume')*f('g')-f('mass')*f('g'))
 if k=='hydraulic_distance':return f('small')*f('distance')/f('large')
 if k=='raft_load':return f('rho')*f('volume')-f('mass')
 if k=='depth_difference':return(f('p1')-f('p2'))/f('rho')/f('g')
 if k=='density_from_weights':return f('fluidrho')*f('airweight')/(f('airweight')-f('subweight'))
 if k=='echo':return f('speed')*f('time')/2
 if k=='scale':return f('picture')/f('bar')*f('actual')
 if k=='density_difference':return f('count1')/f('area1')-f('count2')/f('area2')
 if k=='sa_volume_ratio':return(6*f('small')**2/f('small')**3)/(6*f('large')**2/f('large')**3)
 if k=='doubling':
  cells=c['start']
  for _ in range(c['rounds']):cells+=cells
  return cells
 if k=='difference_in_change':return(f('final1')-f('initial1'))-(f('final2')-f('initial2'))
 if k=='field_count':return f('old_count')*f('diameter_ratio')**2
 if k=='percent_remaining':return(f('total')-f('removed'))/f('total')*100
 raise AssertionError(k)

records=[];types=Counter()
for name in ['COMPUTATIONAL','LIFE','ALIGNMENT']:
 for s,mats in json.loads((HERE/(name+'-NEW.json')).read_text()).items():
  for n,items in mats.items():
   for q in items:
    c=q.get('certificate')
    if not c:continue
    if c['kind']=='qualitative':
     a='konsentrasi gula dapat mendekati sama di kedua sisi'if c['permeable']else'perbedaan konsentrasi gula tidak hilang lewat perpindahan gula';assert q['answer']==a;continue
    expected=F(solve(c));match=re.match(r'(-?\d+(?:/\d+|\.\d+)?)',q['answer']);assert match,q['answer'];actual=F(match[1]);assert expected==actual,(s,n,q['source']['design'],actual,expected)
    records.append(dict(subject=s,material=int(n),design=q['source']['design'],answer=str(actual),method=c['kind']));types[c['kind']]+=1
save(HERE/'NUMERIC-VERIFICATION.json',dict(status='passed',checks=len(records),methods=dict(types),records=records));print('Independent checks',len(records),'methods',len(types))
