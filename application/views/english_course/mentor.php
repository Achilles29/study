<?php
 $ec_character=study_brand_characters()[$mentor??'pijar'];
?>
<aside class="ec-mentor" aria-label="Pesan dari <?php echo html_escape($ec_character['name']); ?>">
 <img class="ec-mascot-motion" src="<?php echo study_brand_image($ec_character['pose'],TRUE); ?>" width="100" height="100" loading="lazy" alt="">
 <div><span class="ec-mentor-name"><?php echo html_escape($ec_character['name']); ?> menemanimu</span><p><?php echo html_escape($mentor_message??$ec_character['quote']); ?></p></div>
</aside>
