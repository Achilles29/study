"""Sebelas aspek relasi terhingga dari teks; tidak memeriksa pelafalan/seluruh semantik."""
from pathlib import Path
from itertools import combinations
import hashlib,json
p=Path(__file__).resolve().parent
assert hashlib.sha256(p.joinpath('teks-final-sumber.txt').read_bytes()).hexdigest()=='5f7907f8e80251e0c615f004c304fce0ab95fdb633037fde2fb2267de46fda60','source changed: reread affected sets before updating model'
checks=[]
def check(n,aspect,ok):
 assert ok,(n,aspect)
 checks.append({'number':n,'aspect':aspect})
# 61 Event model, tracking actual location and each observer's information separately.
actual='meja';belief={'Lila':actual,'Beni':actual};present={'Beni','Nara'}
actual='rak'
for n in present:belief[n]=actual
check(61,'pengamat hadir diperbarui, pengamat pergi tidak',actual==belief['Beni']=='rak' and belief['Lila']=='meja')
# 66 Two sequential exchanges; third actor can participate after receiving new fruit.
fruit={'Tupai':'apel','Kelinci':'pir','Kura':'jambu'}
fruit['Kelinci'],fruit['Kura']=fruit['Kura'],fruit['Kelinci']
fruit['Kura'],fruit['Tupai']=fruit['Tupai'],fruit['Kura']
check(66,'dua pertukaran dengan buah hasil pertukaran pertama',fruit=={'Tupai':'pir','Kelinci':'jambu','Kura':'apel'})
# 68 Ownership and possession are separate; correcting the swap precedes a new loan.
owner={'hijau':'Bima','cokelat':'Andin'};holder={'hijau':'Andin','cokelat':'Bima'}
history=[holder.copy()]
holder['hijau']='Bima';holder['cokelat']='Andin';history.append(holder.copy())
holder['hijau']='Andin';history.append(holder.copy())
check(68,'pengembalian lalu pinjaman baru tidak saling membatalkan',history[1]==owner and history[2]['hijau']=='Andin' and owner['hijau']=='Bima')
# 76 New location knowledge flows from mover to reporter, not yet to owner.
knows={'Lusi':'meja_guru','Rino':'bangku','Cici':'bangku'}
knows['Rino']=knows['Lusi']
receiver_from_mover={'Rino'}
check(76,'penerima pesan baru yang belum menyampaikan kepada pemilik',receiver_from_mover=={'Rino'} and knows['Rino']=='meja_guru' and knows['Cici']=='bangku')
# 79 Monday -> tomorrow Tuesday; on Tuesday speech was yesterday, visit earlier that day.
day={'Senin':0,'Selasa':1};utterance=day['Senin'];meeting=utterance+1;retell=day['Selasa']
check(79,'dua bingkai waktu dan dua peran tetap',meeting==retell and utterance==retell-1 and {'inviter':'Nala','host':'Riko'}['host']=='Riko')
# 84 Remaining agents can act singly or jointly. No unique actor follows from presence.
present={'Wira','Sasa'};possible=[set(s)for k in [1,2]for s in combinations(sorted(present),k)]
check(84,'kemungkinan pencuci sendiri atau bersama',len(possible)==3 and all('Rina'not in s for s in possible) and set.intersection(*possible)==set())
# 85 Embedded story roles and real actors, only actor roles are exchanged.
actor={'penolong':'Tono','ditolong':'Rara','pembaca':'Kiki'}
animal={'penolong':'Bebek','ditolong':'Kelinci'}
actor['penolong'],actor['ditolong']=actor['ditolong'],actor['penolong']
check(85,'pertukaran pemeran bukan pembaca cerita',actor['penolong']=='Rara' and animal['penolong']=='Bebek' and actor['pembaca']=='Kiki')
# 88 Old target and updated target differ; recipient only receives old content.
day={'Selasa':0,'Rabu':1,'Kamis':2};old=day['Selasa']+1;updated=day['Kamis'];received_by_danu=old
check(88,'pesan lama tidak diperbarui oleh rencana yang belum disampaikan',old==day['Rabu'] and updated==day['Kamis'] and received_by_danu!=updated)
# 92 Deictic role resolution before and after changing narrator.
original={'speaker':'Maya','listener':'Tia','book_owner':'Tia','brother_of_Tia':'Danu','receiver':'Danu'}
retelling={'speaker':'Tia','actor':'Maya','bukuku_owner':'Tia','kakakku':'Danu','receiver':'Danu'}
check(92,'aktor tetap saat mu menjadi ku pada dua hubungan',original['speaker']==retelling['actor'] and original['book_owner']==retelling['bukuku_owner'] and original['brother_of_Tia']==retelling['kakakku']==retelling['receiver'])
# 96 Reciprocal loans, then interpret first person Tono / second person Maya.
owner={'kereta':'Tono','kapal':'Maya'};holder={'kereta':'Maya','kapal':'Tono'}
speaker='Tono';listener='Maya'
resolved=[(b,owner[b])for b in owner if holder[b]==speaker and owner[b]==listener]
check(96,'rujukan buku yang kupinjam darimu',resolved==[('kapal','Maya')])
# 99 Explicit receipt and shipping-only evidence. Unknown is not false receipt.
made={'undangan':'Ratna','kartu':'Ari'}
shipped={'Kakek':True};received={'Nenek':True,'Kakek':None}
check(99,'status terkirim tidak sama dengan penerimaan diketahui',received['Nenek']is True and received['Kakek']is None and shipped['Kakek'] and made['kartu']=='Ari')
print(json.dumps({'bounded_aspects':len(checks),'checks':checks,'limitation':'Model relasi ini dibaca bersama cerita; tidak membuktikan kualitas audio, semua interpretasi, atau kesulitan empiris.'},ensure_ascii=False,indent=2))
