<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Home extends MY_Controller
{
	public function index()
	{
		$this->require_http_methods(array('GET', 'HEAD'));
		$this->output->set_header('Cache-Control: private, no-store');
		$this->load->model('Guest_practice_model');
		$state=array('kind'=>'unavailable');$scopes=array();
		try{$state=$this->Guest_practice_model->state($this->Guest_practice_model->ip_key($_SERVER['REMOTE_ADDR']??NULL),$this->Guest_practice_model->browser_secret());$scopes=$this->Guest_practice_model->availability();}catch(Throwable $e){log_message('error','Guest trial unavailable on landing page.');}
		$this->db->from('st_courses');
		$this->db->where('status', 'published');
		$course_count = $this->db->count_all_results();
		$review_highlights = array('rows' => array(), 'summary' => array('total' => 0, 'average' => 0));
		try
		{
			$this->load->model('Review_model');
			$review_highlights = $this->Review_model->landing_sample(3);
		}
		catch (Throwable $exception)
		{
			log_message('error', 'Landing review highlights unavailable: '.$exception->getMessage());
		}

		$this->render_page('home/index', array(
			'page_title' => 'Latihan Soal & Belajar Online SD, SMP, SMA dan Umum',
			'state'=>$state,'scopes'=>$scopes,
			'course_count' => $course_count,
			'review_highlights' => $review_highlights
		));
	}
}
