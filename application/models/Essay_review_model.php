<?php
defined('BASEPATH') OR exit('No direct script access allowed');
class Essay_review_model extends CI_Model
{
 public function __construct(){parent::__construct();$this->load->model(array('Bank_model','Practice_model'));}
 public function listing($page,$status,$search)
 {
  $args=array($status);$where="a.status=? AND EXISTS(SELECT 1 FROM st_practice_answers z WHERE z.attempt_id=a.id AND z.answer_text IS NOT NULL)";
  if($search!==''){$where.=' AND (u.display_name LIKE ? OR s.title LIKE ?)';$args[]='%'.addcslashes($search,'%_\\').'%';$args[]='%'.addcslashes($search,'%_\\').'%';}
  $sql=' FROM st_practice_attempts a JOIN st_practice_sessions s ON s.id=a.session_id JOIN st_users u ON u.id=a.learner_user_id WHERE '.$where;
  $total=(int)$this->Bank_model->rows('SELECT COUNT(*) n'.$sql,$args)[0]['n'];$pages=max(1,(int)ceil($total/25));$page=min(max(1,$page),$pages);
  $rows=$this->Bank_model->rows('SELECT a.id,a.status,a.score,a.submitted_at,u.display_name,s.title'.$sql.' ORDER BY a.submitted_at,a.id LIMIT 25 OFFSET '.(($page-1)*25),$args);
  return compact('rows','total','page','pages');
 }
 public function get($id)
 {
  $a=$this->Bank_model->rows('SELECT a.*,s.title,u.display_name FROM st_practice_attempts a JOIN st_practice_sessions s ON s.id=a.session_id JOIN st_users u ON u.id=a.learner_user_id WHERE a.id=?',array($id))[0]??NULL;
  if(!$a||!in_array($a['status'],array('submitted','graded'),TRUE))return NULL;
  $rows=$this->Bank_model->rows('SELECT sq.question_id,sq.snapshot_json,p.answer_text,p.manual_score,p.review_feedback,p.is_correct FROM st_session_questions sq JOIN st_practice_answers p ON p.attempt_id=? AND p.question_id=sq.question_id WHERE sq.session_id=? ORDER BY sq.sort_order',array($id,$a['session_id']));$a['essays']=array();
  foreach($rows as $row){$snapshot=json_decode($row['snapshot_json'],TRUE);if(($snapshot['question_type']??'single_choice')==='essay'){$row['snapshot']=$snapshot;$a['essays'][]=$row;}}
  return $a['essays']?$a:NULL;
 }
 public function review($actor,$id,$revision,$scores,$feedback)
 {
  if(!is_string($revision)||!ctype_digit($revision)||!is_array($scores)||!is_array($feedback))return array('ok'=>FALSE,'code'=>400,'message'=>'Isian penilaian tidak lengkap.');
  return $this->study_transaction->run($this->db,function()use($actor,$id,$revision,$scores,$feedback){
   if(!$this->Bank_model->administrator($actor))return array('ok'=>FALSE,'code'=>403);
   $lock=$this->Bank_model->rows('SELECT id FROM st_practice_attempts WHERE id=? FOR UPDATE',array($id));$a=$lock?$this->get($id):NULL;
   if(!$a||$a['status']!=='submitted'||(int)$a['answer_revision']!==(int)$revision)return array('ok'=>FALSE,'code'=>409,'message'=>'Penilaian sudah berubah. Muat ulang halaman.');
   if(count($scores)!==count($a['essays']))return array('ok'=>FALSE,'code'=>400,'message'=>'Nilai seluruh soal uraian sebelum menyimpan.');
   $now=gmdate('Y-m-d H:i:s');
   foreach($a['essays'] as $q){$qid=$q['question_id'];$score=$scores[$qid]??NULL;$note=$feedback[$qid]??'';
    if(!is_string($score)||!preg_match('/\A(?:100|[0-9]{1,2})(?:\.[0-9]{1,2})?\z/',$score)||(float)$score>100||!is_string($note)||!mb_check_encoding($note,'UTF-8')||mb_strlen($note)>2000)return array('ok'=>FALSE,'code'=>400,'message'=>'Nilai harus 0–100 dan umpan balik maksimal 2.000 karakter.');
    if(trim($q['answer_text'])===''&&(float)$score>0)return array('ok'=>FALSE,'code'=>400,'message'=>'Jawaban uraian kosong harus diberi nilai 0.');
    $this->db->where('attempt_id',$id)->where('question_id',$qid)->update('st_practice_answers',array('manual_score'=>$score,'is_correct'=>(float)$score===100.0?1:0,'review_feedback'=>trim($note),'reviewed_by_user_id'=>$actor['id'],'reviewed_at'=>$now));
   }
   $sum=$this->Bank_model->rows('SELECT COUNT(*) n,SUM(COALESCE(manual_score,IF(is_correct=1,100,0))) points,SUM(is_correct=1) correct FROM st_practice_answers WHERE attempt_id=?',array($id))[0];
   if((int)$sum['n']!==(int)$a['question_count'])return array('ok'=>FALSE,'code'=>409,'message'=>'Jumlah jawaban tidak sesuai sesi.');
   $score=number_format((float)$sum['points']/(int)$a['question_count'],2,'.','');
   $this->db->where('id',$id)->update('st_practice_attempts',array('status'=>'graded','score'=>$score,'correct_count'=>(int)$sum['correct'],'answer_revision'=>(int)$revision+1));
   $this->db->insert('st_audit_events',array('actor_user_id'=>$actor['id'],'event_type'=>'practice.essay_reviewed','entity_type'=>'practice_attempt','entity_id'=>$id,'details_json'=>json_encode(array('score'=>$score,'essay_count'=>count($scores))),'created_at'=>$now));
   return array('ok'=>TRUE);
  });
 }
}
