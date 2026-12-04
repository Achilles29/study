from core import *
from fractions import Fraction as F
from itertools import combinations,product
from math import isqrt,factorial,comb,prod
from statistics import median
from collections import Counter
from numeric_reference import solve as reference
import sympy as sp,re

def roots(coeff):
 x=sp.Symbol('x');return sorted(set(sp.solve(sum(sp.Rational(v)*x**(2-i)for i,v in enumerate(coeff)),x)))
def quadratic(c,x):return sum(F(v)*F(x)**(2-i)for i,v in enumerate(c))
def vertex(c):return-F(c[1],2*c[0])
def genetic_pairs(parents):return[(a,b)for a in parents[0]for b in parents[1]]
def criterion(pair,name):
 return {'dominant':lambda:'A'in pair,'recessive':lambda:pair==('a','a'),'heterozygous':lambda:len(set(pair))==2,'not_AA':lambda:pair!=('A','A')}[name]()
def transform(point,operations):
 # Homogeneous matrices give an independent composition of the point transforms.
 X=sp.Matrix([*point,1])
 for op in operations:
  k=op[0]
  if k=='translate':M=sp.Matrix([[1,0,op[1]],[0,1,op[2]],[0,0,1]])
  elif k=='reflect_y':M=sp.diag(-1,1,1)
  elif k=='reflect_vertical':M=sp.Matrix([[-1,0,2*op[1]],[0,1,0],[0,0,1]])
  elif k=='reflect_horizontal':M=sp.Matrix([[1,0,0],[0,-1,2*op[1]],[0,0,1]])
  elif k=='rotate90':M=sp.Matrix([[0,-1,0],[1,0,0],[0,0,1]])
  elif k=='rotate180':M=sp.diag(-1,-1,1)
  elif k=='scale':M=sp.diag(op[1],op[1],1)
  elif k=='scale_center':
   ratio,cx,cy=op[1:];M=sp.Matrix([[ratio,0,cx*(1-ratio)],[0,ratio,cy*(1-ratio)],[0,0,1]])
  else:raise AssertionError(op)
  X=M*X
 return X[0]+X[1]

def solve(c):
 k=c['kind'];f=lambda x:F(c[x])
 if k=='square_not_cube':
  cubes={i**3 for i in range(1,c['maximum']+1)if i**3<=c['maximum']};return len({i*i for i in range(1,isqrt(c['maximum'])+1)}-cubes)
 if k=='sum_modular':return sum(pow(b,e,c['mod'])for b,e in c['terms'])%c['mod']
 if k=='sum_integer_range':return sum(range(c['low'],c['high']+1))
 if k=='next_square_multiplier':return next(n for n in range(1,100000)if c['factor']*n>c['threshold']and isqrt(c['factor']*n)**2==c['factor']*n)
 if k=='radical_ratio':return F(c['a'])+1/F(c['a'])
 if k=='power_equation':return c['rightcoeff']*c['a']+c['rightoffset']-c['leftcoeff']*c['a']
 if k=='square_annulus':return sum(c['low']<x*x<=c['high']for x in range(-isqrt(c['high']),isqrt(c['high'])+1))
 if k=='finite_range':return len({(x-c['center'])**2 for x in range(c['lo'],c['hi']+1)})
 if k=='affine_inverse':return(f('y')-f('b'))/f('m')
 if k=='onto_two':return sum(len(set(values))==2 for values in product([0,1],repeat=c['size']))
 if k=='line_intersection_sum':
  m1,b1=c['lines'][0];m2,b2=c['lines'][1];x=F(b2-b1,m1-m2);return x+m1*x+b1
 if k=='equal_output_pairs':return sum(x*x==y*y for x,y in combinations(range(c['lo'],c['hi']+1),2))
 if k=='iterate_affine':
  x=F(c['x'])
  for _ in range(c['times']):x=c['m']*x+c['b']
  return x
 if k=='count_affine_interval':return sum(c['ylo']<=c['m']*x+c['b']<c['yhi']for x in range(c['lo'],c['hi']+1))
 if k=='power':return f('a')**c['exponent']
 if k=='domain_exclude':return len(set(range(c['lo'],c['hi']+1))-set(c['exclude']))
 if k=='factorial':return factorial(c['n'])
 if k=='crossing_cost':
  x=F(c['b0']-c['a0'],c['am']-c['bm']);return c['a0']+c['am']*x
 if k=='axis_triangle':return f('x')*f('y')/2
 if k=='collinear_x':
  ax,ay=c['A'];bx,by=c['B'];return ax+F(c['cy']-ay,by-ay)*(bx-ax)
 if k=='perpendicular_eval':return -1/f('slope')*f('x')+f('b')
 if k=='slope':
  (x1,y1),(x2,y2)=c['points'];return F(y2-y1,x2-x1)
 if k=='compare_affine_count':
  m,b=c['first'];n,d=c['second'];return sum(m*x+b<n*x+d for x in range(c['lo'],c['hi']+1))
 if k=='parallel_band':return f('gap')*f('width')
 if k=='distance_squared':return sum((F(a)-F(b))**2 for a,b in zip(*c['points']))
 if k in['two_price','two_price_complement']:
  values=[x for x in range(c['count']+1)if x*c['expensive']+(c['count']-x)*c['cheap']==c['total']];assert len(values)==1
  return values[0]if k=='two_price'else c['count']-values[0]
 if k=='digit_number':return next(10*x+y for x in range(1,10)for y in range(10)if x+y==c['sum']and(10*x+y)-(10*y+x)==c['difference'])
 if k=='transfer_balance':return(f('total')+2*f('transfer'))/2
 if k=='diophantine_count':return sum(c['a']*x+c['b']*y==c['total']for x in range(c['total']//c['a']+1)for y in range(c['total']//c['b']+1))
 if k in['system_sum','system_x']:
  answer=sp.Matrix(c['matrix']).inv()*sp.Matrix(c['rhs']);return sum(answer)if k=='system_sum'else answer[0]
 if k=='age_sum':return(f('total')+(f('ratio')-1)*f('years'))/(f('ratio')+1)
 if k=='space_diagonal':return sp.sqrt(sum(x*x for x in c['edges']))
 if k=='isosceles_height':return sp.sqrt(f('side')**2-(f('base')/2)**2)
 if k=='point_distance':return sp.sqrt(sum((F(a)-F(b))**2 for a,b in zip(*c['points'])))
 if k=='ladder_drop':return f('initialheight')-sp.sqrt(f('length')**2-f('newbase')**2)
 if k=='rectangle_perimeter':return 2*(f('side')+sp.sqrt(f('diag')**2-f('side')**2))
 if k=='rhombus_perimeter':return 4*sp.sqrt(sum(F(d,2)**2 for d in c['diagonals']))
 if k=='right_triangle_area':return f('leg')*sp.sqrt(f('hyp')**2-f('leg')**2)/2
 if k=='rectangle_route_difference':return sum(c['sides'])-sp.sqrt(sum(v*v for v in c['sides']))
 if k=='transform_sum':return transform(c['point'],c['operations'])
 if k=='repeated_rotation':return transform(c['point'],[['rotate90']]*(c['turns']%4))
 if k=='hollow_cube':return f('edge')**3-prod(c['hole'])
 if k=='painted_cube':
  n=c['n'];return sum(sum(x in[0,n-1]for x in p)==c['faces']for p in product(range(n),repeat=3))
 if k=='open_box_area':return f('l')*f('w')+2*f('h')*(f('l')+f('w'))
 if k=='axis_cube_pack':return prod(v//c['edge']for v in c['box'])
 if k=='right_tri_prism_surface':
  u,v=c['legs'];return u*v+(u+v+sp.sqrt(u*u+v*v))*c['length']
 if k=='pyramid_height':return 3*f('volume')/f('base')
 if k=='wire_cubes':return(f('wire')/(12*f('cubes')))**3
 if k=='weighted_mean_extra':return(sum(F(n)*F(m)for n,m in zip(c['counts'],c['means']))+sum(c['extra']))/(sum(c['counts'])+len(c['extra']))
 if k=='median_impute_mean':return sum(c['median']if x is None else x for x in c['data'])/F(len(c['data']))
 if k=='mean_change':return F(sum(c['new']),len(c['new']))-F(sum(c['old']),len(c['old']))
 if k=='weighted_missing':return(f('mean')*(f('knownweight')+f('unknownweight'))-f('knownweight')*f('known'))/f('unknownweight')
 if k=='dice_not_total':return F(sum(x+y!=c['total']for x,y in product(range(1,7),repeat=2)),36)
 if k=='survey_intersection':return c['a']+c['b']-(c['total']-c['neither'])
 if k=='next_blue_given_red':return F(c['blue'],c['red']+c['blue']-1)
 if k=='sqrt':return sp.sqrt(c['n'])
 if k=='floor_sqrt':return isqrt(c['n'])
 if k=='reciprocal_sum':return sum(1/F(x)for x in c['values'])
 if k=='scientific_exponent':
  coef=F(c['coefficient']);e=c['exponent']
  while coef>=10:coef/=10;e+=1
  while coef<1:coef*=10;e-=1
  return e
 if k=='square_root_filter':return sum(x%c['mod']!=0 for x in range(1,isqrt(c['maximum'])+1))
 if k=='square_difference_product':
  xy=[(x,y)for x in range(1,c['difference']+1)for y in range(1,x)if x-y==c['gap']and x*x-y*y==c['difference']];assert len(xy)==1;return prod(xy[0])
 if k=='power_times':return f('factor')*f('base')**c['exponent']
 if k=='integer_count':return len(range(c['lo'],c['hi']+1))
 if k=='signed_square_count':return sum(x*x>=c['low']for x in range(-c['upper_abs']+1,c['upper_abs']))
 if k=='quadratic_stat':
  rr=roots(c['coeff']);stat=c['stat']
  return {'min':lambda:min(rr),'sum':lambda:sum(rr),'product':lambda:prod(rr),'count':lambda:len(rr),'gap':lambda:max(rr)-min(rr),'square_sum':lambda:sum(x*x for x in rr),'reciprocal_sum':lambda:sum(1/x for x in rr)}[stat]()
 if k=='quadratic_missing_constant':return-f('root')**2-f('b')*f('root')
 if k=='rectangle_from_area':return next(x for x in range(1,c['area']+1)if x*(x+c['difference'])==c['area'])
 if k=='discriminant':return c['coeff'][1]**2-4*c['coeff'][0]*c['coeff'][2]
 if k=='negative_product_count':return sum((x-c['roots'][0])*(x-c['roots'][1])<0 for x in range(min(c['roots']),max(c['roots'])+1))
 if k=='double_root_constant':return f('b')**2/4
 if k=='max_distinct_root_product':return max(x*(c['sum']-x)for x in range(1,c['sum'])if x!=c['sum']-x)
 if k=='inner_frame':return(f('outer')-sp.sqrt(c['innerarea']))/2
 if k=='square_minus_two':return f('value')**2-2
 if k=='roots_in_interval':return sum(bool(c['lo']<=x<=c['hi'])for x in roots(c['coeff']))
 if k=='quadratic_eval':return quadratic(c['coeff'],c['x'])
 if k in ['vertex_value','vertex_x','vertex_sum','vertex_minus_initial']:
  x=vertex(c['coeff']);y=quadratic(c['coeff'],x);return {'vertex_value':lambda:y,'vertex_x':lambda:x,'vertex_sum':lambda:x+y,'vertex_minus_initial':lambda:y-c['coeff'][2]}[k]()
 if k in ['quadratic_interval_max','quadratic_interval_min']:
  xs=[F(c['lo']),F(c['hi'])];vx=vertex(c['coeff'])
  if c['lo']<=vx<=c['hi']:xs.append(vx)
  return(max if k.endswith('max')else min)(quadratic(c['coeff'],x)for x in xs)
 if k=='root_gap':
  rr=roots(c['coeff']);return max(rr)-min(rr)
 if k=='reflected_input':return 2*f('center')-f('input')
 if k=='quadratic_integer_below':return sum((x-c['center'])**2<c['limit']for x in range(c['center']-c['limit'],c['center']+c['limit']+1))
 if k=='quadratic_from_values':
  const=c['f0'];b=c['f1']-const-1;return quadratic([1,b,const],c['x'])
 if k=='three_side_garden':return f('fence')**2/8
 if k=='similar_area_fraction':return f('area')*(f('large')/f('small'))**2
 if k=='nested_triangle_area':return f('whole')*(1-(f('num')/f('den'))**2)
 if k=='division_times':return f('total')*f('num')/f('den')
 if k=='circle_coefficient':return 2*f('r')if c['measure']=='circumference'else f('r')**2
 if k=='cylinder_coefficient':
  r,h=f('r'),f('h');return {'volume':lambda:r*r*h,'lateral':lambda:2*r*h,'total':lambda:2*r*(r+h)}[c['measure']]()
 if k=='sphere_coefficient':return 4*f('r')**2 if c['measure']=='area'else F(4,3)*f('r')**3
 if k=='cone_volume_coefficient':return f('r')**2*f('h')/3
 if k=='arc_coefficient':return 2*f('r')*f('angle')/360
 if k=='sector_coefficient':return f('r')**2*f('angle')/360
 if k=='hollow_cylinder_coefficient':return(f('outer')**2-f('inner')**2)*f('h')
 if k=='hemisphere_closed_coefficient':return 3*f('r')**2
 if k=='cylinder_cone_volume':return f('r')**2*(f('cylinder_h')+f('cone_h')/3)
 if k=='cone_lateral_coefficient':return f('r')*sp.sqrt(f('r')**2+f('h')**2)
 if k=='sphere_cylinder_rise':return F(4,3)*f('sphere_r')**3/f('cylinder_r')**2
 if k=='sector_perimeter':return 2*f('r')+2*f('r')*f('pi')*f('angle')/360
 if k=='repeated_clockwise':return transform(c['point'],[['rotate90']]*(3*c['turns']%4))
 if k=='dilation_center_sum':return sum((F(c['factor'])*F(p)-F(q))/(F(c['factor'])-1)for p,q in zip(c['P'],c['Q']))
 if k=='mean':return F(sum(c['data']),len(c['data']))
 if k=='median':return median(list(map(F,c['data'])))
 if k=='range':return max(c['data'])-min(c['data'])
 if k=='count_equal':return c['data'].count(c['value'])
 if k=='missing_mean_value':return c['count']*c['mean']-sum(c['known'])
 if k=='percentage':return 100*f('part')/f('total')
 if k=='weighted_minus_unweighted':return sum(F(n)*F(m)for n,m in zip(c['counts'],c['means']))/sum(c['counts'])-F(sum(c['means']),len(c['means']))
 if k=='remove_from_mean':return(f('count')*f('mean')-f('removed'))/(f('count')-1)
 if k=='missing_frequency':return f('f1')*(f('mean')-f('v1'))/(f('v2')-f('mean'))
 if k=='transformed_median':return median([F(c['m'])*F(x)+F(c['b'])for x in c['data']])
 if k=='median_change':return median(c['new'])-median(c['old'])
 if k=='number_probability':return F(sum(x%c['mod']==0 for x in range(1,c['maximum']+1)),c['maximum'])
 if k=='complement':return 1-f('p')
 if k=='product_probability':return prod(map(F,c['p']))
 if k in ['two_red','at_least_one_red','different_colors','all_blue_three']:
  data=['R']*c['red']+['B']*c['blue'];space=list(combinations(data,3 if k=='all_blue_three'else 2));test={'two_red':lambda p:all(x=='R'for x in p),'at_least_one_red':lambda p:'R'in p,'different_colors':lambda p:len(set(p))==2,'all_blue_three':lambda p:all(x=='B'for x in p)}[k];return F(sum(test(p)for p in space),len(space))
 if k=='number_union':return F(sum(any(x%m==0 for m in c['mods'])for x in range(1,c['maximum']+1)),c['maximum'])
 if k=='dice_total':return F(sum(a+b==c['total']for a,b in product(range(1,7),repeat=2)),36)
 if k=='total_probability':return sum(F(w)*F(p)for w,p in zip(c['weights'],c['p']))
 if k=='fraction_chain':return f('initial')*prod(map(F,c['fractions']))
 if k=='effective_ventilation':return(f('volume')-f('dead'))*f('frequency')
 if k=='flow_segments':return sum(F(r)*F(t)for r,t in zip(c['rates'],c['times']))
 if k=='work_energy_loss':return f('force')*f('path')-f('weight')*f('height')
 if k=='power_difference':return f('mass')*f('g')*(F(c['heights'][0],c['times'][0])-F(c['heights'][1],c['times'][1]))
 if k=='lever_with_weight':return(f('load')*f('loadarm')+f('barweight')*f('bararm'))/f('effortarm')
 if k=='echo_with_delay':return(f('total')-f('delay'))*f('speed')/2
 if k=='shadow_change':return f('height')*(F(c['screendistances'][1])-F(c['screendistances'][0]))/f('objectdistance')
 if k=='genetic_cross':
  space=genetic_pairs(c['parents']);return F(sum(criterion(p,c['criterion'])for p in space),len(space))
 if k=='genetic_conditional':
  space=[p for p in genetic_pairs(c['parents'])if criterion(p,c['given'])];return F(sum(criterion(p,c['target'])for p in space),len(space))
 if k=='at_least_success':return 1-(1-f('p'))**c['trials']
 if k=='parallel_resistance':return 1/sum(1/F(x)for x in c['resistors'])
 if k=='series_current':return f('voltage')/sum(c['resistors'])
 if k=='voltage_divider':return f('voltage')*F(c['resistors'][c['index']],sum(c['resistors']))
 if k=='kwh':return f('watts')*f('hours')/1000
 if k=='inverse_square':return f('initial')/f('distance_factor')**2
 if k=='series_parallel_current':return f('voltage')/(f('series')+1/sum(1/F(x)for x in c['parallel']))
 if k=='minimum_series_resistance':return max(F(0),f('voltage')/f('maxcurrent')-f('existing'))
 if k=='parallel_branch_drop':return f('voltage')/solve({'kind':'parallel_resistance','resistors':c['resistors']})-f('voltage')/F(c['resistors'][0])
 if k=='coulomb_ratio':return f('q1')*f('q2')/f('distance')**2
 if k=='resistor_energy_segments':return f('R')*sum(F(i)**2*F(t)for i,t in zip(c['currents'],c['times']))
 if k=='transformer_voltage':return f('vp')*f('ns')/f('np')
 if k=='transformer_current':return f('vs')*f('is')/f('vp')
 if k=='transformer_efficiency':return f('vp')*f('ip')*f('eta')/f('vs')
 if k=='reaction_final_molecules':
  extent=min(c['a2'],c['b2']);return c['a2']+c['b2']-2*extent+2*extent
 if k=='mass_ratio_leftover':
  extent=min(f('x')/f('rx'),f('y')/f('ry'));return f('x')-extent*f('rx')
 if k=='water_balance':return f('input')-f('infiltration')-f('evaporation')-f('storage_change')
 if k=='absolute_difference':return abs(f('a')-f('b'))
 if k=='percentage_point_difference':return 100*(f('correct1')/f('total1')-f('correct2')/f('total2'))
 return reference(c)

if __name__=='__main__':
 records=[];constants=[];errors=[]
 for name in ['MATH8','MATH9','SCIENCE8','SCIENCE9']:
  for g,ss in json.loads((HERE/(name+'-NEW.json')).read_text()).items():
   for s,mats in ss.items():
    for n,items in mats.items():
     for q in items:
      c=q.get('certificate')
      if not c:continue
      try:
       answer=F(str(solve(c)));actual=F(q['answer']);assert answer==actual,(actual,answer)
       entry=dict(grade=int(g),subject=s,material=int(n),design=q['source']['design'],method=c['kind'],answer=str(answer))
       (constants if c['kind']=='identity'else records).append(entry)
      except Exception as e:errors.append(dict(grade=g,subject=s,material=n,design=q['source']['design'],certificate=c,error=str(e)))
 save(HERE/'NUMERIC-VERIFICATION.json',dict(status='failed'if errors else'passed',checks=len(records),editorial_constants=len(constants),records=records,constant_records=constants,errors=errors))
 print('Independent data/formula checks',len(records),'constant bindings',len(constants),'errors',len(errors))
 for e in errors[:25]:print(e)
 assert not errors
