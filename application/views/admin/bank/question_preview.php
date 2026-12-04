<?php
$options_text=array_column($record['options'],'option_text');
$layout=Question_media::layout($record['image'],$record['prompt'],$options_text);
$image_url=static function($index)use($record){return site_url('kelola/bank-soal/'.(int)$record['id'].'/gambar'.($index?'/'.(int)$index:''));};
$answer_index=NULL;
foreach($record['options'] as $index=>$option){if($option['is_correct']){$answer_index=$index;break;}}
?>
<section class="container page-section">
 <a class="back-link mb-3" href="<?php echo site_url('kelola/bank-soal'); ?>">Kembali ke bank soal</a>
 <div class="page-heading mb-4">
  <div><p class="eyebrow">Pratinjau soal tersimpan · #<?php echo (int)$record['id']; ?></p><h1 class="h2">Tampilan soal</h1><p class="text-secondary mb-0">Ini adalah isi yang tersimpan di bank soal, termasuk pilihan jawaban dan kuncinya.</p></div>
  <a class="btn btn-outline-primary" href="<?php echo site_url('kelola/bank-soal/'.(int)$record['id']); ?>"><i class="bi bi-pencil-square me-2" aria-hidden="true"></i>Kelola soal</a>
 </div>
 <article class="feature-card">
  <div class="d-flex flex-wrap gap-2 mb-3">
   <?php foreach($record['scopes'] as $scope): ?><span class="badge text-bg-light"><?php echo html_escape($scope['grade_name'].' · '.$scope['subject_name']); ?></span><?php endforeach; ?>
   <span class="badge <?php echo $record['status']==='published'?'text-bg-success':($record['status']==='archived'?'text-bg-secondary':'text-bg-warning'); ?>"><?php echo html_escape(array('published'=>'Aktif','draft'=>'Draft','archived'=>'Arsip')[$record['status']]??$record['status']); ?></span>
  </div>
  <h2 class="h5">Soal</h2>
  <div class="question-rich-text fw-semibold mb-3"><?php echo Question_media::render($record['prompt'],$layout,$image_url,'soal'); ?></div>
  <?php foreach($layout['gallery'] as $index): ?><figure class="mb-3"><img class="img-fluid rounded bank-question-image" src="<?php echo $image_url($index); ?>" alt="Gambar <?php echo (int)$index+1; ?> pendamping soal" loading="lazy"></figure><?php endforeach; ?>
  <?php if($record['question_type']==='essay'): ?><div class="alert alert-info mt-3"><strong>Uraian · pedoman penilaian</strong><p class="mb-0 mt-2"><?php echo nl2br(html_escape($record['answer_key'])); ?></p></div><?php else: ?><h2 class="h5 mt-4">Pilihan jawaban</h2>
  <ol type="A" class="ps-4">
   <?php foreach($record['options'] as $index=>$option): ?><li class="question-rich-text mb-3"><?php echo Question_media::render($option['option_text'],$layout,$image_url,'pilihan '.chr(65+$index)); ?><?php if($option['is_correct']): ?> <span class="badge text-bg-success">Kunci jawaban</span><?php endif; ?></li><?php endforeach; ?>
  </ol>
  <?php if($answer_index!==NULL): ?><div class="alert alert-success mb-0"><strong>Kunci: <?php echo chr(65+$answer_index); ?>.</strong> <?php echo Question_media::render($record['options'][$answer_index]['option_text'],$layout,$image_url,'jawaban benar'); ?></div><?php else: ?><div class="alert alert-warning mb-0">Kunci jawaban belum ditentukan.</div><?php endif; ?>
  <?php endif; ?><?php if(trim((string)$record['explanation'])!==''): ?><section class="mt-4"><h2 class="h5">Pembahasan</h2><p class="mb-0 text-break"><?php echo nl2br(html_escape($record['explanation'])); ?></p></section><?php endif; ?>
 </article>
</section>
