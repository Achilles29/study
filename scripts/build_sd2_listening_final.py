#!/usr/bin/env python3
"""Build MP3/CSV from curated listening JSON; never import or claim auditory review."""
from pathlib import Path
import argparse,csv,hashlib,json,subprocess,tempfile,wave
import numpy as np
from piper import PiperVoice,SynthesisConfig
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/01-menyimak-cerita-dan-menemukan-tokoh'
headers=['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan']
def sha(b):return hashlib.sha256(b).hexdigest()
def stats(f):
 with wave.open(str(f),'rb') as w:
  assert (w.getnchannels(),w.getsampwidth(),w.getframerate())==(1,2,22050)
  a=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(float)
  return len(a)/22050,float(np.max(np.abs(a))),float(np.sqrt(np.mean(a*a)))
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--model',type=Path,required=True);ap.add_argument('--lame',required=True);args=ap.parse_args()
 assert not(p/'import-receipt.json').exists()
 src=(p/'teks-final.json').read_bytes();data=json.loads(src);rv=json.loads((p/'review-teks-final.json').read_text());assert sha(src)==rv['sha256_json']
 voice=PiperVoice.load(args.model);cfg=SynthesisConfig(length_scale=1.2);out=p/'rekaman-final';out.mkdir(exist_ok=True)
 manifestpath=p/'audio-final-manifest.json';old={r['number']:r for r in json.loads(manifestpath.read_text())['records']} if manifestpath.exists() else {};records=[];rows=[]
 with tempfile.TemporaryDirectory(prefix='g2-final-audio-') as td:
  td=Path(td);wav=td/'voice.wav';mp3=td/'voice.mp3';dec=td/'decoded.wav'
  for item in data['items']:
   n=item['number'];story=item['story'];sh=sha(story.encode());assert sh==item['story_sha256'];rec=old.get(n)
   if not rec or rec['story_sha256']!=sh or not(out/(rec['audio_sha256']+'.mp3')).exists():
    with wave.open(str(wav),'wb') as w:voice.synthesize_wav(story,w,cfg)
    secs,peak,rms=stats(wav);words=len(story.split());assert max(.5,words*.15)<secs<min(120,words*1.3+3) and peak>500 and rms>50
    subprocess.run([args.lame,'--silent','--noreplaygain','-m','m','-b','48',str(wav),str(mp3)],check=True)
    subprocess.run([args.lame,'--silent','--decode',str(mp3),str(dec)],check=True);ds,dp,dr=stats(dec);assert abs(ds-secs)<.3 and dp>400 and dr>40
    b=mp3.read_bytes();assert 100<len(b)<=3145728;h=sha(b);(out/(h+'.mp3')).write_bytes(b)
    rec={'number':n,'difficulty':item['difficulty'],'story_sha256':sh,'audio_sha256':h,'seconds':round(secs,3),'bytes':len(b),'peak':round(peak,2),'rms':round(rms,2),'decoded_seconds':round(ds,3)}
   assert sha((out/(rec['audio_sha256']+'.mp3')).read_bytes())==rec['audio_sha256'];records.append(rec)
   opts=item['options'];rows.append(['bahasa-indonesia','sd_2',item['tingkat'],item['prompt']+'\n[SUARA:'+rec['audio_sha256']+']',*[opts[k] for k in 'ABCD'],item['key'],item['explanation'],'',item['difficulty']])
   manifest={'source_json_sha256':sha(src),'voice':'Piper id_ID-news_tts-medium','model_sha256':sha(args.model.read_bytes()),'length_scale':1.2,'codec':'MP3 mono 48 kbps','auditory_review':False,'records':records};manifestpath.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
   print(json.dumps({'number':n,'seconds':rec['seconds']}),flush=True)
 with(p/'draf-final.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.writer(f);w.writerow(headers);w.writerows(rows)
 assert len(rows)==100;print('COMPLETE 100 generated/decoded; ASR semantic review pending',flush=True)
if __name__=='__main__':main()
