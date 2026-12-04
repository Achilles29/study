<?php
defined('BASEPATH') OR exit('No direct script access allowed');
class Guest_practice_model extends CI_Model
{
 const SESSION_LIMIT=3;
 const MAX_QUESTIONS=50;
 public function __construct(){parent::__construct();$this->load->model('Bank_model');$this->load->library('lesson_image_store');}
 private function rows($sql,$args=array()){return $this->Bank_model->rows($sql,$args);}
 public function browser_secret()
 {
  foreach(array($this->input->cookie('study_guest_trial',FALSE),$this->session->userdata('guest_practice_secret')) as $value)if(is_string($value)&&preg_match('/\A[a-f0-9]{64}\z/',$value))return $value;
  return NULL;
 }
 public function ip_key($ip)
 {
  if(!is_string($ip)||!filter_var($ip,FILTER_VALIDATE_IP))return NULL;
  $packed=inet_pton($ip);
  // IPv4-mapped IPv6 is the same quota as its IPv4 address.
  if(strlen($packed)===16&&substr($packed,0,12)===str_repeat("\0",10)."\xff\xff")$packed=substr($packed,12);
  return hash_hmac('sha256',"guest-practice-ip-v1\0".$packed,$this->config->item('encryption_key'));
 }
 // Published shared bank questions follow the same editorial status as member practice.
 // Missing explanation text must not hide a whole grade or subject.
 private function eligible(){return "q.status='published' AND q.visibility='shared' AND q.target_child_user_id IS NULL AND q.question_type='single_choice'";}
 public function availability()
 {
  return $this->rows("SELECT s.grade_id,s.subject_id,g.name grade_name,c.name subject_name,COUNT(DISTINCT s.question_id) total FROM st_bank_scopes s JOIN st_bank_questions b ON b.question_id=s.question_id JOIN st_questions q ON q.id=s.question_id JOIN st_learning_grades g ON g.id=s.grade_id JOIN st_categories c ON c.id=s.subject_id WHERE ".$this->eligible()." AND c.status='active' GROUP BY s.grade_id,s.subject_id,g.name,c.name,g.sort_order,c.sort_order ORDER BY g.sort_order,c.sort_order,c.name");
 }
 public function start_token($ip_key)
 {
  $nonce=bin2hex(random_bytes(16));
  return $nonce.'.'.hash_hmac('sha256','guest-start-v2:'.$ip_key.':'.$nonce,$this->config->item('encryption_key'));
 }
 public function state($ip_key,$secret)
 {
  if(!$ip_key)return array('kind'=>'unavailable','remaining'=>0);
  $ledger=$this->rows('SELECT used_count FROM st_guest_practice WHERE ip_key=?',array($ip_key))[0]??NULL;
  $remaining=max(0,self::SESSION_LIMIT-(int)($ledger['used_count']??0));
  $active=$this->rows("SELECT id,owner_key FROM st_guest_practice_attempts WHERE ip_key=? AND status='in_progress' AND expires_at>UTC_TIMESTAMP() AND snapshot_json IS NOT NULL ORDER BY id DESC LIMIT 1",array($ip_key))[0]??NULL;
  $state=array('kind'=>$remaining?'available':'used','remaining'=>$remaining,'start_token'=>$this->start_token($ip_key));
  if($active){$own=is_string($secret)&&hash_equals($active['owner_key'],hash('sha256',$secret));$state['kind']=$own?'in_progress':'busy';if($own)$state['attempt_id']=(int)$active['id'];}
  elseif($latest=$this->attempt($ip_key,$secret))$state['attempt_id']=(int)$latest['id'];
  return $state;
 }
 public function start($ip_key,$secret,$values)
 {
  if(!is_string($ip_key)||!preg_match('/\A[a-f0-9]{64}\z/',$ip_key)||!is_string($secret)||!preg_match('/\A[a-f0-9]{64}\z/',$secret)||!is_array($values))return array('ok'=>FALSE,'code'=>400);
  foreach(array('grade_id','subject_id','count') as $key)if(!is_string($values[$key]??NULL)||!preg_match('/\A[1-9][0-9]{0,8}\z/',$values[$key]))return array('ok'=>FALSE,'code'=>400);
  if((int)$values['count']>self::MAX_QUESTIONS||!is_string($values['start_token']??NULL)||!preg_match('/\A([a-f0-9]{32})\.([a-f0-9]{64})\z/',$values['start_token'],$token))return array('ok'=>FALSE,'code'=>400);
  if(!hash_equals(hash_hmac('sha256','guest-start-v2:'.$ip_key.':'.$token[1],$this->config->item('encryption_key')),$token[2]))return array('ok'=>FALSE,'code'=>400);
  return $this->study_transaction->run($this->db,function()use($ip_key,$secret,$values){
   $this->Bank_model->guard();
   $ledger=$this->rows('SELECT used_count FROM st_guest_practice WHERE ip_key=? FOR UPDATE',array($ip_key))[0]??NULL;
   $owner=hash('sha256',$secret);$request=hash('sha256',$values['start_token']);
   $previous=$this->rows('SELECT id,owner_key FROM st_guest_practice_attempts WHERE ip_key=? AND request_key=?',array($ip_key,$request))[0]??NULL;
   if($previous)return hash_equals($previous['owner_key'],$owner)?array('ok'=>TRUE,'id'=>(int)$previous['id'],'resumed'=>TRUE):array('ok'=>FALSE,'code'=>409,'reason'=>'busy');
   $active=$this->rows("SELECT id,owner_key FROM st_guest_practice_attempts WHERE ip_key=? AND status='in_progress' AND expires_at>UTC_TIMESTAMP() AND snapshot_json IS NOT NULL ORDER BY id DESC LIMIT 1",array($ip_key))[0]??NULL;
   if($active)return hash_equals($active['owner_key'],$owner)?array('ok'=>TRUE,'id'=>(int)$active['id'],'resumed'=>TRUE):array('ok'=>FALSE,'code'=>409,'reason'=>'busy');
   $used=(int)($ledger['used_count']??0);
   if($used>=self::SESSION_LIMIT)return array('ok'=>FALSE,'code'=>409,'reason'=>'quota_used');
   $selected=NULL;foreach($this->availability() as $row)if((string)$row['grade_id']===$values['grade_id']&&(string)$row['subject_id']===$values['subject_id'])$selected=$row;
   $count=(int)$values['count'];
   if(!$selected||(int)$selected['total']<$count)return array('ok'=>FALSE,'code'=>409,'reason'=>'no_questions');
   $ids=array_column($this->rows("SELECT q.id FROM st_questions q JOIN st_bank_questions b ON b.question_id=q.id WHERE ".$this->eligible()." AND EXISTS(SELECT 1 FROM st_bank_scopes s WHERE s.question_id=q.id AND s.grade_id=? AND s.subject_id=?) ORDER BY RAND() LIMIT ".$count,array($values['grade_id'],$values['subject_id'])),'id');
   if(count($ids)!==$count)return array('ok'=>FALSE,'code'=>409,'reason'=>'no_questions');
   $snapshot=array();
   foreach($ids as $id){$q=$this->Bank_model->get($id);if(!$q||!in_array(count($q['options']),array(3,4),TRUE)||array_sum(array_column($q['options'],'is_correct'))!==1)return array('ok'=>FALSE,'code'=>409,'reason'=>'no_questions');
    if($q['image'])foreach(array_merge(array($q['image']),$q['image']['additional_images']??array()) as $image)if($this->lesson_image_store->read($image)===FALSE)return array('ok'=>FALSE,'code'=>409,'reason'=>'no_questions');
    shuffle($q['options']);$snapshot[(string)$id]=array('prompt'=>$q['prompt'],'explanation'=>(string)$q['explanation'],'options'=>array_map(static function($o){return array('text'=>$o['option_text'],'correct'=>(bool)$o['is_correct']);},$q['options']),'image'=>$q['image']);
   }
   $now=gmdate('Y-m-d H:i:s');$expires=gmdate('Y-m-d H:i:s',time()+86400);
   if(!$ledger)$this->db->insert('st_guest_practice',array('ip_key'=>$ip_key,'owner_key'=>$owner,'title'=>'','created_at'=>$now,'expires_at'=>$expires,'used_count'=>0));
   $this->db->insert('st_guest_practice_attempts',array('ip_key'=>$ip_key,'owner_key'=>$owner,'attempt_no'=>$used+1,'request_key'=>$request,'title'=>$selected['grade_name'].' · '.$selected['subject_name'],'snapshot_json'=>json_encode($snapshot,JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR),'created_at'=>$now,'expires_at'=>$expires));
   $id=(int)$this->db->insert_id();
   $this->db->where('ip_key',$ip_key)->update('st_guest_practice',array('used_count'=>$used+1));
   return array('ok'=>TRUE,'id'=>$id);
  });
 }
 public function attempt($ip_key,$secret,$id=NULL)
 {
  if(!is_string($ip_key)||!is_string($secret))return NULL;
  $where='';$args=array($ip_key,hash('sha256',$secret));if($id!==NULL){$where=' AND id=?';$args[]=$id;}
  return $this->rows('SELECT id,attempt_no,title,status,snapshot_json,answers_json,score,expires_at FROM st_guest_practice_attempts WHERE ip_key=? AND owner_key=? AND expires_at>UTC_TIMESTAMP() AND snapshot_json IS NOT NULL'.$where.' ORDER BY id DESC LIMIT 1',$args)[0]??NULL;
 }
 public function finish($ip_key,$secret,$id,$answers)
 {
  if(!is_string($ip_key)||!is_string($secret)||!is_scalar($id)||!ctype_digit((string)$id)||!is_array($answers))return array('ok'=>FALSE,'code'=>400);
  return $this->study_transaction->run($this->db,function()use($ip_key,$secret,$id,$answers){
   $r=$this->rows('SELECT * FROM st_guest_practice_attempts WHERE id=? AND ip_key=? AND owner_key=? FOR UPDATE',array($id,$ip_key,hash('sha256',$secret)))[0]??NULL;
   if(!$r||!$r['snapshot_json']||$r['expires_at']<=gmdate('Y-m-d H:i:s'))return array('ok'=>FALSE,'code'=>404);
   if($r['status']==='completed')return array('ok'=>TRUE);
   $questions=json_decode($r['snapshot_json'],TRUE,512,JSON_THROW_ON_ERROR);$correct=0;$clean=array();
   if(count($answers)!==count($questions))return array('ok'=>FALSE,'code'=>400);
   foreach($questions as $qid=>$question){$choice=$answers[$qid]??NULL;if(!is_string($choice)||!preg_match('/\A[0-3]\z/',$choice)||!isset($question['options'][(int)$choice]))return array('ok'=>FALSE,'code'=>400);$clean[$qid]=(int)$choice;if($question['options'][(int)$choice]['correct'])$correct++;}
   $this->db->where('id',$id)->update('st_guest_practice_attempts',array('status'=>'completed','answers_json'=>json_encode($clean,JSON_THROW_ON_ERROR),'score'=>(int)round(100*$correct/count($questions)),'finished_at'=>gmdate('Y-m-d H:i:s')));
   return array('ok'=>TRUE);
  });
 }
 public function purge_expired()
 {
  $old=$this->db->query("UPDATE st_guest_practice SET snapshot_json=NULL,answers_json=NULL,score=NULL,title='' WHERE expires_at<=UTC_TIMESTAMP() AND snapshot_json IS NOT NULL");
  $new=$this->db->query("UPDATE st_guest_practice_attempts SET snapshot_json=NULL,answers_json=NULL,score=NULL,title='' WHERE expires_at<=UTC_TIMESTAMP() AND snapshot_json IS NOT NULL");
  return $old&&$new;
 }
}
