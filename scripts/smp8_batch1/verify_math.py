from core import *
from fractions import Fraction as F
from itertools import product,permutations
from math import prod,isqrt,comb
import sympy as sp

def transform(point,ops):
 x,y=map(F,point)
 for op in ops:
  if op[0]=='translate':x+=op[1];y+=op[2]
  elif op[0]=='reflect_x':y=-y
  elif op[0]=='reflect_y':x=-x
  elif op[0]=='reflect_diag':x,y=y,x
  elif op[0]=='reflect_vertical':x=2*op[1]-x
  elif op[0]=='rotate':
   for _ in range((op[1]%360)//90):x,y=-y,x
  elif op[0]=='dilate':x=op[2]+op[1]*(x-op[2]);y=op[3]+op[1]*(y-op[3])
  else:raise ValueError(op)
 return[x,y]
def system(rows):
 x,y=sp.symbols('x y');sol=sp.solve([a*x+b*y-c for a,b,c in rows],[x,y]);return sol[x],sol[y]
def check(c):
 k=c['kind'];x=sp.symbols('x',real=True)
 if k=='power':return sp.Rational(c['base'])**c['exponent']
 if k=='power_product':return prod(sp.Rational(c['base'])**e for e in c['exponents'])
 if k=='power_quotient':return sp.Rational(c['base'])**c['numerator']/sp.Rational(c['base'])**c['denominator']
 if k=='sqrt_exact':return sp.sqrt(c['N'])
 if k=='nested_power':return(sp.Rational(c['base'])**c['inner'])**c['outer']
 if k=='radical':return sp.sqrt(c['N'])
 if k=='radical_sum':return sum(sp.sqrt(n)for n in c['numbers'])
 if k=='signed_square_difference':return(-c['a'])**2-(-c['a']**2)
 if k=='scientific_exponent':
  coeff=F(c['coefficient']);e=c['exponent']
  while coeff>=10:coeff/=10;e+=1
  while coeff<1:coeff*=10;e-=1
  return e
 if k=='last_digit':return pow(c['base'],c['exponent'])%10
 if k=='floor_sqrt':return max(i for i in range(c['N']+1)if i*i<=c['N'])
 if k=='power_sum_exponent':return next(i for i in range(100)if c['count']*c['base']**i==c['base']**c['target_exp'])
 if k=='even_square_count':return sum(i*i<=c['N']for i in range(2,c['N']+1,2))
 if k=='sqrt_squared_difference':return abs(c['a']-c['b'])
 if k=='modular_power':return pow(c['base'],c['exponent'],c['mod'])
 if k=='power_ratio':return sp.Rational(c['base']**c['q'],c['base']**c['p'])
 if k=='square_interval_count':return sum(c['lo']**2<i*i<c['hi']**2 for i in range(-c['hi'],c['hi']+1))
 if k=='affine_eval':return c['m']*c['x']+c['b']
 if k=='affine_inverse':return F(c['y']-c['b'],c['m'])
 if k=='constant_range':return 1
 if k=='interval_count':return len(range(c['lo'],c['hi']+1))
 if k=='affine_difference':return(c['m']*c['x1']+c['b'])-(c['m']*c['x2']+c['b'])
 if k=='quadratic_eval':return c['a']*c['x']**2+c['b']*c['x']+c['c']
 if k=='affine_composition':return c['f'][0]*(c['g'][0]*c['x']+c['g'][1])+c['f'][1]
 if k=='function_count':return c['codomain']**c['domain']
 if k=='square_range':return len(set(n*n for n in range(c['lo'],c['hi']+1)))
 if k=='slope_points':return F(c['points'][1][1]-c['points'][0][1],c['points'][1][0]-c['points'][0][0])
 if k=='piecewise_sum':return sum(i+c['a']if i<0 else 2*i for i in c['inputs'])
 if k=='composition_difference':
  f,g=c['f'],c['g'];return(f[0]*(g[0]*c['x']+g[1])+f[1])-(g[0]*(f[0]*c['x']+f[1])+g[1])
 if k=='fixed_point':return sp.solve(sp.Eq(c['m']*x+c['b'],x),x)[0]
 if k=='quadratic_preimages':return sum(c['coeff'][0]*i*i+c['coeff'][1]*i+c['coeff'][2]==c['target']for i in range(c['lo'],c['hi']+1))
 if k=='quadratic_min':
  a,b,d=c['coeff'];poly=a*x*x+b*x+d;at=sp.solve(sp.diff(poly,x),x)[0];assert a>0;return poly.subs(x,at)
 if k=='onto_two':return sum(len(set(v))==2 for v in product([0,1],repeat=c['domain']))
 if k=='affine_parity_count':return sum((c['m']*i+c['b'])%2==c['parity']for i in range(c['lo'],c['hi']+1))
 if k=='affine_intersection_x':return sp.solve(sp.Eq(c['f'][0]*x+c['f'][1],c['g'][0]*x+c['g'][1]),x)[0]
 if k=='linear_target':
  (x1,y1),(x2,y2)=c['points'];m=F(y2-y1,x2-x1);return x1+F(c['target']-y1,m)
 if k in ['line_slope','parallel_slope']:return c['m']
 if k=='line_y_intercept':return c['b']
 if k=='horizontal_slope':return 0
 if k=='vertical_slope':return 'tidak terdefinisi.'
 if k=='intercept_from_point':return c['point'][1]-c['m']*c['point'][0]
 if k=='perpendicular_slope':return F(-1,c['m'])
 if k=='line_x_intercept':return F(-c['b'],c['m'])
 if k=='general_line_slope':return F(-c['A'],c['B'])
 if k=='intercept_area':return abs(F(c['C'],c['A'])*F(c['C'],c['B']))/2
 if k=='parallel_parameter':return -c['B']*c['m']-c['offset']
 if k=='horizontal_gap':return abs(F(c['y']-c['b1'],c['m'])-F(c['y']-c['b2'],c['m']))
 if k=='integer_line_points':return sum(F(c['m']*i+c['b']).denominator==1 for i in range(c['lo'],c['hi']+1))
 if k=='perpendicular_point_eval':
  P,Q=c['first'];m=F(Q[1]-P[1],Q[0]-P[0]);return c['point'][1]-F(1,m)*(c['x']-c['point'][0])
 if k=='intersection_origin_slope':
  (m1,b1),(m2,b2)=c['f'],c['g'];at=F(b2-b1,m1-m2);return F(m1*at+b1,at)
 if k=='finite_affine_equal':return sum(c['f'][0]*i+c['f'][1]==c['g'][0]*i+c['g'][1]for i in range(c['lo'],c['hi']+1))
 if k=='system':
  X,Y=system(c['rows']);return{'x':X,'y':Y,'sum':X+Y,'product':X*Y,'square_sum':X*X+Y*Y}[c['target']]
 if k=='animals':return sum(1 for i in range(c['heads']+1)if 4*i+2*(c['heads']-i)==c['legs'])and next(i for i in range(c['heads']+1)if 4*i+2*(c['heads']-i)==c['legs'])
 if k=='system_classify':
  M=sp.Matrix([[a,b]for a,b,_ in c['rows']]);aug=sp.Matrix(c['rows']);r=M.rank();return'tidak ada.'if r<aug.rank()else'tak terhingga.'if r<2 else'tepat satu.'
 if k=='integer_system_inequality':return sum(c['prices'][0]*i+c['prices'][1]*(c['N']-i)<=c['budget']for i in range(c['N']+1))
 if k=='system_delta':return system([[a,b,d]for(a,b,_),d in zip(c['rows'],c['delta'])])[0]
 if k=='dependent_parameter':return F(c['second'][0],c['first'][0])*c['first'][1]
 if k=='integer_linear_max':return max(i+j for i in range(c['C']//c['A']+1)for j in range(c['C']//c['B']+1)if c['A']*i+c['B']*j==c['C'])
 if k=='hypotenuse':return sp.sqrt(sum(x*x for x in c['legs']))
 if k=='leg':return sp.sqrt(c['hypotenuse']**2-c['leg']**2)
 if k=='hypotenuse_squared':return sum(x*x for x in c['legs'])
 if k=='point_distance':return sp.sqrt(sum((x-y)**2 for x,y in zip(c['A'],c['B'])))
 if k=='right_angle_condition':return'belum boleh; sudut di antara kedua sisi harus siku-siku.'
 if k=='right_triangle_area':return F(c['leg'],2)*sp.sqrt(c['hypotenuse']**2-c['leg']**2)
 if k=='right_triangle_perimeter':return sum(c['legs'])+sp.sqrt(sum(i*i for i in c['legs']))
 if k=='square_from_diagonal':return F(c['diagonal']**2,2)
 if k=='triangle_angle_type':
  a,b,d=sorted(c['sides']);return'siku-siku.'if a*a+b*b==d*d else'lancip.'if a*a+b*b>d*d else'tumpul.'
 if k=='space_diagonal':return sp.sqrt(sum(i*i for i in c['sides']))
 if k=='isosceles_area':return F(c['base'],2)*sp.sqrt(c['equal']**2-F(c['base'],2)**2)
 if k=='unfold_diagonal_squared':return sum(c['widths'])**2+c['length']**2
 if k=='integer_right_triangles':return sum(x*x+y*y==c['hypotenuse']**2 for x in range(1,c['hypotenuse'])for y in range(x,c['hypotenuse']))
 if k=='legs_difference':return next(x for x in range(1,c['hypotenuse'])if x*x+(x+c['difference'])**2==c['hypotenuse']**2)
 if k=='center_to_corner':return sp.sqrt(sum(i*i for i in c['sides']))/2
 if k=='rhombus_perimeter':return 4*sp.sqrt(sum(F(i,2)**2 for i in c['diagonals']))
 if k=='transform_component':return transform(c['point'],c['ops'])[c['component']]
 if k=='translation_vector_component':return c['Q'][c['component']]-c['P'][c['component']]
 if k=='area_dilation':return c['area']*c['factor']**2
 if k=='inverse_translation_component':return c['image'][c['component']]-c['vector'][c['component']]
 if k=='translation_length':return sp.sqrt(sum(i*i for i in c['vector']))
 if k=='inverse_area_dilation':return F(c['area'],c['factor']**2)
 if k=='rotate_180_center_component':return 2*c['center'][c['component']]-c['point'][c['component']]
 if k=='transform_order_difference':return transform(c['point'],[c['second'],c['first']])[c['component']]-transform(c['point'],[c['first'],c['second']])[c['component']]
 if k=='dilation_fixed_count':return 1 if c['factor']!=1 else sp.oo
 if k=='box_surface':
  a,b,d=c['sides'];return 2*(a*b+a*d+b*d)
 if k=='painted_cube':
  N=c['n'];return sum(sum(i in [0,N-1]for i in point)==c['painted_faces']for point in product(range(N),repeat=3))
 if k=='open_box_area':
  a,b,d=c['sides'];return a*b+2*a*d+2*b*d
 if k=='sum_box_volumes':return sum(prod(v)for v in c['boxes'])
 if k=='weighted_mean':return F(sum(x*w for x,w in zip(c['values'],c['weights'])),sum(c['weights']))
 if k=='two_blue_no_replace':
  colors=[0]*c['red']+[1]*c['blue'];pairs=[(i,j)for i in range(len(colors))for j in range(len(colors))if i!=j];return F(sum(colors[i]==colors[j]==1 for i,j in pairs),len(pairs))
 if k=='missing_middle':return c['median']
 if k=='dice_not_sum':return F(sum(i+j!=c['target']for i in range(1,7)for j in range(1,7)),36)
 raise ValueError(k)

def value(s):
 import re
 s=re.sub(r'(\d+)√(\d+)',r'\1*sqrt(\2)',s)
 return sp.sympify(s)
def run():
 bank=json.loads((HERE/'MATH-NEW.json').read_text());records=[];fail=[]
 for n,items in bank.items():
  for q in items:
   actual=check(q['certificate']);expected=q['answer']
   try:equal=sp.simplify(sp.sympify(actual)-value(expected))==0
   except Exception:equal=str(actual)==expected
   r={'material':int(n),'design':q['source']['design'],'variant':q['source']['variant'],'computed':str(actual),'answer':expected,'status':'passed'if equal else'failed'};records.append(r)
   if not equal:fail.append(r)
 save(HERE/'MATH-VERIFICATION.json',{'status':'passed'if not fail else'failed','checks':len(records),'records':records,'limitations':'Explicit calculations and finite models; not olympiad calibration or proof of qualitative instructional judgments.'});print('Math checks',len(records),'failures',len(fail));print(json.dumps(fail,ensure_ascii=False));assert not fail
if __name__=='__main__':run()
