<?php
defined('BASEPATH') OR exit('No direct script access allowed');
class Migration_Add_guest_practice extends CI_Migration
{
 public function up()
 {
  if(!$this->db->query("CREATE TABLE IF NOT EXISTS st_guest_practice(ip_key CHAR(64) CHARACTER SET ascii COLLATE ascii_bin PRIMARY KEY, owner_key CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL, status VARCHAR(16) NOT NULL DEFAULT 'in_progress', title VARCHAR(200) NOT NULL, snapshot_json MEDIUMTEXT NULL, answers_json TEXT NULL, score TINYINT UNSIGNED NULL, created_at DATETIME NOT NULL, expires_at DATETIME NOT NULL, finished_at DATETIME NULL, KEY guest_expiry(expires_at)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4"))throw new RuntimeException('Guest practice schema unavailable.');
 }
 public function down(){throw new RuntimeException('Preserve one-time guest quotas.');}
}
