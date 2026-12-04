"""Read-only screening of live SD bank: structural, exact arithmetic and media integrity."""
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction
import json,re,unicodedata,ast,hashlib,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];PHASE=sys.argv[1]if len(sys.argv)>1 else'before';assert PHASE in['before','after'];SNAP=Path('/root/backups/sd-quality-20261127')/(PHASE+'.json');DATA=json.loads(SNAP.read_text());questions=DATA['questions'];published=[q for q in questions if q['status']=='published']
def norm(t):return' '.join(unicodedata.normalize('NFC',t).split())
def arith(s):
 s=re.sub(r'(?<![0-9.])([0-9]{1,3}(?:\.[0-9]{3})+)(?![0-9.])',lambda m:m[1].replace('.',''),s.strip());s=s.replace('−','-').replace('–','-').replace('×','*').replace('÷','/').replace(':','/').replace(',','.');s=re.sub(r'(?<=\d)\s*[xX]\s*(?=\d)','*',s)
 if not re.fullmatch(r'[0-9. +*/()\-]+',s)or len(s)>150:return None
 try:
  node=ast.parse(s,mode='eval')
  def calc(n):
   if isinstance(n,ast.Expression):return calc(n.body)
   if isinstance(n,ast.Constant)and type(n.value)in(int,float):return Fraction(str(n.value))
   if isinstance(n,ast.UnaryOp)and isinstance(n.op,(ast.USub,ast.UAdd)):return(-1 if isinstance(n.op,ast.USub)else 1)*calc(n.operand)
   if isinstance(n,ast.BinOp)and isinstance(n.op,(ast.Add,ast.Sub,ast.Mult,ast.Div)):
    a,b=calc(n.left),calc(n.right)
    if isinstance(n.op,ast.Add):return a+b
    if isinstance(n.op,ast.Sub):return a-b
    if isinstance(n.op,ast.Mult):return a*b
    return a/b
   raise ValueError('Unsupported operation')
  return calc(node)
 except (ValueError,SyntaxError,TypeError,ZeroDivisionError):return None
flags=defaultdict(list);math=[];media={};refs=0;scopeprompt=defaultdict(list)
for q in published:
 opts=q['options'];texts=[norm(o['option_text'])for o in opts]
 if q['question_type']=='single_choice'and(len(opts)not in[3,4]or sum(int(o['is_correct'])for o in opts)!=1):flags['invalid_choice_or_key_count'].append(q['id'])
 if len(texts)!=len(set(texts)):flags['duplicate_case_sensitive_option'].append(q['id'])
 if not q['prompt'].strip():flags['empty_prompt'].append(q['id'])
 if not q['explanation'].strip():flags['empty_explanation'].append(q['id'])
 if q['question_type']=='essay'and not(q['answer_key']or'').strip():flags['empty_essay_key'].append(q['id'])
 im=json.loads(q['image_json'])if q['image_json']else None;bundle=([im]+im.get('additional_images',[]))if im else[];refs+=len(bundle)
 for m in bundle:
  media.setdefault(m['storage_key'],m)
 indexes=[int(x)for t in[q['prompt'],q['explanation'],*texts]for x in re.findall(r'\[GAMBAR:(\d+)\]',t)]
 if any(x<1 or x>len(bundle)for x in indexes):flags['invalid_media_marker'].append(q['id'])
 identity=(norm(q['prompt']),tuple(sorted(texts)),tuple(m['sha256']for m in bundle))
 for s in q['scopes']:
  if s['grade']in['sd_1','sd_2','sd_3','sd_4','sd_5','sd_6']:scopeprompt[(s['grade'],s['subject'],identity)].append((q['id'],tuple(o['option_text']for o in opts if int(o['is_correct']))))
 if q['question_type']!='single_choice'or im:continue
 t=q['prompt'].strip();t=re.sub(r'^(?:Hasil (?:dari )?|Hitung(?:lah)?\s*)','',t,flags=re.I);t=re.sub(r'\s*=\s*(?:[. …⋯?]+)?\s*$','',t)
 if not re.search(r'[+\-−–×÷*/:xX]',t):continue
 value=arith(t)
 if value is None:continue
 values=[arith(o['option_text'])for o in opts]
 if any(v is None for v in values):continue
 correct=[i for i,o in enumerate(opts)if int(o['is_correct'])];matches=[i for i,v in enumerate(values)if v==value]
 rec={'id':int(q['id']),'expression':t,'expected':str(value),'key_index':correct[0]if len(correct)==1 else None,'matching_indexes':matches,'status':'passed'if matches==correct else'needs_review'};math.append(rec)
 if rec['status']!='passed':flags['arithmetic_key_mismatch'].append(q['id'])
conflicts=[]
for (g,s,key),entries in scopeprompt.items():
 if len({i for i,_ in entries})>1 and len({a for _,a in entries})>1:conflicts.append({'grade':g,'subject':s,'entries':entries})
from PIL import Image
media_checks=[]
for key,m in media.items():
 p=Path('/www/study-private/lesson-images')/key;errors=[]
 if not p.is_file():errors.append('missing')
 else:
  b=p.read_bytes()
  if hashlib.sha256(b).hexdigest()!=m['sha256']:errors.append('sha256')
  try:
   with Image.open(p)as image:
    if image.size!=(int(m['width']),int(m['height'])):errors.append('dimensions')
    image.verify()
  except Exception:errors.append('decode')
 if errors:media_checks.append({'storage_key':key,'errors':errors})
report={'date':'2026-11-27','status':'screened','snapshot_sha256':hashlib.sha256(SNAP.read_bytes()).hexdigest(),'unique_bank_questions':len(questions),'published_unique_questions':len(published),'published_multiple_choice':sum(q['question_type']=='single_choice'for q in published),'published_essay':sum(q['question_type']=='essay'for q in published),'automatic_arithmetic_checks':len(math),'arithmetic_checks':math,'flags':dict(flags),'conflicting_key_groups':conflicts,'distinct_image_files_checked':len(media),'question_image_references':refs,'image_integrity_errors':media_checks,'limits':['Structural screening is not manual semantic review of all51,683published questions.','Exact arithmetic covers only fully parsed numeric expressions with bare numeric choices; word problems, punctuation grouping and pictures require separate reading.','Case distinctions are preserved because capitalization may be the skill tested. Letter references are read in context, not automatically treated as option letters.']}
(HERE/('AFTER-TRIAGE.json'if PHASE=='after'else'TRIAGE.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k not in['arithmetic_checks','snapshot_sha256','limits']},ensure_ascii=False))
