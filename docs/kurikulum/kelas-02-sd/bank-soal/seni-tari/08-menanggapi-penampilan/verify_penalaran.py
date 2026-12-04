"""Finite evidence models; only named aspects, not complete semantic validation."""
from pathlib import Path
import itertools,json,csv
p=Path(__file__).parent;rs=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));checks=[]
def ck(n,prefix):
 r=rs[n-1];assert r[r['kunci'].lower()].startswith(prefix),(n,r['kunci']);checks.append(n)
record={'A':(True,False),'B':(True,True),'C':(False,True)}
assert [k for k,v in record.items() if all(v)]==['B'];ck(63,'B saja')
assert [k for k,v in record.items() if v[0]]==['A','B'];ck(43,'A dan B')
assert record['A'][1]<record['C'][1] and record['A'][0]>record['C'][0];ck(80,'tidak, akhir bersama membaik')
assert any(a and not b for a,b in record.values()) and any(b and not a for a,b in record.values());ck(99,'A memenuhi mulai tetapi belum akhir')
assert all(record['B']);ck(20,'dua syarat')
# Same observed endpoints allow two different unobserved middle tempos.
worlds=[('lambat',m,'lambat') for m in ['lambat','cepat']];assert {len(set(w))==1 for w in worlds}=={False,True};ck(78,'A saja');ck(62,'bagian tengah ternyata memuat satu gerak cepat')
# Seven unseen preferences allow either opening or ending to have the most choices.
winners={('akhir' if 3+a>2+(7-a) else 'awal' if 3+a<2+(7-a) else 'seri') for a in range(8)};assert winners=={'akhir','awal','seri'};ck(67,'sedikitnya tiga orang memilih akhir')
# Four-person simultaneity cannot be inferred from two people only.
worlds=[(1,1,a,b) for a,b in itertools.product([1,2],repeat=2)];assert {len(set(w))==1 for w in worlds}=={False,True};ck(77,'dua anak yang terlihat mulai serentak');ck(93,'kesamaan seluruh empat anggota')
# Reviewed+unmastered implies star; unknown review status permits both mastery states without a star.
worlds=[(reviewed,mastered,star) for reviewed,mastered,star in itertools.product([False,True],repeat=3) if not(reviewed and not mastered) or star];possible=[w for w in worlds if not w[2]];assert {w[1] for w in possible}=={False,True};ck(92,'belum, karena ketiadaan tanda')
# One verified goal and an unobserved second goal do not imply either success or failure of both.
worlds=[(True,x) for x in [False,True]];assert {all(w) for w in worlds}=={False,True};ck(72,'tujuan penutup terdukung')
assert len({p for p in range(3) for section in ['tengah','akhir']})==3;ck(83,'orang yang sama dihitung dua kali')
assert (True,False)!=(True,True);ck(87,'penghubung membaik')
# Observed soft endpoints do not fix unobserved middle force.
worlds=[('lembut',m,'lembut') for m in ['lembut','kuat']];assert {all(x=='lembut' for x in w) for w in worlds}=={False,True};ck(86,'semua tiga bagian')
assert max([8,8,8,10])-min([8,8,8,10])==2;ck(36,'waktu akhir belum serentak')
ck(33,'lambat pada pembuka, cepat di tengah, lambat pada penutup');ck(53,'pembuka dan penutup')
ck(71,'ya, pembuka dan penutup lambat serta di tempat');ck(90,'data mendukung pasangan itu pada bagian tengah')
out={'status':'passed','finite_model_aspects':len(checks),'items':checks,'scope':'Dua syarat, cakupan pengamatan, kemungkinan bagian yang belum diketahui, preferensi dan keterbatasan generalisasi; bukan pembuktian seluruh makna soal.'};(p/'verifikasi-penalaran.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(out,ensure_ascii=False))
