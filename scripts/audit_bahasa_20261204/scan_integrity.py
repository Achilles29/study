"""Read-only whole-bank structural and narrowly solvable arithmetic checks."""
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction
import ast,operator,re,json
H=Path(__file__).resolve().parent
out=H.parents[1]/'docs/kurikulum/audit-bahasa-20261204'
snap=Path('/root/backups/audit-bahasa-20261204/after-07.json')
qs=json.loads(snap.read_text())['questions']
active=[q for q in qs if q['status']=='published']
flags=defaultdict(list);counts=Counter();math=[];dups=defaultdict(list)
def norm(s):return ' '.join(str(s).split())
def solve(s):
 tree=ast.parse(s,mode='eval')
 def go(t):
  if isinstance(t,ast.Expression):return go(t.body)
  if isinstance(t,ast.Constant)and type(t.value)is int and abs(t.value)<1000000000:return Fraction(t.value)
  if isinstance(t,ast.UnaryOp)and isinstance(t.op,(ast.UAdd,ast.USub)):return go(t.operand)*(1 if isinstance(t.op,ast.UAdd)else -1)
  if isinstance(t,ast.BinOp)and type(t.op)in {ast.Add,ast.Sub,ast.Mult,ast.Div}:
   a,b=go(t.left),go(t.right)
   v={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv}[type(t.op)](a,b)
   if abs(v)>10**15:raise ValueError()
   return v
  raise ValueError()
 return go(tree)
for q in active:
 id=int(q['id']);opts=q['options'];count=sum(int(o['is_correct']) for o in opts)
 if q['question_type']=='single_choice':
  counts['choice']+=1
  if len(opts)!=4: flags['choice_count'].append(id)
  if count!=1: flags['key_count'].append(id)
  texts=[norm(o['option_text'])for o in opts]
  if len(texts)!=len(set(texts)):flags['exact_option_duplicate'].append(id)
  if any(not t for t in texts):flags['empty_option'].append(id)
 if not q['prompt'].strip():flags['empty_prompt'].append(id)
 if not q['explanation'].strip():flags['empty_explanation'].append(id)
 if not q['scopes']:flags['no_scope'].append(id)
 if any(s['subject']=='matematika'for s in q['scopes']) and count==1 and not q['image_json']:
  expr=norm(q['prompt']).replace('×','*').replace('÷','/').replace('−','-')
  m=re.fullmatch(r'(?:Hasil (?:dari )?|Hitung(?:lah)?\s*)?([0-9+*/() \-]{3,70})\s*(?:=\s*)?(?:\.\.\.|…|\?)',expr,re.I)
  if m and re.search(r'[+*/-]',m[1]):
   try:
    v=solve(m[1].strip());vals=[solve(norm(o['option_text']))for o in opts]
    counts['exact_arithmetic_solved']+=1
    matches=[i for i,n in enumerate(vals)if n==v]
    given=next(i for i,o in enumerate(opts)if int(o['is_correct']))
    if matches!=[given]:math.append(dict(id=id,prompt=q['prompt'],options=[o['option_text']for o in opts],key=given,computed=str(v),matching_options=matches))
   except (ValueError,SyntaxError,ZeroDivisionError,TypeError):pass
r=dict(status='structural_screen_only',snapshot=str(snap),unique_active=len(active),counts=dict(counts),flags=dict(flags),arithmetic_review_candidates=math,limits=['Only exact integer-expression arithmetic without units or contextual ambiguity was solved; all other questions need editorial/subject review.','Case-sensitive option comparisons preserve valid spelling exercises.','No edits.'])
(out/'INTEGRITAS-700.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'active':len(active),'counts':counts,'flags':{k:len(v)for k,v in flags.items()},'arithmetic_candidates':math[:20]},ensure_ascii=False))
