<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Migration_Refine_subject_masters extends CI_Migration
{
	private function save_subject($actor, $slug, $name, $status, $sort_order, $description)
	{
		$existing = $this->db->query('SELECT id,name,status FROM st_categories WHERE slug=? FOR UPDATE', array($slug))->row_array();
		$now = gmdate('Y-m-d H:i:s');
		if ($existing)
		{
			if ($existing['name'] !== $name) { throw new RuntimeException('Subject slug already belongs to a different name.'); }
			if ($existing['status'] !== $status)
			{
				$this->db->where('id', $existing['id'])->update('st_categories', array('status' => $status, 'updated_at' => $now));
				$this->audit($actor, 'master.subject_status_changed', (int) $existing['id'], array('slug' => $slug, 'name' => $name, 'status' => $status));
			}
			return (int) $existing['id'];
		}

		$this->db->insert('st_categories', array('name' => $name, 'slug' => $slug, 'description' => $description,
			'sort_order' => $sort_order, 'status' => $status, 'created_at' => $now, 'updated_at' => $now));
		if ($this->db->affected_rows() !== 1) { throw new RuntimeException('Subject master insert failed.'); }
		$id = (int) $this->db->insert_id();
		$this->audit($actor, 'master.subject_created', $id, array('slug' => $slug, 'name' => $name, 'status' => $status));
		return $id;
	}

	private function audit($actor, $event, $id, $details)
	{
		$this->db->insert('st_audit_events', array('actor_user_id' => $actor, 'event_type' => $event,
			'entity_type' => 'subject', 'entity_id' => $id, 'correlation_id' => 'subject-masters-066',
			'details_json' => json_encode($details, JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR), 'created_at' => gmdate('Y-m-d H:i:s')));
		if ($this->db->affected_rows() !== 1) { throw new RuntimeException('Subject audit record failed.'); }
	}

	public function up()
	{
		$admin = $this->db->query("SELECT u.id FROM st_users u JOIN st_user_roles ur ON ur.user_id=u.id JOIN st_roles r ON r.id=ur.role_id WHERE u.id=1 AND u.status='active' AND r.role_code='system_admin' FOR UPDATE")->row_array();
		if ( ! $admin) { throw new RuntimeException('Active system administrator required to update subject masters.'); }
		$actor = (int) $admin['id'];
		if ( ! $this->db->trans_begin()) { throw new RuntimeException('Subject master transaction unavailable.'); }
		try
		{
			// Keep the established general Seni Budaya category and its existing scopes.
			foreach (array(
				array('seni-musik', 'Seni Musik', 'active', 11, 'Mata pelajaran Seni Musik.'),
				array('seni-rupa', 'Seni Rupa', 'active', 12, 'Mata pelajaran Seni Rupa.'),
				array('seni-tari', 'Seni Tari', 'active', 13, 'Mata pelajaran Seni Tari.'),
				array('seni-teater', 'Seni Teater', 'archived', 90, 'Dinonaktifkan dari pilihan mata pelajaran.'),
				array('muatan-lokal', 'Muatan Lokal', 'archived', 91, 'Dinonaktifkan dari pilihan mata pelajaran.'),
				array('pendidikan-kepercayaan', 'Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa', 'archived', 92, 'Dinonaktifkan dari pilihan mata pelajaran.')
			) as $subject)
			{
				$this->save_subject($actor, $subject[0], $subject[1], $subject[2], $subject[3], $subject[4]);
			}

			$religion = $this->db->query("SELECT id FROM st_categories WHERE slug='agama' AND name='Pendidikan Agama' FOR UPDATE")->row_array();
			if ( ! $religion) { throw new RuntimeException('Expected general religion subject master is missing.'); }
			$this->save_subject($actor, 'agama', 'Pendidikan Agama', 'archived', 7, 'Dinonaktifkan dari pilihan mata pelajaran.');

			if ( ! $this->db->trans_status() || ! $this->db->trans_commit()) { throw new RuntimeException('Subject master transaction failed.'); }
		}
		catch (Throwable $error)
		{
			$this->db->trans_rollback();
			throw $error;
		}
	}

	public function down()
	{
		throw new RuntimeException('Preserve imported question scopes and the refined subject master.');
	}
}
