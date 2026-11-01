<?php
defined('BASEPATH') OR exit('No direct script access allowed');
class Guest_practice extends MY_Controller
{
 private $ip_key;
 private $secret;
 public function _remap($method,$params=array())
 {
  if(!in_array($method,array('index','attempt','image','report'),TRUE)){show_404();return;}
  try{call_user_func_array(array($this,$method),$params);}catch(Throwable $e){log_message('error','Guest practice request unavailable.');show_error('Latihan belum dapat dimuat. Coba kembali; sesi yang sudah dibuat tetap menggunakan kuota yang sama.',503);}
 }
 public function __construct()
 {
  parent::__construct();$this->load->model('Guest_practice_model');
  $this->output->set_header('Cache-Control: private, no-store')->set_header('X-Robots-Tag: noindex, nofollow')->set_header('Referrer-Policy: same-origin');
  // Nginx already resolves Cloudflare's trusted proxy chain. Ignore client-supplied forwarding headers.
  $this->ip_key=$this->Guest_practice_model->ip_key($_SERVER['REMOTE_ADDR']??NULL);
  $this->secret=$this->Guest_practice_model->browser_secret();
 }
 public function index()
 {
  $this->require_http_methods(array('GET','HEAD','POST'));
  if($this->current_user){redirect('latihan/mandiri','location',303);return;}
  $error='';
  if($this->input->method(TRUE)==='POST'){
   if(!$this->secret){$this->secret=bin2hex(random_bytes(32));$this->session->set_userdata('guest_practice_secret',$this->secret);}
   $r=$this->Guest_practice_model->start($this->ip_key,$this->secret,array('grade_id'=>$this->input->post('grade_id',FALSE),'subject_id'=>$this->input->post('subject_id',FALSE),'count'=>$this->input->post('count',FALSE),'start_token'=>$this->input->post('start_token',FALSE)));
   if($r['ok']){$this->input->set_cookie(array('name'=>'study_guest_trial','value'=>$this->secret,'expire'=>86400,'httponly'=>TRUE,'secure'=>(bool)$this->config->item('cookie_secure'),'samesite'=>'Lax'));redirect('coba-latihan/sesi/'.$r['id'],'location',303);return;}
   $this->output->set_status_header($r['code']??503);
   $error=($r['reason']??'')==='quota_used'?'Kesempatan latihan tanpa akun pada IP ini sudah digunakan. Daftar atau login gratis untuk melanjutkan.':(($r['reason']??'')==='no_questions'?'Soal pada pilihan ini belum siap. Pilih mapel lain; kuota percobaan belum terpakai.':'Latihan belum dapat dimulai. Periksa pilihan lalu coba kembali.');
  }
  if(isset($r)&&($r['reason']??'')==='busy')$error='Ada sesi yang masih berlangsung pada IP ini. Lanjutkan dari browser yang memulainya.';
  $this->render_page('guest_practice/index',array('page_title'=>'Coba Latihan Mandiri Gratis','state'=>$this->Guest_practice_model->state($this->ip_key,$this->secret),'scopes'=>$this->Guest_practice_model->availability(),'error'=>$error));
 }
 public function attempt($id=NULL)
 {
  $this->require_http_methods(array('GET','HEAD','POST'));$error='';
  if($id===NULL){$latest=$this->Guest_practice_model->attempt($this->ip_key,$this->secret);redirect($latest?'coba-latihan/sesi/'.$latest['id']:'coba-latihan','location',303);return;}
  if($this->input->method(TRUE)==='POST'){
   $r=$this->Guest_practice_model->finish($this->ip_key,$this->secret,$id,$this->input->post('answers',FALSE));
   if($r['ok']){redirect('coba-latihan/sesi/'.$id,'location',303);return;}
   $this->output->set_status_header($r['code']??503);$error='Jawab seluruh soal sebelum mengirim. Jika sesi sudah berakhir, daftar atau login untuk melanjutkan.';
  }
  $attempt=$this->Guest_practice_model->attempt($this->ip_key,$this->secret,$id);if(!$attempt){redirect('coba-latihan','location',303);return;}
  $questions=json_decode($attempt['snapshot_json'],TRUE,512,JSON_THROW_ON_ERROR);$answers=json_decode($attempt['answers_json']??'{}',TRUE);
  if($attempt['status']!=='completed'&&$this->input->method(TRUE)==='POST'&&is_array($this->input->post('answers',FALSE)))$answers=array_filter($this->input->post('answers',FALSE),static function($v){return is_string($v)&&preg_match('/\A[0-3]\z/',$v);});
  $this->render_page('guest_practice/attempt',compact('attempt','questions','answers','error')+array('page_title'=>'Latihan Percobaan · '.$attempt['title'],'state'=>$this->Guest_practice_model->state($this->ip_key,$this->secret)));
 }
 public function image($question='',$index='0',$id=NULL)
 {
  $this->require_http_methods(array('GET','HEAD'));$attempt=$this->Guest_practice_model->attempt($this->ip_key,$this->secret,$id);
  if(!$attempt||!ctype_digit($question)){show_404();return;}$questions=json_decode($attempt['snapshot_json'],TRUE);$metadata=$this->Bank_model->image_at($questions[$question]['image']??NULL,$index);
  $bytes=$metadata?$this->lesson_image_store->read($metadata):FALSE;if($bytes===FALSE){show_404();return;}
  $this->output->set_header('X-Content-Type-Options: nosniff')->set_content_type($metadata['mime_type'])->set_output($bytes);
 }
 public function report($id=NULL)
 {
  $this->require_http_methods(array('POST'));
  $attempt=$this->Guest_practice_model->attempt($this->ip_key,$this->secret,$id);
  if(!$attempt||$attempt['status']!=='completed'){show_404();return;}
  $questions=json_decode($attempt['snapshot_json'],TRUE,512,JSON_THROW_ON_ERROR);$answers=json_decode($attempt['answers_json']??'{}',TRUE)?:array();$question_id=$this->input->post('question_id',FALSE);
  if(!is_string($question_id)||!isset($questions[$question_id])){show_error('Soal laporan tidak cocok dengan latihan ini.',400);return;}
  $number=1;foreach(array_keys($questions) as $key){if((string)$key===$question_id)break;$number++;}$this->load->model('Question_report_model');
  $choice=$answers[ $question_id ]??NULL;$chosen=is_int($choice)?($questions[$question_id]['options'][$choice]['text']??NULL):NULL;
  $context=array('options'=>array_map(static function($option){return array('text'=>$option['text'],'correct'=>(bool)$option['correct']);},$questions[$question_id]['options']),'selected_answer'=>$chosen,'explanation'=>$questions[$question_id]['explanation']??'','image'=>$questions[$question_id]['image']??NULL);
  $result=$this->Question_report_model->create(array('attempt_type'=>'guest','attempt_id'=>$attempt['id'],'question_id'=>$question_id,'question_number'=>$number,'question_title'=>$attempt['title'],'question_prompt'=>$questions[$question_id]['prompt'],'question_context'=>$context,'category'=>$this->input->post('category',FALSE),'description'=>$this->input->post('description',FALSE)??'','reporter_user_id'=>NULL,'reporter_key'=>'guest:'.$this->secret));
  if(!$result['ok'])$this->session->set_flashdata('warning',($result['reason']??'')==='duplicate'?'Laporan untuk soal ini sudah pernah dikirim dari latihan ini.':'Laporan belum dapat dikirim. Periksa isian lalu coba kembali.');
  else $this->session->set_flashdata('success','Terima kasih. Laporan soal sudah dikirim kepada pengelola.');
  redirect('coba-latihan/sesi/'.$id.'#guest-q-'.$number,'location',303);
 }
}
