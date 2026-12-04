"""Create this studio's reusable dialogue and original score locally. No API calls.

Usage: /path/to/piper/python tools/generate_audio.py --model /path/id_ID-news_tts-medium.onnx
Voice model is external; do not copy the model into the public web directory.
"""
import argparse, json, math, subprocess, tempfile, wave
from pathlib import Path
import numpy as np
from piper import PiperVoice, SynthesisConfig

ROOT=Path(__file__).resolve().parents[1]
LINES=[
 ('bima','Diskon lima puluh persen, tambah dua puluh persen. Jadi tujuh puluh persen?', 'Diskon 50% + 20% = 70%?', 'think','close',0),
 ('nara','Tunggu. Potongan kedua dihitung dari harga yang mana?', 'Potongan kedua, dari harga yang mana?', 'think','close',0),
 ('pijar','Yuk, kita lihat dengan seratus keping. Anggap harganya seratus ribu rupiah.', 'Mulai dari Rp100.000', 'wave','wide',100),
 ('cipta','Diskon lima puluh persen. Separuhnya diambil. Tinggal lima puluh ribu!', '50% × Rp100.000 = Rp50.000', 'point','wide',50),
 ('tegar','Sekarang, dua puluh persen dari lima puluh ribu. Yaitu sepuluh ribu.', '20% × Rp50.000 = Rp10.000', 'point','wide',50),
 ('rukun','Kita kurangi lagi sepuluh ribu. Jadi, cukup bayar empat puluh ribu!', 'Rp50.000 − Rp10.000 = Rp40.000', 'celebrate','wide',40),
 ('waskita','Total potongannya enam puluh ribu. Artinya, diskon enam puluh persen!', 'Total diskon = 60%', 'point','close',0),
 ('bima','Oh, paham! Kalau urutan diskonnya dibalik, hasilnya sama atau beda?', 'Kalau urutannya dibalik, sama atau beda?', 'celebrate','close',0),
 ('nara','Coba jawab! Belajar, coba, pahami. Di Project Pintar.', 'Lanjutkan rasa ingin tahumu.', 'wave','wide',0),
]

def main():
 p=argparse.ArgumentParser();p.add_argument('--model',required=True);args=p.parse_args()
 out=ROOT/'assets/audio';out.mkdir(parents=True,exist_ok=True)
 voice=PiperVoice.load(args.model);shots=[];cursor=0
 pitch={'bima':1.08,'nara':1.16,'pijar':1.2,'cipta':1.12,'tegar':.96,'rukun':1.02,'waskita':.93}
 with tempfile.TemporaryDirectory(prefix='pintar-studio-voice-') as d:
  for i,(speaker,text,caption,gesture,camera,demo) in enumerate(LINES):
   wav=Path(d)/'raw.wav';final=out/f'{i+1:02d}-{speaker}.wav'
   with wave.open(str(wav),'wb') as w:voice.synthesize_wav(text,w,SynthesisConfig(length_scale=1.02,noise_scale=.58))
   shift=pitch[speaker]
   subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(wav),'-af',f'asetrate=22050*{shift},aresample=24000,atempo={1/shift},afade=t=in:d=0.025,loudnorm=I=-19:TP=-2:LRA=7','-ar','24000','-ac','1',str(final)],check=True)
   with wave.open(str(final),'rb') as w:seconds=w.getnframes()/w.getframerate()
   duration=round(seconds+1.0,3)
   shots.append(dict(id=f'shot-{i+1}',speaker=speaker,text=text,caption=caption,gesture=gesture,camera=camera,demo=demo,start=round(cursor,3),duration=duration,audio=f'assets/audio/{final.name}',voiceDuration=round(seconds,3)))
   cursor+=duration
 # An original, restrained pentatonic music-box score. No stock recordings.
 sr=24000;n=int((cursor+.2)*sr);mix=np.zeros(n,dtype=np.float64)
 notes=[60,64,67,72,69,67,64,62,60,67,69,72,76,72,67,64]
 for k,t in enumerate(np.arange(.3,cursor,0.85)):
  freq=440*2**((notes[k%len(notes)]-69)/12);tt=np.arange(int(sr*2.3))/sr
  tone=(np.sin(2*np.pi*freq*tt)+.25*np.sin(2*np.pi*freq*2*tt)+.10*np.sin(2*np.pi*freq*3*tt))*np.exp(-tt*2.5)*np.minimum(tt/.015,1)
  at=int(t*sr);ln=min(len(tone),n-at);mix[at:at+ln]+=tone[:ln]*.065
 # Gentle low roots once every four beats.
 for k,t in enumerate(np.arange(0,cursor,3.4)):
  freq=[130.81,174.61,164.81,146.83][k%4];tt=np.arange(sr*3)/sr
  tone=np.sin(2*np.pi*freq*tt)*np.sin(np.pi*np.minimum(tt/3,1))**2*.018
  at=int(t*sr);ln=min(len(tone),n-at);mix[at:at+ln]+=tone[:ln]
 fade=np.minimum(np.arange(n)/sr/1.5,1)*np.minimum((n-np.arange(n))/sr/2,1);mix*=fade
 with wave.open(str(out/'rumah-pintar-score.wav'),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
 episode={'version':1,'id':'diskon-beruntun','title':'Diskon kok tidak sama?','subtitle':'Satu harga. Dua diskon. Sebuah kejutan.','duration':round(cursor,3),'shots':shots,'music':'assets/audio/rumah-pintar-score.wav','voice':'Suara sintetis lokal Piper id_ID-news_tts-medium; variasi nada per karakter.','credit':'Musik asli dibuat secara prosedural untuk Studio Cerita Project Pintar.'}
 (ROOT/'episodes/diskon.json').write_text(json.dumps(episode,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({'shots':len(shots),'duration':episode['duration'],'audio_files':len(shots)+1}))
if __name__=='__main__':main()
