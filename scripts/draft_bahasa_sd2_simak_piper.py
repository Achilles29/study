#!/usr/bin/env python3
"""Generate review-only Indonesian listening drafts from a local Piper voice.

Input: the three human-readable drafts. Output: MP3 files in --stage and a
review-only CSV/manifest in the topic directory. Never writes to the database.
"""
import argparse, csv, hashlib, json, random, re, subprocess, tempfile, wave
from pathlib import Path
import numpy as np
from piper import PiperVoice, SynthesisConfig

ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/01-menyimak-cerita-dan-menemukan-tokoh'
PATTERN=re.compile(r'^([0-9]+)\. \*\*Naskah:\*\* (.*?) \*\*Pertanyaan:\*\* (.*?) \*\*Pilihan:\*\* A\. (.*?); B\. (.*?); C\. (.*?); D\. (.*?) \*\*Kunci:\*\* ([ABCD])\. \*\*Pembahasan:\*\* (.*)$')
HEADERS=['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan']

def stats(path):
 with wave.open(str(path),'rb') as w:
  if (w.getnchannels(),w.getsampwidth(),w.getframerate()) != (1,2,22050):raise ValueError('unexpected wave format')
  a=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(np.float64)
  return len(a)/22050,float(np.max(np.abs(a))),float(np.sqrt(np.mean(a*a)))

def main():
 a=argparse.ArgumentParser();a.add_argument('--stage',type=Path,required=True);a.add_argument('--model',type=Path,required=True);a.add_argument('--lame',required=True);args=a.parse_args()
 args.stage.mkdir(parents=True,exist_ok=True)
 voice=PiperVoice.load(args.model);cfg=SynthesisConfig(length_scale=1.2);rows=[];records=[]
 with tempfile.TemporaryDirectory(prefix='study-piper-') as d:
  d=Path(d);wav=d/'voice.wav';mp3=d/'voice.mp3';decoded=d/'decoded.wav'
  for level,count in [('mudah',30),('sedang',30),('sulit',40)]:
   lines=[x for x in (FOLDER/f'draf-{level}.md').read_text().splitlines() if re.match(r'^\d+\. ',x)]
   if len(lines)!=count:raise ValueError(f'{level}: {len(lines)}')
   for expected,line in enumerate(lines,1):
    m=PATTERN.fullmatch(line)
    if not m:raise ValueError(f'Could not parse {level} {expected}')
    number,story,question,a,b,c,dchoice,key,explanation=m.groups()
    if int(number)!=expected:raise ValueError('out of order')
    with wave.open(str(wav),'wb') as w:voice.synthesize_wav(story,w,cfg)
    seconds,peak,rms=stats(wav);words=len(story.split())
    if not max(.5,words*.15)<seconds<min(120,words*1.3+3) or peak<500 or rms<50:raise ValueError(f'Unexpected waveform {level} {expected}')
    subprocess.run([args.lame,'--silent','--noreplaygain','-m','m','-b','48',str(wav),str(mp3)],check=True)
    subprocess.run([args.lame,'--silent','--decode',str(mp3),str(decoded)],check=True)
    ds,dp,dr=stats(decoded)
    if abs(ds-seconds)>.3 or dp<400 or dr<40:raise ValueError(f'Unexpected decoded wave {level} {expected}')
    data=mp3.read_bytes()
    if not 100<len(data)<=3145728:raise ValueError('MP3 size')
    digest=hashlib.sha256(data).hexdigest();(args.stage/(digest+'.mp3')).write_bytes(data)
    options=[a,b,c,dchoice];correct=options['ABCD'.index(key)]
    if len({x.casefold().strip() for x in options})!=4:raise ValueError(f'Duplicate options {level} {expected}')
    random.Random(20261116+len(rows)).shuffle(options)
    rows.append(['bahasa-indonesia','sd_2','advanced' if level=='sulit' else 'basic',question+'\n[SUARA:'+digest+']',*options,'ABCD'[options.index(correct)],explanation,'',level])
    records.append({'level':level,'number':expected,'story_sha256':hashlib.sha256(story.encode('utf-8')).hexdigest(),'audio_sha256':digest,'seconds':round(seconds,3),'bytes':len(data)})
 with (FOLDER/'draf-piper.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(HEADERS);w.writerows(rows)
 (FOLDER/'audio-piper-manifest.json').write_text(json.dumps({'voice':'Piper id_ID-news_tts-medium','model_sha256':hashlib.sha256(args.model.read_bytes()).hexdigest(),'length_scale':1.2,'codec':'MP3 mono 48 kbps','records':records},ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({'rows':len(rows),'assets':len(set(x['audio_sha256'] for x in records)),'seconds':round(sum(x['seconds'] for x in records),1),'stage':str(args.stage)}))
if __name__=='__main__':main()
