#!/usr/bin/env python3
"""Build staged recordings and a review-only CSV from the Indonesian listening drafts.

Requires local espeak-ng with the Indonesian voice and LAME; no network service is
used. The generated MP3 assets remain in the chosen staging directory until a
separate review and explicit publication step. This script never writes to the DB.
"""
import argparse
import csv
import hashlib
import json
import math
import random
import re
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT/'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/01-menyimak-cerita-dan-menemukan-tokoh'
PATTERN = re.compile(r'^([0-9]+)\. \*\*Naskah:\*\* (.*?) \*\*Pertanyaan:\*\* (.*?) \*\*Pilihan:\*\* A\. (.*?); B\. (.*?); C\. (.*?); D\. (.*?) \*\*Kunci:\*\* ([ABCD])\. \*\*Pembahasan:\*\* (.*)$')
HEADERS = ['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan']

def wave_stats(path):
    with wave.open(str(path), 'rb') as w:
        if w.getnchannels()!=1 or w.getsampwidth()!=2 or w.getframerate()!=22050:
            raise ValueError(f'Unexpected recording format: {path}')
        samples=np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').astype(np.float64)
        return len(samples)/w.getframerate(), float(np.max(np.abs(samples))), float(math.sqrt(np.mean(samples*samples)))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--stage',type=Path,required=True)
    ap.add_argument('--espeak',default='espeak-ng')
    ap.add_argument('--lame',default='lame')
    args=ap.parse_args()
    args.stage.mkdir(parents=True,exist_ok=True)
    rows=[]; manifest=[]
    with tempfile.TemporaryDirectory(prefix='study-narration-') as tmp:
        tmp=Path(tmp)
        for level,count in [('mudah',30),('sedang',30),('sulit',40)]:
            lines=[x for x in (FOLDER/f'draf-{level}.md').read_text().splitlines() if re.match(r'^\d+\. ',x)]
            if len(lines)!=count: raise ValueError(f'{level}: expected {count}, got {len(lines)}')
            for expected,line in enumerate(lines,1):
                m=PATTERN.fullmatch(line)
                if not m: raise ValueError(f'Unable to parse {level} question {expected}')
                number,story,question,a,b,c,d,key,explanation=m.groups()
                if int(number)!=expected: raise ValueError(f'Out-of-order {level} question {expected}')
                wav=tmp/'voice.wav'; mp3=tmp/'voice.mp3'; decoded=tmp/'decoded.wav'
                subprocess.run([args.espeak,'-v','id','-s','135','-b','1','-w',str(wav),'--stdin'],input=story.encode('utf-8'),check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
                seconds,peak,rms=wave_stats(wav)
                words=len(story.split())
                if not (max(.5, words*.15) < seconds < min(120, words*1.3+3)) or peak<500 or rms<50:
                    raise ValueError(f'Unexpected duration or silent audio in {level} {expected}: {seconds:.2f}s, peak {peak}, rms {rms:.1f}')
                subprocess.run([args.lame,'--silent','--noreplaygain','-m','m','-b','48',str(wav),str(mp3)],check=True,stderr=subprocess.PIPE)
                subprocess.run([args.lame,'--silent','--decode',str(mp3),str(decoded)],check=True,stderr=subprocess.PIPE)
                decoded_seconds,decoded_peak,decoded_rms=wave_stats(decoded)
                if abs(seconds-decoded_seconds)>.3 or decoded_peak<400 or decoded_rms<40:
                    raise ValueError(f'Invalid decoded MP3 in {level} {expected}')
                data=mp3.read_bytes()
                if not 100<len(data)<=3145728: raise ValueError('MP3 size outside supported bounds')
                digest=hashlib.sha256(data).hexdigest(); asset=args.stage/(digest+'.mp3')
                if asset.exists() and asset.read_bytes()!=data: raise ValueError(f'Hash collision: {asset}')
                if not asset.exists(): asset.write_bytes(data)
                choices=[a,b,c,d]; correct=choices['ABCD'.index(key)]
                if len(set(x.casefold().strip() for x in choices))!=4: raise ValueError(f'Duplicate options in {level} {expected}')
                random.Random(20261116+len(rows)).shuffle(choices)
                rows.append(['bahasa-indonesia','sd_2','advanced' if level=='sulit' else 'basic',question+'\n[SUARA:'+digest+']',*choices,'ABCD'[choices.index(correct)],explanation,'',level])
                manifest.append({'level':level,'number':expected,'story_sha256':hashlib.sha256(story.encode('utf-8')).hexdigest(),'audio_sha256':digest,'seconds':round(seconds,3),'bytes':len(data)})
    with (FOLDER/'draf.csv').open('w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f);out.writerow(HEADERS);out.writerows(rows)
    (FOLDER/'audio-manifest.json').write_text(json.dumps({'voice':'espeak-ng id','speed_wpm':135,'codec':'MP3 mono 48 kbps','records':manifest},ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'rows':len(rows),'assets':len(set(x['audio_sha256'] for x in manifest)),'seconds':round(sum(x['seconds'] for x in manifest),1),'stage':str(args.stage)},ensure_ascii=False))
if __name__=='__main__': main()
