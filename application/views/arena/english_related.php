<?php if(!empty($related)): ?>
<aside class="feature-card my-3" aria-label="Materi English Hack terkait">
 <p class="eyebrow"><?php echo $related['kind']==='quest'?'English Quest · pendamping English Hack':'Latihan tambahan Inggris'; ?></p>
 <p><strong>Rekomendasi <?php echo html_escape($related['level_label']); ?></strong> · <?php echo html_escape($related['topic_label']); ?></p>
 <p><?php echo html_escape($related['focus']); ?></p>
 <details<?php echo !empty($run)&&$run['status']==='running'?'':' open'; ?>><summary>Pelajari atau ulangi materi terkait</summary><ul class="mt-2 mb-2"><?php foreach($related['unit_links'] as $linked): ?><li><?php if($linked['available']): ?><a href="<?php echo site_url('belajar/kelas-inggris/unit/'.$linked['id']); ?>"><?php echo html_escape($linked['title']); ?></a><?php else: ?><?php echo html_escape($linked['title']); ?> · belum tersedia<?php endif; ?></li><?php endforeach; ?></ul></details>
 <p class="small text-secondary mb-2">Aktivitas ini dicatat di Arena. Ketuntasan level English Hack mengikuti latihan, tugas, checkpoint, dan proyek akhir kelas.</p>
 <a href="<?php echo site_url('belajar/kelas-inggris/pendamping'); ?>">Lihat semua latihan pendamping</a>
</aside>
<?php endif; ?>
