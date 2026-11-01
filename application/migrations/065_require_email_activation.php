<?php
defined('BASEPATH') OR exit('No direct script access allowed');
class Migration_Require_email_activation extends CI_Migration
{
 public function up()
 {
  foreach(array("ALTER TABLE st_account_tokens MODIFY token_type ENUM('email_verification','password_reset','account_activation') NOT NULL", "ALTER TABLE st_mail_deliveries MODIFY purpose ENUM('verify','reset','probe','activation') NOT NULL") as $sql)if(!$this->db->query($sql))throw new RuntimeException('Activation schema unavailable.');
  $this->load->library('study_transaction');
  $result=$this->study_transaction->run($this->db,function(){
   $q=$this->db->query("SELECT u.id,u.auth_version,a.details_json FROM st_users u JOIN st_audit_events a ON a.entity_id=u.id AND a.event_type='account.registered' WHERE u.status='active' AND u.email_verified_at IS NULL AND u.account_kind IN('adult','parent') AND JSON_UNQUOTE(JSON_EXTRACT(a.details_json,'$.method'))='email_password' AND NOT EXISTS(SELECT 1 FROM st_google_identities g WHERE g.user_id=u.id) AND NOT EXISTS(SELECT 1 FROM st_user_roles r WHERE r.user_id=u.id) FOR UPDATE");
   if(!$q)throw new RuntimeException('Activation upgrade unavailable.');
   foreach($q->result_array() as $user){$now=gmdate('Y-m-d H:i:s');$this->db->where('id',$user['id'])->update('st_users',array('status'=>'pending','auth_version'=>(int)$user['auth_version']+1,'updated_at'=>$now));$this->db->insert('st_audit_events',array('actor_user_id'=>$user['id'],'event_type'=>'account.registration_pending','entity_type'=>'user','entity_id'=>$user['id'],'details_json'=>$user['details_json'],'created_at'=>$now));$this->db->where('user_id',$user['id'])->where('used_at',NULL)->update('st_account_tokens',array('used_at'=>$now));}
   return array('ok'=>TRUE);
  });if(!$result['ok'])throw new RuntimeException('Activation upgrade not committed.');
 }
 public function down(){throw new RuntimeException('Preserve activation tokens and pending accounts.');}
}
