<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Question_reports extends MY_Controller
{
	public function __construct()
	{
		parent::__construct();
		$this->require_role(array('system_admin'));
		$this->load->model('Question_report_model');
		$this->output->set_header('Cache-Control: private, no-store')->set_header('X-Robots-Tag: noindex, nofollow');
	}

	public function index()
	{
		$this->require_http_methods(array('GET','HEAD'));
		$status=$this->input->get('status',FALSE)??'open';
		if(!in_array($status,array('all','open','reviewed','resolved'),TRUE)){show_error('Filter laporan tidak valid.',400);return;}
		$report=$this->Question_report_model->listing($status,$this->get_positive_query_int('halaman'));
		$this->render_page('admin/question_reports',compact('report','status')+array('page_title'=>'Laporan soal','admin_section'=>'notifications'));
	}

	public function detail($id=0)
	{
		$this->require_http_methods(array('GET','HEAD','POST'));
		$record=$this->Question_report_model->find($id);
		if(!$record){show_404();return;}
		$this->load->model('Bank_model');
		$bank_question=$this->Bank_model->get($record['question_id']);
		if($this->input->method(TRUE)==='POST'){
			$result=$this->Question_report_model->update_status($id,$this->input->post('status',FALSE),$this->current_user['id']);
			if(!$result['ok']){show_error('Status laporan belum dapat diperbarui.', $result['code']??400);return;}
			$this->session->set_flashdata('success','Status laporan diperbarui.');
			redirect('kelola/laporan-soal/'.$id,'location',303);return;
		}
		$this->render_page('admin/question_report_detail',compact('record','bank_question')+array('page_title'=>'Laporan soal #'.(int)$id,'admin_section'=>'notifications'));
	}

	public function image($id=0,$index='0')
	{
		$this->require_http_methods(array('GET','HEAD'));
		$record=$this->Question_report_model->find($id);$image=$record?($record['question_context']['image']??NULL):NULL;
		$this->load->model('Bank_model');$image=$this->Bank_model->image_at($image,(string)$index);
		if(!$image){show_404();return;}
		$this->load->library('lesson_image_store');$bytes=$this->lesson_image_store->read($image);
		if($bytes===FALSE){show_404();return;}
		$this->output->set_header('Cache-Control: private, no-store')->set_header('X-Content-Type-Options: nosniff')->set_header('X-Robots-Tag: noindex, nofollow')->set_content_type($image['mime_type'])->set_output($bytes);
	}
}
