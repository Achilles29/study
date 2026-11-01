<?php $this->load->view('auth/page_open',array('auth_scene'=>'token')); ?>
<p class="eyebrow">TINGGAL SATU KONFIRMASI</p><h1>Aktifkan akun belajarmu.</h1>
<p class="pp-form-intro">Konfirmasi bahwa kamu pemilik email yang digunakan untuk mendaftar. Kamu dapat melakukannya dari perangkat mana pun, tanpa login terlebih dahulu.</p>
<?php if($error): ?><p class="alert alert-warning" role="alert"><?php echo html_escape($error); ?></p><?php endif; ?>
<?php echo form_open('aktifkan-akun',array('id'=>'activation-confirm-form')); ?>
<label class="form-label" for="account-token">Kode aktivasi dari email</label><input class="form-control mb-3" id="account-token" name="token" type="password" minlength="64" maxlength="64" pattern="[a-f0-9]{64}" autocomplete="off" required data-account-token aria-describedby="activation-token-help">
<p id="activation-token-help" class="small text-secondary">Kode terisi otomatis dari tautan email. Jika kosong, tempel kode yang disertakan dalam pesan. Kode berlaku 30 menit dan hanya dapat digunakan sekali.</p>
<button class="btn btn-primary w-100" type="submit">Aktifkan akun saya</button><?php echo form_close(); ?>
<p class="small mt-3 mb-0">Tautan kedaluwarsa? <a href="<?php echo site_url('daftar/verifikasi'); ?>">Minta email aktivasi baru</a>.</p>
<?php $this->load->view('auth/page_close'); ?>
<script src="<?php echo base_url('assets/js/account-token.js?v='.filemtime(FCPATH.'assets/js/account-token.js')); ?>" defer></script>
