<?php
if(PHP_SAPI!=='cli'||getenv('DB_DATABASE')!=='study_qa_monitor_sso039')exit(2);
$_SERVER['argv']=array('index.php','cli/migrate');ob_start();require dirname(__DIR__).'/index.php';ob_end_clean();
$ci=&get_instance();$ci->load->model('English_companion_model');$m=$ci->English_companion_model;$db=$ci->db;$user=NULL;
function ec_check($v,$message){if(!$v)throw new RuntimeException($message);}
try{
 $all=$m->catalog(2);ec_check(count($all)===39,'39 curated activities');
 foreach($all as $p){ec_check($p['available'],'Fixture available: '.$p['slug']);ec_check(count($p['unit_links'])>0,'Every activity has course links');foreach($p['unit_links'] as $u)ec_check((bool)$ci->english_course_content->unit($u['id']),'Valid linked unit');}
 foreach($ci->Arena_model->quest_catalog(2) as $p){$meta=$m->related($p['slug']);ec_check($meta&&$meta['level']&&$meta['topic'],'Every episode classified');ec_check($m->related($p['slug'].'-kosakata')===$meta,'Vocabulary links to same units');}
 foreach($ci->Arena_model->english_catalog(2) as $p)if((int)$p['chapter']>0)ec_check((bool)$m->related($p['slug']),'Every legacy chapter lesson has return links');
 ec_check($m->related('unknown')===NULL,'Unmapped packs do not gain unrelated links');
 $past=array_column($m->catalog(2,'A201'),'slug');ec_check(in_array('quest-haunted-museum',$past,TRUE)&&in_array('quest-market-mystery',$past,TRUE),'Simple Past links to existing appropriate episodes');
 ec_check($m->catalog(2,'C208')===array(),'No invented advanced activities');
 // Availability reflects publication and the original Arena pack switch.
 $db->trans_begin();
 try{
  $db->where('slug','quest-lost-library')->update('st_arena_packs',array('enabled'=>0));
  $rows=array_column($m->catalog(2),NULL,'slug');ec_check(!$rows['quest-lost-library']['available'],'Paused pack respected');
  $db->where('level_id','a2')->update('st_english_levels',array('status'=>'draft'));
  $fresh=new English_companion_model();$meta=$fresh->related('quest-haunted-museum');ec_check(!array_filter($meta['unit_links'],static fn($u)=>$u['available']),'Draft units not linked as available');
 }finally{$db->trans_rollback();}
 $now=gmdate('Y-m-d H:i:s');$db->insert('st_users',array('username'=>'qa-companion-'.bin2hex(random_bytes(6)),'display_name'=>'QA Companion Isolation','password_hash'=>password_hash(bin2hex(random_bytes(20)),PASSWORD_DEFAULT),'account_kind'=>'adult','learning_stage'=>'adult','status'=>'active','created_at'=>$now,'updated_at'=>$now));$user=$db->insert_id();ec_check($user>0,'Synthetic learner');
 $before=$ci->English_course_model->summary($user);$other=$m->activity(2);
 $quests=$ci->Arena_model->quest_catalog($user);ec_check(!$quests[1]['unlocked'],'Ordered episode gate retained');
 ec_check(!$ci->Arena_model->start($user,$quests[1]['slug'],hash('sha256',random_bytes(20)),'calm')['ok'],'Direct start cannot bypass episode gate');
 foreach(array('quest-lost-library','quest-lost-library','inggris-hello-english-grammar') as $slug){
  $r=$ci->Arena_model->start($user,$slug,hash('sha256',random_bytes(20)),'calm');ec_check($r['ok'],'Start companion '.$slug);$id=$r['id'];
  for($i=0;$i<100;$i++){
   $run=$ci->Arena_model->owned($id,$user);if($run['status']!=='running')break;
   $s=json_decode($run['snapshot_json'],TRUE);$state=json_decode($run['state_json'],TRUE);$item=$s['items'][$state['position']];$visible=$ci->arena_engine->present($run);
   if($run['game_type']==='english'){if($visible['feedback']||in_array($item['kind'],array('read','mission'),TRUE)){$action='next';$value=$item['kind']==='mission'?'practiced':'';}else{$action='answer';$value=$item['kind']==='sentence'?$item['english']:array_search($item['answer'],$item['options'],TRUE);}}
   elseif($visible['feedback']){$action='next';$value='';}
   else{$action='answer';$value=$item['kind']==='sentence'?$item['answer']:array_key_first(array_filter($item['choices'],static fn($c)=>$item['kind']==='story'||$c['correct']));}
   $result=$ci->Arena_model->act($user,$id,(string)$run['revision'],$action,$value);ec_check($result['ok'],'Advance companion '.$slug.' '.$item['kind'].' '.$action.' '.json_encode($result));
  }
  ec_check($ci->Arena_model->owned($id,$user)['status']==='completed','Completed companion');
  ec_check($ci->English_course_model->summary($user)===$before,'Arena completion cannot grant course mastery');
 }
 $activity=$m->activity($user);ec_check((int)$activity['quest']['completed']===2&&(int)$activity['quest']['activities']===1,'Replays count separately from unique episodes');ec_check((int)$activity['english']['completed']===1,'Legacy completion recorded separately');ec_check($m->activity(2)===$other,'Other learner history untouched');
 ec_check($ci->English_course_model->progress($user)===array(),'No course progress inserted');
 echo "PASS: 39 mapped activities, all 15 quests and vocabulary decks, legacy return links, publication/pack availability, ordered gating, real completion and replay isolated from course mastery and other learners.\n";
}finally{
 if($user){$db->where('learner_user_id',$user)->delete('st_arena_runs');$db->where('id',$user)->delete('st_users');}
}
