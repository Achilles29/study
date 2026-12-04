<?php
defined('BASEPATH') OR exit('No direct script access allowed');

/** CLI-only reviewed remaining grade8 subjects; isolated digest gate and exact readback. */
class Import_reviewed_smp8_remaining_material extends CI_Controller
{
    private $staged_keys = array();
    private function remove_staged($image) { if (isset($this->staged_keys[$image['storage_key']])) { $this->lesson_image_store->remove($image['storage_key']); unset($this->staged_keys[$image['storage_key']]); } }
	public function index($grade = '', $subject = '', $topic = '', $mode = 'check')
	{
		if (PHP_SAPI !== 'cli' || getenv('STUDY_IMPORT_REVIEWED_SMP8_REMAINING') !== '1' || ! in_array($mode, array('check', 'apply'), TRUE)) { show_404(); exit(1); }
		if ( ! preg_match('/\A(?:pengayaan-smp-)?kelas-08-smp\z/', $grade)
			|| ! preg_match('/\A[a-z0-9-]{2,80}\z/', $subject)
			|| ! preg_match('/\A[0-9]{2}-[a-z0-9-]{2,100}\z/', $topic)) { throw new InvalidArgumentException('Invalid material path.'); }

		if (!in_array($subject, array('bahasa-indonesia','bahasa-inggris','informatika','ips','koding-dan-kecerdasan-artifisial','pendidikan-pancasila','pjok','prakarya-budi-daya','prakarya-kerajinan','prakarya-pengolahan','prakarya-rekayasa','seni-musik','seni-rupa','seni-tari','informatika-kompetitif','logika-dan-riset','matematika-olimpiade','sains-olimpiade-ipa','sosial-olimpiade-ips'), TRUE)) { throw new InvalidArgumentException('Subject outside authorized stage.'); }
		if ($grade !== (in_array($subject, array('informatika-kompetitif','logika-dan-riset','matematika-olimpiade','sains-olimpiade-ipa','sosial-olimpiade-ips'), TRUE) ? 'pengayaan-smp-kelas-08-smp' : 'kelas-08-smp')) { throw new RuntimeException('Curriculum track mismatch.'); }
		$subject_code = array('pendidikan-pancasila'=>'ppkn', 'pjok'=>'penjaskes', 'informatika'=>'tik', 'koding-dan-kecerdasan-artifisial'=>'koding-ka')[$subject] ?? $subject;
		$root = realpath(FCPATH.'docs/kurikulum');
		$grade_folder = preg_replace('/\A(pengayaan-(?:sd|smp|sma))-/', '$1/', $grade);
		$folder = realpath($root.'/'.$grade_folder.'/bank-soal/'.$subject.'/'.$topic);
		if ( ! $folder || strpos($folder, $root.DIRECTORY_SEPARATOR) !== 0) { throw new RuntimeException('Material directory unavailable.'); }
		$csv = $folder.'/impor.csv'; $review_path = $folder.'/review.json';
		if ($mode === 'apply' && is_file($folder.'/import-receipt.json')) { throw new RuntimeException('Published material is frozen; inspect its receipt instead of reimporting.'); }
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
				if ($row['mapel'] !== $subject_code || $row['kelas'] !== $this->grade_code($grade) || ! isset($counts[$row['kesulitan']])) { throw new RuntimeException('Subject, grade, difficulty or image mismatch.'); }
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
		$curriculum_note = strpos($grade, 'pengayaan-') === 0 ? 'Rancangan pengayaan Project Pintar; CP 046/H/KR/2025 sebagai rujukan fase' : 'CP 046/H/KR/2025';
		$source = 'Karya asli Project Pintar; '.$grade.'/'.$subject.'/'.$topic.'; '.$curriculum_note.'; '.date('Y-m-d').'.';
		$this->load->library('lesson_image_store');
		$images = array(); $keep = FALSE;
		try
		{
			$images = $this->stage_images($rows, $review, $folder);
			$questions = $this->Bank_model->normalize_rows($rows, 'owned', $source, $images);
			$fingerprints = array_column($questions, 'fingerprint');
			if (count(array_unique($fingerprints)) !== 100) { throw new RuntimeException('Duplicate questions within material.'); }
			$known = $this->Bank_model->rows('SELECT question_id FROM st_bank_questions WHERE fingerprint IN ('.implode(',', array_fill(0, count($fingerprints), '?')).')', $fingerprints);
			foreach ($known as $record)
            {
                $actual = $this->Bank_model->get($record['question_id']);
                $expected = $questions[array_search($actual['fingerprint'], $fingerprints, TRUE)];
                if ($actual['status'] !== 'published' || $actual['prompt'] !== $expected['prompt'] || $actual['explanation'] !== $expected['explanation'] || $actual['question_difficulty'] !== $expected['question_difficulty'] || count($actual['options']) !== 4) { throw new RuntimeException('Existing question #'.$record['question_id'].' matches item #'.(array_search($actual['fingerprint'], $fingerprints, TRUE)+1).' but content or difficulty differs; reconcile before reuse.'); }
                foreach ($actual['options'] as $j=>$option) { if ($option['option_text'] !== $expected['options'][$j] || (int)$option['is_correct'] !== ($j === $expected['correct'] ? 1 : 0)) { throw new RuntimeException('Existing option order or key differs from reviewed source.'); } }
            }
			if ($mode === 'check') { echo json_encode(array('status'=>'ready','grade'=>$grade,'subject'=>$subject,'topic'=>$topic,'rows'=>count($questions),'expected_new'=>100-count($known),'expected_reused'=>count($known),'images'=>count($images),'difficulty'=>$counts,'sha256_csv'=>$digest), JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR), PHP_EOL; return; }

			$preview = $this->Bank_model->preview($admin, $questions);
			if ( ! ($preview['ok'] ?? FALSE)) { throw new RuntimeException('Bank preview failed.'); }
			$result = $this->Bank_model->commit($admin, $preview['token'], TRUE);
			// Once committed, attachments belong to the database even if later verification fails.
			if ($result['ok'] ?? FALSE) { $keep = TRUE; }
			if ( ! ($result['ok'] ?? FALSE) || (int)($result['result']['new'] ?? -1000) + (int)($result['result']['reused'] ?? -1000) !== 100 || count($result['result']['question_ids'] ?? array()) !== 100) { throw new RuntimeException('Bank import failed; inspect preview and result before retrying.'); }
			$ids = $result['result']['question_ids'];
			foreach ($questions as $i=>$expected)
			{
				$actual = $this->Bank_model->get($ids[$i]);
				if ( ! $actual || $actual['status'] !== 'published' || $actual['fingerprint'] !== $expected['fingerprint'] || $actual['prompt'] !== $expected['prompt'] || $actual['explanation'] !== $expected['explanation'] || $actual['question_difficulty'] !== $expected['question_difficulty'] || count($actual['options']) !== 4) { throw new RuntimeException('Committed question readback mismatch.'); }
				foreach ($actual['options'] as $j=>$option) { if ($option['option_text'] !== $expected['options'][$j] || (int)$option['is_correct'] !== ($j === $expected['correct'] ? 1 : 0)) { throw new RuntimeException('Committed option readback mismatch.'); } }
				$scope = array_filter($actual['scopes'], static function($scope) use ($expected) { return (int)$scope['subject_id'] === $expected['subject_id'] && (int)$scope['grade_id'] === $expected['grade_id'] && $scope['difficulty'] === $expected['difficulty']; });
				if ( ! $scope) { throw new RuntimeException('Committed scope readback mismatch.'); }
			}
			foreach ($images as $image) { if ($this->lesson_image_store->read($image) === FALSE) { throw new RuntimeException('Committed image readback mismatch.'); } }
			// Retain staged files only when referenced by the committed package.
            $used = array(); foreach ($ids as $id) { $q = $this->Bank_model->get($id); if ($q['image']) { foreach (array_merge(array($q['image']), $q['image']['additional_images'] ?? array()) as $im) { $used[$im['storage_key']] = TRUE; if ($this->lesson_image_store->read($im) === FALSE) { throw new RuntimeException('Stored media unreadable.'); } } } }
            foreach ($images as $im) { if (!isset($used[$im['storage_key']])) { $this->remove_staged($im); } }
            $receipt = array('status'=>'published' ,'grade'=>$grade,'subject'=>$subject,'topic'=>$topic,'new'=>(int)$result['result']['new'],'reused'=>(int)$result['result']['reused'],'readback_exact_matches'=>100,'sha256_csv'=>$digest,'sha256_images'=>$review['sha256_images'] ?? array(),'question_ids'=>$ids,'fingerprints'=>$fingerprints);
			if (file_put_contents($folder.'/import-receipt.json', json_encode($receipt, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR).PHP_EOL, LOCK_EX) === FALSE) { throw new RuntimeException('Could not record verified import.'); }
			echo json_encode(array_diff_key($receipt, array('fingerprints'=>TRUE)), JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR), PHP_EOL;
		}
		finally { if ( ! $keep) { foreach ($images as $image) { $this->remove_staged($image); } } }

	}

	/** Decode only checksummed attachments referenced by this material; never scan unrelated folders. */
	private function stage_images($rows, $review, $folder)
	{
		$names = array();
		foreach ($rows as $row)
		{
			foreach (explode('|', $row['gambar']) as $name) { if (trim($name) !== '') { $names[trim($name)] = TRUE; } }
			foreach (array('soal','a','b','c','d') as $field) { foreach (Question_media::references($row[$field]) as $name) { if ( ! ctype_digit($name)) { $names[$name] = TRUE; } } }
		}
		$manifest = $review['sha256_images'] ?? array();
		if ( ! is_array($manifest) || count($names) > 500 || array_diff_key($names, $manifest) || array_diff_key($manifest, $names)) { throw new RuntimeException('Reviewed image manifest differs from references.'); }
		$images = array(); $bytes = 0; $pixels = 0;
		try
		{
			foreach ($names as $name=>$_)
			{
				if ( ! preg_match('/\A[a-zA-Z0-9][a-zA-Z0-9_.-]{0,100}\.(?:png|jpe?g)\z/', $name)) { throw new RuntimeException('Unsafe image basename.'); }
				$path = $folder.'/gambar/'.$name;
				if (is_link($folder.'/gambar') || is_link($path) || ! is_file($path) || realpath($path) !== $path || ! hash_equals((string)$manifest[$name], hash_file('sha256', $path))) { throw new RuntimeException('Image changed after review.'); }
				$bytes += filesize($path); $size = getimagesize($path);
				if ( ! $size) { throw new RuntimeException('Image dimensions unavailable.'); }
				$pixels += $size[0] * $size[1];
				if ($bytes > 33554432 || $pixels > 64000000) { throw new RuntimeException('Image batch limit exceeded.'); }
				// Reuse byte-identical stored media before conversion: re-encoding PNG can change its fingerprint.
                $reusable = NULL;
                $records = $this->Bank_model->rows('SELECT image_json FROM st_bank_questions WHERE image_json LIKE ? LIMIT 100', array('%'.$manifest[$name].'%'));
                foreach ($records as $record) { $bundle = json_decode($record['image_json'], TRUE); foreach (array_merge(array($bundle), $bundle['additional_images'] ?? array()) as $im) { if (($im['sha256'] ?? '') === $manifest[$name] && $this->lesson_image_store->read($im) !== FALSE) { $reusable = $im; unset($reusable['additional_images'], $reusable['text_markers_version']); break 2; } } }
                if ($reusable) { $reusable['original_name'] = $name; $images[$name] = $reusable; continue; }
                $stored = $this->lesson_image_store->from_local_file($path, $name);
				if (($stored['status'] ?? '') !== 'ok') { throw new RuntimeException('Image conversion failed.'); }
				$image = $stored['image']; $image['mime_type'] = str_replace('\\/', '/', $image['mime_type']); $this->staged_keys[$image['storage_key']] = TRUE; $image['original_name'] = $name; $images[$name] = $image;
				$root = realpath((string)getenv('STUDY_MEDIA_ROOT')); $target = $root.'/'.$image['storage_key'];
				if ( ! $root || ! is_file($target) || realpath($target) !== $target || ! chown($target, 'www') || ! chgrp($target, 'www') || ! chmod($target, 0600) || $this->lesson_image_store->read($image) === FALSE) { throw new RuntimeException('Private media ownership or readback failed.'); }
			}
			return $images;
		}
		catch (Throwable $e) { foreach ($images as $image) { $this->remove_staged($image); } throw $e; }
	}



	private function grade_code($folder)
	{
		if (preg_match('/\A(?:pengayaan-(?:sd|smp|sma)-)?kelas-(\d{2})-(sd|smp|sma)\z/', $folder, $matches) !== 1) { throw new InvalidArgumentException('Invalid grade.'); }
		return $matches[2].'_'.(int)$matches[1];
	}
}
