from pathlib import Path
from collections import Counter
import csv,json,re,unicodedata
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
ROWS=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
LIVE={int(q['id']):q for q in json.loads(Path('/root/backups/smp7-stage2-20261129/before.json').read_text())['questions']}
USED={int(q['id'])for q in LIVE.values()if any(s['grade']=='smp_7'for s in q['scopes'])};OUT={}
def select(target,n,grade,subject,material,alignment):
 r=next(r for r in ROWS if r['kelas']==f'kelas-0{grade}-sd'and r['mapel']==subject and int(r['nomor_materi'])==material);p=ROOT/r['folder'];ids=json.loads((p/'import-receipt.json').read_text())['question_ids'];items=[];counts=Counter()
 for no,ident in enumerate(ids[:60],1):
  q=LIVE[int(ident)];diff={'easy':'mudah','medium':'sedang'}[q['question_difficulty']]
  if ident in USED or int(ident)in USED:continue
  assert q['status']=='published'and len(q['options'])==4
  scope=next(s for s in q['scopes']if s['grade']==f'sd_{grade}'and s['subject']=={'pendidikan-pancasila':'ppkn'}.get(subject,subject))
  existing={**q,'subject':subject,'grade':f'sd_{grade}','scope_difficulty':scope['difficulty']}
  items.append({'existing':existing,'difficulty':diff,'source':{'kind':'shared_reviewed_foundation','folder':r['folder'],'number':no,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':subject,'target_subject':target,'target_grade':'smp_7','target_material':n,'alignment':alignment}});USED.add(int(ident));counts[diff]+=1
 OUT.setdefault(target,{})[str(n)]=items
for target,grade,src in [(2,5,1),(3,5,2),(4,6,3),(5,6,4),(6,6,6),(7,6,1),(8,6,8)]:select('bahasa-inggris',target,grade,'bahasa-inggris',src,{2:'Prasyarat kebiasaan dan jadwal; simpulan lintas rutinitas pada kasus baru.',3:'Prasyarat deskripsi orang/tempat; rujukan dan pembatas makna diperdalam.',4:'Prasyarat instruksi; kondisi dan perbaikan prosedur pada soal baru.',5:'Prasyarat urutan dan cerita lampau; retelling dan inferensi baru.',6:'Prasyarat membandingkan teks fungsional; pemberitahuan/pesan dibahas pada kasus baru.',7:'Prasyarat interaksi dan opini santun, dengan alasan serta tanggapan baru.',8:'Prasyarat presentasi multimodal dan kejelasan proyek.'}[target])
for target,grade,src in [(2,5,2),(3,6,3),(4,6,6),(5,6,5),(8,6,8)]:select('pendidikan-pancasila',target,grade,'pendidikan-pancasila',src,{2:'Norma serta aturan sebagai prasyarat; pembeda dasar norma dan penerapan adil diperdalam.',3:'Hubungan hak,kewajiban,keadilan dan batas penggunaan fasilitas.',4:'Persatuan dalam keberagaman, Bhinneka Tunggal Ika dan perbedaan identitas.',5:'Musyawarah inklusif, pertimbangan alasan dan tindak lanjut keputusan.',6:'Wilayah,kedaulatan dan keterkaitan antardaerah dalam NKRI.',7:'Penghormatan identitas sebagai dasar anti diskriminasi dan kesempatan setara.',8:'Partisipasi warga sekolah, evaluasi dan refleksi aksi.'}[target])
for target,grade,srcsub,src in [(2,6,'pengayaan-sosial-olimpiade-ips',1),(4,6,'pengayaan-sosial-olimpiade-ips',6),(7,6,'pengayaan-sosial-olimpiade-ips',4),(8,6,'pengayaan-sosial-olimpiade-ips',7)]:select('ips',target,grade,srcsub,src,{2:'Prasyarat peta,legenda,skala dan hubungan ruang; kondisi geografis dibahas kasus baru.',3:'Prasyarat kebutuhan,pilihan dan kegiatan ekonomi rumah tangga.',4:'Prasyarat rantai pasok,sumber daya,perdagangan dan distribusi.',5:'Prasyarat interaksi serta kerja sama masyarakat; lembaga sosial diperdalam.',7:'Warisan budaya dan pertukaran sebagai prasyarat keragaman Nusantara.',8:'Investigasi sosial,pengumpulan bukti,pilihan solusi serta evaluasi.'}[target])
(HERE/'FOUNDATIONS.json').write_text(json.dumps(OUT,ensure_ascii=False,indent=2)+'\n')
for s,a in OUT.items():
 for n,items in a.items():print(s,n,len(items),dict(Counter(x['difficulty']for x in items)))
