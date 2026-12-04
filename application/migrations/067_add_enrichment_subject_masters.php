<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Migration_Add_enrichment_subject_masters extends CI_Migration
{
	public function up()
	{
		$admin = $this->db->query("SELECT u.id FROM st_users u JOIN st_user_roles ur ON ur.user_id=u.id JOIN st_roles r ON r.id=ur.role_id WHERE u.id=1 AND u.status='active' AND r.role_code='system_admin'")->row_array();
		if ( ! $admin) { throw new RuntimeException('Active system administrator required.'); }
		$subjects = array(
			array('pengayaan-sains-olimpiade-ipa', 'Pengayaan Sains Olimpiade IPA'),
			array('pengayaan-sosial-olimpiade-ips', 'Pengayaan Sosial Olimpiade IPS'),
			array('informatika-dan-literasi-digital', 'Informatika dan Literasi Digital'),
			array('koding-dan-kecerdasan-artifisial-pradasar', 'Koding dan Kecerdasan Artifisial Pradasar'),
			array('logika-dan-berpikir-kritis', 'Logika dan Berpikir Kritis'),
			array('matematika-olimpiade', 'Pengayaan Matematika Olimpiade'),
			array('sains-olimpiade-ipa', 'Pengayaan Sains Olimpiade IPA SMP'),
			array('sosial-olimpiade-ips', 'Pengayaan Sosial Olimpiade IPS SMP'),
			array('informatika-kompetitif', 'Pengayaan Informatika Kompetitif'),
			array('logika-dan-riset', 'Pengayaan Logika dan Riset'),
			array('sains-olimpiade', 'Pengayaan Sains Olimpiade SMA'),
			array('bumi-antariksa-geografi', 'Pengayaan Bumi, Antariksa, dan Geografi'),
			array('ekonomi-dan-data-sosial', 'Pengayaan Ekonomi dan Data Sosial')
		);
		$now = gmdate('Y-m-d H:i:s');
		if ( ! $this->db->trans_begin()) { throw new RuntimeException('Subject transaction unavailable.'); }
		try
		{
			foreach ($subjects as $index => $subject)
			{
				$existing = $this->db->query('SELECT id,name,status FROM st_categories WHERE slug=? FOR UPDATE', array($subject[0]))->row_array();
				if ($existing)
				{
					if ($existing['name'] !== $subject[1]) { throw new RuntimeException('Existing enrichment subject has a different name.'); }
					if ($existing['status'] !== 'active') { $this->db->where('id', $existing['id'])->update('st_categories', array('status'=>'active', 'updated_at'=>$now)); }
					continue;
				}
				$this->db->insert('st_categories', array('name'=>$subject[1], 'slug'=>$subject[0],
					'description'=>'Jalur pengayaan Project Pintar; bukan mata pelajaran wajib nasional.',
					'sort_order'=>200+$index, 'status'=>'active', 'created_at'=>$now, 'updated_at'=>$now));
				if ($this->db->affected_rows() !== 1) { throw new RuntimeException('Enrichment subject insert failed.'); }
				$this->db->insert('st_audit_events', array('actor_user_id'=>(int)$admin['id'],
					'event_type'=>'master.subject_created', 'entity_type'=>'subject', 'entity_id'=>(int)$this->db->insert_id(),
					'correlation_id'=>'subject-masters-067',
					'details_json'=>json_encode(array('slug'=>$subject[0], 'name'=>$subject[1], 'status'=>'active'), JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR),
					'created_at'=>$now));
				if ($this->db->affected_rows() !== 1) { throw new RuntimeException('Enrichment subject audit failed.'); }
			}
			if ( ! $this->db->trans_status() || ! $this->db->trans_commit()) { throw new RuntimeException('Enrichment subject transaction failed.'); }
		}
		catch (Throwable $error)
		{
			$this->db->trans_rollback();
			throw $error;
		}
	}

	public function down()
	{
		throw new RuntimeException('Preserve enrichment subject masters and imported question scopes.');
	}
}
