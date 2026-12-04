<?php
// Read-only end-to-end parser + bank-validation regression. No DB or media writes.
if(PHP_SAPI!=='cli')exit(2);
define('BASEPATH',__DIR__);
class CI_Model {}
function study_grades(){return array('sd_1'=>array('id'=>3,'name'=>'Kelas 1'));}
require dirname(__DIR__,2).'/application/libraries/Question_pdf.php';
require dirname(__DIR__,2).'/application/libraries/Question_import.php';
require dirname(__DIR__,2).'/application/models/Bank_model.php';
class PdfValidationBank extends Bank_model {
 public function __construct(){}
 public function subjects(){return array(array('id'=>1,'slug'=>'matematika'),array('id'=>2,'slug'=>'bahasa-inggris'),array('id'=>3,'slug'=>'pendidikan-pancasila'),array('id'=>4,'slug'=>'sains'));}
}
class PdfValidationLoader {public function library($name){if($name!=='question_pdf')throw new RuntimeException('Unexpected library');}}
$fake_ci=(object)array('load'=>new PdfValidationLoader(),'question_pdf'=>new Question_pdf());
function &get_instance(){global $fake_ci;return $fake_ci;}
$parser=new Question_import();$bank=new PdfValidationBank();
foreach(array('MTK'=>'matematika','Inggris'=>'bahasa-inggris','Sains'=>'sains','Pendidikan Pancasila Kelas 2 - Bab 2 - Soal dan Pembahasan - Project Pintar'=>'pendidikan-pancasila') as $name=>$subject){
 $pancasila=$subject==='pendidikan-pancasila';$expected=$pancasila?40:32;
 $analysis=$parser->analyze(dirname(__DIR__,2).'/docs/source/'.$name.'.pdf','pdf',array('mapel'=>$subject,'kelas'=>'sd_1','tingkat'=>'basic','kesulitan'=>''));$images=array();
 foreach($analysis['images'] as $filename=>$encoded){$bytes=base64_decode($encoded,TRUE);$size=getimagesizefromstring($bytes);if(!$size||$size['mime']!=='image/png')throw new RuntimeException('Invalid generated illustration');$images[$filename]=array('storage_key'=>'validation-only.png','sha256'=>hash('sha256',$bytes),'width'=>$size[0],'height'=>$size[1],'mime_type'=>'image/png','original_name'=>$filename);}
 unset($analysis['images']);$result=$bank->inspect_import($analysis,'owned','Read-only validation of owner-supplied PDF',$images);
 if(!$result['ready']||$result['ready_count']!==$expected)throw new RuntimeException(json_encode(array('errors'=>$result['errors'],'items'=>array_column($result['items'],'errors'))));
 $essays=array_filter($result['questions'],static function($q){return $q['question_type']==='essay';});
 if(count($essays)!==($pancasila?20:2)||count($images)!==($pancasila?19:($name==='Sains'?3:5)))throw new RuntimeException('Question or illustration count differs');
 if($pancasila){foreach($result['questions'] as $q){if($q['explanation']===''||($q['question_type']==='single_choice'&&count($q['options'])!==3))throw new RuntimeException('Missing explanation or incorrect option count');}}
 echo 'PASS '.$name.'.pdf: '.$expected.' rows ready, '.count($essays).' essays, '.count($images).' PNG illustrations, all keys valid.'.PHP_EOL;
}
