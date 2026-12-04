"""Independent enumeration of finite question models; not empirical difficulty calibration."""
from pathlib import Path
from itertools import permutations,product,combinations
from fractions import Fraction as F
from collections import Counter
import json,hashlib,subprocess

HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
results=[]
def check(file,needle,result,expected,key):
 rows=[(i,l.split('|'))for i,l in enumerate((HERE/file).read_text().splitlines(),1)if needle in l.split('|')[1]]
 assert len(rows)==1,(file,needle,len(rows))
 number,row=rows[0]
 assert result==expected,(file,number,result,expected)
 assert row[2].startswith(key),(file,number,row[2],key)
 results.append({'source':file,'question':number,'model':needle,'result':'passed'})

f='music-02.txt'
check(f,'Dua bagian harus lambat',len([p for p in set(permutations('LLCC'))if p[0]=='L'and p[-1]=='C']),2,'12 detik dan 2')
check(f,'Lima frasa masing-masing',len([p for p in combinations(range(2,6),2)if p[1]-p[0]>1]),3,'3')
check(f,'C hanya ikut pada aksen',sorted(set([1,5,9])^set([2,5,8,11])),[1,2,8,9,11],'1, 2, 8, 9, 11')
check(f,'Metronom P memakai 80',16*120//80,24,'24')
edges={frozenset(x)for x in [('A','B'),('B','C'),('C','D'),('D','A')]}
check(f,'Semua versi harus dicoba sekali',len([p for p in permutations('ABCD')if p[0]=='A'and p[-1]=='C'and all(frozenset(p[i:i+2])in edges for i in range(3))]),0,'tidak ada')
check(f,'Susunan kuat bunyi empat frasa',[p for p in permutations(range(1,5))if p[0]!=1 and p[1]>p[0]and p[2]==1 and p[3]>p[1]],[(2,3,1,4)],'2–3–1–4')
check(f,'dua aksen harus dipindah',abs(3-1)+abs(9-7),4,'4')
check(f,'Empat bagian boleh ditempatkan',[p for p in permutations('PQRS')if p[0]=='P'and p[-1]=='S'and all((c in 'PR')==(i%2==0)for i,c in enumerate(p))],[('P','Q','R','S')],'1')
check(f,'kartu tingkat kuat bunyi',len([p for p in set(permutations([1,1,2,2,3,3,4,4]))if list(p)==sorted(p)]),1,'1')
check(f,'Dalam tiga percobaan pada tempo sama',[(a==8 and b>=7)for a,b in [(6,8),(8,5),(8,7)]],[False,False,True],'hanya percobaan ketiga')
check(f,'Dua pola dinamika tiga frasa',sum(a!=b for a,b in zip('LKLKLKLKL','LKLKLKLKL'[1:])),8,'8')
check(f,'Empat kartu instruksi',[p for p in permutations('ABCD')if all((x in 'AC')==(i%2==0)for i,x in enumerate(p))and p.index('A')<p.index('C')and p.index('B')<p.index('D')],[('A','B','C','D')],'1')
check(f,'Sebuah frasa diulang tiga kali',4+2+4+2,12,'12')
check(f,'Empat bagian masing-masing dua ketukan',next(x for x in range(5)if 2*x+(4-x)==6),2,'2')
check(f,'dua aksen yang tidak boleh berdampingan',len([p for p in combinations(range(2,6),2)if p[1]-p[0]>1]),3,'3')
check(f,'Pada rancangan 10 ketukan',(len({1,3,5,7,9}&{3,6,9}),len({3,6,9}-{1,3,5,7,9})),(2,1),'2 perubahan, 1')
check(f,'Urutan dinamika empat frasa',len([p for p in product('LK',repeat=4)if p[0]==p[-1]=='L'and sum(a!=b for a,b in zip(p,p[1:]))==2]),3,'3')

f='music-05.txt'
check(f,'Nada pertama 2, terakhir 3',[p for p in permutations(range(1,5))if p[0]==2 and p[-1]==3 and sum(a>b for a,b in zip(p,p[1:]))==1],[(2,4,1,3)],'2–4–1–3')
check(f,'tepat dua gerak berpindah',len([p for p in product('DM',repeat=4)if p[0]=='D'and p[-1]=='M'and sum(a!=b for a,b in zip(p,p[1:]))==2]),0,'tidak')
check(f,'Do pertama harus pembuka',len([p for p in set(permutations('DDRM'))if p[0]=='D'and p[-1]!='D'and p.index('R')<p.index('M')]),2,'2')
check(f,'Tingkat 5 harus di tengah',len([p for p in permutations(range(1,6))if p[0]==1 and p[2]==5 and p[0]<p[1]<p[2]and p[2]>p[3]>p[4]]),3,'3')
check(f,'dimulai C, dan dua sisanya berbeda',max(1+a+b for a,b in permutations([1,2,3],2)),6,'tidak ada')
check(f,'Jumlah nada berbeda',(len(set([2,4,1,2])),[2,4,1,2][-1]),(3,2),'3 jenis; terakhir 2')
check(f,'re paling lama',[p for p in product(range(1,5),repeat=3)if sum(p)==4 and p[1]>p[0]and p[1]>p[2]],[(1,2,1)],'1–2–1')
check(f,'Nada yang berbunyi harus tetap',len(set(permutations('DRM00'))&{p for p in set(permutations('DRM00'))if p[0]!='0'and p[-1]!='0'and ''.join(c for c in p if c!='0')=='DRM'}),3,'3')
check(f,'Dua bagian sama-sama delapan',(sum([2,3,1,1,1])+4*2,5+4),(16,9),'16 ketukan, 9')
check(f,'pada ketukan global berapa',4+2+1,7,'7')
check(f,'Enam posisi berisi',len([p for p in set(permutations('DDRRMM'))if p[0]=='D'and p==p[::-1]]),2,'2')
check(f,'Di antara setiap dua motif',(4+3+4+2,2+2),(13,4),'13 ketukan, 4')
check(f,'Ada berapa pergeseran',len([n for n in range(1,6)if max([1+n,3+n,2+n])<=5]),2,'2')
check(f,'Dua motif berbeda dipilih agar total',[(a,b)for a,b in combinations('ABCD',2)if {'A':3,'B':2,'C':4,'D':1}[a]+{'A':3,'B':2,'C':4,'D':1}[b]==5],[('A','B'),('C','D')],'2')
check(f,'Empat nada memiliki durasi',len([p for p in product([1,2],repeat=4)if sum(p)==6 and p[0]==1 and p[-1]==2]),2,'2')
check(f,'B muncul tepat dua kali',sorted(set(permutations('AABBC')) & {p for p in set(permutations('AABBC'))if p[0]==p[-1]=='A'and all(not(a==b=='B')for a,b in zip(p,p[1:]))}),[('A','B','C','B','A')],'A–B–C–B–A saja')
check(f,'Tiga nada hanya do dan mi',len([p for p in product('DM',repeat=3)if p[0]=='D'and p.count('M')==2]),1,'1')
notes='DRRDDRRD'
check(f,'Empat kartu disusun A–B–A–B',(len(notes),sum(a!=b for a,b in zip(notes,notes[1:]))),(8,4),'8 awal nada, 4')
check(f,'dua tempat tengah hanya re atau mi',len(list(permutations('RM'))),2,'2 motif')

f='music-07.txt'
check(f,'Apa perubahan minimum',3+2+2+1+2-9,1,'persingkat dari 2 menjadi 1')
check(f,'Sari siap melodi/aba-aba',[p for p in permutations('MIA')if p[0]in'MA'and p[1]in'IM'and p[2]=='A'],[('M','I','A')],'Danu aba-aba')
check(f,'A dan B menyiapkan alat',max(3,5)+2+1+4,12,'12')
check(f,'B tepat sebelum D, dan C penutup',len([p for p in permutations('ABCD')if p.index('A')<p.index('C')and p.index('D')==p.index('B')+1 and p[-1]=='C']),2,'2')
check(f,'A memakai 1–4, B 3–6',max(sum(a<=t<=b for a,b in [(1,4),(3,6),(5,8),(7,10)])for t in range(1,11)),2,'2;')
check(f,'Target awal bersama pada 5',sum(abs(x-5)for x in [4,5,7]),3,'3')
check(f,'Bagian pembuka 4 ketukan',(4+2+8+1,4+2+8+2),(15,16),'mulai 15, berakhir 16')
cards={'A':set('AJ'),'B':set('AI'),'C':set('JS'),'D':set('IS')}
check(f,'memeriksa alat serta jalur',[(a,b)for a,b in combinations(cards,2)if len(cards[a]|cards[b])==4],[('A','D'),('B','C')],'2 kartu, dengan 2')
check(f,'Pentas enam bagian',len([p for p in set(permutations('AAAABB'))if p[0]==p[-1]=='A'and 'BB'not in ''.join(p)]),3,'3')
check(f,'Pengantar B hanya boleh',max(3,1+3)+1+2,7,'menit 7')
check(f,'A tepat sebelum B; C sebelum D',len([p for p in permutations('ABCD')if p.index('B')==p.index('A')+1 and p.index('C')<p.index('D')and p[-1]=='D']),2,'2')
check(f,'waktu masuk tepat A',[(a>=4 and b>=4)for a,b in [(5,3),(4,5),(5,4)]],[False,True,True],'A, tambahan satu')
check(f,'Tiga kelompok berbagi panggung',3*2+2,8,'menit 8')
check(f,'Satu tugas persiapan 2 menit',max(2,1)+3,5,'menit 5')
check(f,'Empat pengantar berbeda',len([p for p in permutations('ABCD')if p.index('A')<p.index('B')<p.index('C')]),4,'4')
check(f,'Dua alat X dan Y diperlukan',max(2+2,4+1)+3,8,'menit 8')

f='rupa-01-proporsi.txt'
check(f,'tinggi total baru',(6+2)*2,16,'16')
check(f,'lebar 9 petak',F(9,6)*4,6,'6')
check(f,'tinggi 5 petak',tuple(F(n,2)for n in [2,4,4]),(1,2,2),'kepala 1, badan 2, kaki 2')
check(f,'Kertas selebar 16',2*(3+2)+2+4,16,'tepat muat')
check(f,'Bentuk asli 3×5',max(n for n in range(1,10)if n*3<=10 and n*5<=16),3,'3')
check(f,'Dua objek lebar 2 dan 3',max(n for n in [1,2]if n*5+1+2<=12),1,'1; 8')
check(f,'lebar baru 6',(F(6,8)*12,F(6,8)*6),(9,F(9,2)),'9 dan 4½')
check(f,'Tiga objek akan disusun',2*(2+3+2)+2-15,1,'1')
check(f,'lebar bidang baru 10',F(10,4)*6,15,'tidak, tinggi sebandingnya 15')

f='rupa-04-poster.txt'
check(f,'Bidang poster tinggi 18',3+8+3+2+4-18,2,'2')
check(f,'J paling atas, W tepat di atas T',len([p for p in permutations('JGWT')if p[0]=='J'and p.index('T')==p.index('W')+1 and p[-1]!='G']),1,'1')
check(f,'Bidang selebar 14',(14-2-2)//2,5,'5')
check(f,'J pertama, W tepat sebelum T',len([p for p in permutations('JAGWT')if p[0]=='J'and p.index('T')==p.index('W')+1 and p.index('A')<p.index('G')]),3,'3')
check(f,'Tiga gambar lebar 3',sum([3,4,3])+2+2-13,1,'mengurangi total lebar gambar minimal 1')
check(f,'durasi A2, B1, C3, D1',max(2+1,3)+1,4,'4')
check(f,'Faktor terbesar yang muat',max(n for n in [1,2,3]if n*(3+2)+1+2<=14),2,'2')
check(f,'Tiga ikon berbeda',len([p for p in permutations('BDA')if p.index('B')<p.index('D')and p[-1]!='A']),2,'2')
check(f,'Tiga bagian poster ingin',3+4+5+2,14,'total 14')
check(f,'J pertama dan S terakhir',len([p for p in permutations('JWTS')if p[0]=='J'and p[-1]=='S'and p.index('W')<p.index('T')]),1,'1')
check(f,'Papan memuat dua poster',5+5+2+2,14,'belum muat')
check(f,'Empat calon gambar',len([p for p in combinations('ABCD',2)if len(set(p)&set('AB'))==1]),4,'4')

f='rupa-07-kurasi.txt'
check(f,'Satu panel lebar 20',5+4+5+4+2,20,'tepat muat')
check(f,'A harus sebelum B, B tepat sebelum C',len([p for p in permutations('ABCD')if p.index('A')<p.index('B')and p.index('C')==p.index('B')+1 and p[-1]!='D']),2,'2')
check(f,'Tim label 3 menit',max(3,5+2)+1,8,'8')
check(f,'Tiga karya dipilih',len(list(combinations('ABCD',3))),4,'4')
cover={'A':set('GW'),'B':set('WB'),'C':set('G'),'D':set('B')}
check(f,'Pameran perlu contoh garis',len([p for p in combinations(cover,2)if len(cover[p[0]]|cover[p[1]])==3]),3,'3')
check(f,'Bidang lebar 14',4+3+2+2+4-14,1,'kurangi 1')
check(f,'Dua tema harus mendapat',2*min(5,3,6//2),6,'6')
check(f,'tepat dua karya kertas',len(list(combinations('ABC',2)))*2,6,'6')
check(f,'A sebelum B, B sebelum D',len([p for p in permutations('ABCD')if p.index('A')<p.index('B')<p.index('D')and p.index('C')<p.index('D')]),3,'3')
check(f,'Lima karya masing-masing lebar 2',5*2+4,14,'14')
check(f,'A mendapat satu hari',len([p for p in permutations('ABC',2)if 'A'in p and p[0]in'AB'and p[1]in'AC']),2,'2')
check(f,'Lima tempat dipakai tiga karya',len([p for p in permutations('ABC')if p.index('A')<p.index('B')]),3,'3')

f='tari-03-iringan.txt'
check(f,'A4, B3, C2',(4+3+1+1,4+3+1+2),(9,10),'9–10')
check(f,'P berganti arah',set([1,5,9,13])&set([3,9,15]),{9},'9 saja')
check(f,'tepat satu dari A/B',len((set(range(1,5))|set(range(9,13)))^set(range(3,9))),10,'10')
check(f,'tempo baru satu hitungan setengah',12*F(1,2)+2,8,'8')
check(f,'lengan mengulang siklus',min(t for t in range(1,30)if t%3==0 and t%4==0),12,'12')
check(f,'C harus di tengah',len([p for p in set(permutations('AABBC'))if p[2]=='C'and all(a!=b for a,b in zip(p,p[1:]))]),4,'4')
check(f,'Penari awalnya',sum(abs(x-4)for x in [2,4,6]),4,'4')
check(f,'Pola tiga posisi',(4-1,len(set('ABC'))),(3,3),'3 pose, 3 jenis')
check(f,'Empat motif berbeda',len([p for p in permutations('ABCD')if p.index('A')<p.index('B')and p.index('D')==p.index('C')+1 and p[-1]=='B']),2,'2')
check(f,'Dalam 12 hitungan',set(range(1,13,2))&set(range(2,13,3)),{5,11},'5 dan 11')
check(f,'Akhir motif bersama',min(t for t in range(1,30)if t%4==0 and t%6==0),12,'12')
check(f,'Lima motif memakai A tiga',len([p for p in set(permutations('AAABB'))if p[0]==p[-1]=='A'and 'BB'not in ''.join(p)]),1,'1')
check(f,'Pola enam hitungan diisi',len([p for p in permutations('ABC')if p.index('A')<p.index('C')and p[0]!='B']),2,'2')
check(f,'Dua tanda musik',len([p for p in combinations([3,4,8],2)if p[1]-p[0]>1]),2,'2')
check(f,'Total 11',(11-3-2)//2,3,'3')
check(f,'A/B/C memilih sumber',[p for p in permutations('BTL')if p[0]!='B'and p[1]=='T'and p[2]!='L'],[('L','T','B')],'B tepuk')
check(f,'Kedua motif masing-masing empat',(max(4,6),len(set(range(1,5))&set(range(3,7)))) ,(6,2),'akhir 6; bersama 2')

f='tari-07-pentas.txt'
check(f,'Jatah panggung 8',1+1+1+5+1-8,1,'rencana 9')
check(f,'Tiga kelompok masing-masing 3',3*3+2+1,12,'12')
check(f,'A menyiapkan properti 4',max(4,3)+2+4,10,'10')
check(f,'A pembuka, C tepat sebelum D',len([p for p in permutations('ABCD')if p[0]=='A'and p.index('D')==p.index('C')+1 and p[-1]!='B']),1,'1')
check(f,'A sebelum C, B tepat sebelum D',len([p for p in permutations('ABCD')if p.index('A')<p.index('C')and p.index('D')==p.index('B')+1 and p[-1]=='C']),2,'2')
check(f,'B dibatalkan',(4+1,4+2),(5,6),'C 5–6, total 6')
check(f,'A harus siap sebelum B',6+3+1,10,'10')
check(f,'Lima bagian hanya A atau B',len([p for p in set(permutations('AAABB'))if p[0]==p[-1]=='A'and 'BB'not in ''.join(p)]),1,'A–B–A–B–A')
check(f,'Uji A 2 menit',max(2+3,2+2)+1,6,'menit 6')
check(f,'A tidak boleh 1, B tidak boleh 2',[p for p in permutations([1,2,3])if p[0]!=1 and p[1]!=2 and p[2]==1],[(2,3,1)],'1; C1, A2, B3')
check(f,'Dua penari harus mengisi',len(set('PQ')&set('QR')),1,'tidak, hanya Q')
check(f,'Tiga tari A/B/C',3*2+1+2,9,'tepat muat')
check(f,'Setelah tiap kelompok kecuali terakhir',3*2+2,8,'tidak, perlu 8')
check(f,'Karya harus berawal motif A',(2+3+1+2,2+3+1+1),(8,7),'8 hitungan; C mulai 7')

# Existing source verifiers are read-only; inspect for writes before executing.
source_results=[]
sys_path=HERE.parent/'sd4_bank'
import sys
sys.path.insert(0,str(sys_path))
from build import plans
folders=set()
for _,_,make,_ in plans:
 for it in make():
  if 'existing'in it:folders.add(it['source']['folder'])
for folder in sorted(folders):
 script=ROOT/folder/'verify.py';txt=script.read_text()
 assert not any(token in txt for token in ['write_text','write_bytes','unlink(','subprocess','os.system','open(\'w'])
 completed=subprocess.run(['python3',str(script)],capture_output=True,text=True,timeout=60)
 assert completed.returncode==0,(folder,completed.stdout,completed.stderr)
 source_results.append({'folder':folder,'script_sha256':hashlib.sha256(script.read_bytes()).hexdigest(),'result':'passed','output':completed.stdout.strip()})
report={'date':'2026-11-18','status':'passed','new_model_checks':len(results),'checks':results,'shared_source_verifiers':source_results,'limits':['Finite models test stated data/constraints, not complete semantic or empirical guarantees.','Prior Grade3 curation is reused for unchanged PhaseB items; scripts are rerun without editing source artifacts.','No claim of an official Olympiad syllabus or human review of real movement/performance.']}
(HERE/'MODEL-VERIFICATION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'new_model_checks':len(results),'shared_source_verifiers_passed':len(source_results),'status':'passed'}))
