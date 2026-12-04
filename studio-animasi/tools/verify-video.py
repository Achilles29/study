"""Verify a real exported pilot with FFprobe and decode it with FFmpeg."""
import argparse, hashlib, json, re, subprocess, math
from fractions import Fraction
from pathlib import Path

p=argparse.ArgumentParser();p.add_argument('video',type=Path);a=p.parse_args()
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(a.video)]))
video=next(s for s in info['streams'] if s['codec_type']=='video')
audio=next(s for s in info['streams'] if s['codec_type']=='audio')
assert video['codec_name']=='h264',video['codec_name']
assert audio['codec_name']=='aac',audio['codec_name']
assert Fraction(video['avg_frame_rate'])==30
episode=json.loads((Path(__file__).resolve().parents[1]/'episodes/diskon.json').read_text())
expected_frames=math.ceil(episode['duration']*30)
assert int(video['nb_read_frames'])==expected_frames,video.get('nb_read_frames')
assert abs(float(info['format']['duration'])-expected_frames/30)<.15
assert video['width']%2==0 and video['height']%2==0
subprocess.run(['ffmpeg','-v','error','-i',str(a.video),'-f','null','-'],check=True)
volume=subprocess.run(['ffmpeg','-hide_banner','-i',str(a.video),'-vn','-af','volumedetect','-f','null','-'],capture_output=True,text=True,check=True).stderr
mean=float(re.search(r'mean_volume: ([-.\d]+)',volume).group(1));peak=float(re.search(r'max_volume: ([-.\d]+)',volume).group(1))
assert mean>-45,mean
result={'file':a.video.name,'sha256':hashlib.sha256(a.video.read_bytes()).hexdigest(),'bytes':a.video.stat().st_size,'width':video['width'],'height':video['height'],'fps':30,'frames':expected_frames,'duration':float(info['format']['duration']),'video_codec':video['codec_name'],'audio_codec':audio['codec_name'],'sample_rate':audio['sample_rate'],'channels':audio['channels'],'mean_volume_db':mean,'max_volume_db':peak,'full_decode':'passed'}
(a.video.parent/'video-verification.json').write_text(json.dumps(result,indent=2)+'\n')
for t in [round(s['start']+2) for s in episode['shots']]:
 subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(a.video),'-frames:v','1',str(a.video.parent/f'video-frame-{t:02d}.png')],check=True)
print(json.dumps(result))
