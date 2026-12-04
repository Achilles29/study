<?php
if(PHP_SAPI!=='cli')exit(1);
$e=parse_ini_file('/etc/projectpintar/environment.conf',false,INI_SCANNER_RAW)['env'];if($e['DB_DATABASE']!=='db_study')throw new RuntimeException('Wrong DB');
$db=new mysqli($e['DB_HOST'],$e['DB_USERNAME'],$e['DB_PASSWORD'],$e['DB_DATABASE'],(int)$e['DB_PORT']);$db->set_charset('utf8mb4');
$path='/root/backups/smp7-stage5-20261130/categories-before.json';$rows=$db->query('SELECT * FROM st_categories ORDER BY id')->fetch_all(MYSQLI_ASSOC);
if(!file_exists($path)){file_put_contents($path,json_encode($rows,JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR));chmod($path,0600);}
$names=['prakarya-budi-daya'=>'Prakarya Budi Daya','prakarya-kerajinan'=>'Prakarya Kerajinan','prakarya-pengolahan'=>'Prakarya Pengolahan','prakarya-rekayasa'=>'Prakarya Rekayasa'];
$db->begin_transaction();$out=[];
try{
 foreach($names as $slug=>$name){
  $s=$db->prepare('SELECT * FROM st_categories WHERE slug=? FOR UPDATE');$s->bind_param('s',$slug);$s->execute();$old=$s->get_result()->fetch_assoc();
  if($old){if($old['status']!=='active'||$old['name']!==$name)throw new RuntimeException('Existing master requires inspection');$out[]=['slug'=>$slug,'id'=>(int)$old['id'],'created'=>false];continue;}
  $description='Pilihan Prakarya Fase D; empat elemen observasi, perencanaan, produksi, serta evaluasi dan refleksi.';$order=(int)$db->query('SELECT COALESCE(MAX(sort_order),0)+1 AS n FROM st_categories')->fetch_assoc()['n'];
  $s=$db->prepare("INSERT INTO st_categories(name,slug,description,sort_order,status,created_at,updated_at) VALUES(?,?,?,?,'active',NOW(),NOW())");$s->bind_param('sssi',$name,$slug,$description,$order);$s->execute();$out[]=['slug'=>$slug,'id'=>(int)$db->insert_id,'created'=>true];
 }
 $db->commit();file_put_contents(__DIR__.'/MASTERS.json',json_encode($out,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL);echo 'Four active Prakarya masters ready.',PHP_EOL;
}catch(Throwable $x){$db->rollback();throw $x;}
