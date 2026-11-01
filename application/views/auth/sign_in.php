<?php $this->load->view('auth/page_open',array('auth_scene'=>'login')); ?>
<p class="eyebrow">LANJUTKAN PERJALANANMU</p><h1>Halo, senang bertemu lagi.</h1><p class="pp-form-intro">Masuk untuk melanjutkan latihan, menemukan materi baru, dan melihat progresmu.</p>
		<?php if ($submit_error): ?><div class="alert alert-warning" role="alert"><?php echo html_escape($submit_error); ?></div><?php endif; ?>
		<?php $this->load->view('auth/google_button', array('google_purpose' => 'login')); ?><div class="pp-auth-divider">atau masuk dengan sandi</div>
		<?php echo form_open('masuk', array('autocomplete' => 'on')); ?>
			<div class="mb-3">
				<label class="form-label" for="identity">Nama pengguna atau email</label>
				<input class="form-control" type="text" name="identity" id="identity" value="<?php echo html_escape(set_value('identity')); ?>" autocomplete="username" maxlength="190" required aria-invalid="<?php echo isset($form_errors['identity']) ? 'true' : 'false'; ?>" <?php echo isset($form_errors['identity']) ? 'aria-describedby="identity-error"' : ''; ?>>
				<?php if (isset($form_errors['identity'])): ?><div class="field-error" id="identity-error"><?php echo html_escape(strip_tags($form_errors['identity'])); ?></div><?php endif; ?>
			</div>
			<div class="mb-3">
				<label class="form-label" for="password">Kata sandi</label>
				<input class="form-control" type="password" name="password" id="password" autocomplete="current-password" maxlength="72" required aria-invalid="<?php echo isset($form_errors['password']) ? 'true' : 'false'; ?>" <?php echo isset($form_errors['password']) ? 'aria-describedby="password-error"' : ''; ?>>
				<?php if (isset($form_errors['password'])): ?><div class="field-error" id="password-error"><?php echo html_escape(strip_tags($form_errors['password'])); ?></div><?php endif; ?>
			</div>
			<p class="text-end small mb-4"><a href="<?php echo site_url('lupa-sandi'); ?>">Lupa kata sandi?</a></p>
			<button class="btn btn-primary btn-lg rounded-pill w-100" type="submit"><i class="bi bi-box-arrow-in-right me-2" aria-hidden="true"></i>Masuk</button>
		<?php echo form_close(); ?>

		<p class="text-center text-secondary mt-4 mb-0">Belum punya akun? <a href="<?php echo site_url('daftar'); ?>">Buat akun</a></p>
<p class="small text-secondary text-center mt-3">Belum verifikasi email? <a href="<?php echo site_url('daftar/verifikasi'); ?>">Kirim ulang aktivasi</a></p>
<?php $this->load->view('auth/page_close'); ?>
