<?php $auth_scene=$auth_scene??'register'; ?>
<section class="pp-auth pp-auth-<?php echo html_escape($auth_scene); ?>">
 <div class="container"><div class="pp-auth-layout">
 <?php $this->load->view('auth/learning_panel',array('auth_scene'=>$auth_scene)); ?>
 <div class="pp-auth-card">
 <?php if(in_array($auth_scene,array('register','login'),TRUE)): ?><nav class="pp-auth-switch" aria-label="Pilih akses akun"><a href="<?php echo site_url('daftar'); ?>"<?php echo $auth_scene==='register'?' aria-current="page"':''; ?>>Daftar gratis</a><a href="<?php echo site_url('masuk'); ?>"<?php echo $auth_scene==='login'?' aria-current="page"':''; ?>>Masuk</a></nav><?php else: ?><a class="pp-auth-back" href="<?php echo site_url('masuk'); ?>"><i class="bi bi-arrow-left" aria-hidden="true"></i> Kembali ke halaman masuk</a><?php endif; ?>
