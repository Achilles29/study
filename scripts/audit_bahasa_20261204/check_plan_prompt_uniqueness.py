"""Read-only exact normalized prompt preflight including retained rows."""
from pathlib import Path
from collections import defaultdict
import json,sys
H=Path(__file__).resolve().parent
S=H/('stage-'+sys.argv[1]);P=json.loads((S/'PLAN.json').read_text())
B=Path('/root/backups/audit-bahasa-20261204')
old=json.loads((B/f'after-{int(P["stage"])-1:02}.json').read_text())['questions']
target={e['id']:e for e in P['entries']}
assert len(target)==P['questions']
norm=lambda s:' '.join(s.casefold().split())
prompts=defaultdict(list)
for q in old:
 i=int(q['id'])
 if q['status']=='published':
  prompts[norm(target[i]['new_prompt'] if i in target else q['prompt'])].append(i)
reviewed=set(target)
for f in H.glob('stage-*/PLAN.json'):
 if f.parent!=S and (f.parent/'RECONCILED.json').is_file():
  reviewed|={e['id']for e in json.loads(f.read_text())['entries']}
bad=[v for v in prompts.values()if len(v)>1 and reviewed.intersection(v)]
assert not bad,('Exact normalized collisions involving reviewed or planned IDs',bad)
print(json.dumps({'status':'ready_exact_prompt_uniqueness','target':len(target),'reviewed_union':len(reviewed),'collisions':0}))
