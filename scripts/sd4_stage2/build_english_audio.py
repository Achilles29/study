"""Generate and decode local speech; acoustic/ASR evidence is distinct from human listening."""
from pathlib import Path
import sys,json,hashlib,subprocess,tempfile,wave,os,shutil
import numpy as np
from piper import PiperVoice,SynthesisConfig
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd4_bank'))
from package import ROOT,casefile,destination,export
MODEL=Path('/tmp/sd4-stage2-model/en_US-ljspeech-high.onnx');LAME='/tmp/study-speech-runtime/usr/bin/lame';p=destination('bahasa-inggris',8);assert not(p/'import-receipt.json').exists();p.mkdir(parents=True,exist_ok=True);out=p/'rekaman';out.mkdir(exist_ok=True)
items=casefile(ROOT/'scripts/sd4_stage2/english-08-audio.txt',audio=True);stories={x['source']['case']:x['story']for x in items};voice=PiperVoice.load(MODEL);config=SynthesisConfig(length_scale=1.12);manifest=p/'audio-manifest.json';prior=json.loads(manifest.read_text())if manifest.exists()else{};old={r['case']:r for r in prior.get('records',[])};records=[]
def sha(b):return hashlib.sha256(b).hexdigest()
def stats(path):
 with wave.open(str(path),'rb')as w:
  assert w.getnchannels()==1 and w.getsampwidth()==2 and w.getframerate()==22050
  a=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(float);return len(a)/22050,float(np.max(np.abs(a))),float(np.sqrt(np.mean(a*a)))
with tempfile.TemporaryDirectory(prefix='sd4-listening-')as tmp:
 tmp=Path(tmp)
 for case,story in stories.items():
  digest=sha(story.encode());rec=old.get(case)
  if not rec or rec['story_sha256']!=digest or not(out/(rec['audio_sha256']+'.mp3')).exists():
   wav=tmp/'speech.wav';mp3=tmp/'speech.mp3';decoded=tmp/'decoded.wav'
   with wave.open(str(wav),'wb')as w:voice.synthesize_wav(story,w,config)
   secs,peak,rms=stats(wav);assert len(story.split())*.15<secs<min(120,len(story.split())*1.5+4) and peak>500 and rms>50
   subprocess.run([LAME,'--silent','--noreplaygain','-m','m','-b','48',str(wav),str(mp3)],check=True);subprocess.run([LAME,'--silent','--decode',str(mp3),str(decoded)],check=True);decoded_secs,_,_=stats(decoded);assert abs(decoded_secs-secs)<.3
   b=mp3.read_bytes();digest_audio=sha(b);assert 100<len(b)<=3145728;(out/(digest_audio+'.mp3')).write_bytes(b)
   rec={'case':case,'story':story,'story_sha256':digest,'audio_sha256':digest_audio,'seconds':round(secs,3),'bytes':len(b),'peak':round(peak,2),'rms':round(rms,2),'decoded_seconds':round(decoded_secs,3)}
  assert sha((out/(rec['audio_sha256']+'.mp3')).read_bytes())==rec['audio_sha256'];records.append(rec)
  data={'voice':'Piper en_US-ljspeech-high','model_sha256':sha(MODEL.read_bytes()),'length_scale':1.12,'codec':'MP3 mono 48 kbps','human_auditory_review':False,'records':records};manifest.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'case':case,'seconds':rec['seconds'],'bytes':rec['bytes']}),flush=True)
bycase={r['case']:r for r in records};public=ROOT/'assets/question-audio';public.mkdir(exist_ok=True)
for rec in records:
 src=out/(rec['audio_sha256']+'.mp3');dst=public/src.name
 if not dst.exists():shutil.copyfile(src,dst);os.chmod(dst,0o644);shutil.chown(dst,user='www',group='www')
 assert sha(dst.read_bytes())==rec['audio_sha256']
for item in items:
 rec=bycase[item['source']['case']];item['prompt']+='\n[SUARA:'+rec['audio_sha256']+']';item['source']['audio_sha256']=rec['audio_sha256'];item.pop('story')
p=export('bahasa-inggris',8,items,['20 contoh presentasi pendek berbahasa Inggris digunakan untuk 100 pertanyaan berbeda: 30 mudah, 30 sedang, 40 sulit.','Soal di aplikasi memuat pemutar suara dan pertanyaan; transkrip disimpan terpisah untuk pemeriksaan.','Contoh presentasi melatih pemahaman topik sehari-hari, pemilihan pertanyaan/penutup, susunan informasi, sumber, waktu dan pembaruan. Penampilan lisan murid tetap memerlukan penilaian langsung.','Berkas suara dikodekan dan dibaca ulang secara teknis; pemeriksaan ASR semantik masih diperlukan sebelum impor.'])
review=json.loads((p/'review.json').read_text());review['sha256_audio']={r['audio_sha256']+'.mp3':r['audio_sha256']for r in records};review['human_auditory_review']=False;(p/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
trans=['# Transkrip paparan — Bahasa Inggris kelas 4 SD','', 'Transkrip untuk peninjauan; pada soal aplikasi isi ini disampaikan lewat rekaman.','']
for rec in records:trans.extend([f"## Paparan {rec['case']}",'',rec['story'],'',f"[Putar rekaman](rekaman/{rec['audio_sha256']}.mp3)",''])
(p/'TRANSKRIP-PAPARAN.md').write_text('\n'.join(trans));print('AUDIO GENERATED/DECODED; 100 QUESTIONS EXPORTED; ASR REVIEW PENDING',flush=True)
