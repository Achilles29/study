<?php
defined('BASEPATH') OR exit('No direct script access allowed');
class Essay_reviews extends MY_Controller
{
 public function __construct(){parent::__construct();$this->require_role(array('system_admin'));$this->load->model('Essay_review_model');$this->output->set_header('Cache-Control: private, no-store');}
 public function index()
 {
  $this->require_http_methods(array('GET','HEAD'));$status=$this->get_scalar_query_param('status',12)?:'submitted';if(!in_array($status,array('submitted','graded'),TRUE)){show_404();return;}$search=$this->get_scalar_query_param('cari',150);$report=$this->Essay_review_model->listing($this->get_positive_query_int('halaman'),$status,$search);
  $this->render_page('admin/essay_reviews',compact('report','status','search')+array('page_title'=>'Penilaian uraian','admin_section'=>'essay_reviews'));
 }
 public function detail($id='0')
 {
  $this->require_http_methods(array('GET','HEAD','POST'));$record=$this->Essay_review_model->get($id);if(!$record){show_404();return;}$error='';
  if($this->input->method(TRUE)==='POST'){$r=$this->Essay_review_model->review($this->current_user,$id,$this->input->post('revision',FALSE),$this->input->post('scores',FALSE),$this->input->post('feedback',FALSE));if($r['ok']){$this->session->set_flashdata('success','Nilai dan umpan balik tersimpan. Peserta sekarang dapat melihat hasil akhir.');redirect('kelola/penilaian-uraian/'.$id,'location',303);return;}$this->output->set_status_header($r['code']??503);$error=$r['message']??'Penilaian belum tersimpan. Muat ulang sebelum mencoba lagi.';}
  $this->render_page('admin/essay_review',compact('record','error')+array('page_title'=>'Periksa jawaban uraian','admin_section'=>'essay_reviews'));
 }
 public function image($id='0',$question='0',$index='0')
 {
  $this->require_http_methods(array('GET','HEAD'));$a=$this->Essay_review_model->get($id);if(!$a){show_404();return;}$q=NULL;foreach($a['essays'] as $e)if((string)$e['question_id']===(string)$question)$q=$e;
  $image=$this->Bank_model->image_at($q['snapshot']['image']??NULL,$index);if(!$image){show_404();return;}$this->load->library('lesson_image_store');$bytes=$this->lesson_image_store->read($image);if($bytes===FALSE){show_404();return;}$this->output->set_content_type($image['mime_type'])->set_header('X-Content-Type-Options: nosniff')->set_output($bytes);
 }
}
