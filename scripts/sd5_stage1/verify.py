"""Recalculate numeric certificates and check their binding to exported keys."""
from pathlib import Path
from fractions import Fraction
from itertools import permutations,combinations,product
from math import gcd,lcm,ceil,floor,isqrt
from collections import Counter
import json,csv,hashlib,sys
from common import fmt,dec,mixed
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal'
env={'__builtins__':{},'Fraction':Fraction,'F':Fraction,'range':range,'min':min,'max':max,'sum':sum,'len':len,'str':str,'int':int,'map':map,'set':set,'list':list,'tuple':tuple,'sorted':sorted,'abs':abs,'next':next,'any':any,'all':all,'enumerate':enumerate,'zip':zip,'gcd':gcd,'lcm':lcm,'ceil':ceil,'floor':floor,'isqrt':isqrt,'permutations':permutations,'combinations':combinations,'product':product}
def net_answer(cells,labels,targets):
 # Independently track the normals of top/right/up faces while walking the net.
 by_cell=dict(zip(map(tuple,cells),labels));start=tuple(cells[0])
 states={start:((0,0,1),(1,0,0),(0,1,0))};queue=[start]
 negative=lambda v:tuple(-x for x in v)
 for x,y in queue:
  top,right,up=states[x,y]
  for dx,dy,st in [(1,0,(right,negative(top),up)),(-1,0,(negative(right),top,up)),(0,1,(up,right,negative(top))),(0,-1,(negative(up),right,top))]:
   cell=x+dx,y+dy
   if cell not in by_cell:continue
   if cell in states:assert states[cell]==st
   else:states[cell]=st;queue.append(cell)
 normals={by_cell[p]:v[0]for p,v in states.items()};assert len(set(normals.values()))==6
 return sum(next(b for b in normals if normals[b]==negative(normals[t]))for t in targets)
env['net_answer']=net_answer
reports=[];errors=[]
for p in sorted(BASE.glob('*/*/AUTHORING.json')):
 items=json.loads(p.read_text());rows=list(csv.DictReader((p.parent/'impor.csv').open(encoding='utf-8-sig')))
 by_prompt={r['soal']:r for r in rows};n=0
 for i,it in enumerate(items,1):
  proof=it['source'].get('proof')
  if not proof:continue
  try:
   actual=eval(proof['expression'],env)
   assert Fraction(actual)==Fraction(proof['expected']),(actual,proof['expected'])
   render=dec if proof.get('format')=='decimal'else mixed if proof.get('format')=='percent'else fmt
   assert it['answer']==render(actual)+proof['unit'],(it['answer'],actual)
   row=by_prompt[it['prompt']]
   assert row[row['kunci'].lower()]==it['answer']
   n+=1
  except Exception as e:errors.append({'file':str(p.relative_to(ROOT)),'number':i,'error':str(e),'prompt':it['prompt']})
 reports.append({'folder':str(p.parent.relative_to(ROOT)),'numeric_certificates_passed':n,'csv_sha256':hashlib.sha256((p.parent/'impor.csv').read_bytes()).hexdigest()})
report={'date':'2026-11-20','status':'failed'if errors else'passed','numeric_certificates_passed':sum(r['numeric_certificates_passed']for r in reports),'materials':reports,'errors':errors,'limits':['Numeric certificates check stated finite models; editorial reading and curriculum alignment remain required.']}
(Path(__file__).resolve().parent/'NUMERIC-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report if errors else {k:v for k,v in report.items()if k not in['materials','limits']},ensure_ascii=False,indent=2))
sys.exit(bool(errors))
