<?php
defined('BASEPATH') OR exit('No direct script access allowed');

/** Explicitly reviewed Grade 1 PJOK revisions, with optimistic version checks and stable IDs. */
class Revise_reviewed_pjok_hard extends CI_Controller
{
    public function index($mode = 'check')
    {
        if (PHP_SAPI !== 'cli' || getenv('STUDY_REVISE_PJOK_HARD') !== '1' || !in_array($mode,array('check','apply'),TRUE)) { show_404(); exit(1); }
        $work = '/tmp/sd1-pjok-hard-review';
        $path = $work.'/proposal.json';
        $digest = hash_file('sha256',$path);
        if ($mode === 'apply' && !hash_equals($digest,(string)getenv('STUDY_REVISE_PJOK_SHA'))) { throw new RuntimeException('Apply digest gate disabled.'); }
        $plan = json_decode(file_get_contents($path),TRUE,512,JSON_THROW_ON_ERROR);
        if (($plan['review_complete'] ?? FALSE) !== TRUE || count($plan['materials'] ?? array()) !== 7) { throw new RuntimeException('Review incomplete.'); }
        $this->load->database(); $this->db->db_debug=FALSE;
        if ($this->db->database !== 'db_study') { throw new RuntimeException('Wrong database.'); }
        $this->load->model('Bank_model');
        $admin=$this->db->query("SELECT u.* FROM st_users u JOIN st_user_roles ur ON ur.user_id=u.id JOIN st_roles r ON r.id=ur.role_id WHERE u.id=1 AND u.status='active' AND r.role_code='system_admin'")->row_array();
        if (!$admin) { throw new RuntimeException('Administrator unavailable.'); }
        $admin['auth_stamp']=study_credential_stamp($admin);
        $pending=array(); $seen=array(); $by_material=array();
        foreach ($plan['materials'] as $index=>$material) {
            $folder=$material['folder'];
            if (!preg_match('/\A0[2-8]-[a-z0-9-]+\z/',$folder) || (int)substr($folder,0,2) !== $index+2 || count($material['replacements'])!==40) { throw new RuntimeException('Unexpected material.'); }
            $base=FCPATH.'docs/kurikulum/kelas-01-sd/bank-soal/pjok/'.$folder;
            if (!hash_equals($material['old_sha256_csv'],hash_file('sha256',$base.'/impor.csv')) || !hash_equals($material['new_sha256_csv'],hash_file('sha256',$work.'/'.$folder.'/impor.csv'))) { throw new RuntimeException('Source CSV changed.'); }
            if (!hash_equals($material['source_sha256'],hash_file('sha256',FCPATH.'scripts/sd1_pjok_review/'.substr($folder,0,2).'-sulit.txt'))) { throw new RuntimeException('Authored source changed.'); }
            $receipt=json_decode(file_get_contents($base.'/import-receipt.json'),TRUE,512,JSON_THROW_ON_ERROR);
            $handle=fopen($base.'/impor.csv','rb'); $headers=fgetcsv($handle,0,',','"',''); $headers[0]=preg_replace('/\A\xEF\xBB\xBF/','',$headers[0]); $rows=array();
            while (($values=fgetcsv($handle,0,',','"',''))!==FALSE) { $rows[]=array_combine($headers,$values); } fclose($handle);
            if (count($rows)!==100) { throw new RuntimeException('Unexpected CSV count.'); }
            foreach ($material['replacements'] as $offset=>$entry) {
                $number=$offset+61; $id=(int)$entry['question_id'];
                if ($entry['number']!==$number || (int)$receipt['question_ids'][$number-1]!==$id || $rows[$number-1]!==$entry['old_row']) { throw new RuntimeException('Question identity drift.'); }
                $old=$this->Bank_model->get($id);
                if (!$old || $old['status']!=='published' || $old['question_difficulty']!=='hard' || count($old['options'])!==4 || count($old['scopes'])!==1) { throw new RuntimeException('Published question or scope drift.'); }
                $scope=$old['scopes'][0];
                $row=$entry['new_row'];
                if ($row['mapel']!=='penjaskes' || $row['kelas']!=='sd_1' || $row['tingkat']!==$entry['old_row']['tingkat'] || $row['kesulitan']!=='sulit' || $row['gambar']!==$entry['old_row']['gambar']) { throw new RuntimeException('Only reviewed hard content may change.'); }
                $images=array();
                if ($row['gambar']!=='') { $images[$row['gambar']]=$old['image']; }
                $q=$this->Bank_model->normalize_rows(array($row),$old['rights_status'],$old['source_note'],$images)[0];
                if ($q['image']!==$old['image'] || (int)$q['subject_id']!==(int)$scope['subject_id'] || (int)$q['grade_id']!==(int)$scope['grade_id'] || $q['difficulty']!==$scope['difficulty']) { throw new RuntimeException('Media or scope changed.'); }
                if (isset($seen[$q['fingerprint']])) { throw new RuntimeException('Duplicate reviewed revisions.'); }
                $seen[$q['fingerprint']]=TRUE;
                $other=$this->Bank_model->rows('SELECT question_id FROM st_bank_questions WHERE fingerprint=? AND question_id<>?',array($q['fingerprint'],$id));
                if ($other) { throw new RuntimeException('Reviewed item duplicates another bank question.'); }
                $already=$old['fingerprint']===$q['fingerprint'];
                if (!$already && ($old['fingerprint']!==$entry['old_fingerprint'] || (int)$old['content_version']!==$entry['old_version'])) { throw new RuntimeException('Concurrent content change; revision stopped.'); }
                if ($already && (int)$old['content_version']!==$entry['old_version']+1) { throw new RuntimeException('Unexpected resumed revision version.'); }
                $pending[]=array('id'=>$id,'q'=>$q,'old'=>$old,'entry'=>$entry,'folder'=>$folder,'already'=>$already);
                $by_material[$folder]=array();
            }
        }
        if (count($pending)!==280) { throw new RuntimeException('Unexpected revision total.'); }
        if ($mode==='check') { echo json_encode(array('status'=>'ready','materials'=>7,'revisions'=>280,'proposal_sha256'=>$digest,'identities_and_scopes_preserved'=>TRUE),JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR),PHP_EOL; return; }
        foreach ($pending as $item) {
            if (!$item['already']) {
                $result=$this->Bank_model->save($admin,$item['id'],(string)$item['old']['content_version'],$item['q'],'published');
                if (empty($result['ok'])) { throw new RuntimeException('Native revision rejected for #'.$item['id']); }
            }
            $actual=$this->Bank_model->get($item['id']); $q=$item['q']; $old=$item['old'];
            if ($actual['status']!=='published' || $actual['fingerprint']!==$q['fingerprint'] || $actual['prompt']!==$q['prompt'] || $actual['explanation']!==$q['explanation'] || $actual['image']!==$old['image'] || $actual['scopes']!==$old['scopes'] || (int)$actual['content_version']!==$item['entry']['old_version']+1) { throw new RuntimeException('Revision readback mismatch.'); }
            foreach ($actual['options'] as $i=>$option) {
                if ($option['id']!==$old['options'][$i]['id'] || $option['option_text']!==$q['options'][$i] || (int)$option['is_correct']!==($i===$q['correct']?1:0)) { throw new RuntimeException('Option readback mismatch.'); }
            }
            $by_material[$item['folder']][]=array('number'=>$item['entry']['number'],'question_id'=>$item['id'],'old_fingerprint'=>$item['entry']['old_fingerprint'],'new_fingerprint'=>$q['fingerprint'],'old_content_version'=>$item['entry']['old_version'],'new_content_version'=>(int)$actual['content_version'],'readback_exact_match'=>TRUE);
            // Journal after each successful native transaction so an interrupted run is resumable.
            file_put_contents($work.'/revision-receipt.json',json_encode(array('status'=>'in_progress','proposal_sha256'=>$digest,'materials'=>$by_material),JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);
        }
        $result=array('status'=>'published_revisions','proposal_sha256'=>$digest,'verified_revisions'=>280,'identities_and_scopes_preserved'=>TRUE,'materials'=>$by_material);
        file_put_contents($work.'/revision-receipt.json',json_encode($result,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);
        echo json_encode(array_diff_key($result,array('materials'=>TRUE)),JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR),PHP_EOL;
    }
}
