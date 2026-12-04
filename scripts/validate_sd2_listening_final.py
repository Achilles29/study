#!/usr/bin/env python3
"""Validate final Grade 2 listening associations, signal evidence and recognizer hashes."""
from pathlib import Path
from collections import Counter
import csv,json,hashlib,re,argparse,subprocess,tempfile,os,pwd
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/01-menyimak-cerita-dan-menemukan-tokoh'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--stage',action='store_true');a=ap.parse_args()
 data=json.loads((p/'teks-final.json').read_text());rv=json.loads((p/'review-teks-final.json').read_text());m=json.loads((p/'audio-final-manifest.json').read_text());small=json.loads((p/'transkripsi-final.json').read_text())['records'];medium=json.loads((p/'transkripsi-pemeriksaan-medium.json').read_text())['records'];rows=list(csv.DictReader((p/'draf-final.csv').open(encoding='utf-8-sig',newline='')))
 assert sha((p/'teks-final.json').read_bytes())==rv['sha256_json']==m['source_json_sha256'];assert rv['audio_text_revision']['reread_completed'];assert len(data['items'])==len(m['records'])==len(small)==len(rows)==100;assert len(medium)==28
 sr={r['number']:r for r in small};mr={r['number']:r for r in medium};files=[]
 for n,(item,record,row) in enumerate(zip(data['items'],m['records'],rows),1):
  assert n==item['number']==record['number'];assert sha(item['story'].encode())==item['story_sha256']==record['story_sha256'];h=record['audio_sha256'];assert re.fullmatch('[a-f0-9]{64}',h)
  f=p/'rekaman-final'/(h+'.mp3');b=f.read_bytes();assert not f.is_symlink() and sha(b)==h and len(b)==record['bytes'] and 100<len(b)<=3145728
  assert max(.5,len(item['story'].split())*.15)<record['seconds']<min(120,len(item['story'].split())*1.3+3) and record['peak']>500 and record['rms']>50 and abs(record['decoded_seconds']-record['seconds'])<.3
  assert row['soal']==item['prompt']+'\n[SUARA:'+h+']';assert item['story'] not in row['soal'];assert row['mapel']=='bahasa-indonesia'and row['kelas']=='sd_2'and row['kesulitan']==item['difficulty']and row['tingkat']==item['tingkat'];assert row['gambar']=='';assert row['bahasan']==item['explanation']and row['kunci']==item['key'];assert all(row[k.lower()]==v for k,v in item['options'].items())
  assert sr[n]['story_sha256']==record['story_sha256']and sr[n]['audio_sha256']==h and sr[n]['transcript'].strip()
  if n in mr:assert mr[n]['story_sha256']==record['story_sha256']and mr[n]['audio_sha256']==h and mr[n]['transcript'].strip()
  files.append(f)
 assert Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40};assert Counter(r['kunci']for r in rows)==dict.fromkeys('ABCD',25);assert len(set(r['audio_sha256']for r in m['records']))==100
 if a.stage:
  qc=json.loads((p/'review-audio-final.json').read_text());assert qc['semantic_transcript_review_completed']and qc['sha256_audio_manifest']==sha((p/'audio-final-manifest.json').read_bytes())and qc['sha256_transcripts_small']==sha((p/'transkripsi-final.json').read_bytes())and qc['sha256_transcripts_medium']==sha((p/'transkripsi-pemeriksaan-medium.json').read_bytes())
  target=ROOT/'assets/question-audio';target.mkdir(exist_ok=True);assert not target.is_symlink()and target.resolve().parent==ROOT/'assets';account=pwd.getpwnam('www');os.chown(target,account.pw_uid,account.pw_gid);os.chmod(target,0o755)
  for src in files:
   dst=target/src.name
   if dst.exists():assert not dst.is_symlink()and sha(dst.read_bytes())==src.stem
   else:
    temp=target/('.g2-'+src.name+'.tmp');assert not temp.exists();temp.write_bytes(src.read_bytes());os.chown(temp,account.pw_uid,account.pw_gid);os.chmod(temp,0o644);os.replace(temp,dst)
 # Native production parser plus player markup against exact staged/temp assets.
 with tempfile.TemporaryDirectory(prefix='g2-audio-native-') as td:
  d=Path(td);assets=d/'assets/question-audio';assets.mkdir(parents=True)
  for src in files:os.link(src,assets/src.name)
  php=d/'check.php';php.write_text("""<?php
define('BASEPATH',__DIR__);define('FCPATH',$argv[1].'/');require '/www/wwwroot/study/application/libraries/Question_media.php';
$m=json_decode(file_get_contents($argv[2]),true,512,JSON_THROW_ON_ERROR);$count=0;
foreach($m['records']as$r){$h=$r['audio_sha256'];if(!Question_media::audio_file($h))throw new RuntimeException('Invalid media');$html=Question_media::render('Pertanyaan [SUARA:'.$h.']',array('enabled'=>false),static function(){return '';});if(substr_count($html,'<audio ')!==1||strpos($html,'/soal/suara/'.$h)===false||strpos($html,'tidak tersedia')!==false)throw new RuntimeException('Player mismatch');$count++;}echo json_encode(array('native_files'=>$count,'native_players'=>$count)),PHP_EOL;
""")
  parsed=json.loads(subprocess.run(['php',str(php),td,str(p/'audio-final-manifest.json')],check=True,capture_output=True,text=True).stdout)
 report={'status':'passed','items':100,'mp3_files':100,'small_recognition_records':100,'medium_recognition_records':28,'native_files':parsed['native_files'],'native_players':parsed['native_players'],'source_json_sha256':rv['sha256_json'],'audio_manifest_sha256':sha((p/'audio-final-manifest.json').read_bytes()),'staged':a.stage,'auditory_review':False};(p/'audit-audio-final.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False))
if __name__=='__main__':main()
