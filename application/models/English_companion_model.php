<?php
defined('BASEPATH') OR exit('No direct script access allowed');

/** Read-only integration: Arena records never update English Hack assessments. */
class English_companion_model extends CI_Model
{
 private $publication;
 public function __construct(){parent::__construct();$this->load->library('english_companions');$this->load->model(array('Arena_model','English_course_model'));}
 public function catalog($user,$unit=NULL)
 {
  $arena=$this->Arena_model->settings();$settings=array('english'=>$this->Arena_model->english_settings(),'quest'=>$this->Arena_model->quest_settings());
  $packs=array_merge($this->Arena_model->english_catalog($user),$this->Arena_model->quest_catalog($user));$out=array();
  foreach($packs as $pack){$meta=isset($this->english_companions->entries[$pack['slug']])?$this->related($pack['slug']):NULL;if(!$meta||($unit!==NULL&&!in_array($unit,$meta['units'],TRUE)))continue;
   $pack['available']=$arena['enabled']==='1'&&$settings[$meta['kind']]['enabled']==='1'&&(bool)$pack['enabled'];$out[]=$pack+$meta;
  }return $out;
 }
 public function related($slug)
 {
  $meta=$this->english_companions->get($slug);if(!$meta)return NULL;
  if($this->publication===NULL)$this->publication=array($this->English_course_model->settings(),$this->English_course_model->levels());
  list($settings,$levels)=$this->publication;
  foreach($meta['unit_links'] as &$unit)$unit['available']=(int)$settings['enabled']===1&&($levels[$unit['level_id']]['status']??'draft')==='published';unset($unit);
  return $meta;
 }
 public function for_pack($id)
 {
  $r=$this->db->query('SELECT slug FROM st_arena_packs WHERE id=?',array($id));if(!$r)throw new RuntimeException('Companion unavailable.');$p=$r->row_array();return $p?$this->related($p['slug']):NULL;
 }
 public function activity($user)
 {
  $r=$this->db->query("SELECT game_type,COUNT(*) attempts,SUM(status='completed') completed,COUNT(DISTINCT CASE WHEN status='completed' THEN pack_id END) activities FROM st_arena_runs WHERE learner_user_id=? AND game_type IN ('english','quest') GROUP BY game_type",array($user));
  if(!$r)throw new RuntimeException('Companion activity unavailable.');$out=array_fill_keys(array('english','quest'),array('attempts'=>0,'completed'=>0,'activities'=>0));foreach($r->result_array() as $row)$out[$row['game_type']]=$row;return $out;
 }
}
