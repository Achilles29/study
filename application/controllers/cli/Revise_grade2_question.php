<?php
defined('BASEPATH') OR exit('No direct script access allowed');
/** One reviewed clarification, guarded to one published Grade 2 question and source version. */
class Revise_grade2_question extends CI_Controller
{
 public function index($mode='check')
 {
  if(PHP_SAPI!=='cli'||getenv('STUDY_REVISE_GRADE2_SINGLE')!=='1'||!in_array($mode,array('check','apply'),TRUE)){show_404();exit(1);}
  $folder=FCPATH.'docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sosial-olimpiade-ips/08-wawancara-dan-kesimpulan';
  $proposal_path='/tmp/g2-ips08-correction61.json';$proposal=json_decode(file_get_contents($proposal_path),TRUE,512,JSON_THROW_ON_ERROR);
  if(hash_file('sha256',$folder.'/impor.csv')!=='6d7dceacb81fdbf3772b9080d1b29cf98df2ca7afc4092e29a25421e2ccf26d9'||($proposal['question_number']??NULL)!==61||empty($proposal['manual_review']['complete_set_reread']))throw new RuntimeException('Reviewed source or proposal changed.');
  if($mode==='apply'&&!hash_equals(hash_file('sha256',$proposal_path),(string)getenv('STUDY_REVISE_PROPOSAL_SHA')))throw new RuntimeException('Proposal apply gate disabled.');
  $handle=fopen($folder.'/impor.csv','rb');$head=fgetcsv($handle);$head[0]=preg_replace('/\A\xEF\xBB\xBF/','',$head[0]);$rows=array();while(($values=fgetcsv($handle))!==FALSE)$rows[]=array_combine($head,$values);fclose($handle);
  if(count($rows)!==100||$rows[60]!==$proposal['old_row'])throw new RuntimeException('Unexpected source row.');
  foreach($rows[60]as$key=>$value){if(!in_array($key,array('soal','bahasan'),TRUE)&&$proposal['proposed_row'][$key]!==$value)throw new RuntimeException('Only prompt and explanation may change.');}
  $receipt=json_decode(file_get_contents($folder.'/import-receipt.json'),TRUE,512,JSON_THROW_ON_ERROR);$id=66362;if($receipt['question_ids'][60]!==$id)throw new RuntimeException('Unexpected question identity.');
  $this->load->database();$this->db->db_debug=FALSE;if($this->db->database!=='db_study')throw new RuntimeException('Wrong database target.');
  $this->load->model('Bank_model');$old=$this->Bank_model->get($id);
  if(!$old||$old['status']!=='published'||$old['fingerprint']!==$receipt['fingerprints'][60]||count($old['scopes'])!==1)throw new RuntimeException('Question version drift.');
  $admin=$this->db->query("SELECT u.* FROM st_users u JOIN st_user_roles ur ON ur.user_id=u.id JOIN st_roles r ON r.id=ur.role_id WHERE u.id=1 AND u.status='active' AND r.role_code='system_admin'")->row_array();if(!$admin)throw new RuntimeException('Administrator unavailable.');$admin['auth_stamp']=study_credential_stamp($admin);
  $images=array('08-tiga-jawaban.png'=>$old['image']);$q=$this->Bank_model->normalize_rows(array($proposal['proposed_row']),$old['rights_status'],$old['source_note'],$images)[0];
  if($q['image']!==$old['image']||$q['options']!==array_column($old['options'],'option_text')||$q['question_difficulty']!==$old['question_difficulty']||$q['correct']!==3||$q['difficulty']!==$old['scopes'][0]['difficulty']||(int)$q['subject_id']!==(int)$old['scopes'][0]['subject_id']||(int)$q['grade_id']!==(int)$old['scopes'][0]['grade_id'])throw new RuntimeException('Media, option, key or scope drift.');
  $out=array('status'=>'ready','question_id'=>$id,'number'=>61,'old_content_version'=>(int)$old['content_version'],'new_fingerprint'=>$q['fingerprint'],'new_prompt'=>$q['prompt'],'new_explanation'=>$q['explanation'],'media_options_key_scope_unchanged'=>TRUE);
  if($mode==='check'){echo json_encode($out,JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR),PHP_EOL;return;}
  $result=$this->Bank_model->save($admin,$id,(string)$old['content_version'],$q,'published');if(empty($result['ok']))throw new RuntimeException('Single-question revision rejected.');
  $actual=$this->Bank_model->get($id);if($actual['fingerprint']!==$q['fingerprint']||$actual['prompt']!==$q['prompt']||$actual['explanation']!==$q['explanation']||$actual['image']!==$old['image']||$actual['status']!=='published'||(int)$actual['content_version']!==(int)$old['content_version']+1||$actual['scopes']!==$old['scopes'])throw new RuntimeException('Single-question revision readback mismatch.');
  foreach($actual['options']as$i=>$option){if($option['id']!==$old['options'][$i]['id']||$option['option_text']!==$q['options'][$i]||(int)$option['is_correct']!==($i===$q['correct']?1:0))throw new RuntimeException('Option revision drift.');}
  $out['status']='published_revision';$out['old_fingerprint']=$old['fingerprint'];$out['new_content_version']=(int)$actual['content_version'];$out['readback_exact_match']=TRUE;$out['proposal_sha256']=hash_file('sha256',$proposal_path);file_put_contents('/tmp/g2-ips08-correction61-receipt.json',json_encode($out,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);echo json_encode($out,JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR),PHP_EOL;
 }
}
