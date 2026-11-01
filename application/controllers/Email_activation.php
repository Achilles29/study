<?php
defined('BASEPATH') OR exit('No direct script access allowed');
class Email_activation extends MY_Controller
{
 public function _remap($method)
 {
  if(!in_array($method,array('waiting','confirm'),TRUE)){show_404();return;}
  $this->require_http_methods(array('GET','HEAD','POST'));
  header('Cache-Control: private, no-store');header('Referrer-Policy: no-referrer');header('X-Robots-Tag: noindex, nofollow');
  $this->load->model('Mail_model');$this->db->db_debug=FALSE;
  try{$this->$method();}catch(Throwable $e){log_message('error','Account activation request unavailable; no token recorded.');show_error('Aktivasi belum dapat diproses. Akun tetap tersimpan; coba kembali nanti.',503);}
 }
 public function waiting()
 {
  $error='';$email=$this->session->userdata('activation_email');if(!is_string($email))$email='';
  if($this->input->method(TRUE)==='POST'){
   $value=$this->input->post('email',FALSE);$website=$this->input->post('website',FALSE);
   if(!is_string($value)||strlen($value)>190||!filter_var(trim($value),FILTER_VALIDATE_EMAIL)||$website!==''){$this->output->set_status_header(400);$error='Masukkan alamat email yang digunakan saat mendaftar.';}
   else{
    $email=strtolower(trim($value));$this->session->set_userdata('activation_email',$email);
    try{$this->Mail_model->activation_request($email,$_SERVER['REMOTE_ADDR']??'');}catch(Throwable $e){log_message('error','Activation resend could not be confirmed.');}
    // Same result for unknown, active, suspended, throttled and unavailable accounts.
    $this->session->set_flashdata('notice','Permintaan diterima. Jika email ini memiliki pendaftaran yang menunggu aktivasi dan pengiriman tersedia, tautan akan dikirim. Periksa kotak masuk/spam. Beri jeda 60 detik sebelum mencoba lagi; maksimal 5 pengiriman per jam.');redirect('daftar/verifikasi','location',303);return;
   }
  }
  $this->render_page('auth/activation_waiting',array('page_title'=>'Verifikasi email pendaftaran','email'=>$email,'error'=>$error));
 }
 public function confirm()
 {
  $error='';
  if($this->input->method(TRUE)==='POST'){
   $result=$this->Mail_model->consume(NULL,NULL,$this->input->post('token',FALSE),'activation');
   if($result['ok']){$this->session->unset_userdata('activation_email');$this->session->set_flashdata('success','Email berhasil diverifikasi dan akunmu sudah aktif. Silakan masuk dengan email dan kata sandi yang kamu buat saat mendaftar.');redirect('masuk','location',303);return;}
   $this->output->set_status_header($result['code']??503);$error='Aktivasi belum berhasil. Kode mungkin kedaluwarsa, sudah digunakan, atau telah diganti. Minta tautan baru; jika pernah berhasil mengaktifkan akun, silakan masuk.';
  }
  $this->render_page('auth/activation_confirm',array('page_title'=>'Aktifkan akun Project Pintar','error'=>$error));
 }
}
