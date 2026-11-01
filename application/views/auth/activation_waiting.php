<?php $this->load->view('auth/page_open',array('auth_scene'=>'token')); ?>
<p class="eyebrow">KONFIRMASI EMAILMU</p><h1>Cek email, lalu mulai belajar.</h1>
<p class="pp-form-intro">Pendaftaran lewat email belum mengaktifkan akun secara otomatis. Buka pesan dari Project Pintar, ikuti tautan, lalu pilih <strong>Aktifkan akun saya</strong>.</p>
<?php if($error): ?><p class="alert alert-warning" role="alert"><?php echo html_escape($error); ?></p><?php endif; ?>
<ol class="small ps-3"><li class="mb-2">Periksa kotak masuk, termasuk folder <strong>Spam</strong> atau <strong>Promosi</strong>.</li><li class="mb-2">Konfirmasikan tautan dalam <strong>30 menit</strong>.</li><li>Setelah akun aktif, masuk dengan email dan kata sandimu.</li></ol>
<div class="pp-auth-divider">belum menerima email?</div>
<?php echo form_open('daftar/verifikasi',array('id'=>'activation-resend-form')); ?>
<div class="d-none" aria-hidden="true"><label for="activation-website">Biarkan kosong</label><input name="website" id="activation-website" value="" tabindex="-1" autocomplete="off"></div>
<label class="form-label" for="activation-email">Email saat mendaftar</label><input class="form-control mb-3" id="activation-email" name="email" type="email" value="<?php echo html_escape($email); ?>" autocomplete="email" maxlength="190" required>
<button class="btn btn-primary w-100" type="submit">Kirim ulang email aktivasi</button><?php echo form_close(); ?>
<p class="small text-secondary mt-3">Tunggu setidaknya 60 detik sebelum kirim ulang. Gunakan tautan terbaru yang berhasil diterima.</p>
<p class="small"><a href="<?php echo site_url('aktifkan-akun'); ?>">Sudah punya kode? Masukkan di sini</a>.</p><p class="small mb-0">Sudah aktif? <a href="<?php echo site_url('masuk'); ?>">Masuk ke akun</a>.</p>
<?php $this->load->view('auth/page_close'); ?>
