<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Question_report_model extends CI_Model
{
	public function __construct(){parent::__construct();$this->load->library('study_transaction');$this->load->model('Notification_model');}

	private function unpack($row)
	{
		if(!$row)return NULL;
		$d=json_decode($row['details_json'],TRUE)?:array();
		$status=$this->db->query("SELECT JSON_UNQUOTE(JSON_EXTRACT(details_json,'$.status')) status FROM st_audit_events WHERE event_type='question.report_status' AND JSON_UNQUOTE(JSON_EXTRACT(details_json,'$.report_id'))=? ORDER BY id DESC LIMIT 1",array((string)$row['id']))->row_array();
		return array('id'=>(int)$row['id'],'attempt_type'=>$d['attempt_type']??'practice','attempt_id'=>(int)($d['attempt_id']??0),'question_id'=>(int)($d['question_id']??0),'question_number'=>(int)($d['question_number']??0),'question_title'=>$d['question_title']??'Latihan','question_prompt'=>$d['question_prompt']??'','question_context'=>$d['question_context']??array(),'category'=>$d['category']??'other','description'=>$d['description']??'','reporter_user_id'=>$row['actor_user_id']??NULL,'status'=>in_array($status['status']??'',array('open','reviewed','resolved'),TRUE)?$status['status']:'open','created_at'=>$row['created_at']);
	}

	public function create($data)
	{
		$allowed=array('wrong_key','bad_explanation','unclear','bad_options','other');
		if(!in_array($data['attempt_type']??'',array('practice','guest'),TRUE)||!preg_match('/\A[1-9][0-9]{0,18}\z/',(string)($data['attempt_id']??''))||!preg_match('/\A[1-9][0-9]{0,18}\z/',(string)($data['question_id']??''))||!in_array($data['category']??'',$allowed,TRUE)||!is_string($data['reporter_key']??NULL))return array('ok'=>FALSE,'code'=>400);
		if(!is_string($data['description']??''))return array('ok'=>FALSE,'code'=>400);$description=trim($data['description']??'');if(!mb_check_encoding($description,'UTF-8')||mb_strlen($description,'UTF-8')>500)return array('ok'=>FALSE,'code'=>400);
		$key=hash('sha256',$data['reporter_key']);$report=array('attempt_type'=>$data['attempt_type'],'attempt_id'=>(int)$data['attempt_id'],'question_id'=>(int)$data['question_id'],'question_number'=>(int)$data['question_number'],'question_title'=>mb_substr(trim((string)$data['question_title']),0,180,'UTF-8'),'question_prompt'=>mb_substr(trim((string)$data['question_prompt']),0,12000,'UTF-8'),'question_context'=>$data['question_context']??array(),'category'=>$data['category'],'description'=>$description,'reporter_key'=>$key);
		return $this->study_transaction->run($this->db,function()use($report,$data){
			$duplicate=$this->db->query("SELECT id FROM st_audit_events WHERE event_type='question.reported' AND JSON_UNQUOTE(JSON_EXTRACT(details_json,'$.attempt_type'))=? AND JSON_UNQUOTE(JSON_EXTRACT(details_json,'$.attempt_id'))=? AND JSON_UNQUOTE(JSON_EXTRACT(details_json,'$.question_id'))=? AND JSON_UNQUOTE(JSON_EXTRACT(details_json,'$.reporter_key'))=? LIMIT 1 FOR UPDATE",array($report['attempt_type'],(string)$report['attempt_id'],(string)$report['question_id'],$report['reporter_key']))->row_array();
			if($duplicate)return array('ok'=>FALSE,'code'=>409,'reason'=>'duplicate');
			$now=gmdate('Y-m-d H:i:s');$details=$report+array('reporter_key'=>$report['reporter_key']);
			if(!$this->db->insert('st_audit_events',array('actor_user_id'=>!empty($data['reporter_user_id'])?(int)$data['reporter_user_id']:NULL,'event_type'=>'question.reported','entity_type'=>'question_report','entity_id'=>$report['question_id'],'correlation_id'=>NULL,'details_json'=>json_encode($details,JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR),'created_at'=>$now)))throw new RuntimeException('Question report write failed.');
			$report['id']=(int)$this->db->insert_id();$this->Notification_model->question_report_created($report);return array('ok'=>TRUE,'id'=>$report['id']);
		});
	}

	public function listing($status='open',$page=1)
	{
		if(!in_array($status,array('all','open','reviewed','resolved'),TRUE))$status='open';
		$base=" FROM st_audit_events a WHERE a.event_type='question.reported'";
		$status_sql="COALESCE((SELECT JSON_UNQUOTE(JSON_EXTRACT(s.details_json,'$.status')) FROM st_audit_events s WHERE s.event_type='question.report_status' AND JSON_UNQUOTE(JSON_EXTRACT(s.details_json,'$.report_id'))=CAST(a.id AS CHAR) ORDER BY s.id DESC LIMIT 1),'open')";
		$where=$status==='all'?'':' AND '.$status_sql.'=?';$args=$status==='all'?array():array($status);
		$total=(int)$this->db->query('SELECT COUNT(*) total'.$base.$where,$args)->row_array()['total'];$page=max(1,min((int)$page,max(1,(int)ceil($total/20))));$offset=($page-1)*20;
		$rows=$this->db->query('SELECT a.id,a.actor_user_id,a.details_json,a.created_at'.$base.$where.' ORDER BY a.id DESC LIMIT 20 OFFSET '.$offset,$args)->result_array();
		return array('rows'=>array_map(array($this,'unpack'),$rows),'total'=>$total,'page'=>$page);
	}

	public function find($id)
	{
		if(!is_scalar($id)||!ctype_digit((string)$id))return NULL;
		$row=$this->db->query("SELECT id,actor_user_id,details_json,created_at FROM st_audit_events WHERE id=? AND event_type='question.reported'",array((int)$id))->row_array();return $this->unpack($row);
	}

	public function update_status($id,$status,$user_id)
	{
		if(!is_scalar($id)||!ctype_digit((string)$id)||!in_array($status,array('open','reviewed','resolved'),TRUE)||!$this->find($id))return array('ok'=>FALSE,'code'=>400);
		$details=array('report_id'=>(int)$id,'status'=>$status);
		if(!$this->db->insert('st_audit_events',array('actor_user_id'=>(int)$user_id,'event_type'=>'question.report_status','entity_type'=>'question_report','entity_id'=>(int)$id,'correlation_id'=>NULL,'details_json'=>json_encode($details),'created_at'=>gmdate('Y-m-d H:i:s'))))return array('ok'=>FALSE,'code'=>503);
		return array('ok'=>TRUE);
	}
}
