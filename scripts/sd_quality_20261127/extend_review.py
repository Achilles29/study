"""Add confirmed legacy repetitions and manually read grade-level mismatches to the audit plan."""
from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parent;B=Path('/root/backups/sd-quality-20261127');D=json.loads((B/'before.json').read_text());by={int(q['id']):q for q in D['questions']};p=P/'REVISION-PLAN.json';d=json.loads(p.read_text());assert not(P/'APPLY-RECEIPT.json').exists();assert len(d['entries'])==40
(B/'initial-40-plan.json').write_bytes(p.read_bytes());(B/'initial-40-plan.json').chmod(0o600)
entries={e['id']:e for e in d['entries']};reasons={i:[entries[i]['reason']]for i in d['quarantine_ids']}
# A native duplicate check confirmed this existing same-grade repeat; keep3080with its explanation.
reasons[18410]=['Salinan hitungan82−28yang sudah tersedia sebagai3080; pertahankan satu soal, bukan mengubah tanda baca untuk menghindari deduplikasi.']
# Each item below was read against the class2curriculum. Currency denominations are not rejected merely for large nominal values.
level_ids=[742,743,1672,1674,1676,1680,1682,1692,1694,1696,1890,1904,2036,2052,2054,2056,2058,2072,2074,2076,2106,2256,2270,2618,2678,2918,2926,2940,2942,2944,3054,3070,3078,3082,3090,3096,3100,3264,3276,3286,3292,3294,3300,3308,3926,3948,3964,3990,4006,4014,4042,4044]
for ident in level_ids:
 q=by[ident];assert (q['source_note'].startswith('Pustaka quiz_questions ')or q['source_note']=='karya sendiri')and q['rights_status']in['pending_review','owned']and len(q['scopes'])==1 and q['scopes'][0]['grade']=='sd_2'and q['scopes'][0]['subject']=='matematika'
 reasons.setdefault(ident,[]).append('Materi lama di luar paket kelas2/FaseA: bilangan tiga digit atau lebih, persen/pecahan di luar setengah-seperempat, sudut formal, bilangan Romawi atau perbandingan laju/aljabar yang belum menjadi prasyarat paket. Perlu tinjauan penempatan; tidak mengubah kunci.')
# Broad groups require same prompt, same media identity and same correct answer; variations here only change distractors/punctuation.
# All90groups are legacy SD2; no ProjectPintar curriculum question is retired.
groups=json.loads((P/'DUPLICATE-SCREEN.json').read_text());decisions=[]
for g in groups:
 ids=list(map(int,g['ids']));assert g['grade']=='sd_2'
 for ident in ids:assert len(by[ident]['scopes'])==1 and(by[ident]['source_note'].startswith('Pustaka quiz_questions ')or by[ident]['source_note']in['acccccccc','karya sendiri','sumber sendiri'])
 candidates=[i for i in ids if i not in reasons]
 preferred=[i for i in candidates if i in entries and entries[i]['new_status']=='published']
 keeper=(preferred or candidates or[None])[0]
 for ident in ids:
  if ident==keeper:continue
  reasons.setdefault(ident,[]).append(f'Pertanyaan, media dan arti kunci berulang dalam kelompok{ids}; versi yang dipertahankan:{keeper if keeper else "tidak ada sebelum tinjauan jenjang"}.')
 decisions.append({**g,'keeper':keeper,'retired':[i for i in ids if i!=keeper]})
for ident,why in sorted(reasons.items()):
 q=by[ident]
 if ident not in entries:
  entries[ident]={'id':ident,'old_version':int(q['content_version']),'old_fingerprint':q['fingerprint'],'old_prompt':q['prompt'],'old_explanation':q['explanation'],'old_status':q['status'],'old_options':q['options'],'expected_scopes':q['scopes'],'rights_status':q['rights_status'],'source_note':q['source_note'],'image_json':q['image_json'],'question_difficulty':q['question_difficulty'],'correct':next(i for i,o in enumerate(q['options'])if int(o['is_correct']))}
 e=entries[ident];e.update(new_prompt=q['prompt'],new_explanation=q['explanation'],new_options=[o['option_text']for o in q['options']],new_status='draft',reason='; '.join(why),quarantine_only=True)
d['entries']=list(entries.values());d['quarantine_ids']=sorted(reasons);d['review_complete']=False;d['duplicate_groups_reviewed']=90;d['strict_duplicate_groups']=34;d['legacy_level_ids_reviewed']=level_ids
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');(P/'DUPLICATE-DECISIONS.json').write_text(json.dumps(decisions,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'targets':len(entries),'active_revisions':sum(e['new_status']=='published'for e in entries.values()),'draft_quarantine':len(reasons),'level_items_read':len(level_ids),'duplicate_groups':len(groups)},ensure_ascii=False))
