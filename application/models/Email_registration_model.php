<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Email_registration_model extends CI_Model
{
 public function __construct(){parent::__construct();$this->load->model(array('Google_auth_model','Mail_model'));$this->load->library('study_transaction');}
 public function register($v,$address)
 {
  if(!is_array($v))return array('ok'=>FALSE,'code'=>400);
  foreach(array('account_kind','username','email','display_name','password','password_confirm','agree_terms','website','policy_hash') as $field)if(!is_string($v[$field]??NULL))return array('ok'=>FALSE,'code'=>400);
  $v['username']=strtolower(trim($v['username']));$v['email']=strtolower(trim($v['email']));$v['display_name']=trim($v['display_name']);
  if(!in_array($v['account_kind'],array('adult','parent'),TRUE)||!preg_match('/\A[a-z0-9_-]{4,80}\z/',$v['username'])||strlen($v['email'])>190||!filter_var($v['email'],FILTER_VALIDATE_EMAIL)||!mb_check_encoding($v['display_name'],'UTF-8')||mb_strlen($v['display_name'])<2||mb_strlen($v['display_name'])>120||!study_valid_password($v['password'],12)||$v['password']!==$v['password_confirm']||$v['agree_terms']!=='yes'||$v['website']!==''||!is_string($address)||!filter_var($address,FILTER_VALIDATE_IP))return array('ok'=>FALSE,'code'=>400);
  $packed=inet_pton($address);if(strlen($packed)===16&&substr($packed,0,12)===str_repeat("\0",10)."\xff\xff")$packed=substr($packed,12);
  $ip_hash=hash_hmac('sha256','email-registration|'.$packed,$this->config->item('encryption_key'));
  $created=$this->study_transaction->run($this->db,function()use($v,$ip_hash){
   // Shared policy lock serializes public registrations, including Google registrations.
   $policy=$this->Google_auth_model->registration_policy(TRUE);
   if(!$policy||!hash_equals($policy['hash'],$v['policy_hash']))return array('ok'=>FALSE,'code'=>409,'reason'=>'policy_changed');
   $recent=$this->db->query("SELECT COUNT(DISTINCT entity_id) n FROM st_audit_events WHERE event_type IN('account.registered','account.registration_pending') AND created_at>UTC_TIMESTAMP()-INTERVAL 1 HOUR AND JSON_UNQUOTE(JSON_EXTRACT(details_json,'$.registration_ip_hash'))=?",array($ip_hash));
   if($recent===FALSE)throw new RuntimeException('Registration limit unavailable.');
   if((int)$recent->row_array()['n']>=10)return array('ok'=>FALSE,'code'=>409,'reason'=>'throttled');
   $existing=$this->db->query('SELECT id FROM st_users WHERE username=? OR email=? FOR UPDATE',array($v['username'],$v['email']));
   if($existing===FALSE)throw new RuntimeException('Registration identity check unavailable.');
   if($existing->num_rows())return array('ok'=>FALSE,'code'=>409,'reason'=>'identity_used');
   $now=gmdate('Y-m-d H:i:s');
   $this->db->insert('st_users',array('username'=>$v['username'],'email'=>$v['email'],'display_name'=>$v['display_name'],'account_kind'=>$v['account_kind'],'learning_stage'=>$v['account_kind']==='parent'?'unset':'adult','password_hash'=>password_hash($v['password'],PASSWORD_DEFAULT),'email_verified_at'=>NULL,'status'=>'pending','created_at'=>$now,'updated_at'=>$now));
   $id=(int)$this->db->insert_id();
   $this->db->insert('st_wallets',array('owner_user_id'=>$id,'balance_credits'=>0,'created_at'=>$now,'updated_at'=>$now));
   $this->db->insert('st_audit_events',array('actor_user_id'=>$id,'event_type'=>'account.registration_pending','entity_type'=>'user','entity_id'=>$id,'details_json'=>json_encode(array('account_kind'=>$v['account_kind'],'method'=>'email_password','adult_confirmed'=>TRUE,'policy_version'=>$policy['version'],'policy_hash'=>$policy['hash'],'registration_ip_hash'=>$ip_hash),JSON_THROW_ON_ERROR),'created_at'=>$now));
   return array('ok'=>TRUE,'id'=>$id);
  });
  if(!$created['ok'])return $created;
  // Sending happens after commit: a transport failure leaves a recoverable pending account.
  try{$delivery=$this->Mail_model->request_message($created['id'],NULL,'activation',$v['email'],$address);}catch(Throwable $e){log_message('error','Registration activation email could not be confirmed.');$delivery=array('ok'=>FALSE,'code'=>503);}
  return $created+array('activation_required'=>TRUE,'email_sent'=>!empty($delivery['ok'])&&!empty($delivery['sent']),'delivery_code'=>$delivery['code']??200);
 }
}
