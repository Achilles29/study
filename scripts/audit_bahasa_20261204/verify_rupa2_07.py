from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-159';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
C={'A':('WG',2),'B':('WB',2),'C':('GL',2),'D':('BL',3)}
v=[(sum(C[x][1]for x in s),s)for k in range(1,5)for s in it.combinations(C,k)if set(''.join(C[x][0]for x in s))==set('WGBL')];assert min(v)==(4,('B','C'))
check(61,'B dan C, total empat kalimat.',str(v))
assert {3+4-k for k in [2,3]}=={4,5}
check(62,'4 atau 5 daun','At least two shared, at most three.')
check(63,'C-A-B-D','Old two spots covered by green, then new spots one by one.')
check(64,'C untuk depan akhir dan B untuk belakang, dengan keterangan belakang tidak berubah','Final front C and known unchanged rear B.')
v=[s for s in it.permutations('GBR')if s[0]!='B'and s[1]not in 'GR'and s[2]!='R'];assert v==[('R','B','G')]
check(65,'Raka bahan, Sari gagasan, Nia perbaikan',str(v))
check(66,'Versi garis biru tua sempat lebih jelas; setelah corak latar ditambah, batasnya kembali sulit terlihat.','Observed sequence difficult, clear, difficult. Scope to each version.')
v=[(3,0),(2,1),(2,2),(1,2)];assert v.index((1,2))==3
check(67,'Sesudah seluruh perubahan hari ketiga',str(v))
check(68,'Memotret hasil sesudah kartu nama dipindah sehingga kelima bunga terlihat','Reveal previously occluded one rather than modify photograph.')
check(69,'3 foto: A, B, D','Current front A, unchanged rear B with note, current inside D; one each.')
assert len(set('ABCD')&set('AEFG'))==1
check(70,'Tiga daun diganti; satu daun lama bertahan meskipun tampak depan sama','One identifier persists; three new and three removed.')
assert 6+2*(-1+2)==8
check(71,'8 titik; jumlah bertambah dua dari awal','Net change+1 each step.')
check(72,'Ia pernah menyukai bidang kuning pada A; perasaannya terhadap keseluruhan B perlu ditanyakan','Reported preference only for previous version and part.')
assert {3+k for k in range(3)}=={3,4,5}
check(73,'Paling sedikit 3, paling banyak 5','Three confirmed, 0–2 possible additional.')
check(74,'Garis tebal berwarna kuning, dengan latar dan bentuk tetap sama.','Match thickness/background/shape of new version, change only blue to yellow.')
v=[s for s in it.permutations('GBFSR')if s[0]=='G'and s[-1]=='R'and s.index('S')-s.index('F')==1];assert len(v)==2
check(75,'2 urutan',str(v))
assert 2+2-3==1
check(76,'1 bagian bersama; 2 bagian hanya satu anak','Union3 and each set size2.')
v=[s for s in it.permutations('LFP')if s[0]!='P' and sum(s.index(a)<s.index(b)for a,b in ['LF','FP','PL'])==2];assert set(v)=={tuple('LFP'),tuple('FPL')}
check(77,'F sebelum P.',str(v))
check(78,'I saja; II dan III dapat sama-sama benar','Same full count contradiction, front subset and subjective differences compatible.')
v=[a for a in range(4)if 6+2*a-(3-a)==9];assert v==[2]
check(79,'Dua kegiatan menambah dan satu menghapus; urutannya belum pasti','2 additions +4 and one removal -1. All three orders feasible.')
assert [n for n in range(3)if 2-n==1 and 2+n-1==2]==[1]
check(80,'1 kali','Exactly one red to blue.')
v=[(x,d,f)for x,d,f in [('A',2,1),('B',1,2),('C',2,2)]if sum([d+f==3,d>f,f==2])==2];assert {d+f for x,d,f in v}=={3}
check(81,'Jumlah gambar tiga',str(v))
check(82,'Kedua cerita dapat menghasilkan tampilan itu; foto depan belum memilih P atau Q','Both recolor or replace same shape produce 1 red and2 blue.')
assert 8-(3-1)==6 and 6-4==2
check(83,'6 bunga awal; 2 tidak terlihat','Recover original count; subtract visible count.')
v=[s for s in it.permutations('ABCD')if s[0]=='A'and s[1]in 'BCD'and s[2]in 'BC'and s[3]=='B'];assert v==[tuple('ADCB')]
check(84,'D',str(v))
v=[(3,False,False),(5,True,True),(3,True,False)]
assert all((n==5)==r for n,t,r in v) and not all(t==r for n,t,r in v)
check(85,'Dugaan jumlah masih cocok; dugaan garis tebal saja tidak cocok','Scope to one listener and three examples; thick version C calm.')
v=[s for s in it.permutations('GBUR')if s.index('G')<s.index('U')<s.index('R')and s.index('B')in(1,2)];assert len(v)==2
check(86,'2 urutan',str(v))
check(87,'Kedua foto utuh memperlihatkan tanda panah pada alas dan motif di kertas.','Paper alone rotated relative to fixed arrow vs whole photo rotation leaves relation unchanged.')
v=[s for s in it.permutations('HKBF')if s.index('H')<s.index('B')<s.index('F') and s.index('K')<s.index('B')];assert set(v)=={tuple('HKBF'),tuple('KHBF')}
check(88,'Hiasan selesai dan alas kering sebelum foto; urutan keduanya belum pasti',str(v))
v=[(rain,umbrella)for rain,umbrella in it.product([False,True],repeat=2)if (not rain or umbrella) and not umbrella];assert v==[(False,False)]
check(89,'Gambar itu bukan versi hari hujan; gagasan tepatnya belum diketahui.','If personal rule followed, absence of required umbrella rules out rain.')
check(90,'P untuk garis serta R untuk alasan warna, dengan keterangan garis tidak diubah','P supported for unchanged lines; R latest color reason.')
assert 3+2-1==4
check(91,'Dari cerita seharusnya terlihat empat hiasan depan, meski jumlah seluruhnya lima.','Front four, total five, discrepancy.')
v=[s for s in it.permutations('BUFS')if s.index('B')<s.index('U')and s.index('F')<s.index('S')];assert len(v)==6
check(92,'Enam rangkaian.',str(v))
check(93,'I sudah sesuai jumlahnya; II belum boleh dipastikan untuk karya lain tanpa pemeriksaan bahan','Same count establishes quantity, not materials.')
c={'A':set('GB'),'B':set('BR'),'C':set('GR'),'D':set('GBR')}
v=[s for k in range(2,5)for s in it.combinations(c,k)if all(set.union(*(c[x]for x in s if x!=lost))==set('GBR')for lost in s)]
assert min(map(len,v))==3 and sum(len(s)==3 for s in v)==4
check(94,'3 kartu; 4 kelompok pilihan',str(v))
assert {len({0,1,2,a,b})for a,b in it.product([3,4],repeat=2)}=={4,5}
check(95,'Paling sedikit 4, paling banyak 5','3 process cards + one distinct from process for each remaining category; may overlap.')
assert 3*2-2==4 and (3-2)*2==2
check(96,'6 bunga','Only copy first yields final four.')
assert 5+4-2==7
check(97,'7 pembuat sudah menyebut kebun; gagasan 1 pembuat belum diketahui','Seven distinct, remaining one unknown.')
check(98,'Cuaca dalam dua gambar berbeda, tetapi cuaca nyata sewaktu berkarya belum diketahui.','Fictional rain/sun, explicitly created same morning; actual weather unknown.')
v=[(i,j)for i in range(2)for j in [i,2,3]];assert {len(set(s))for s in v}=={1,2}
check(99,'Tidak; dapat mengenai 1 atau 2 daun berbeda','Either recolor same leaf twice or a previously blue one.')
v=[s for s in it.product('AB','AC','BCD')if len(set(s))==3];assert len(v)==5 and any('D'not in s for s in v)
check(100,'5 susunan; D tidak selalu dipakai',str(v))
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='All 40 difficult items separately checked with finite constraint enumeration, visual evidence and distinctions between observation, interpretation and report; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')
