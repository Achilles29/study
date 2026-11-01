<?php
defined('BASEPATH') OR exit('No direct script access allowed');

/** One editorial map shared by course recommendations and Arena return links. */
class English_companions
{
 public $topics;
 public $entries=array();
 public function __construct()
 {
  $ci=&get_instance();$ci->load->library('english_course_content');$ci->config->load('english_companions');$map=$ci->config->item('english_companions');$this->topics=$map['topics'];
  foreach($map['legacy'] as $chapter=>$entry){
   $entry['level']=$ci->english_course_content->unit($entry['units'][0])['level_id'];
   $entry['focus']='Perkuat pola dasar melalui materi Stage 1 yang dipilih untuk unit ini.';
   foreach($entry['parts'] as $part)$this->entries['inggris-'.$chapter.'-'.$part]=$entry+array('kind'=>'english');
  }
  foreach($map['quests'] as $slug=>$entry)$this->entries[$slug]=$entry+array('kind'=>'quest');
  foreach($this->entries as &$entry){
   $entry['topic_label']=$this->topics[$entry['topic']];$entry['level_label']=$ci->english_course_content->level($entry['level'])['cefr'];
   $entry['unit_links']=array();foreach($entry['units'] as $id){$unit=$ci->english_course_content->unit($id);if(!$unit)throw new RuntimeException('Invalid English companion unit.');$entry['unit_links'][]=array('id'=>$id,'title'=>$unit['title'],'level_id'=>$unit['level_id']);}
  }unset($entry);
 }
 public function get($slug)
 {
  if(isset($this->entries[$slug]))return $this->entries[$slug];
  // Existing vocabulary decks and uncurated chapter lessons keep a route back to their subject.
  if(str_ends_with($slug,'-kosakata'))return $this->entries[substr($slug,0,-9)]??NULL;
  if(preg_match('/\A(inggris-.+)-(dialogue|grammar|vocabulary|skills|mission|checkpoint)\z/',$slug,$m)){
   foreach(array('grammar','skills','vocabulary') as $part)if(isset($this->entries[$m[1].'-'.$part]))return $this->entries[$m[1].'-'.$part];
  }
  return NULL;
 }
}
