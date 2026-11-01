<?php
if(PHP_SAPI!=='cli'||getenv('DB_DATABASE')!=='study_qa_monitor_sso039')exit(2);
$_SERVER['argv']=['index.php','cli/migrate'];ob_start();require dirname(__DIR__).'/index.php';ob_end_clean();
$ci=&get_instance();$ci->load->model('Bank_model');$m=$ci->Bank_model;
function search_check($condition,$message){if(!$condition)throw new RuntimeException($message);}
$all=$m->listing('',0,'all',1,'','',25);
search_check(count($all['rows'])===25,'Selected page size');
$next=$m->listing('',0,'all',2,'','',25);
search_check(!array_intersect(array_column($all['rows'],'id'),array_column($next['rows'],'id')),'Disjoint pages');
$last=$m->listing('',0,'all',PHP_INT_MAX,'','',25);
search_check($last['page']===(int)ceil($all['total']/25),'Clamp out of range page');
$target=$m->get($last['rows'][count($last['rows'])-1]['id']);
foreach([(string)$target['id'],'#'.$target['id']] as $term){$result=$m->listing('',0,'all',1,'',$term);search_check(in_array($target['id'],array_column($result['rows'],'id')),'ID search reaches final page');}
$term=mb_substr($target['prompt'],0,100);$result=$m->listing('',0,'all',1,'',$term,100);
$expected=(int)$ci->db->query("SELECT COUNT(*) n FROM st_bank_questions b JOIN st_questions q ON q.id=b.question_id WHERE q.prompt LIKE ? ESCAPE '!'",['%'.$ci->db->escape_like_str($term).'%'])->row_array()['n'];
search_check($result['total']===$expected,'Global prompt search count');
search_check($m->listing('',0,'all',1,'',"' OR 1=1 --")['total']===0,'SQL injection is literal');
foreach(['%','_','!'] as $literal){$r=$m->listing('',0,'all',1,'',$literal,100);foreach($r['rows'] as $q)search_check(str_contains($q['prompt'],$literal),'LIKE wildcard escaped');}
search_check($m->listing('',0,'all',1,'','',999)['per_page']===20,'Page size bounded');
$scope=$target['scopes'][0];$r=$m->listing(study_grade_code($scope['grade_id']),(int)$scope['subject_id'],$target['status'],1,'','#'.$target['id']);
search_check($r['total']===1,'Combined grade subject status filters');
$other=$target['status']==='published'?'archived':'published';search_check($m->listing('',0,$other,1,'','#'.$target['id'])['total']===0,'Status filter applies to ID search');
echo "PASS: global prompt and ID search, combined filters, escaped wildcards, SQL injection, page sizes and pagination.\n";
