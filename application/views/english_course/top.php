<?php
 defined('BASEPATH') OR exit('No direct script access allowed');
 $this->load->helper('branding');
 $ec_manager=strpos($navigation_view??'','admin/')===0;
 $ec_path=trim($this->uri->uri_string(),'/');
?>
<link rel="stylesheet" href="<?php echo base_url('assets/css/english-hack.css?v='.filemtime(FCPATH.'assets/css/english-hack.css')); ?>">
<link rel="stylesheet" href="<?php echo base_url('assets/css/english-course.css?v='.filemtime(FCPATH.'assets/css/english-course.css')); ?>">
<?php if(!$ec_manager): ?><link rel="stylesheet" href="<?php echo base_url('assets/css/english-experience.css?v='.filemtime(FCPATH.'assets/css/english-experience.css')); ?>"><?php endif; ?>
<div class="container page-section ec-page"><div class="eh ec<?php echo !$ec_manager?' ec-learner':''; ?>" data-english-experience>
<?php if($ec_manager): $this->load->view('admin/english_hack/nav'); else: ?>
<header class="ec-class-header">
 <a class="ec-class-brand" href="<?php echo site_url('belajar/kelas-inggris'); ?>"><img src="<?php echo base_url('assets/images/branding/ico.png'); ?>" width="48" height="48" alt=""><span><strong>English Hack</strong><small>Belajar bersama Project Pintar</small></span></a>
 <button class="ec-motion-toggle" type="button" data-ec-motion aria-pressed="false" hidden><i class="bi bi-pause-circle" aria-hidden="true"></i><span>Gerak maskot: mati</span></button>
</header>
<nav class="ec-nav" aria-label="Navigasi English Hack">
 <?php foreach(array('belajar/kelas-inggris'=>array('Kelas utama','bi-journal-bookmark'),'belajar/kelas-inggris/riwayat'=>array('Progres & karya','bi-bar-chart'),'belajar/kelas-inggris/pendamping'=>array('Latihan pendamping','bi-compass')) as $path=>$item): $active=$ec_path===$path||($path==='belajar/kelas-inggris'&&!in_array($ec_path,array('belajar/kelas-inggris/riwayat','belajar/kelas-inggris/pendamping'),TRUE)); ?>
 <a href="<?php echo site_url($path); ?>"<?php echo $active?' aria-current="page"':''; ?>><i class="bi <?php echo $item[1]; ?>" aria-hidden="true"></i><?php echo $item[0]; ?></a>
 <?php endforeach; ?>
 <a class="ec-arena-link" href="<?php echo site_url('belajar/arena'); ?>">Arena Belajar <i class="bi bi-arrow-up-right" aria-hidden="true"></i></a>
 <?php if(in_array('system_admin',$current_user['roles'],TRUE)): ?><a href="<?php echo site_url('kelola/kelas-inggris'); ?>">Kelola kelas</a><?php endif; ?>
</nav>
<?php endif; ?>
<?php if(!empty($error)): ?><div class="ec-error" role="alert"><?php echo html_escape($error); ?></div><?php endif; ?>
