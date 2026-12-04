from core import *
from fractions import Fraction as F
from math import prod

def evaluate(c):
 k=c['kind']
 if k=='magnification':return c['ocular']*c['objective']
 if k=='cell_scale':return F(c['scale_micrometers']*c['image_cm'],c['scale_cm'])
 if k=='cell_surface_volume':return F(6*c['side']**2,c['side']**3)
 if k=='field_of_view':return F(c['initial'],c['factor'])
 if k=='nutrient_energy':return sum(m*f for m,f in zip(c['masses'],c['factors']))
 if k=='portion_amount':return c['per_portion']*F(c['portions'])
 if k=='absorption_percent':return 100*F(c['absorbed'],c['available'])
 if k=='nutrient_energy_change':return sum((a-b)*f for a,b,f in zip(c['after'],c['before'],c['factors']))
 if k=='ventilation_model':return c['volume']*c['frequency']
 if k=='renal_balance':return c['input']-c['reabsorbed']
 if k=='pump_model':return c['per_cycle']*c['frequency']*c['time']
 if k=='effective_ventilation_model':return(c['volume']-c['dead'])*c['cycles']
 if k=='diffusion_ratio_model':return F(c['area_factor'],c['thickness_factor'])
 if k=='work_parallel':return c['force']*c['distance']
 if k=='power_rate':return F(c['work'],c['time'])
 if k=='potential_energy':return c['mass']*c['g']*c['height']
 if k=='lever_balance':return F(c['input_force']*c['input_arm'],c['output_arm'])
 if k=='kinetic_energy':return F(c['mass']*c['speed']**2,2)
 if k=='efficiency_percent':return 100*F(c['useful'],c['input'])
 if k=='incline_ideal':return F(c['weight']*c['height'],c['length'])
 if k=='energy_chain':
  out=F(c['initial'])
  for f in c['efficiencies']:out*=F(f)
  return out
 if k=='ideal_machine_distance':return F(c['load']*c['lift'],c['input_force'])
 if k=='speed_from_work':
  import sympy as sp
  return sp.sqrt(F(2*c['work'],c['mass']))
 if k=='lever_total':return F(c['load']*c['length'],c['load']+c['input_force'])
 if k=='pressure':return F(c['force'],c['area'])
 if k=='pressure_force':return c['pressure']*c['area']
 if k=='contact_area':return F(c['force'],c['pressure'])
 if k=='hydrostatic':return c['density']*c['g']*c['depth']
 if k=='hydrostatic_difference':return c['density']*c['g']*(c['depths'][1]-c['depths'][0])
 if k=='hydraulic_force':return F(c['input_force']*c['output_area'],c['input_area'])
 if k=='buoyancy':return c['density']*c['g']*F(c['volume'])
 if k=='absolute_hydrostatic':return c['surface']+c['density']*c['g']*c['depth']
 if k=='boyle':return F(c['P1']*c['V1'],c['V2'])
 if k=='minimum_box_pressure':
  a,b,d=c['sides'];return min(F(c['weight'],area)for area in [a*b,a*d,b*d])
 if k=='hydraulic_displacement':return F(c['input_area']*c['input_distance'],c['output_area'])
 if k=='floating_density':return c['fluid_density']*F(c['fraction'])
 if k=='two_fluids_difference':return(c['densities'][1]-c['densities'][0])*c['g']*c['depth']
 if k=='apparent_weight':return c['weight']-c['apparent']
 if k=='layered_hydrostatic':return sum(r*h*c['g']for r,h in zip(c['densities'],c['depths']))
 if k=='hydraulic_input_force':return F(c['output_force']*c['input_area'],c['output_area'])
 if k=='pressure_ratio':return F(c['masses'][0]*c['g'],c['areas'][0])/F(c['masses'][1]*c['g'],c['areas'][1])
 if k=='period_from_count':return F(c['time'],c['count'])
 if k=='wavelength':return F(c['speed'],c['frequency'])
 if k=='echo_distance':return c['speed']*F(c['time'])/2
 if k=='mirror_gap_change':return 2*c['shift']
 if k=='oxygen_atoms':return c['water']+2*c['carbon_dioxide']
 if k=='pollutant_mass_difference':return c['concentration']*(c['volumes'][1]-c['volumes'][0])
 if k=='weighted_mean':return F(sum(v*w for v,w in zip(c['values'],c['weights'])),sum(c['weights']))
 raise ValueError(k)

def run():
 rows=[];fails=[]
 for n,items in json.loads((HERE/'SCIENCE-NEW.json').read_text()).items():
  for q in items:
   if not q.get('certificate'):continue
   v=evaluate(q['certificate']);passed=F(v)==F(q['answer']);r={'material':int(n),'design':q['source']['design'],'variant':q['source']['variant'],'computed':str(v),'answer':q['answer'],'status':'passed'if passed else'failed'};rows.append(r)
   if not passed:fails.append(r)
 save(HERE/'SCIENCE-VERIFICATION.json',{'status':'passed'if not fails else'failed','checks':len(rows),'records':rows,'limitations':'Calculations only; qualitative keys require editorial review. Biological and physical models are not individual medical advice.'});print('Science calculations',len(rows),'failures',len(fails));print(json.dumps(fails,ensure_ascii=False));assert not fails
if __name__=='__main__':run()
