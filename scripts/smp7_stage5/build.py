from core import *
from collections import Counter
import re,unicodedata
from package import export
NEWFILES={'matematika-olimpiade':'MATH-NEW.json','informatika-kompetitif':'INFO-NEW.json','sains-olimpiade-ipa':'SCIENCE-NEW.json','sosial-olimpiade-ips':'SOCIAL-NEW.json','logika-dan-riset':'LOGIC-NEW.json'}
def normalized(x):return ' '.join(unicodedata.normalize('NFC',re.sub(r'\[GAMBAR:[^]]+\]','',x)).split())
def prepare():
 f=json.loads((HERE/'FOUNDATIONS-DRAFT.json').read_text());excluded=[]
 for s,ns in f.items():
  for n,qs in ns.items():
   keep=[]
   for q in qs:
    prompt=q['existing']['prompt'];stem=prompt.split('\n\n')[-1].lower()
    reason=None
    if s=='matematika-olimpiade'and n=='5'and re.search(r'peluang|lebih adil|keadilan|menang lebih besar',stem):reason='Peluang bukan sasaran langsung materi pencacahan.'
    if s=='matematika-olimpiade'and n=='4'and re.search(r'luas|keliling|panjang|volume',stem)and not re.search(r'sudut|garis|susun|segitiga|persegi',stem):reason='Dasar bangun perlu terikat hubungan sudut/garis/susunan, bukan hanya hitung ukuran.'
    if s=='sains-olimpiade-ipa'and n=='5'and re.search(r'lampu|listrik|cahaya|bunyi|penyimpan',prompt,re.I)and not re.search(r'termometer|suhu|°c',prompt,re.I):reason='Neraca energi umum belum langsung menilai suhu atau perpindahan kalor.'
    if s=='informatika-kompetitif'and n=='1'and re.search(r'panjang pita|mm:|dalam cm',prompt,re.I):reason='Konversi satuan belum langsung menguji simbol dan urutan data.'
    if reason:excluded.append({'subject':s,'material':int(n),'question_id':q['source']['question_id'],'reason':reason})
    else:keep.append(q)
   ns[n]=keep
 save(HERE/'FOUNDATIONS.json',f);save(HERE/'FOUNDATION-EXCLUSIONS.json',excluded)
 return f
def run():
 baseline=json.loads(Path('/root/backups/smp7-stage5-20261130/before.json').read_text());prior={normalized(q['prompt'])for q in baseline['questions']if any(x['grade']=='smp_7'for x in q['scopes'])};seen=set();found=prepare();pr=json.loads((HERE/'PRAKARYA-AUTHORING.json').read_text());report=[];skipped=[]
 for s in SUBJECTS:
  new=pr[s]if s in pr else json.loads((HERE/NEWFILES[s]).read_text())
  for n in range(1,9):
   p=destination(s,n);assert not(p/'import-receipt.json').exists(),'Published package frozen'
   shared=found.get(s,{}).get(str(n),[]);counts=Counter(q['difficulty']for q in shared);items=shared.copy()
   for q in shared:
    key=normalized(q['existing']['prompt']);assert key not in seen|prior,(s,n,'source repeats');seen.add(key)
   for q in new[str(n)]:
    d=q['difficulty'];key=normalized(q['prompt'])
    if counts[d]>={'mudah':30,'sedang':30,'sulit':40}[d]:continue
    if key in seen|prior:skipped.append({'subject':s,'material':n,'design':q['source']['design'],'variant':q['source']['variant'],'reason':'normalized prompt already used'});continue
    items.append(q);counts[d]+=1;seen.add(key)
   assert counts=={'mudah':30,'sedang':30,'sulit':40},(s,n,counts)
   items.sort(key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
   # New diagrams are added only after question content is final.
   from images import decorate
   decorate(s,n,items)
   export(s,n,items,['Rancangan tahunan kelas7/FaseD, bukan urutan bab wajib pemerintah.','Asal ID bersama dan desain/varian kasus dicatat. Label kesulitan editorial belum dikalibrasi lomba.','Beberapa butir berbagi konteks atau desain; jumlah soal bukan jumlah ide independen.'])
   save(p/'AUTHORING.json',items);report.append({'subject':s,'material':n,'folder':str(p.relative_to(ROOT)),'new':sum('existing'not in q for q in items),'shared':len(shared),'questions':100})
 save(HERE/'BUILD.json',report);save(HERE/'DUPLICATE-CANDIDATES-SKIPPED.json',skipped)
 print('Built',len(report),'materials; new',sum(x['new']for x in report),'shared',sum(x['shared']for x in report),'skipped duplicates',len(skipped))
if __name__=='__main__':run()
