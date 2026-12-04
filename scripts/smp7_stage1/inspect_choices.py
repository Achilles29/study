from build import merged,SUBJECTS
from collections import Counter
import json,re
from pathlib import Path
HERE=Path(__file__).resolve().parent
bad=[];flags=[];prompts=[]
for s in SUBJECTS:
 for n in range(1,9):
  a=merged(s,n)
  for i,q in enumerate(a,1):
   p=q.get('prompt',q.get('existing',{}).get('prompt',''));assert '{'not in p and 'PLACEHOLDER'not in p,(s,n,i,p)
   if'existing'in q:continue
   if len(q['answer'])>max(map(len,q['wrong']))*1.6 and len(q['answer'])>65:flags.append({'subject':s,'material':n,'number':i,'key':q['answer'],'max_wrong':max(map(len,q['wrong'])),'question':p.split('\n')[-1],'source':q['source']})
   if any(x in p for x in ['Dengarkan:','Dini bercerita:','ke-1 membandingkan']):bad.append((s,n,i))
print('Template flags:',bad,'Long key candidates:',len(flags))
(HERE/'CHOICE-REVIEW-CANDIDATES.json').write_text(json.dumps(flags,ensure_ascii=False,indent=2)+'\n')
for q in sorted(flags,key=lambda q:len(q['key'])/q['max_wrong'],reverse=True)[:28]:print(q['subject'],q['material'],q['number'],q['question'],'=>',q['key'])
