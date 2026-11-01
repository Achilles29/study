<?php
defined('BASEPATH') OR exit('No direct script access allowed');
class Public_learning extends MY_Controller
{
	public function index($grade = NULL, $subject = NULL)
	{
		$this->require_http_methods(array('GET','HEAD'));
		$this->load->model('Public_learning_model');
		if($grade!==NULL && !preg_match('/\A(?:[1-9]|1[0-2])\z/',(string)$grade)) { show_404(); return; }
		$grade=$grade===NULL?NULL:(int)$grade;
		$subjects=$this->Public_learning_model->subjects();
		if($subject!==NULL && (!isset($subjects[$subject]) || $grade===NULL)) { show_404(); return; }
		try {
			$courses=$this->Public_learning_model->courses($grade,$subject);
			if(!$courses) { show_404(); return; }
			$path='latihan-soal'.($grade!==NULL?'/kelas-'.$grade:'').($subject!==NULL?'/'.$subject:'');
			if(trim($this->uri->uri_string(),'/')!==$path) { redirect($path,'location',301); return; }
			$title=$subject!==NULL?'Latihan Soal '.$subjects[$subject]['label'].' '.$this->Public_learning_model->grade_label($grade).' dan Pembahasan':($grade!==NULL?'Latihan Soal '.$this->Public_learning_model->grade_label($grade).' dan Pembahasan':'Latihan Soal Online SD, SMP, SMA dan Umum');
			$intro=$subject!==NULL?$subjects[$subject]['intro']:$this->Public_learning_model->grade_intro($grade);
			if($grade===2 && $subject==='matematika') { $intro='Coba contoh nilai tempat dan urutan bilangan; pelajari penjumlahan, pecahan, bentuk, serta data.'; }
			if($grade===NULL) { $intro='Pilih kelas dan mata pelajaran, baca contoh soal beserta pembahasan, lalu lanjutkan latihan kursus. Materi berasal dari kursus gratis yang sudah diterbitkan; hasil latihan dapat disimpan setelah masuk akun.'; }
			$breadcrumbs=array(array('label'=>'Beranda','path'=>''),array('label'=>'Latihan soal','path'=>'latihan-soal'));
			if($grade!==NULL) { $breadcrumbs[]=array('label'=>$this->Public_learning_model->grade_label($grade),'path'=>'latihan-soal/kelas-'.$grade); }
			if($subject!==NULL) { $breadcrumbs[]=array('label'=>$subjects[$subject]['label'],'path'=>$path); }
			$lessons=$subject!==NULL?$this->Public_learning_model->lessons(array_column($courses,'id')):array();
			$samples=array();
			if($subject!==NULL) { foreach($courses as $course) { $samples[$course['id']]=$this->Public_learning_model->samples($course['id']); } }
			$this->render_page('public_learning/index',compact('grade','subject','subjects','courses','intro','path','breadcrumbs','lessons','samples')+array('page_title'=>$title));
		} catch(RuntimeException $error) { show_error('Halaman belajar belum dapat dimuat. Coba kembali.',503); }
	}
 public function general()
 {
  $this->require_http_methods(array('GET','HEAD'));
  $this->render_page('public_learning/general',array('page_title'=>'Belajar Online untuk Umum · Bahasa Inggris & Keterampilan','path'=>'latihan-soal/umum','intro'=>'Belajar sepanjang hayat bersama Project Pintar: English Hack dari fondasi hingga komunikasi profesional, materi lintas kelas, dan latihan mandiri.','breadcrumbs'=>array(array('label'=>'Beranda','path'=>''),array('label'=>'Latihan soal','path'=>'latihan-soal'),array('label'=>'Umum','path'=>'latihan-soal/umum'))));
 }
}
