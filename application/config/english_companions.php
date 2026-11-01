<?php
defined('BASEPATH') OR exit('No direct script access allowed');
// Editorial links only. These do not migrate content, unlock activities or award course mastery.
$config['english_companions'] = array(
 'topics' => array('introductions'=>'Perkenalan & percakapan','sounds'=>'Huruf & bunyi','objects'=>'Benda & kepemilikan','places'=>'Tempat & arah','numbers'=>'Angka & waktu','daily'=>'Kegiatan sehari-hari','requests'=>'Kemampuan & permintaan','past'=>'Cerita masa lalu','future'=>'Rencana & masa depan','advice'=>'Instruksi & saran','description'=>'Deskripsi & kosakata','passive'=>'Passive Voice'),
 'legacy' => array(
  'hello-english'=>array('units'=>array('F02'),'topic'=>'introductions','parts'=>array('grammar','skills')),
  'alphabet-sounds'=>array('units'=>array('F01'),'topic'=>'sounds','parts'=>array('vocabulary','skills')),
  'my-classroom'=>array('units'=>array('F03','F04'),'topic'=>'objects','parts'=>array('grammar','skills')),
  'numbers-colors'=>array('units'=>array('F05','F06'),'topic'=>'numbers','parts'=>array('grammar','skills')),
  'people-around-me'=>array('units'=>array('F02','F04'),'topic'=>'introductions','parts'=>array('grammar','skills')),
  'my-body-feelings'=>array('units'=>array('F05'),'topic'=>'description','parts'=>array('grammar','skills')),
  'my-home'=>array('units'=>array('F05','A105'),'topic'=>'places','parts'=>array('grammar','skills')),
  'food-drinks'=>array('units'=>array('A101','A102'),'topic'=>'daily','parts'=>array('grammar','skills')),
  'what-i-can-do'=>array('units'=>array('F07','A107'),'topic'=>'requests','parts'=>array('grammar','skills')),
  'my-day'=>array('units'=>array('F06','A103'),'topic'=>'daily','parts'=>array('grammar','skills')),
  'questions-answers'=>array('units'=>array('F08','A102'),'topic'=>'introductions','parts'=>array('grammar','skills')),
  'stage-one-project'=>array('units'=>array('A108'),'topic'=>'introductions','parts'=>array('skills','mission'))
 ),
 'quests' => array(
  'quest-lost-library'=>array('level'=>'a1','topic'=>'requests','units'=>array('F05','A107'),'focus'=>'Meminta izin dengan sopan dan menyebutkan letak benda.'),
  'quest-market-mystery'=>array('level'=>'a2','topic'=>'past','units'=>array('A106','A201'),'focus'=>'Kosakata belanja serta tindakan lampau: found dan gave.'),
  'quest-forest-rescue'=>array('level'=>'a2','topic'=>'advice','units'=>array('A203','A206'),'focus'=>'Mengikuti petunjuk, memakai will dan must saat menolong.'),
  'quest-space-station'=>array('level'=>'a2','topic'=>'numbers','units'=>array('F06','A201','A206'),'focus'=>'Membaca jadwal, mengikuti instruksi, dan menceritakan misi.'),
  'quest-school-festival'=>array('level'=>'a2','topic'=>'future','units'=>array('A107','A201','A203'),'focus'=>'Menyebutkan kemampuan, rencana pentas, dan kejadian lampau.'),
  'quest-ocean-treasure'=>array('level'=>'a2','topic'=>'past','units'=>array('A101','A201'),'focus'=>'Kosakata laut serta perbedaan contains dan returned.'),
  'quest-clockwork-castle'=>array('level'=>'a2','topic'=>'numbers','units'=>array('F07','A103','A201'),'focus'=>'Instruksi, waktu kejadian, serta bentuk lampau woke.'),
  'quest-mountain-camp'=>array('level'=>'a2','topic'=>'advice','units'=>array('F07','A206'),'focus'=>'Mengikuti arah dan memberikan saran menggunakan should.'),
  'quest-dragon-academy'=>array('level'=>'a2','topic'=>'past','units'=>array('A101','A201'),'focus'=>'Membedakan kebiasaan shows dan kejadian lampau brought.'),
  'quest-pirate-islands'=>array('level'=>'a2','topic'=>'places','units'=>array('A105','A201'),'focus'=>'Posisi benda serta tindakan lampau placed dan buried.'),
  'quest-haunted-museum'=>array('level'=>'a2','topic'=>'past','units'=>array('A201','A203'),'focus'=>'Mengenali kejadian lampau dan rencana pemulihan menggunakan will.'),
  'quest-future-city'=>array('level'=>'a2','topic'=>'future','units'=>array('F07','A203','A207'),'focus'=>'Instruksi, need to, serta prediksi tentang kota masa depan.'),
  'quest-sky-kingdom'=>array('level'=>'a2','topic'=>'past','units'=>array('A101','A201'),'focus'=>'Kosakata cuaca dan cerita perjalanan: sailed dan landed.'),
  'quest-jungle-temple'=>array('level'=>'b1','topic'=>'passive','units'=>array('A101','B105'),'focus'=>'Membandingkan tindakan aktif dengan is carved pada petunjuk kuil.'),
  'quest-winter-village'=>array('level'=>'a2','topic'=>'past','units'=>array('A201','A208'),'focus'=>'Menceritakan kejadian berurutan: wrapped, covered, dan worked.')
 )
);
