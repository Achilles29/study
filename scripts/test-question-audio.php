<?php
// Database-free validation and rendering tests using a private temporary asset root.
$root = sys_get_temp_dir().'/study-question-audio-'.bin2hex(random_bytes(6));
mkdir($root.'/assets/question-audio', 0700, TRUE);
define('FCPATH', $root.'/');
function site_url($path='') { return 'https://example.invalid/sub/'.$path; }
define('BASEPATH', __DIR__);
class CI_Model {}
function study_grades() { return array('sd_1'=>array('id'=>3,'name'=>'Kelas 1')); }
require dirname(__DIR__).'/application/models/Bank_model.php';
class AudioTestBank extends Bank_model {
 public function __construct() {}
 public function subjects() { return array(array('id'=>2,'slug'=>'matematika','name'=>'Matematika')); }
}
$model=new AudioTestBank();
$n=0;
function check075($ok,$message){ global $n; if(!$ok) throw new RuntimeException($message); $n++; }
$audio_dir = FCPATH.'assets/question-audio/';
$fixture = __DIR__.'/fixtures/question-audio-test.mp3';
$digest = hash_file('sha256', $fixture);
$path = $audio_dir.$digest.'.mp3';
copy($fixture, $path);
$start = $n;
try {
 $row = array('mapel'=>'matematika','kelas'=>'sd_1','tingkat'=>'basic','kesulitan'=>'mudah','soal'=>'Pertanyaan?','a'=>'Satu','b'=>'Dua','c'=>'Tiga','d'=>'Empat','kunci'=>'B','bahasan'=>'Penjelasan.','gambar'=>'');
 $marker = '[SUARA:'.$digest.']';
 $row['soal'] = 'Siapa yang datang? '.$marker;
 $valid = $model->normalize_rows(array($row), 'owned', 'QA original');
 check075(count($valid)===1 && $valid[0]['prompt']===$row['soal'], 'Valid audio reference retained in prompt');
 check075(Question_media::audio_references($row['soal'])===array($digest), 'Audio reference parsed exactly');
 check075(Question_media::audio_range(NULL,100)===array(0,99,200),'Full response range');
 check075(Question_media::audio_range('bytes=5-14',100)===array(5,14,206),'Explicit byte range');
 check075(Question_media::audio_range('bytes=95-',100)===array(95,99,206),'Open-ended byte range');
 check075(Question_media::audio_range('bytes=-5',100)===array(95,99,206),'Suffix byte range');
 check075(Question_media::audio_range('bytes=90-500',100)===array(90,99,206),'Range end clipped');
 foreach(array('bytes=100-', 'bytes=9-3', 'bytes=-0', 'bytes=0-1,4-5', 'bytes=garbage', 'bytes=-') as $bad_range){
  check075(Question_media::audio_range($bad_range,100)===NULL,'Invalid or unsupported byte range rejected');
 }

 $html = Question_media::render('<script>x</script> '.$marker, array('enabled'=>FALSE), static function(){throw new RuntimeException('unexpected image');});
 check075(strpos($html, '&lt;script&gt;')!==FALSE && strpos($html, '<audio controls')!==FALSE && strpos($html, 'https://example.invalid/sub/soal/suara/'.$digest)!==FALSE, 'Audio rendered at safe same-origin path and HTML escaped');
 $mixed = Question_media::render($marker.' [GAMBAR:1]', array('enabled'=>TRUE, 'count'=>1), static function(){return '/image?a=1&b=2';});
 check075(strpos($mixed, '<audio controls')!==FALSE && strpos($mixed, 'src="/image?a=1&amp;b=2"')!==FALSE, 'Audio and existing image markers coexist');
 foreach(array('[SUARA:../../x]', '[SUARA:https://example.invalid/a.mp3]', '[SUARA:'.$digest, '[SUARA:'.strtoupper($digest).']', $marker.' '.$marker) as $bad){
  $x=$row;$x['soal']='Pertanyaan '.$bad;
  try { $model->normalize_rows(array($x),'owned','QA original'); throw new RuntimeException('accepted invalid audio'); }
  catch(RuntimeException $e){check075($e->getMessage()!=='accepted invalid audio', 'Malformed, remote, or multiple audio markers rejected');}
 }
 foreach(array('a','bahasan') as $field){
  $x=$row;$x[$field]='Teks '.$marker;
  try { $model->normalize_rows(array($x),'owned','QA original'); throw new RuntimeException('accepted misplaced audio'); }
  catch(RuntimeException $e){check075($e->getMessage()!=='accepted misplaced audio', 'Audio outside prompt rejected');}
 }
 $missing=str_repeat('0',64);$x=$row;$x['soal']='Pertanyaan [SUARA:'.$missing.']';
 try { $model->normalize_rows(array($x),'owned','QA original'); throw new RuntimeException('accepted missing audio'); }
 catch(RuntimeException $e){check075($e->getMessage()!=='accepted missing audio','Missing audio rejected');}
 $missing_html=Question_media::render($x['soal'],array('enabled'=>FALSE),static function(){});
 check075(strpos($missing_html,'Rekaman soal tidak tersedia.')!==FALSE && strpos($missing_html,'<audio')===FALSE, 'Unavailable audio fails visibly');
 file_put_contents($path, 'corrupt');
 check075(Question_media::audio_file($digest)===NULL, 'Modified audio rejected by hash');
 copy($fixture,$path);
 $not_audio='ordinary text';$text_hash=hash('sha256',$not_audio);$text_path=$audio_dir.$text_hash.'.mp3';file_put_contents($text_path,$not_audio);
 check075(Question_media::audio_file($text_hash)===NULL,'Non-MP3 file rejected');
 unlink($text_path);
 unlink($path);symlink($fixture,$path);
 check075(Question_media::audio_file($digest)===NULL,'Symlinked audio rejected');
 echo 'PASS '.($n-$start)." additional question audio validation/rendering checks.\n";
} finally {
 if(is_link($path)||is_file($path)) unlink($path);
 rmdir($audio_dir);rmdir(FCPATH.'assets');rmdir($root);
}
