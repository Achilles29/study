<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Auth extends MY_Controller
{
	public function sign_up()
	{
		$this->require_http_methods(array('GET', 'HEAD', 'POST'));

		if ($this->current_user)
		{
			redirect(study_account_landing($this->current_user));
			return;
		}

		$this->output->set_header('Cache-Control: private, no-store');
		$this->load->model(array('Google_auth_model','Email_registration_model'));
		$policy = $this->Google_auth_model->registration_policy();
		$google_config = $this->Google_auth_model->config_public();
		$google_enabled = $google_config['enabled'] && $google_config['registration_enabled'] && $policy;
		$errors = array();
		$submit_error = NULL;
		if ($this->input->method(TRUE) === 'POST')
		{
			$fields = array('account_kind', 'username', 'email', 'display_name', 'password', 'password_confirm', 'agree_terms', 'website', 'policy_hash');
			foreach ($fields as $field)
			{
				$value = $this->input->post($field, FALSE);
				if ($value !== NULL && ! is_string($value))
				{
					show_error('Periksa kembali data yang diisi.', 400);
					return;
				}
			}

			if ($submit_error === NULL)
			{
				$this->form_validation->set_rules('account_kind', 'Jenis akun', 'required|in_list[adult,parent]');
				$this->form_validation->set_rules('username', 'Nama pengguna', 'required|trim|min_length[4]|max_length[80]|alpha_dash|is_unique[st_users.username]');
				$this->form_validation->set_rules('email', 'Email', 'required|trim|valid_email|max_length[190]|is_unique[st_users.email]');
				$this->form_validation->set_rules('display_name', 'Nama tampilan', 'required|trim|min_length[2]|max_length[120]');
				$this->form_validation->set_rules('password', 'Kata sandi', 'required|min_length[12]|study_valid_password[12]');
				$this->form_validation->set_rules('password_confirm', 'Ulangi kata sandi', 'required|matches[password]');
				$this->form_validation->set_rules('agree_terms', 'Persetujuan', 'required|in_list[yes]');

				if ($this->form_validation->run())
				{
					$result = $this->Email_registration_model->register($this->input->post(NULL, FALSE), $_SERVER['REMOTE_ADDR'] ?? NULL);
					if ($result['ok'])
					{
						$this->session->set_userdata('activation_email',strtolower(trim($this->input->post('email',FALSE))));
						$this->session->set_flashdata($result['email_sent']?'success':'error',$result['email_sent']?'Email aktivasi sudah dikirim. Akun belum aktif sampai kamu mengonfirmasi email.':'Pendaftaran tersimpan, tetapi pengiriman email belum dapat dipastikan. Akun belum aktif. Periksa kotak masuk atau kirim ulang setelah 60 detik.');
						redirect('daftar/verifikasi', 'location', 303);
						return;
					}
					$this->output->set_status_header($result['code'] ?? 503);
					$messages = array('policy_changed'=>'Kebijakan pendaftaran berubah. Muat ulang halaman, baca kebijakan terbaru, lalu coba lagi.', 'throttled'=>'Batas pendaftaran pada jaringan ini sementara tercapai. Coba kembali satu jam lagi atau masuk ke akun yang sudah dibuat.', 'identity_used'=>'Nama pengguna atau email sudah digunakan. Masuk ke akunmu atau gunakan data lain.');
					$submit_error = $messages[$result['reason'] ?? ''] ?? 'Akun belum dapat dibuat. Periksa data, lalu coba kembali. Tidak ada akun yang dibuat sebagian.';
				}
				else
				{
					$errors = $this->form_validation->error_array();
				}
			}
		}

		$this->render_page('auth/sign_up', array(
			'page_title' => 'Buat akun belajar',
			'form_errors' => $errors,
			'submit_error' => $submit_error,
			'google_enabled' => $google_enabled,
			'policy' => $policy
		));
	}

	public function sign_in()
	{
		$this->require_http_methods(array('GET', 'HEAD', 'POST'));
		if ($this->current_user)
		{
			redirect(study_account_landing($this->current_user));
			return;
		}

		$errors = array();
		$submit_error = NULL;
		if ($this->input->method(TRUE) === 'POST')
		{
			$identity = $this->input->post('identity', TRUE);
			$password = $this->input->post('password', FALSE);
			if ( ! is_string($identity) || ! is_string($password))
			{
				$identity = '';
				$password = '';
				$submit_error = 'Nama pengguna/email atau kata sandi belum benar.';
			}
			else
			{
				$this->form_validation->set_rules('identity', 'Nama pengguna atau email', 'required|trim|max_length[190]');
				$this->form_validation->set_rules('password', 'Kata sandi', 'required|study_valid_password[1]');
				if ($this->form_validation->run())
				{
					$result = $this->Account_model->authenticate($identity, $password, $this->input->ip_address());
					if ($result['ok'])
					{
						$this->session->sess_regenerate(TRUE);
						$this->session->set_userdata('user_id', (int) $result['user']['id']);
						$this->session->set_userdata('auth_stamp', $result['user']['auth_stamp']);
						redirect(study_account_landing($this->Account_model->find_active_user($result['user']['id'])));
						return;
					}

					if (!empty($result['pending_activation'])) {
						$this->session->set_userdata('activation_email',$result['email']);
						$this->session->set_flashdata('notice','Akunmu menunggu verifikasi email. Buka tautan aktivasi atau minta kirim ulang di sini.');
						redirect('daftar/verifikasi','location',303);return;
					}
					$submit_error = $result['throttled']
						? 'Terlalu banyak percobaan masuk. Tunggu beberapa menit, lalu coba lagi.'
						: 'Nama pengguna/email atau kata sandi belum benar.';
				}
				else
				{
					$errors = $this->form_validation->error_array();
				}
			}
		}

		$google_enabled = FALSE; $debug = $this->db->db_debug; $this->db->db_debug = FALSE;
		try { $q = $this->db->query('SELECT enabled FROM st_google_config WHERE id=1'); $google_enabled = $q !== FALSE && ! empty($q->row_array()['enabled']); } catch (Throwable $ignored) { /* Local password login remains available. */ } finally { $this->db->db_debug = $debug; }
		$this->render_page('auth/sign_in', array(
			'google_enabled' => $google_enabled,
			'page_title' => 'Masuk ke akun',
			'form_errors' => $errors,
			'submit_error' => $submit_error
		));
	}

	public function sign_out()
	{
		if ($this->input->method(TRUE) !== 'POST')
		{
			show_404();
			return;
		}

		if ($this->current_user)
		{
			$this->Account_model->record_logout($this->current_user['id']);
		}
		$this->session->sess_destroy();
		redirect('/');
	}
}
