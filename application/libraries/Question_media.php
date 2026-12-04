<?php
defined('BASEPATH') OR exit('No direct script access allowed');

/** Restricted image markers, never HTML or remote URLs. Stored references are 1-based. */
class Question_media
{
 const MARKER = '/\[GAMBAR:\s*([^\]\r\n]+?)\s*\]/iu';
 const CANONICAL = '/\[GAMBAR:([1-9][0-9]{0,2})\]/';
 const AUDIO = '/\[SUARA:([a-f0-9]{64})\]/';

 /** Audio references are content hashes, never paths or external URLs. */
 public static function audio_references($text)
 {
  preg_match_all(self::AUDIO, $text, $matches);
  $rest = preg_replace(self::AUDIO, '', $text);
  if (preg_match('/\[\s*SUARA\b/iu', $rest)) {
   throw new RuntimeException('Penanda suara tidak valid. Gunakan penanda rekaman yang tersedia.');
  }
  return $matches[1];
 }

 public static function audio_file($digest)
 {
  if (!is_string($digest) || !preg_match('/\A[a-f0-9]{64}\z/', $digest) || !defined('FCPATH')) { return NULL; }
  $directory = realpath(FCPATH.'assets/question-audio');
  $candidate = FCPATH.'assets/question-audio/'.$digest.'.mp3';
  if (!$directory || is_link($candidate) || !is_file($candidate)) { return NULL; }
  $path = realpath($candidate);
  $size = filesize($candidate);
  if (!$path || strpos($path, $directory.DIRECTORY_SEPARATOR) !== 0 || !$size || $size > 3145728) { return NULL; }
  $actual = @hash_file('sha256', $path);
  if (!is_string($actual) || !hash_equals($digest, $actual)) { return NULL; }
  // The production PHP runtime does not necessarily have the fileinfo
  // extension. Validate an optional ID3 header and an MPEG audio frame.
  $bytes = @file_get_contents($path);
  if (!is_string($bytes) || strlen($bytes) < 100) { return NULL; }
  $offset = 0;
  if (substr($bytes, 0, 3) === 'ID3') {
   if (strlen($bytes) < 10) { return NULL; }
   $tag_size = 0;
   for ($i=6; $i<=9; $i++) {
    $value = ord($bytes[$i]);
    if ($value > 127) { return NULL; }
    $tag_size = ($tag_size << 7) | $value;
   }
   $offset = 10 + $tag_size + ((ord($bytes[5]) & 0x10) ? 10 : 0);
  }
  if (strlen($bytes) <= $offset + 4) { return NULL; }
  $a=ord($bytes[$offset]); $b=ord($bytes[$offset+1]); $c=ord($bytes[$offset+2]);
  return $a === 255 && ($b & 224) === 224 && ($b & 24) !== 8 && ($b & 6) !== 0
   && ($c & 240) !== 0 && ($c & 240) !== 240 && ($c & 12) !== 12 ? $path : NULL;
 }

 /** Resolve one HTTP byte range; NULL means the range is unsatisfiable. */
 public static function audio_range($header, $size)
 {
  if (!is_int($size) || $size < 1) { return NULL; }
  if ($header === NULL || $header === '') { return array(0, $size-1, 200); }
  if (!is_string($header) || strlen($header) > 128 || !preg_match('/\Abytes=([0-9]*)-([0-9]*)\z/', trim($header), $m)) { return NULL; }
  if ($m[1] === '' && $m[2] === '') { return NULL; }
  if ($m[1] === '') {
   $suffix = (int)$m[2];
   if ($suffix < 1) { return NULL; }
   return array(max(0, $size-$suffix), $size-1, 206);
  }
  $start = (int)$m[1];
  $end = $m[2] === '' ? $size-1 : min($size-1, (int)$m[2]);
  return $start >= $size || $end < $start ? NULL : array($start, $end, 206);
 }

 public static function references($text)
 {
  preg_match_all(self::MARKER, $text, $matches);
  $rest = preg_replace(self::MARKER, '', $text);
  if (preg_match('/\[\s*GAMBAR\b/iu', $rest)) {
   throw new RuntimeException('Penanda gambar belum lengkap. Gunakan [GAMBAR: nama.png] dan tutup dengan ].');
  }
  return array_map('trim', $matches[1]);
 }

 public static function compile($text, $names)
 {
  self::references($text);
  return preg_replace_callback(self::MARKER, static function($m) use ($names) {
   $ref = trim($m[1]);
   if (preg_match('/\A[1-9][0-9]{0,2}\z/', $ref)) {
    $index = (int)$ref - 1;
    if (!isset($names[$index])) { throw new RuntimeException('Nomor gambar '.$ref.' tidak tersedia pada lampiran soal ini.'); }
   } else {
    $index = array_search($ref, $names, TRUE);
    if ($index === FALSE) { throw new RuntimeException('Lampirkan gambar dengan nama persis: '.$ref); }
   }
   return '[GAMBAR:'.($index+1).']';
  }, $text);
 }

 public static function indexes($text, $enabled)
 {
  if (!$enabled) { return array(); }
  preg_match_all(self::CANONICAL, $text, $m);
  return array_values(array_unique(array_map(static function($n){return (int)$n-1;}, $m[1])));
 }

 /** Only non-sensitive rendering metadata may leave the snapshot model. */
 public static function layout($image, $prompt, $options)
 {
  $count = $image ? 1 + count($image['additional_images'] ?? array()) : 0;
  $enabled = ($image['text_markers_version'] ?? NULL) === 1;
  $used = self::indexes(implode("\n", array_merge(array($prompt), $options)), $enabled);
  return array('enabled'=>$enabled, 'count'=>$count,
   'gallery'=>$count ? array_values(array_diff(range(0,$count-1), $used)) : array());
 }

 public static function render($text, $layout, $image_url, $context='soal')
 {
  $escape = static function($s){return htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');};
  $images = !empty($layout['enabled']);
  if (!$images && !preg_match(self::AUDIO, $text)) { return nl2br($escape($text)); }
  $pattern = $images
   ? '/(\[GAMBAR:[1-9][0-9]{0,2}\]|\[SUARA:[a-f0-9]{64}\])/'
   : '/(\[SUARA:[a-f0-9]{64}\])/';
  $parts = preg_split($pattern, $text, -1, PREG_SPLIT_DELIM_CAPTURE);
  $html = '';
  foreach ($parts as $part) {
   if (preg_match('/\A\[SUARA:([a-f0-9]{64})\]\z/', $part, $m)) {
    if (!self::audio_file($m[1])) {
     $html .= '<span class="text-danger">Rekaman soal tidak tersedia.</span>';
    } else {
     $relative = 'soal/suara/'.$m[1];
     $url = function_exists('site_url') ? site_url($relative) : '/'.$relative;
     $html .= '<audio controls preload="none" style="max-width:100%" aria-label="Rekaman '.$escape($context).'">'.
      '<source src="'.$escape($url).'" type="audio/mpeg">Peramban ini tidak mendukung pemutaran audio.</audio>';
    }
   } elseif ($images && preg_match('/\A\[GAMBAR:([1-9][0-9]{0,2})\]\z/', $part, $m)) {
    $index = (int)$m[1]-1;
    if ($index >= $layout['count']) {
     $html .= '<span class="text-danger">[Gambar tidak tersedia]</span>';
    } else {
     $html .= '<img class="question-inline-image" src="'.$escape($image_url($index)).
      '" alt="'.$escape('Gambar '.$m[1].' pada '.$context).'" loading="lazy">';
    }
   } else { $html .= nl2br($escape($part)); }
  }
  return $html;
 }
}
