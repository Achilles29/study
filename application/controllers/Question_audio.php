<?php
defined('BASEPATH') OR exit('No direct script access allowed');
require_once dirname(__DIR__).'/libraries/Question_media.php';

/** Immutable, content-addressed recordings for curated question prompts. */
class Question_audio extends CI_Controller
{
 public function play($digest = '')
 {
  $method = $this->input->method(TRUE);
  if (!in_array($method, array('GET','HEAD'), TRUE)) {
   $this->output->set_status_header(405)->set_header('Allow: GET, HEAD');
   return;
  }
  $path = Question_media::audio_file($digest);
  if (!$path) { show_404(); return; }
  $bytes = @file_get_contents($path);
  if (!is_string($bytes) || !hash_equals($digest, hash('sha256', $bytes))) { show_404(); return; }
  $size = strlen($bytes);
  $range = Question_media::audio_range($_SERVER['HTTP_RANGE'] ?? NULL, $size);
  $this->output->set_header('X-Content-Type-Options: nosniff')
   ->set_header('X-Robots-Tag: noindex, nofollow')
   ->set_header('Cache-Control: public, max-age=31536000, immutable')
   ->set_header('Accept-Ranges: bytes');
  if ($range === NULL) {
   $this->output->set_status_header(416)->set_header('Content-Range: bytes */'.$size)->set_output('');
   return;
  }
  list($start,$end,$status) = $range;
  $length = $end - $start + 1;
  if ($status === 206) { $this->output->set_status_header(206)->set_header('Content-Range: bytes '.$start.'-'.$end.'/'.$size); }
  $this->output->set_content_type('audio/mpeg')->set_header('Content-Length: '.$length)
   ->set_output($method === 'HEAD' ? '' : substr($bytes,$start,$length));
 }
}
