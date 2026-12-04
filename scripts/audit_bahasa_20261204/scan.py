"""Read-only editorial triage. Flags are review candidates, never automatic edits."""
from pathlib import Path
from collections import Counter,defaultdict
import json,re,csv,hashlib,html

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
BACK=Path('/root/backups/audit-bahasa-20261204')
OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
OUT.mkdir(exist_ok=True)
data=json.loads((BACK/'bank.json').read_text())
qs=data['questions']; live=[q for q in qs if q['status']=='published']
by={int(q['id']):q for q in qs}
def norm(s):return ' '.join(html.unescape(s).split())
def canonical(s,names):
 return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1]) if m[1].strip().isdigit() else names.index(m[1].strip())+1)+']',s.strip())
def signature(prompt,options,key):return (norm(prompt),tuple(norm(o) for o in options),key)
index=defaultdict(list)
for q in live:
 key=next((i for i,o in enumerate(q['options']) if int(o['is_correct'])),None)
 index[signature(q['prompt'],[o['option_text'] for o in q['options']],key)].append(int(q['id']))
rules={
 'pembuka_dengarkan':r'^\s*(?:dengarkan(?:lah)?|simak(?:lah)?)(?:\s+(?:cerita|kalimat|teks|petunjuk|instruksi)(?:\s+ini)?)?\s*:',
 'pembuka_tokoh_bercerita':r'^\s*\w+\s+bercerita\s*:',
 'akhiran_ialah_adalah':r'\b(?:ialah|adalah)\s*\.{2,}\s*$',
 'pilihan_paling_tepat':r'\b(?:yang\s+)?paling\s+(?:tepat|sesuai|benar|baik|kuat|lengkap)\b',
 'meta_model_kontrak':r'\b(?:kontrak|model mainan|sesuai kondisi contoh|batas klaim|bukti terbatas)\b',
}
compiled={k:re.compile(v,re.I) for k,v in rules.items()}
flags=defaultdict(list);groups=defaultdict(list);shared=defaultdict(list);explanations=defaultdict(list)
for q in live:
 ident=int(q['id']);p=q['prompt'];wrong=[o['option_text']for o in q['options']if not int(o['is_correct'])]
 for k,rx in compiled.items():
  if rx.search(p):flags[k].append(ident)
 if len(wrong)==3 and sum(bool(re.search(r'\b(?:pasti|selalu|semua|seluruh|otomatis|hanya)\b',o,re.I))for o in wrong)>=2:flags['dua_pengecoh_absolut_atau_hanya'].append(ident)
 opts=[o['option_text']for o in q['options']]
 if opts:
  lengths=sorted((len(o),i) for i,o in enumerate(opts));ki=next((i for i,o in enumerate(q['options'])if int(o['is_correct'])),None)
  if len(lengths)>=2 and lengths[-1][1]==ki and lengths[-1][0]>max(35,1.6*lengths[-2][0]):flags['kunci_jauh_lebih_panjang'].append(ident)
 scopes=set((s['grade'],s['subject'])for s in q['scopes'])
 tokens=re.findall(r"[\w'-]+",p.lower());prefix=' '.join(tokens[:8])
 context=p.rsplit('\n\n',1)[0] if '\n\n' in p else None
 for scope in scopes:
  if len(tokens)>=8:groups[(*scope,prefix)].append(ident)
  if context and len(context.split())>=35:shared[(*scope,norm(context))].append(ident)
  explanations[(*scope,norm(q['explanation']))].append(ident)
repeated=[{'grade':g,'subject':s,'prefix':p,'ids':ids,'count':len(ids)}for(g,s,p),ids in groups.items()if len(ids)>=8]
repeated.sort(key=lambda x:(-x['count'],x['grade']or'',x['subject']))
contexts=[{'grade':g,'subject':s,'words':len(p.split()),'context':p,'ids':ids,'count':len(ids)}for(g,s,p),ids in shared.items()if len(ids)>=4]
contexts.sort(key=lambda x:(-x['count']*x['words'],x['grade']or''))
reasons=defaultdict(set)
for k,ids in flags.items():
 for ident in ids:reasons[ident].add(k)
for r in repeated:
 for ident in r['ids']:reasons[ident].add('delapan_kata_awal_berulang')
for r in contexts:
 for ident in r['ids']:reasons[ident].add('konteks_panjang_bersama')
packets=[];mapped=set();rows_total=0
paths=sorted((ROOT/'docs/kurikulum').rglob('impor.csv'))
for p in paths:
 with p.open(encoding='utf-8-sig',newline='')as f:rows=list(csv.DictReader(f))
 if not rows or 'soal' not in rows[0]:continue
 ids=[];unmatched=[]
 for n,r in enumerate(rows,1):
  names=r['gambar'].split('|')if r['gambar']else[]
  try:sig=signature(canonical(r['soal'],names),[canonical(r[c],names)for c in'abcd'],'ABCD'.index(r['kunci'].strip().upper()))
  except (ValueError,KeyError):unmatched.append(n);ids.append(None);continue
  hit=[i for i in index.get(sig,[])if any(s['grade']==r['kelas']and s['subject']==r['mapel']for s in by[i]['scopes'])]
  if len(hit)==1:ids.append(hit[0]);mapped.add(hit[0])
  else:unmatched.append(n);ids.append(None)
 rows_total+=len(rows)
 counts=Counter(k for i in ids if i for k in reasons[i])
 packets.append({'csv':str(p.relative_to(ROOT)),'csv_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'rows':len(rows),'exact_published_matches':sum(i is not None for i in ids),'unmatched_numbers':unmatched,'ids':ids,'candidate_counts':dict(counts),'candidates':sum(bool(reasons[i])for i in ids if i),'state':'unreviewed'})
packets.sort(key=lambda x:(-x['candidates'],x['csv']))
report={'status':'screening_complete_editorial_review_pending','snapshot_at':data['captured_at'],'snapshot_sha256':hashlib.sha256((BACK/'bank.json').read_bytes()).hexdigest(),'unique_bank_questions':len(qs),'published_unique_questions':len(live),'published_unique_questions_with_import_match':len(mapped),'import_files_scanned_including_historical_versions':len(packets),'import_rows_including_reuse_and_historical_versions':rows_total,'flag_counts':{k:len(v)for k,v in flags.items()},'published_unique_candidates':len(reasons),'repeated_eight_word_prefix_groups':len(repeated),'long_shared_context_groups':len(contexts),'limits':['Flags identify candidates, not confirmed defects. Common phrasing and intentional shared passages can be appropriate.','Import file totals include historical revisions; use exact matches and grade/subject scopes to identify live content.','Counts per grade or packet overlap because live question IDs may be reused.','This is not a manual reading or curriculum/key validation of every question.','No database or question-source changes are performed by this scanner.']}
for name,value in [('SKRINING.json',report),('KANDIDAT.json',dict(flags)),('AWAL-BERULANG.json',repeated),('KONTEKS-BERSAMA.json',contexts),('ANTRIAN-PAKET.json',packets)]:
 (OUT/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
print('Top prefixes:',json.dumps([{k:r[k]for k in['grade','subject','prefix','count']}for r in repeated[:15]],ensure_ascii=False))
