<?php
defined('BASEPATH') OR exit('No direct script access allowed');
class Migration_Add_pdf_essay_questions extends CI_Migration
{
 public function up()
 {
  $queries=array("ALTER TABLE st_questions MODIFY question_type ENUM('single_choice','true_false','short_text','essay') NOT NULL DEFAULT 'single_choice'");
  $columns=array('st_questions'=>array('answer_key'=>'TEXT NULL'),'st_exam_templates'=>array('question_kind'=>"VARCHAR(16) NOT NULL DEFAULT 'mixed'"),'st_practice_answers'=>array('manual_score'=>'DECIMAL(5,2) NULL','review_feedback'=>'TEXT NULL','reviewed_by_user_id'=>'BIGINT UNSIGNED NULL','reviewed_at'=>'DATETIME NULL'),'st_practice_answer_events'=>array('answer_text'=>'TEXT NULL'));
  foreach($columns as $table=>$fields)foreach($fields as $field=>$type)if(!$this->db->field_exists($field,$table))$queries[]="ALTER TABLE $table ADD $field $type";
  foreach($queries as $sql)if(!$this->db->query($sql))throw new RuntimeException('PDF/essay schema migration failed.');
 }
 public function down(){throw new RuntimeException('Essay answers must not be removed by a downgrade.');}
}
