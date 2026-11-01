<?php
defined('BASEPATH') OR exit('No direct script access allowed');
class Migration_Expand_guest_practice extends CI_Migration
{
 public function up()
 {
  if(!$this->db->field_exists('used_count','st_guest_practice')&&!$this->db->query('ALTER TABLE st_guest_practice ADD used_count TINYINT UNSIGNED NOT NULL DEFAULT 1'))throw new RuntimeException('Guest quota upgrade failed.');
  if(!$this->db->query("CREATE TABLE IF NOT EXISTS st_guest_practice_attempts(id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,ip_key CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,owner_key CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,attempt_no TINYINT UNSIGNED NOT NULL,request_key CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,status VARCHAR(16) NOT NULL DEFAULT 'in_progress',title VARCHAR(200) NOT NULL,snapshot_json MEDIUMTEXT NULL,answers_json TEXT NULL,score TINYINT UNSIGNED NULL,created_at DATETIME NOT NULL,expires_at DATETIME NOT NULL,finished_at DATETIME NULL,UNIQUE KEY guest_attempt_number(ip_key,attempt_no),UNIQUE KEY guest_request(ip_key,request_key),KEY guest_attempt_expiry(expires_at),CONSTRAINT guest_attempt_quota FOREIGN KEY(ip_key) REFERENCES st_guest_practice(ip_key)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4"))throw new RuntimeException('Guest attempts upgrade failed.');
  if(!$this->db->query("INSERT IGNORE INTO st_guest_practice_attempts(ip_key,owner_key,attempt_no,request_key,status,title,snapshot_json,answers_json,score,created_at,expires_at,finished_at) SELECT ip_key,owner_key,1,SHA2(CONCAT('legacy:',ip_key),256),status,title,snapshot_json,answers_json,score,created_at,expires_at,finished_at FROM st_guest_practice"))throw new RuntimeException('Guest history upgrade failed.');
 }
 public function down(){throw new RuntimeException('Preserve guest history and quotas.');}
}
