"""Additional checks for later packets, without rerunning the earlier49 checks."""
from core import *
from fractions import Fraction as F
from itertools import combinations
records=[]
def check(s,n,needle,expected,method='Independent rational arithmetic'):
 matches=[q for q in read_draft(s,n)if needle in q['prompt']];assert len(matches)==1,(s,n,needle,len(matches))
 q=matches[0];assert q['answer']==expected,(s,n,needle,q['answer'],expected)
 records.append(dict(subject=s,material=n,source_line=q['source_line'],expected=expected,method=method,source_sha256=digest(draft_path(s,n))))
en='bahasa-inggris';pp='pendidikan-pancasila'
check(en,3,"What is B's total cost for ten uses?",f'{5*10} tokens')
check(en,3,"What is A's average cost over ten uses?",f'{30//10} tokens per use')
assert 30//5==6
check(en,3,'when are total costs first equal','At six uses')
assert 8*60-(7*60+30)==30
check(en,3,'How much earlier is the departure','Thirty minutes')
assert 11-9==2
check(en,3,'How long is the scheduled session','Two hours')
check(en,4,'Which is the proportion among respondents',f'{8*100//10}%')
assert 11*60-10==10*60+50
check(en,6,'When should a confirmed 11 a.m. participant arrive','10.50 a.m.')
assert F('1.5')+F(2)==F('3.5')<=4
check(en,6,'A PDF is 1.5 MB and a JPG is 2 MB','Their 3.5 MB total meets the limit.')
assert 3+3>4
check(en,6,'A pupil uploads two 3 MB files','Reduce the total below or equal to 4 MB while keeping the required formats.')
check(en,6,'What is the discounted price',f'{12-2} tokens')
check(en,7,'Which percentage is correct among respondents',f'{18*100//24}% supported the time.')
assert 20+30+25==75
check(en,7,'What total can safely be reported','Seventy-five recorded entries')
assert 30-22==8
check(en,8,'How many parcel receipts remain unconfirmed','Eight')
check(pp,1,'Jumlah orang seluruhnya',str(30+10))
assert F(20,40)==F(1,2)
check(pp,1,'Bagian kebutuhan total yang dapat dipenuhi','Setengah')
assert 30//2==15 and 10//2==5
check(pp,1,'Pembagian sesuai kriteria model','A 15 paket dan B 5 paket')
assert F(28,40)*30==21 and F(28,40)*10==7
check(pp,1,'Jika stok naik menjadi 28','A 21 dan B 7')
assert F(10,10)==1 and F(10,30)==F(1,3)
check(pp,1,'Mengapa 10 paket untuk tiap kelompok','B terpenuhi seluruhnya, sedangkan A hanya sepertiga')
check(pp,2,'Jumlah minimal pengusul',f'{300//3} anggota')
check(pp,2,'Jumlah minimal kehadiran',f'{300*2//3} anggota')
check(pp,2,'Persetujuan minimal',f'{300//2+1} anggota')
assert 200>=300*2//3 and 120<300//2+1
check(pp,2,'Jika hadir 200 dan setuju 120','Belum memenuhi ambang persetujuan meskipun kehadiran cukup')
assert 151>=300//2+1 and 190<300*2//3
check(pp,2,'Jika 151 setuju tetapi hanya 190 hadir','Ambang kehadiran belum terpenuhi')
check(pp,3,'Jumlah suara sah ialah',str(240-12))
check(pp,3,'Tingkat pemberian suara terhadap terdaftar',f'{240*100//300}%')
check(pp,3,'Selisih suara sah A dan B',str(120-108))
check(pp,3,'Persentase A dari suara sah sekitar',f'{120/228*100:.2f}%'.replace('.',','))
check(pp,7,'Jumlah formulir pada kasus',str(25+5))
check(pp,7,'pemeriksaan lengkap menemukan 8 buku',f'{60-8} buku')
check(pp,7,'Biaya P dan Q bersama',f'{4+6} kupon')
check(pp,7,'Relawan untuk P dan Q bersama',f'{2+2} orang')
check(pp,7,'Penerima P dan Q bersama',f'{6+9} orang')
programs={'P':(4,2,6),'Q':(6,2,9),'R':(5,4,10)}
def optimum(budget,workers):
 feasible=[]
 for k in range(1,4):
  for names in combinations(programs,k):
   values=[sum(programs[x][i]for x in names)for i in range(3)]
   if values[0]<=budget and values[1]<=workers:feasible.append((values[2],names))
 return max(feasible)
assert optimum(10,5)==(15,('P','Q'))
check(pp,7,'Kombinasi yang memenuhi batas','P dan Q','Exhaustive enumeration of all7 nonempty program subsets')
assert 2+4==6>5
check(pp,7,'Mengapa P dan R tidak layak','Memerlukan 6 relawan, melebihi 5 yang tersedia')
assert optimum(10,6)==(16,('P','R'))
check(pp,7,'Jika hanya jumlah relawan naik menjadi 6','P dan R, menjangkau 16 orang','Exhaustive subset enumeration under changed worker capacity')
assert optimum(9,5)==(10,('R',))
check(pp,7,'Jika hanya dana turun menjadi 9','R saja, menjangkau 10 orang','Exhaustive subset enumeration under changed budget')
alts={'P':(6,1,True,False),'Q':(9,3,True,True),'R':(7,2,False,False)}
def feasible_alts(b,w):return[x for x,(c,t,printable,audio)in alts.items()if c<=b and t<=w and printable and audio]
assert feasible_alts(10,3)==['Q']and feasible_alts(8,3)==[]and feasible_alts(10,2)==[]
check(pp,8,'Alternatif yang memenuhi kedua fungsi','Q','Full enumeration of3 alternatives and4 requirements')
check(pp,8,'Jika hanya anggaran turun menjadi 8','Belum ada alternatif yang memenuhi kedua fungsi dan batas','Enumeration under changed budget')
check(pp,8,'Jika hanya pendamping tersedia menjadi 2','Q melampaui tenaga, sementara P dan R belum memenuhi dua fungsi','Enumeration under changed staff capacity')
assert 6+2==8 and 1+1==2
check(pp,8,'Ada tambahan modul suara S','Memenuhi fungsi dengan biaya8 dan2pendamping, lebih rendah dari Q')
check(pp,8,'Selisih jumlah keberhasilan',f'{16-12} orang')
check(pp,8,'Persentase keberhasilan versi baru',f'{16*100//20}%')
check(pp,8,'Berapa peserta belum berhasil',f'{20-16} orang')
# Feasible overlap of sets A(success old,size12) and B(success new,size16), universe20.
overlaps=range(max(0,12+16-20),min(12,16)+1)
improved=sorted({16-k for k in overlaps});assert improved==list(range(4,9))
check(pp,8,'orang yang berubah dari gagal pada lama','Antara 4 dan 8 orang, belum diketahui tepatnya','Enumeration of all feasible2x2 success/failure tables with fixed margins12/16 in20 participants')
save(HERE/'ADDITIONAL-NUMERIC-VERIFICATION.json',dict(status='passed',checks=len(records),records=records,limits='Selected later-packet arithmetic and finite-constraint checks; not proof of every semantic judgement.'))
print('Additional numeric checks passed:',len(records))
