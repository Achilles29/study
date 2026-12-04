<?php
/** Isolated native media-pipeline test. No framework boot, database, or production media writes. */
if (PHP_SAPI !== 'cli') exit(2);
define('BASEPATH', dirname(__DIR__).'/system/'); define('FCPATH', dirname(__DIR__).'/'); define('ENVIRONMENT','development');
class CI_Controller {} class CI_Model {}
function study_grades() { return array('sd_3'=>array('id'=>3)); }
require FCPATH.'application/libraries/Lesson_image_store.php';
require FCPATH.'application/models/Bank_model.php';
require FCPATH.'application/controllers/cli/Import_grade3_material.php';
function ensure($condition,$message) { if (!$condition) throw new RuntimeException($message); }
function rejects($callback) { try {$callback();} catch (RuntimeException $e) { return; } throw new RuntimeException('Expected rejection.'); }
$base=sys_get_temp_dir().'/grade3-media-'.bin2hex(random_bytes(8)); mkdir($base,0700); mkdir($base.'/private',0700);mkdir($base.'/material',0700);mkdir($base.'/material/gambar',0700);
$old=getenv('STUDY_MEDIA_ROOT'); putenv('STUDY_MEDIA_ROOT='.$base.'/private');
try {
 $image=imagecreatetruecolor(32,24);imagefilledrectangle($image,0,0,31,23,imagecolorallocate($image,200,240,255));imagepng($image,$base.'/material/gambar/diagram.png');imagedestroy($image);
 $store=(new ReflectionClass('Lesson_image_store'))->newInstanceWithoutConstructor();$prop=new ReflectionProperty('Lesson_image_store','root');$prop->setValue($store,$base.'/private');
 $controller=new Import_grade3_material();$controller->lesson_image_store=$store;
 $method=new ReflectionMethod($controller,'stage_images');
 $row=array('mapel'=>'bahasa-inggris','kelas'=>'sd_3','tingkat'=>'basic','kesulitan'=>'mudah','soal'=>'Where is the box? [GAMBAR: diagram.png]','a'=>'under the table','b'=>'on the table','c'=>'near the door','d'=>'behind the chair','kunci'=>'A','bahasan'=>'The picture places the box under the table.','gambar'=>'diagram.png');
 $review=array('sha256_images'=>array('diagram.png'=>hash_file('sha256',$base.'/material/gambar/diagram.png')));
 $stage=fn($r,$manifest)=>$method->invoke($controller,$r,$manifest,$base.'/material');
 $images=$stage(array($row),$review);ensure(count($images)===1,'One reviewed image required.');$metadata=$images['diagram.png'];ensure($store->read($metadata)!==FALSE,'Stored image readback.');
 $bank=(new ReflectionClass('Bank_model'))->newInstanceWithoutConstructor();$questions=$bank->normalize_rows(array($row),'owned','Karya asli Project Pintar',$images,array('bahasa-inggris'=>array('id'=>1)));
 ensure($questions[0]['prompt']==='Where is the box? [GAMBAR:1]','Inline marker compilation.');ensure(Question_media::layout($questions[0]['image'],$questions[0]['prompt'],$questions[0]['options'])['gallery']===array(),'No duplicate gallery.');
 $variant=$row;$variant['soal']='Choose the matching image.';$variant['a']='[GAMBAR: diagram.png]';$options=$bank->normalize_rows(array($variant),'owned','Karya asli Project Pintar',$images,array('bahasa-inggris'=>array('id'=>1)));ensure($options[0]['options'][0]==='[GAMBAR:1]','Option marker compilation.');
 $broken=$review;$broken['sha256_images']['diagram.png']=str_repeat('0',64);rejects(fn()=>$stage(array($row),$broken));
 $traversal=$row;$traversal['gambar']='../diagram.png';$traversal['soal']='Unsafe image reference';rejects(fn()=>$stage(array($traversal),array('sha256_images'=>array('../diagram.png'=>$review['sha256_images']['diagram.png']))));
 $bad=$row;$bad['bahasan']='Not supported: [GAMBAR: diagram.png]';rejects(fn()=>$bank->normalize_rows(array($bad),'owned','Karya asli Project Pintar',$images,array('bahasa-inggris'=>array('id'=>1))));
 ensure($store->remove($metadata['storage_key']),'Remove private staging copy.');ensure(count(glob($base.'/private/*'))===0,'Staging cleanup.');
 $second=$row;$second['gambar']='diagram.png | missing.png';$manifest=$review;$manifest['sha256_images']['missing.png']=str_repeat('a',64);rejects(fn()=>$stage(array($second),$manifest));ensure(count(glob($base.'/private/*'))===0,'Cleanup after partial staging failure.');
 echo "PASS: prompt/option markers, checksums, traversal rejection, private readback, cleanup; no database writes.\n";
} finally {
 foreach(glob($base.'/private/*')?:array() as $file)unlink($file);
 foreach(glob($base.'/material/gambar/*')?:array() as $file)unlink($file);
 rmdir($base.'/private');rmdir($base.'/material/gambar');rmdir($base.'/material');rmdir($base);
 $old===FALSE?putenv('STUDY_MEDIA_ROOT'):putenv('STUDY_MEDIA_ROOT='.$old);
}
