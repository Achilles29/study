"""Produce local casting auditions and a hook-led pilot on a working copy.

Uses the already approved Edge provider. The cast file owns unique voice IDs;
spoken text owns phrasing; no forced punctuation deletion or silence trimming.
"""
import argparse,asyncio,json
from pathlib import Path
from voice_pipeline import ROOT,CACHE,ASSETS,voice,mix,execute

DOCS=ROOT.parent/'docs/studio-animasi/revision-5'
CAST=json.loads((ROOT/'voices/cast.json').read_text())['cast']
LINES=[
 ('hook','bima','nara','Diskon lima puluh persen terus dua puluh persen. Kamu bakal bayar berapa?','mengajak penonton menebak sebelum cerita','penasaran',.08,.45),
 ('shot-1','bima','nara','Aku yakin diskonnya jadi tujuh puluh persen.','terlalu yakin dengan tebakan','yakin',.10,.3),
 ('shot-2','nara','bima','Coba pikir dulu. Dua puluh persennya dari harga yang mana?','mengajak memeriksa dasar perhitungan','penasaran',.10,.42),
 ('shot-3','pijar','bima','Kita coba pakai harga seratus ribu rupiah.','mengajak mencoba contoh konkret','hangat',.12,.55),
 ('shot-4','bima','nara','Diskon separuh berarti tinggal lima puluh ribu. Terus?','memahami potongan pertama lalu bertanya','penasaran',.10,.36),
 ('shot-5','nara','bima','Dua puluh persen dari lima puluh ribu itu sepuluh ribu.','menunjukkan dasar potongan kedua','jelas',.12,.6),
 ('shot-6','bima','nara','Oh jadi bayarnya empat puluh ribu!','menemukan harga yang dibayar','paham',.12,.95),
 ('shot-7','pijar','bima','Betul! Hematnya enam puluh ribu. Berarti enam puluh persen.','menghubungkan penghematan dengan persentase','hangat',.12,.55),
 ('shot-8','bima','nara','Hampir aja aku menjumlahkan dua diskonnya.','mengakui kekeliruan','lega',.12,.4),
 ('shot-9','nara','bima','Sudah paham? Yuk coba soal lain di Project Pintar.','mengajak mencoba sendiri','ramah',.12,.6),
]

async def profiles():
 out={};manifest=[];lines=[];cursor=0
 for actor,c in CAST.items():
  draft=dict(speaker=actor,voiceId=c['voiceId'],rate=c['rate'],subtitle=c['sampleText'],spokenText=c['sampleText'],pause={'before':.08,'after':.35})
  line,record=await voice(draft,'profile-'+actor)
  line.update(id='voice-'+actor,start=0,text=c['sampleText'],purpose=c['character'])
  out[actor]={'voiceId':c['voiceId'],'character':c['character'],'sample':line}
  record['actor']=actor;manifest.append(record)
  lines.append(line)
 (DOCS/'voice-cast.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 (DOCS/'cast-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 mix(lines,ASSETS/'cast-v5-seven-voices.wav')

async def episode():
 base=json.loads((ROOT/'episodes/diskon.json').read_text())
 base.update(revision=5,shots=[],voiceCast=json.loads((DOCS/'voice-cast.json').read_text()),voice='Tujuh voice ID berbeda pada layanan Edge yang sama; hook Bima dan frasa percakapan tanpa koma buatan.',voiceSelection={'take':'B-refined','source':'User asked for distinct character voices, a hook and smoother comma phrasing.','pitchChanged':False,'interiorSilenceCuts':0})
 records=[];cursor=0
 for id,speaker,listener,text,purpose,emotion,before,after in LINES:
  c=CAST[speaker]
  draft=dict(id=id,speaker=speaker,listener=listener,text=text,subtitle=text,spokenText=text.replace('Project Pintar','Projek Pintar'),voiceId=c['voiceId'],rate=c['rate'],purpose=purpose,direction={'intent':purpose,'emotion':emotion,'intensity':.7,'phrasing':'Kalimat utuh; titik memisahkan gagasan. Tidak menyisipkan jeda setelah kata pembuka.','relation':'Hook langsung ke penonton' if id=='hook' else 'Menanggapi ucapan sebelumnya'},pause={'before':before,'after':after})
  line,record=await voice(draft,id);line['start']=round(cursor,3);cursor+=line['duration'];base['shots'].append(line);record.update(shot=id,actor=speaker);records.append(record)
 base.pop('reviewAudio',None)
 base['duration']=round(cursor,3)
 base['music']='assets/audio/rumah-pintar-score-conversation-v5.wav'
 execute(['ffmpeg','-loglevel','error','-y','-stream_loop','-1','-i',str(ASSETS/'rumah-pintar-score.wav'),'-t',str(base['duration']),'-af',f'volume=0.45,afade=t=in:d=1,afade=t=out:st={max(0,base["duration"]-2)}:d=2','-ar','48000','-ac','2',str(ROOT/base['music'])])
 (DOCS/'diskon-staged.json').write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n')
 (DOCS/'voice-manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
 mix(base['shots'],ASSETS/'dialogue-v5-full-review.wav')
 print(json.dumps({'duration':base['duration'],'shots':len(base['shots']),'uniqueCastVoices':len(set(x['voiceId'] for x in CAST.values()))}),flush=True)

async def main():
 parser=argparse.ArgumentParser();parser.add_argument('--profiles',action='store_true');parser.add_argument('--episode',action='store_true');args=parser.parse_args()
 if not(args.profiles or args.episode):parser.error('Choose --profiles and/or --episode')
 assert len(CAST)==7 and len({c['voiceId'] for c in CAST.values()})==7,'Each character needs its own voice ID.'
 DOCS.mkdir(parents=True,exist_ok=True);ASSETS.mkdir(parents=True,exist_ok=True);CACHE.mkdir(parents=True,exist_ok=True)
 if args.profiles:await profiles()
 if args.episode:await episode()

if __name__=='__main__':asyncio.run(main())
