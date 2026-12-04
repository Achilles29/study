"""Independent evaluators for the 300 computed questions plus authored calculations."""
from pathlib import Path
from collections import Counter,deque
from fractions import Fraction
from itertools import permutations
import heapq,json
HERE=Path(__file__).resolve().parent
def display(x):
 if isinstance(x,Fraction)and x.denominator==1:return str(x.numerator)
 return str(x)
def program(x,ops):
 for op in ops:
  if op[0]=='set':x=op[1]
  elif op[0]=='add':x+=op[1]
  elif op[0]=='mul':x*=op[1]
  elif op[0]=='repeat':
   for _ in range(op[1]):x=program(x,op[2])
  elif op[0].startswith('if_'):
   cond={'if_gt':x>op[1],'if_lt':x<op[1],'if_ge':x>=op[1]}[op[0]]
   x=program(x,op[2]if cond else op[3])
  else:raise AssertionError(op)
 return x
def solve(p):
 kind=p['kind']
 if kind=='dag':
  completed=set();running={};t=0
  while len(completed)<len(p['durations']):
   for task,duration in enumerate(p['durations']):
    if task not in completed and task not in running and all(a in completed for a,b in p['depends']if b==task):running[task]=t+duration
   t=min(running.values());done=[task for task,end in running.items()if end==t]
   for task in done:completed.add(task);del running[task]
  return t
 if kind in ['batches','resource']:
  remaining=p['n'];count=0;cap=p.get('capacity',min(p.get('capacities',[1])))
  while remaining>0:remaining-=cap;count+=1
  return count
 if kind=='topological':
  def visit(done):
   if len(done)==len(p['nodes']):return 1
   return sum(visit(done+[x])for x in p['nodes']if x not in done and all(a in done for a,b in p['edges']if b==x))
  return visit([])
 if kind=='route':
  queue=[(0,p['start'],p['start']==p.get('via'))];seen=set()
  while queue:
   cost,node,visited=heapq.heappop(queue)
   if(node,visited)in seen:continue
   seen.add((node,visited))
   if node==p['end']and(visited or not p.get('via')):return cost
   for a,b,w in p['edges']:
    if node in[a,b]:
     next_=b if node==a else a;heapq.heappush(queue,(cost+w,next_,visited or next_==p.get('via')))
  raise AssertionError('No route')
 if kind=='cover':
  goal=frozenset(p['universe']);q=deque([(frozenset(),0)]);seen=set()
  while q:
   state,n=q.popleft()
   if state==goal:return n
   if state in seen:continue
   seen.add(state)
   for group in p['sets']:q.append((state|frozenset(group),n+1))
 if kind=='distinct_any':return len({x for x,eligible in p['records']if eligible==1})
 if kind=='unique_ids':return len(Counter(x[0]for x in p['records']))
 if kind=='queue':
  q=deque(p['initial'])
  for _ in range(p['rotate']):q.append(q.popleft())
  return q.popleft()
 if kind=='bits':
  capacity=1;count=0
  while capacity<p['count']:capacity*=2;count+=1
  return count
 if kind=='run_saving':
  runs=sum(i==0 or value!=p['sequence'][i-1]for i,value in enumerate(p['sequence']))
  return len(p['sequence'])*p['literal_bits']-runs*p['bits_per_run']
 if kind=='binarysum':
  def read(bits):
   n=0
   for b in bits:n=n*2+int(b)
   return n
  value=read(p['left'])+read(p['right']);digits=[]
  while value:digits.append(str(value%2));value//=2
  return ''.join(reversed(digits)).zfill(5)
 if kind=='interval':return len([x for x in p['values']if not(x<p['lower']or x>=p['upper'])])
 if kind=='grid_percent':return Fraction(Counter(x for row in p['grid']for x in row)[1]*100,sum(len(row)for row in p['grid']))
 if kind=='expand':
  index=p['position']
  for symbol,count in p['groups']:
   if index<=count:return symbol
   index-=count
 if kind=='missing_sum':return p['total']-sum(p['known'])
 if kind=='prefix_decode':
  pending='';count=0;inverse={value:key for key,value in p['codes'].items()}
  for bit in p['stream']:
   pending+=bit
   if pending in inverse:count+=1;pending=''
  assert not pending;return count
 if kind=='program':return program(p['initial'],p['ops'])
 if kind=='while_add':
  x=0;count=0
  while x<p['limit']:x+=p['step'];count+=1
  return count
 if kind=='boundary':return next(x for x in range(0,p['threshold']+2)if(x>=p['threshold'])!=(x>p['threshold']))
 if kind=='filter':return sum(x>=p['minimum']and(x%2==0)==p['even']for x in p['values'])
 if kind=='sum_range':
  total=0
  for i in range(1,p['n']+1):total+=i
  return total
 if kind=='missed_iteration':return sum(p['increment']for _ in range(p['count']))-sum(p['increment']for _ in range(p['count']-1))
 if kind=='while_initial':
  x=p['initial'];count=0
  while x<p['limit']:x+=1;count+=1
  return count
 if kind=='toggle':
  visible=True
  for _ in range(p['times']):visible=not visible
  return'terlihat'if visible else'tersembunyi'
 if kind=='list_edit':
  x=p['initial'].copy();x[p['insert_index']-1:p['insert_index']-1]=[p['insert_value']];del x[p['delete_index']-1];return x[p['read_index']-1]
 if kind=='reset_event':
  score=None
  for _ in range(p['clicks']):
   score=0
   for _ in range(p['increment_count']):score+=1
  return score
 if kind=='button':return'aktif'if p['initial']+p['add']>=p['threshold']else'nonaktif'
 if kind=='assignment':return min(sum(p['costs'][i][task]for i,task in enumerate(order))for order in permutations(range(2)))
 if kind=='binary_search':
  possibilities=p['possibilities'];count=0
  while possibilities>1:possibilities=(possibilities+1)//2;count+=1
  return count
 if kind=='branch_output':return len(''.join('AB'if i%2 else'C'for i in range(1,p['n']+1)))
 if kind=='while_double':
  x=1;count=0
  while x<p['limit']:x=x+x;count+=1
  return count
 if kind=='boundary_pair':return f"{p['threshold']-1} dan {p['threshold']}"
 if kind=='fifo':
  q=deque(p['initial']);q.popleft();q.append(p['append']);return q.popleft()
 if kind=='first_multiple':
  x=0
  while x<p['target']:x+=p['step']
  return x
 if kind=='latest':
  best={}
  for ident,version,value in p['records']:
   if ident not in best or version>best[ident][0]:best[ident]=(version,value)
  return sum(value for _,value in best.values())
 if kind=='weighted_mean':return sum(Fraction(mean)*count for mean,count in zip(p['means'],p['counts']))/sum(p['counts'])
 if kind=='mean_missing':
  valid=[x for x in p['values']if x is not None];return Fraction(sum(valid),len(valid))
 if kind=='known_price':return sum(number*p['prices'][ident]for ident,number in p['items']if ident in p['prices'])
 if kind=='sample_percent':return Fraction(p['yes'],p['responded'])*100
 if kind=='true_ratio':return Fraction(p['second'],p['first'])
 if kind=='overlap':return sum(ident in p['train']for ident in set(p['test']))
 if kind=='nearest':
  distances=[abs(p['point']-value)for value,label in p['examples']];return p['examples'][distances.index(min(distances))][1]
 if kind=='accuracy':return Fraction(sum(p['correct']),sum(p['total']))*100
 if kind=='sensor_rule':
  if p['light']<6:return'tinjau manusia'
  return'X'if p['temperature']>=30 else'Y'
 if kind=='majority':
  counts=Counter(p['labels']);maximum=max(counts.values());winners=[label for label,n in counts.items()if n==maximum];return p['tie']if p['tie']in winners else winners[0]
 raise AssertionError(kind)
items=json.loads((HERE/'QUANT-AUTHORING.json').read_text());checks=[]
for q in items:
 result=display(solve(q['source']['parameters']));assert result==q['answer'],(q['source'],q['answer'],result)
 assert sum(x==result for x in[q['answer'],*q['wrong']])==1
 checks.append({'subject':q['source']['subject'],'material':q['source']['material'],'design':q['source']['skill'],'variant':q['source']['variant'],'answer':result,'status':'passed'})
report={'status':'passed','computed_questions':len(checks),'designs':60,'checks':checks,'limitations':'Independent arithmetic, enumeration, graph search and interpreter checks; editorial review still needed for wording and pedagogy.'}
(HERE/'NUMERIC-VERIFICATION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('Independent computations passed:',len(checks))
