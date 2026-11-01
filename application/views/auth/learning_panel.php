<?php
$this->load->helper('branding');$friends=study_brand_characters();$scene=$auth_scene??'register';
$stories=array(
 'register'=>array('label'=>'PETUALANGAN BARUMU','title'=>'Rasa ingin tahu.<br>Awal hal-hal hebat.','copy'=>'Bersama lima sahabat, temukan keseruan belajar dengan caramu sendiri.','character'=>'all'),
 'login'=>array('label'=>'SELAMAT DATANG KEMBALI','title'=>'Teman belajarmu<br>sudah menunggu.','copy'=>'Lanjutkan langkah kecilmu hari ini. Selalu ada hal baru untuk dipahami.','character'=>'rukun'),
 'complete'=>array('label'=>'TINGGAL SELANGKAH LAGI','title'=>'Ide besar dimulai<br>dari langkah kecil.','copy'=>'Lengkapi akunmu, lalu mulai jelajahi ruang untuk rasa ingin tahumu.','character'=>'cipta'),
 'forgot'=>array('label'=>'KITA CARI JALANNYA','title'=>'Lupa sandi?<br>Tenang, ada jalan.','copy'=>'Ambil jeda sebentar. Kita bantu agar kamu bisa kembali belajar.','character'=>'waskita'),
 'token'=>array('label'=>'SIAP MELANGKAH LAGI','title'=>'Satu langkah lagi.<br>Kamu pasti bisa.','copy'=>'Selesaikan konfirmasi akunmu, lalu lanjutkan perjalanan belajarmu.','character'=>'tegar')
);$story=$stories[$scene]??$stories['register'];$this->load->view('components/brand_story',array('story'=>$story,'friends'=>$friends));
