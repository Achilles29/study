from build import merged,SUBJECTS
from pathlib import Path
import json,re
HERE=Path(__file__).resolve().parent;flags=[];dup={};found=0
for s in SUBJECTS:
 for n in range(1,9):
  a=merged(s,n)
  for no,q in enumerate(a,1):
   if'existing'in q:found+=1;continue
   assert all('|'not in x for x in [q['prompt'],q['answer'],*q['wrong'],q['explanation']])
   assert not re.search(r'PLACEHOLDER|\{[^}]+\}|Dengarkan:|Dini bercerita:',q['prompt'])
   assert len(q['explanation'])>20,(s,n,no,q['explanation'])
   norm=' '.join(q['prompt'].split());assert norm not in dup,(s,n,no,dup.get(norm));dup[norm]=(s,n,no)
   if len(q['answer'])>max(map(len,q['wrong']))*1.5 and len(q['answer'])>62:flags.append({'subject':s,'material':n,'number':no,'key':q['answer'],'question':q['prompt'].split('\n')[-1],'source':q['source']})
(HERE/'CHOICE-CANDIDATES.json').write_text(json.dumps(flags,ensure_ascii=False,indent=2)+'\n')
print('New',len(dup),'shared',found,'long-key candidates',len(flags))
for x in flags:print(x['subject'],x['material'],x['number'],'|',x['key'])
