<?php
defined('BASEPATH') OR exit('No direct script access allowed');
function study_brand_characters()
{
 return array(
  'pijar'=>array('name'=>'Pijar','pose'=>'pijar-menyapa-v2','trait'=>'Rasa ingin tahu','quote'=>'Satu pertanyaan kecil bisa membuka dunia yang besar.'),
  'cipta'=>array('name'=>'Cipta','pose'=>'cipta-berkreasi-v2','trait'=>'Berani mencoba','quote'=>'Ide bagus dimulai dari keberanian untuk mencoba.'),
  'tegar'=>array('name'=>'Tegar','pose'=>'tegar-melangkah-v2','trait'=>'Terus melangkah','quote'=>'Pelan-pelan juga sampai. Yang penting, terus belajar.'),
  'rukun'=>array('name'=>'Rukun','pose'=>'rukun-menyambut-v2','trait'=>'Tumbuh bersama','quote'=>'Belajar terasa lebih hangat saat kita saling membantu.'),
  'waskita'=>array('name'=>'Waskita','pose'=>'waskita-membaca-v2','trait'=>'Pahami lebih dalam','quote'=>'Bukan hanya tahu jawabannya, pahami juga alasannya.')
 );
}
function study_brand_image($pose,$small=FALSE){return base_url('assets/branding/profil/poses/'.$pose.($small?'-160':'').'.webp');}
