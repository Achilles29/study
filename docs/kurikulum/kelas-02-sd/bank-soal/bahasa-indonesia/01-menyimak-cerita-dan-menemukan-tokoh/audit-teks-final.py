"""Audit teks saja: struktur/hash/kemiripan, tidak menilai audio atau menjamin semantik."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import hashlib,json,re,difflib
p=Path(__file__).resolve().parent
obj=json.loads(p.joinpath('teks-final.json').read_text());rows=obj['items'];errors=[]
def need(condition,message):
 if not condition:errors.append(message)
need(len(rows)==100,'count')
for n,q in enumerate(rows,1):
 need(q['number']==n,f'number{n}')
 need(q['difficulty']==('mudah'if n<=30 else'sedang'if n<=60 else'sulit'),f'level{n}')
 need(20<=len(q['story'].split())<=65,f'words{n}')
 need(q['story_sha256']==hashlib.sha256(q['story'].encode()).hexdigest(),f'storyhash{n}')
 need(set(q['options'])==set('ABCD'),f'options{n}')
 need(len(set(v.strip().casefold()for v in q['options'].values()))==4,f'duplicate options{n}')
 need(q['key']in q['options'],f'key{n}')
 need(all(isinstance(x,str)and x.strip() for x in [q['story'],q['prompt'],q['explanation'],*q['options'].values()]),f'blank{n}')
 need(q['story']not in q['prompt'],f'story visible in prompt{n}')
 need('[SUARA:'not in q['story']and'[SUARA:'not in q['prompt'],f'prematureaudio{n}')
need(Counter(x['key']for x in rows)==Counter(A=25,B=25,C=25,D=25),'keybalance')
normalized=[re.sub(r'\s+',' ',x['story']).strip().casefold()for x in rows]
need(len(set(normalized))==100,'duplicate story')
hits=[]
for i,j in combinations(range(len(rows)),2):
 ratio=difflib.SequenceMatcher(None,normalized[i],normalized[j]).ratio()
 if ratio>=.75:hits.append({'numbers':[i+1,j+1],'ratio':round(ratio,4)})
result={'status':'struktur_teks_lulus'if not errors else'gagal','questions':len(rows),'difficulty_counts':dict(Counter(x['difficulty']for x in rows)),'key_positions':dict(Counter(x['key']for x in rows)),'word_range':[min(x['story_word_count']for x in rows),max(x['story_word_count']for x in rows)],'duplicate_stories':len(rows)-len(set(normalized)),'text_similarity_75_percent_or_more':hits,'errors':errors,'sha256_json':hashlib.sha256(p.joinpath('teks-final.json').read_bytes()).hexdigest(),'sha256_source':hashlib.sha256(p.joinpath('teks-final-sumber.txt').read_bytes()).hexdigest(),'limitation':'Pemeriksaan ini tidak membuktikan seluruh kunci/inferensi/kesulitan benar, dan tidak memeriksa suara. Semantik dibaca manual; root menangani audio.'}
p.joinpath('audit-teks-final.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False))
if errors:raise SystemExit(1)
