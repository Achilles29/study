from pathlib import Path
import csv,json,hashlib
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;BACK=Path('/root/backups/smp-quality-g9-20261201');SUBJECTS=['matematika','ipa','bahasa-indonesia']
S8=json.loads((HERE/'SCOPE-G8.json').read_text());S9=json.loads((HERE/'SCOPE-G9.json').read_text());LIVE={int(q['id']):q for q in json.loads((BACK/'before.json').read_text())['questions']}
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def parent(g,s,n):return ROOT/next(r['folder']for r in(S8 if g==8 else S9)if r['mapel']==s and int(r['nomor_materi'])==n)
def destination(g,s,n):return parent(g,s,n)/'revisi-20261201'if g==8 else parent(g,s,n)
def retained(i,g,s,folder,no):
 q=LIVE[int(i)];scope=next(x for x in q['scopes']if x['grade']==f'smp_{g}'and x['subject']==s)
 return dict(difficulty={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']],existing={**q,'scope_difficulty':scope['difficulty']},source=dict(kind='shared_reviewed',question_id=int(i),content_version=int(q['content_version']),fingerprint=q['fingerprint'],folder=str(folder.relative_to(ROOT)),source_grade=g,number=no,alignment='Pakai ulang dinyatakan sebagai prasyarat; isi dan opsi tetap, kesesuaian dinilai pada cakupan materi.'))
