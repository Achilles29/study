<?php
defined('BASEPATH') OR exit('No direct script access allowed');
/** Private local parser. PDF bytes never leave this server. */
class Question_pdf
{
 public function analyze($path,$defaults)
 {
  $bytes=file_get_contents($path);
  if(substr($bytes,0,5)!=='%PDF-')throw new RuntimeException('Isi berkas bukan PDF yang valid.');
  $body='';$h=curl_init('http://localhost/parse');
  curl_setopt_array($h,array(CURLOPT_UNIX_SOCKET_PATH=>'/tmp/projectpintar-pdf/worker.sock',CURLOPT_POST=>TRUE,CURLOPT_POSTFIELDS=>$bytes,CURLOPT_HTTPHEADER=>array('Content-Type: application/pdf'),CURLOPT_CONNECTTIMEOUT=>3,CURLOPT_TIMEOUT=>42,CURLOPT_PROXY=>'',CURLOPT_WRITEFUNCTION=>static function($h,$chunk)use(&$body){if(strlen($body)+strlen($chunk)>41943040)return 0;$body.=$chunk;return strlen($chunk);}));
  $ok=curl_exec($h);$status=curl_getinfo($h,CURLINFO_RESPONSE_CODE);curl_close($h);
  if(!$ok||$status!==200)throw new RuntimeException('PDF belum dapat dibaca. Periksa berkas atau bagi menjadi beberapa halaman; layanan PDF mungkin sedang sibuk.');
  $r=json_decode($body,TRUE,64);unset($body);
  if(!is_array($r)||isset($r['error']))throw new RuntimeException($r['error']??'Hasil pembacaan PDF tidak valid.');
  if(!isset($r['items'],$r['images'])||count($r['items'])>500)throw new RuntimeException('Hasil PDF terlalu besar.');
  foreach($r['items'] as &$item){foreach(array('mapel','kelas','tingkat','kesulitan') as $k)$item['row'][$k]=$defaults[$k]??'';}unset($item);
  return $r;
 }
 public function store_images($images)
 {
  $ci=&get_instance();$ci->load->library(array('lesson_image_store','question_image_upload'));$stored=array();$total=0;
  try{foreach($images as $name=>$encoded){
   if(!preg_match('/\Apdf-p[0-9]+-soal[0-9]+-[0-9]+\.png\z/',$name))throw new RuntimeException('Nama gambar PDF tidak valid.');
   $bytes=base64_decode($encoded,TRUE);$total+=strlen($bytes?:'');
   if($bytes===FALSE||$total>33554432||count($stored)>=500)throw new RuntimeException('Gambar PDF terlalu besar. Bagi berkas menjadi beberapa bagian.');
   $r=$ci->lesson_image_store->from_generated_png($bytes,$name);
   if($r['status']!=='ok')throw new RuntimeException($r['message']);
   $stored[$name]=$r['image']+array('original_name'=>$name);
  }return $stored;}catch(Throwable $e){$ci->question_image_upload->discard($stored);throw $e;}
 }
}
