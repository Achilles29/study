<div class="eh-two ec-companion-cards">
<?php foreach($packs as $pack): ?>
<article class="eh-card ec-unit-card" data-companion="<?php echo html_escape($pack['slug']); ?>">
 <p class="eh-label"><?php echo $pack['kind']==='quest'?'English Quest · Cerita':'Latihan tambahan · Stage 1'; ?></p>
 <h3><?php echo html_escape($pack['title']); ?></h3>
 <div class="eh-tags"><span class="eh-tag">Rekomendasi <?php echo html_escape($pack['level_label']); ?></span><span class="eh-tag"><?php echo html_escape($pack['topic_label']); ?></span></div>
 <p><?php echo html_escape($pack['focus']); ?></p>
 <p class="eh-small"><?php echo $pack['completed']?'✓ Aktivitas pernah diselesaikan':'Belum diselesaikan'; ?><?php if($pack['best_score']!==NULL): ?> · hasil terbaik <?php echo (float)$pack['best_score']; ?>%<?php endif; ?></p>
 <?php if(!empty($show_unit_links)): ?><details><summary>Materi English Hack terkait</summary><ul class="ec-linked-units"><?php foreach($pack['unit_links'] as $linked): ?><li><?php if($linked['available']): ?><a href="<?php echo site_url('belajar/kelas-inggris/unit/'.$linked['id']); ?>"><?php echo html_escape($linked['title']); ?></a><?php else: ?><?php echo html_escape($linked['title']); ?> · belum tersedia<?php endif; ?></li><?php endforeach; ?></ul></details><?php endif; ?>
 <div class="eh-actions mt-3"><?php if(!$pack['available']): ?><span class="ec-badge ec-badge-waiting">Sedang dijeda</span><?php elseif(!$pack['unlocked']): ?><span class="ec-badge ec-badge-waiting">Selesaikan aktivitas prasyarat</span><a class="eh-btn" href="<?php echo site_url($pack['kind']==='quest'?'belajar/arena/game/english-quest':'belajar/arena/game/kelas-inggris?versi=lama'); ?>">Lihat urutan</a><?php else: ?><a class="eh-btn" href="<?php echo site_url('belajar/arena/pilih/'.$pack['slug']); ?>"><?php echo $pack['completed']?'Ulangi aktivitas':'Lihat aktivitas'; ?></a><?php endif; ?></div>
</article>
<?php endforeach; ?>
</div>
