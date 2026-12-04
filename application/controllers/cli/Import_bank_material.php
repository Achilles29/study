<?php
defined('BASEPATH') OR exit('No direct script access allowed');

/** Import one reviewed text-only curriculum material through the bank model. */
class Import_bank_material extends CI_Controller
{
	public function index($grade = '', $subject = '', $topic = '', $mode = 'check')
	{
		if (PHP_SAPI !== 'cli' || ! in_array($mode, array('check', 'apply'), TRUE)) { show_404(); exit(1); }
		if ( ! preg_match('/\A(?:kelas-(?:0[2-6]-sd|0[7-9]-smp|1[0-2]-sma)|pengayaan-sd-kelas-0[2-6]-sd|pengayaan-smp-kelas-0[7-9]-smp|pengayaan-sma-kelas-1[0-2]-sma)\z/', $grade)
			|| ! preg_match('/\A[a-z0-9-]{2,80}\z/', $subject)
			|| ! preg_match('/\A[0-9]{2}-[a-z0-9-]{2,100}\z/', $topic)) { throw new InvalidArgumentException('Invalid material path.'); }

		$root = realpath(FCPATH.'docs/kurikulum');
		$grade_folder = preg_replace('/\A(pengayaan-(?:sd|smp|sma))-/', '$1/', $grade);
		$folder = realpath($root.'/'.$grade_folder.'/bank-soal/'.$subject.'/'.$topic);
		if ( ! $folder || strpos($folder, $root.DIRECTORY_SEPARATOR) !== 0) { throw new RuntimeException('Material directory unavailable.'); }
		$csv = $folder.'/impor.csv'; $review_path = $folder.'/review.json';
		if ( ! is_file($csv) || ! is_file($review_path) || is_link($csv) || is_link($review_path)) { throw new RuntimeException('Reviewed CSV unavailable.'); }
		$review = json_decode(file_get_contents($review_path), TRUE, 512, JSON_THROW_ON_ERROR);
		$digest = hash_file('sha256', $csv);
		if (($review['status'] ?? '') !== 'siap_impor' || ! hash_equals((string)($review['sha256_csv'] ?? ''), $digest)) { throw new RuntimeException('CSV changed after review.'); }
		if ($mode === 'apply' && getenv('STUDY_IMPORT_BANK_MATERIAL') !== $digest) { throw new RuntimeException('Apply digest gate disabled.'); }

		$handle = fopen($csv, 'rb');
		if ( ! $handle) { throw new RuntimeException('CSV unreadable.'); }
		try
		{
			$header = fgetcsv($handle, 0, ',', '"', ''); $header[0] = preg_replace('/\A\xEF\xBB\xBF/', '', $header[0] ?? '');
			$expected = array('mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan');
			if ($header !== $expected) { throw new RuntimeException('Unexpected CSV columns.'); }
			$rows = array(); $counts = array('mudah'=>0,'sedang'=>0,'sulit'=>0);
			while (($values = fgetcsv($handle, 0, ',', '"', '')) !== FALSE)
			{
				if (count($values) !== count($header)) { throw new RuntimeException('Invalid CSV row.'); }
				$row = array_combine($header, $values);
				if ($row['mapel'] !== $subject || $row['kelas'] !== $this->grade_code($grade) || $row['gambar'] !== '' || ! isset($counts[$row['kesulitan']])) { throw new RuntimeException('Subject, grade, difficulty or image mismatch.'); }
				$counts[$row['kesulitan']]++; $rows[] = $row;
			}
			if (count($rows) !== 100 || $counts !== array('mudah'=>30,'sedang'=>30,'sulit'=>40)) { throw new RuntimeException('Material must contain 30 easy, 30 medium, and 40 hard questions.'); }
		}
		finally { fclose($handle); }

		$this->load->database(); $this->db->db_debug = FALSE;
		if ( ! in_array($this->db->database, array('db_study','study_qa_monitor_sso039'), TRUE)) { throw new RuntimeException('Database target denied.'); }
		$admin = $this->db->query("SELECT u.* FROM st_users u JOIN st_user_roles ur ON ur.user_id=u.id JOIN st_roles r ON r.id=ur.role_id WHERE u.id=1 AND u.status='active' AND r.role_code='system_admin'")->row_array();
		if ( ! $admin) { throw new RuntimeException('Active administrator unavailable.'); }
		$admin['auth_stamp'] = study_credential_stamp($admin);
		$this->load->model('Bank_model');
		$source = 'Karya asli Project Pintar; '.$grade.'/'.$subject.'/'.$topic.'; CP 046/H/KR/2025; '.date('Y-m-d').'.';
		$questions = $this->Bank_model->normalize_rows($rows, 'owned', $source);
		$fingerprints = array_column($questions, 'fingerprint');
		if (count(array_unique($fingerprints)) !== 100) { throw new RuntimeException('Duplicate questions within material.'); }
		$known = $this->Bank_model->rows('SELECT question_id FROM st_bank_questions WHERE fingerprint IN ('.implode(',', array_fill(0, count($fingerprints), '?')).')', $fingerprints);
		if ($known) { throw new RuntimeException('Identical bank questions already exist; review before importing.'); }
		if ($mode === 'check') { echo json_encode(array('status'=>'ready','grade'=>$grade,'subject'=>$subject,'topic'=>$topic,'rows'=>count($questions),'difficulty'=>$counts,'sha256_csv'=>$digest), JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR), PHP_EOL; return; }

		$preview = $this->Bank_model->preview($admin, $questions);
		if ( ! ($preview['ok'] ?? FALSE)) { throw new RuntimeException('Bank preview failed.'); }
		$result = $this->Bank_model->commit($admin, $preview['token'], TRUE);
		if ( ! ($result['ok'] ?? FALSE) || (int)($result['result']['new'] ?? -1) !== 100 || (int)($result['result']['reused'] ?? -1) !== 0) { throw new RuntimeException('Bank import failed; inspect preview and result before retrying.'); }
		echo json_encode(array('status'=>'published','grade'=>$grade,'subject'=>$subject,'topic'=>$topic,'new'=>100,'sha256_csv'=>$digest,'question_ids'=>$result['result']['question_ids']), JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR), PHP_EOL;
	}

	private function grade_code($folder)
	{
		if (preg_match('/\A(?:pengayaan-(?:sd|smp|sma)-)?kelas-(\d{2})-(sd|smp|sma)\z/', $folder, $matches) !== 1) { throw new InvalidArgumentException('Invalid grade.'); }
		return $matches[2].'_'.(int)$matches[1];
	}
}
