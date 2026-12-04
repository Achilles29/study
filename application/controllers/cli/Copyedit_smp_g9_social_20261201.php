<?php
defined('BASEPATH') OR exit('No direct script access allowed');
/** One digest-bound copyedit through the bank's versioned edit path. */
class Copyedit_smp_g9_social_20261201 extends CI_Controller
{
 public function index()
 {
  if(PHP_SAPI!=='cli'||getenv('STUDY_COPYEDIT_G9_SOCIAL')!=='1'){show_404();exit(1);}
  $base=FCPATH.'scripts/smp_g9_social_20261201/';$planfile=$base.'COPYEDIT-PLAN.json';
  if(getenv('STUDY_COPYEDIT_G9_SHA')!==hash_file('sha256',$planfile))throw new RuntimeException('Copyedit digest mismatch');
  if(is_file($base.'COPYEDIT-RECEIPT.json'))throw new RuntimeException('Completed copyedit is frozen');
  $plan=json_decode(file_get_contents($planfile),TRUE,512,JSON_THROW_ON_ERROR);
  $oldfolder=FCPATH.$plan['original_folder'];$csv=$oldfolder.'/impor.csv';
  if(hash_file('sha256',$csv)!==$plan['old_csv_sha256'])throw new RuntimeException('Original CSV changed');
  $fh=fopen($csv,'rb');$header=fgetcsv($fh,0,',','"','');$header[0]=preg_replace('/\A\xEF\xBB\xBF/','',$header[0]);$rows=array();
  while(($values=fgetcsv($fh,0,',','"',''))!==FALSE)$rows[]=array_combine($header,$values);fclose($fh);
  if(count($rows)!==100)throw new RuntimeException('Wrong row count');
  $row=$rows[$plan['number']-1];$key=strtolower($row['kunci']);
  if($row[$key]!==$plan['old_answer']||$row['gambar']!=='')throw new RuntimeException('Copyedit source mismatch');
  $this->load->database();$this->db->db_debug=FALSE;if($this->db->database!=='db_study')throw new RuntimeException('Wrong target');
  $admin=$this->db->query("SELECT u.* FROM st_users u JOIN st_user_roles ur ON ur.user_id=u.id JOIN st_roles r ON r.id=ur.role_id WHERE u.id=1 AND u.status='active' AND r.role_code='system_admin'")->row_array();if(!$admin)throw new RuntimeException('Administrator unavailable');$admin['auth_stamp']=study_credential_stamp($admin);
  $this->load->model('Bank_model');$old=$this->Bank_model->get($plan['question_id']);
  if(!$old||$old['status']!=='published'||(int)$old['content_version']!==$plan['content_version']||$old['fingerprint']!==$plan['old_fingerprint'])throw new RuntimeException('Question version changed');
  $expected=$this->Bank_model->normalize_rows(array($row),$old['rights_status'],$old['source_note'],array())[0];
  if($expected['prompt']!==$old['prompt']||$expected['explanation']!==$old['explanation']||$expected['fingerprint']!==$old['fingerprint'])throw new RuntimeException('Original content mismatch');
  foreach($old['options']as $i=>$option)if($option['option_text']!==$expected['options'][$i]||(int)$option['is_correct']!==($i===$expected['correct']?1:0))throw new RuntimeException('Original options mismatch');
  $row[$key]=$plan['new_answer'];$q=$this->Bank_model->normalize_rows(array($row),$old['rights_status'],$old['source_note'],array())[0];
  file_put_contents('/root/backups/smp-g9-social-20261201/copyedit-before.json',json_encode($old,JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR));
  $result=$this->Bank_model->save($admin,(string)$old['id'],(string)$old['content_version'],$q,'published');if(!($result['ok']??FALSE))throw new RuntimeException('Native versioned copyedit failed');
  $after=$this->Bank_model->get($old['id']);
  if((int)$after['content_version']!==(int)$old['content_version']+1||$after['prompt']!==$old['prompt']||$after['explanation']!==$old['explanation']||$after['scopes']!==$old['scopes']||$after['fingerprint']!==$q['fingerprint'])throw new RuntimeException('Copyedit readback mismatch');
  foreach($old['options']as $i=>$option)if($after['options'][$i]['id']!==$option['id']||$after['options'][$i]['is_correct']!==$option['is_correct']||$after['options'][$i]['option_text']!==$q['options'][$i])throw new RuntimeException('Copyedit option IDs or key changed');
  $receipt=array('status'=>'complete','plan_sha256'=>hash_file('sha256',$planfile),'question_id'=>(int)$old['id'],'number'=>$plan['number'],'old_version'=>(int)$old['content_version'],'new_version'=>(int)$after['content_version'],'old_fingerprint'=>$old['fingerprint'],'new_fingerprint'=>$after['fingerprint'],'option_ids_and_key_preserved'=>TRUE,'prompt_and_explanation_preserved'=>TRUE,'source_note_preserved'=>$after['source_note']===$old['source_note'],'scopes_preserved'=>TRUE);
  file_put_contents($base.'COPYEDIT-RECEIPT.json',json_encode($receipt,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);echo json_encode($receipt),PHP_EOL;
 }
}
