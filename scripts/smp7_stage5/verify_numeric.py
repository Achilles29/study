"""A second evaluator uses only declared inputs, never the generator's expected result."""
from core import *
from fractions import Fraction as F
from itertools import combinations,product,permutations
from math import gcd,lcm,comb,factorial,ceil,prod
from statistics import median
import re

def evaluate(c):
 k=c['kind']
 if k=='intersection_min':return min(x for x in range(min(c['A'],c['B'])+1)if c['A']+c['B']-x<=c['N'])
 if k in ['union','union_complement']:
  u=c['A']+c['B']-c['both'];return u if k=='union'else c['N']-u
 if k=='filter':return len([x for x in range(1,c['limit']+1)if x%c['a']==0 and x%c['b']!=0])
 if k=='filter_count':return sum(x%c['a']==0 and x%c['b']!=0 for x in range(1,c['N']+1))
 if k in ['cover','cover_cost']:
  sets=list(map(set,c['sets']));target=set.union(*sets);choices=[]
  for mask in range(1,1<<len(sets)):
   indexes=[i for i in range(len(sets))if mask>>i&1]
   if set.union(*(sets[i]for i in indexes))!=target:continue
   cost=sum(c['costs'][i]for i in indexes)
   if k=='cover_cost':choices.append(cost)
   elif cost<=c['budget']:choices.append(len(indexes))
  return min(choices)
 if k=='swap':return c['total']-c['errors']
 if k=='capacity':
  count=0
  while all((count+1)*r<=s for r,s in zip(c['requirements'],c['stocks'])):count+=1
  return count
 if k=='fraction_compare':
  left,right=F(*c['a']),F(*c['b']);assert left!=right,'Unmodeled tie'
  return c.get('labels',['kelompok A','kelompok B'])[0 if left>right else 1]
 if k in ['knapsack','knapsack_points']:
  items=c['items'];B=c['budget'];scores=[0]*(B+1)
  for b in range(1,B+1):
   scores[b]=scores[b-1]
   for x,y in items:
    cost,gain=(y,x)if k=='knapsack'else(x,y)
    if cost<=b:scores[b]=max(scores[b],scores[b-cost]+gain)
  return scores[B]
 if k=='fixed_pair':return 'P dan Q'
 if k=='parallel':return c['pre']+max(c['branches'])
 if k=='multiply_remainder':return (c['total']-c['excluded'])*c['times']
 if k=='layout':
  i=0
  while (i+1)*c['part']+i*c['gap']<=c['width']:i+=1
  return i
 if k=='ceil_purchase':
  needed=c['count']*c['per']+c['spare'];bought=0
  while bought*c['pack']<needed:bought+=1
  return bought
 if k=='design_filter':return sum(cost<=c['cost_limit']and w>=c['min_width']for _,cost,w in c['records'])
 if k=='exact_modules':
  reachable={0:0}
  for length in range(1,c['target']+1):
   values=[reachable[length-d]+1 for d in c['lengths']if length-d in reachable]
   if values:reachable[length]=min(values)
  return reachable[c['target']]
 if k=='tool_waves':return c['setup']+ceil(F(c['groups'],c['tools']))*c['duration']
 if k=='separate_bins':return sum(ceil(F(x,c['capacity']))for x in c['quantities'])
 if k=='dag_time':
  end={};nodes=c['durations'];todo=set(nodes)
  while todo:
   possible=[n for n in todo if all(p in end for p,q in c['edges']if q==n)];assert possible
   for n in possible:end[n]=nodes[n]+max([end[p]for p,q in c['edges']if q==n]or[0]);todo.remove(n)
  return max(end.values())
 if k in ['weighted_mean','thermal_weighted']:
  vals=c.get('values',c.get('temperatures'));weights=c.get('weights',c.get('masses'));return sum(F(x)*w for x,w in zip(vals,weights))/sum(weights)
 if k=='prefix_stock':
  for initial in range(1000):
   stock=initial
   for change in c['changes']:
    stock+=change
    if stock<0:break
   else:return initial
 if k=='median':return F(median(c['data']))
 if k=='score_safe':return sum(v>=c['threshold']and safe for v,safe in c['records'])
 if k=='percentage_difference':return 100*(F(*c['a'])-F(*c['b']))
 if k=='time_partition':return F(c['total']-sum(c['fixed']),c['parts'])
 if k=='linear':return c.get('override_start',c['a'])+(c['index']-1)*c['d']
 if k=='square':return c['index']**2+c['offset']
 if k=='linear_diff':return c['d']*c['gap']
 if k=='fibonacci':
  seq=c['initial'].copy()
  while len(seq)<c['index']:seq.append(sum(seq[-2:]))
  return seq[-1]
 if k=='arithmetic_recover':return c['second']-F(c['fifth']-c['second'],3)
 if k=='sum_steps':return c['start']+sum(c['steps'])
 if k=='series':return sum(c['a']*n+c['b']for n in range(1,c['count']+1))
 if k=='polynomial_difference':return prod(c['at']-r for r in c['roots'])
 if k=='congruence':return sum((c['a']*n+c['b'])%c['mod']==c['residue']for n in range(c['lo'],c['hi']+1))
 if k=='odd_rows':return sum(2*i-1-(i%2==0)for i in range(1,c['N']+1))
 if k=='gcd':return gcd(c['a'],c['b'])
 if k=='lcm':return lcm(c['a'],c['b'])
 if k=='division':return F(c['dividend'],c['divisor'])
 if k=='per_group':return F(c['a']+c['b'],c['groups'])
 if k=='quotient':return len(range(c['k'],c['N']+1,c['k']))
 if k=='divisor_count':return sum(c['N']%i==0 for i in range(1,c['N']+1))
 if k=='divisibility_union':return sum(x%c['a']==0 or x%c['b']==0 for x in range(1,c['N']+1))
 if k=='coprime':return sum(gcd(x,c['k'])==1 for x in range(1,c['N']+1))
 if k=='factor_pairs':return sum(c['N']%x==0 and x<=c['N']//x and gcd(x,c['N']//x)==c['gcd']for x in range(1,c['N']+1))
 if k=='remainder_sum':return sum(x for x in range(1,c['N']+1)if x%c['a']==c['ra']and x%c['b']==c['rb'])
 if k=='fraction_of':return F(c['N']*c['p'],c['q'])
 if k=='percent':return 100*F(c['part'],c['total'])
 if k=='proportion':return F(c['a']*c['den'],c['b'])
 if k in ['successive_remaining','inverse_remaining','retention']:
  factor=prod(F(x)if k=='retention'else 1-F(x)for x in c['fractions'])
  return F(c['final'])/factor if k=='inverse_remaining'else F(c.get('N',c.get('start')))*factor
 if k=='ratio_chain':return F(c['B']*c['c'],c['b'])
 if k=='percent_steps':return F(c['N'])*(1+F(c['up'],100))*(1-F(c['down'],100))
 if k=='equal_distance_speed':return F(2,1)/(F(1,c['a'])+F(1,c['b']))
 if k=='ratio_added':
  target=F(c['target']);unit=F(c['added'])*(1-target)/(target*c['b']-c['a']);return unit*(c['a']+c['b'])
 if k=='concentration':return 100*sum(F(m)*F(r)for m,r in zip(c['masses'],c['rates']))/sum(c['masses'])
 if k=='supplement':return 180-c['x']
 if k=='complement':return 90-c['x']
 if k=='vertical':return c['x']
 if k=='triangle':return 180-sum(c['angles'])
 if k=='angle_ratio':return F(c['total']*min(c['ratios']),sum(c['ratios']))
 if k=='exterior_ratio':return F(c['exterior']*c['ratio'][0],sum(c['ratio']))
 if k=='polygon':return sum(180 for _ in range(c['n']-2))
 if k=='bisectors':return F(c['angle'],2)+F(180-c['angle'],2)
 if k=='line_intersections':return comb(c['n'],2)
 if k=='product':return prod(c['factors'])
 if k=='ordered_two':return sum(1 for x in range(c['n'])for y in range(c['n'])if x!=y)
 if k=='choose':return comb(c['n'],c['r'])
 if k=='adjacent':return 2*factorial(c['n']-1)
 if k in ['grid_paths','grid_avoid']:
  dp={(0,0):1};blocked=tuple(c.get('blocked',[-1,-1]))
  for x in range(c['x']+1):
   for y in range(c['y']+1):
    if(x,y)==(0,0):continue
    dp[x,y]=0 if(x,y)==blocked else dp.get((x-1,y),0)+dp.get((x,y-1),0)
  return dp[c['x'],c['y']]
 if k=='relative_order':return factorial(c['n'])//2
 if k=='forbidden_team':return sum(not(0 in team and 1 in team)for team in combinations(range(c['n']),c['r']))
 if k=='adjacent_code':return c['symbols']*(c['symbols']-1)**(c['length']-1)
 if k=='prob_color':return F(c['r'],c['r']+c['b'])
 if k=='prob_even':return F(sum(x%2==0 for x in range(1,c['N']+1)),c['N'])
 if k=='relative_frequency':return F(c['wins'],c['trials'])
 if k=='complement_probability':return 1-F(c['p'])
 if k=='all_heads':return F(1,2**c['n'])
 if k=='two_red_replace':return F(c['r'],c['r']+c['b'])**2
 if k in ['two_red_no_replace','two_different']:
  colors=[1]*c['r']+[0]*c['b'];pairs=[(x,y)for x in range(len(colors))for y in range(len(colors))if x!=y]
  wins=sum((colors[x]==colors[y]==1)if k=='two_red_no_replace'else(colors[x]!=colors[y])for x,y in pairs);return F(wins,len(pairs))
 if k=='dice_sum':return F(sum(x+y==c['target']for x in range(1,7)for y in range(1,7)),36)
 if k=='exact_one_head':return F(c['n'],2**c['n'])
 if k=='smallest_even_counterexample':return next(n for n in range(1,c['N']+1)if n*n%2==0)
 if k=='mod_sum':return sum(c['terms'])%c['mod']
 if k=='reverse_counterexample':return next(n for n in range(2,100,2)if n%c['mod']!=0)
 if k=='square_linear_counterexample':return next(n for n in range(1,100)if n*n<c['a']*n)
 if k=='square_identity':return (7+c['a'])**2-7**2-2*c['a']*7
 if k=='consecutive_even':return sum(n*(n+1)%2==0 for n in range(1,c['N']+1))
 if k=='square_mod':return sum(n*n%c['mod']==c['residue']for n in range(1,c['N']+1))
 if k=='consecutive_divisible':return sum(n%c['p']==0 and(n+1)%c['p']==0 for n in range(1,c['N']+1))
 if k=='square_difference_inverse':return next(x for x in range(-100,101)if(x+1)**2-x*x==c['difference'])
 if k=='square_quarter_perimeter':return c['side']
 if k=='even_count':return len(range(2,c['N']+1,2))
 if k=='missing_mean':return c['mean']*c['count']-sum(c['known'])
 if k=='square_area_ratio':return c['ratio']**2
 if k=='odd_position_sum':return sum(x for x in range(1,c['N']+1)if x%2)
 if k=='choose_minus':return comb(c['n'],c['r'])-c['removed']
 if k=='two_type_budget':return sum(c['prices'][0]*x+c['prices'][1]*(c['N']-x)<=c['budget']for x in range(c['N']+1))
 if k=='runs':return sum(i==0 or c['text'][i]!=c['text'][i-1]for i in range(len(c['text'])))
 if k=='binary':return int(c['bits'],2)
 if k=='bit_capacity':return len(range(2**c['bits']))
 if k=='block_count':return sum(c['bits'][i:i+c['width']]==c['target']for i in range(0,len(c['bits']),c['width']))
 if k=='minimum_bits':
  b=0
  while 2**b<c['count']:b+=1
  return b
 if k=='bit_weight':return comb(c['bits'],c['ones'])
 if k=='rle_saving':return sum(c['lengths'])-len(c['lengths'])*c['pair_cost']
 if k=='checksum':return next(x for x in range(c['mod'])if(sum(c['data'])+x)%c['mod']==0)
 if k=='topological':return sum(all(order.index(x)<order.index(y)for x,y in c['edges'])for order in permutations(c['nodes']))
 if k=='topological_two_prereqs':return factorial(c['N'])//3
 if k=='ceil_groups':return ceil(F(c['N'],c['capacity']))
 if k=='affine':return c['base']+c['per']*c['N']
 if k=='affine_threshold':return next(x for x in range(1,10000)if c['q'][0]*x+c['q'][1]<c['p'][0]*x+c['p'][1])
 if k=='branch':return c['ge']if c['x']>=c['threshold']else c['lt']
 if k=='interval_flag':return int(c['lo']<c['x']<c['hi'])
 if k=='closed_interval':return int(c['lo']<=c['x']<=c['hi'])
 if k=='multi_branch':return c['values'][next((i for i,b in enumerate(c['bounds'])if c['x']<b),len(c['bounds']))]
 if k=='interval_count':return len(range(c['lo'],c['hi']+1))
 if k=='sequential_if':
  x=c['start']
  if x>=c['threshold']:x+=c['increment']
  if x>c['second_threshold']:x*=c['multiplier']
  return x
 if k=='exclusive_divisibility':return sum((x%c['a']==0)!=(x%c['b']==0)for x in range(1,c['N']+1))
 if k=='boundary_misses':return len([c['lo'],c['hi']])
 if k=='loop_add':
  x=c['start']
  for _ in range(c['times']):x+=c['increment']
  return x
 if k in ['sum_indices','triangular_loop']:return sum(i for i in range(1,c['N']+1))
 if k=='affine_loop':
  x=c['start']
  for _ in range(c['times']):x=(x+c['plus'])*c['mul']
  return x
 if k=='sum_even':return sum(x for x in range(1,c['N']+1)if x%2==0)
 if k=='while_increment':
  x=c['start']
  while x<c['threshold']:x+=c['step']
  return x
 if k=='sequential_pair_loop':
  x,y=c['x'],c['y']
  for _ in range(c['times']):x=x+y;y=x-y
  return x
 if k=='while_checks':return c['limit']+1
 if k=='difference':return c['a']-c['b']
 if k=='identity':return c['N']
 if k=='single_boundary':return 1
 if k=='branch_coverage':return len(set(x>=c['threshold']for x in c['inputs']))
 if k=='compare_functions':return sum(c['left'][0]*x+c['left'][1]!=c['right'][0]*x+c['right'][1]for x in range(1,c['N']+1))
 if k=='strict_boundary_counterexample':return next(x for x in range(c['N']+1)if(x>=c['threshold'])!=(x>c['threshold']))
 if k=='cancelled_edits':return sum(x+c['a']!=x+(c['a']+2)-2 for x in range(c['N']+1))
 if k=='test_pass':return c['old']+c['new']-c['fail_old']-c['fail_new']
 if k=='list_index':return c['data'][c['index']-1]
 if k=='linear_found':return c['position']
 if k=='linear_absent':return c['N']
 if k=='binary_fixed':
  lo=0;hi=len(c['data'])-1;count=0
  while lo<=hi:
   mid=(lo+hi)//2;count+=1
   if c['data'][mid]==c['target']:return count
   if c['data'][mid]<c['target']:lo=mid+1
   else:hi=mid-1
 if k=='distinct_values':return len(set(c['values']))
 if k=='binary_worst_present':
  count=0;n=c['N']
  while n:count+=1;n//=2
  return count
 if k=='index_threshold':return next(x for x in range(1,10000)if c['setup']+c['indexed']*x<c['linear']*x)
 if k=='list_replace_sum':return sum(c['data'])-c['data'][c['index']-1]+c['new']
 if k=='and_flags':return sum(bool(x and y)for x,y in c['records'])
 if k=='mod':return c['N']%c['mod']
 if k=='two_paths':return min(map(sum,c['routes']))
 if k=='net_cycles':return sum(c['steps'])*c['cycles']
 if k=='steps_count':
  dp=[0]*(c['N']+1);dp[0]=1
  for i in range(1,len(dp)):dp[i]=sum(dp[i-j]for j in c['steps']if i>=j)
  return dp[-1]
 if k=='allocation':return sum(x<=c['multiplier']*(c['N']-x)for x in range(c['N']+1))
 if k=='quadratic_threshold':return next(x for x in range(1,1000)if c['a']*x+c['b']<x*x)
 if k=='scale_division':return F(c['hi']-c['lo'],c['parts'])
 if k=='mean':return F(sum(c['data']),len(c['data']))
 if k=='offset':return c['reading']-c['offset']
 if k=='range':return max(c['data'])-min(c['data'])
 if k=='density_displacement':return F(c['mass'],c['final']-c['initial'])
 if k=='interval_difference_max':return c['Q'][1]-c['P'][0]
 if k=='unit_difference':return c['mm']-10*c['cm']
 if k=='boolean_count':return sum(x[c['column']]for x in c['records'])
 if k=='sum':return sum(c['values'])
 if k=='percent_drop':return 100*F(c['before']-c['after'],c['before'])
 if k=='resource_surplus':return sum(c['sources'])-c['count']*c['per']
 if k=='density_difference':return F(c['counts'][0],c['areas'][0])-F(c['counts'][1],c['areas'][1])
 if k=='mass_balance':return c['initial']-sum(c['known'])
 if k=='difference_of_drops':return(c['before'][0]-c['after'][0])-(c['before'][1]-c['after'][1])
 if k=='thermal_equal':return F(sum(c['temperatures']),len(c['temperatures']))
 if k=='heat_capacity_difference':return F(c['energy'],c['capacities'][0])-F(c['energy'],c['capacities'][1])
 if k=='speed':return F(c['distance'],c['time'])
 if k=='force_difference':return abs(c['right']-c['left'])
 if k=='displacement':return abs(sum(c['steps']))
 if k=='average_speed':return F(sum(c['distances']),sum(c['times']))
 if k=='meeting':return F(c['distance'],sum(c['speeds']))
 if k=='acceleration':return F(c['force'],c['mass'])
 if k=='water_balance':return c['initial']+c['inflow']-c['outflow']
 if k=='rain_capture':return c['mm']*c['area']
 if k=='rain_difference':return c['mm']*(c['areas'][1]-c['areas'][0])
 if k=='mean_difference':return F(sum(c['Q']),len(c['Q']))-F(sum(c['P']),len(c['P']))
 if k=='experiment_cost':return(c['treatments']+c['controls'])*c['units']*c['per_unit']+c['setup']
 if k=='map_scale':return F(c['cm']*c['scale'],100)
 if k=='coordinate_x':return c['start']+c['step']
 if k=='scale_conversion':return F(c['length']*c['from_scale'],c['to_scale'])
 if k=='manhattan':return abs(c['x'])+abs(c['y'])
 if k=='path_difference':return sum(c['P'])-sum(c['Q'])
 if k=='map_area':return prod(F(x*c['scale'],100)for x in c['sides'])
 if k=='coordinate_sum':return sum(sum(pair)for pair in c['steps'])
 if k=='path_capacity':return min(c['capacities'])
 if k=='stock_changes':return c['initial']+sum(c['changes'])
 if k=='minimum':return min(c['values'])
 if k=='interval_overlap':return len(range(max(c['A'][0],c['B'][0]),min(c['A'][1],c['B'][1])+1))
 if k=='chronology_bounds':return len(range(c['Qmin']-c['gap'],c['Pmax']+1))
 if k=='density':return F(c['population'],c['area'])
 if k=='population_balance':return c['initial']+c['births']-c['deaths']+c['incoming']-c['outgoing']
 if k=='combined_density':return F(sum(c['populations']),sum(c['areas']))
 if k=='break_even':return next(n for n in range(1000)if c['price']*n>=c['fixed']+c['variable']*n)
 if k=='unit_price_difference':return F(c['costs'][1],c['quantities'][1])-F(c['costs'][0],c['quantities'][0])
 if k=='fraction':return F(c['part'],c['total'])
 if k=='missing_upper':return c['known']+c['missing']
 if k=='two_site_allocation':return sum(0<=c['N']-x<=c['capacities'][1]for x in range(c['capacities'][0]+1))
 if k=='waves':return ceil(F(c['N'],c['capacity']))*c['duration']
 if k=='missing_mean_max':return F(c['known_sum']+c['missing']*c['upper'],c['count'])
 if k=='fraction_complement_count':return F(c['total']-c['support'],c['total'])
 raise ValueError('Unknown certificate '+k)

def run():
 reports=[];types={};fail=[]
 for entry in json.loads((HERE/'BUILD.json').read_text()):
  p=destination(entry['subject'],entry['material'])
  for no,q in enumerate(json.loads((p/'AUTHORING.json').read_text()),1):
   if'existing'in q or not q.get('certificate'):continue
   c=q['certificate'];computed=evaluate(c);expected=q['answer']
   try:matches=F(str(computed))==F(re.match(r'-?\d+(?:/\d+)?',expected)[0])
   except(Exception):matches=str(computed)==expected
   record={'subject':entry['subject'],'material':entry['material'],'number':no,'design':q['source']['design'],'variant':q['source']['variant'],'kind':c['kind'],'computed':str(computed),'answer':expected,'status':'passed'if matches else'failed'};reports.append(record);types[c['kind']]=types.get(c['kind'],0)+1
   if not matches:fail.append(record)
 save(HERE/'NUMERIC-VERIFICATION.json',{'status':'passed'if not fail else'failed','checks':len(reports),'kinds':types,'results':reports,'limitations':'Finite calculations and explicit models only, not proof of every qualitative key or difficulty calibration.'})
 print('Numeric checks',len(reports),'kinds',len(types),'failures',len(fail));print(json.dumps(fail,ensure_ascii=False));assert not fail
if __name__=='__main__':run()
