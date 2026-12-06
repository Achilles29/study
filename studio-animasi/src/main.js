import {createWorld} from './world.js';
import {CAST} from './characters.js';
import {shotAt,srt,validateRecipe} from './timeline.js';
import {composite} from './compositor.js';
import {StudioAudio,sliceAudio} from './audio.js';
import {normalizeEpisode} from './direction.js';

const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],canvas=$('#stage'),ctx=canvas.getContext('2d',{alpha:false});
const state={time:0,playing:false,started:false,explore:false,focus:null,gesture:'idle',expression:'neutral',camera:'auto',format:'landscape',lighting:'sunset',sound:true,exporting:false,ambient:0,audition:null};
let world,episode,original,audio,last=0,lastDraw=0,lastShot='',toastTimer,downloadURL=null,exportAbort=null,playStartTime=0,playStartOffset=0,dirty=true;
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
const timeText=t=>`${String(Math.floor(t/60)).padStart(2,'0')}:${String(Math.floor(t%60)).padStart(2,'0')}`;
function toast(message){$('#toast').textContent=message;$('#toast').classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(()=>$('#toast').classList.remove('show'),4200);}
function avatar(c,container){container.replaceChildren();container.style.background=c.color;const img=new Image();img.src=`assets/portraits/${c.id}-v2.png`;img.alt=c.name;container.append(img);}
function download(blob,name){const url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),60_000);}
function showModal(html){$('#modal-body').innerHTML=html;$('#modal').showModal();}
function escapeHTML(s){return s.replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
function currentShot(t=state.time){return shotAt(episode,t);}
function updateSelection(){
  const s=currentShot(),c=CAST.find(c=>c.id===(state.explore&&state.focus?state.focus:s.speaker));
  $('#speaker-name').textContent=c.name;$('#speaker-trait').textContent=c.trait;avatar(c,$('#speaker-avatar'));
  $('#dialogue').textContent='“'+(state.explore?(episode.voiceCast?.[c.id]?.sample.text||c.line):s.text)+'”';$('#shot-number').textContent=state.explore?'3D':`${String(episode.shots.indexOf(s)+1).padStart(2,'0')} / ${String(episode.shots.length).padStart(2,'0')}`;
  $('#selection-kind').textContent=state.explore?'SAHABAT TERPILIH':'ADEGAN TERPILIH';
  $('#voice-preview').disabled=!episode.voiceCast?.[c.id]&&!episode.shots.some(shot=>shot.speaker===c.id);$('#voice-preview').title=$('#voice-preview').disabled?'Tokoh ini menjadi pendengar pada episode ini.':'Dengarkan dialog terpilih';
  $('#expression').value=state.explore?state.expression:(s.expression||'directed');
  $('#scene-purpose').textContent=s.purpose||s.intent||'';
  $('#gesture').value=state.explore?state.gesture:s.gesture;
  $('#camera').value=state.explore?state.camera:s.camera;
  $$('.shot').forEach(b=>{const selected=b.dataset.id===s.id;b.classList.toggle('selected',selected);b.setAttribute('aria-current',selected?'step':'false');});
  $$('.cast-card').forEach(b=>b.classList.toggle('selected',state.explore&&b.dataset.id===state.focus));
  $('#scene-pill').innerHTML=state.explore?'JELAJAH 3D':`${String(episode.shots.indexOf(s)+1).padStart(2,'0')} <span>/</span> ${String(episode.shots.length).padStart(2,'0')}`;
  $('#explore').classList.toggle('active',state.explore);$('#explore span').textContent=state.explore?'Kembali ke cerita':'Jelajahi dunia';
  $('#timeline-hint').textContent=state.explore?'Geser panggung untuk memutar kamera':'Pilih adegan untuk melompat';
  lastShot=s.id;
}
function updateTransport(){
  $('#play use').setAttribute('href',state.playing?'#i-pause':'#i-play');$('#play').setAttribute('aria-label',state.playing?'Jeda episode':'Putar episode');
  $('#time').innerHTML=`${timeText(state.time)} <span>/ ${timeText(episode.duration)}</span>`;$('#scrubber').value=state.time;
  for(const b of $$('.shot')){const s=episode.shots.find(s=>s.id===b.dataset.id);b.style.setProperty('--progress',`${Math.max(0,Math.min(1,(state.time-s.start)/s.duration))*100}%`);}
}
function setSize(quality=720){const portrait=state.format==='portrait',square=state.format==='square';const w=portrait?quality:square?quality:Math.round(quality*16/9/2)*2,h=portrait?Math.round(quality*16/9/2)*2:quality;canvas.width=w;canvas.height=h;world.resize(w,h);canvas.className=portrait?'portrait':square?'square':'';dirty=true;}
function renderAt(t,{clean=false,forceStory=false}={}){
  const shot=currentShot(t),explore=forceStory?false:state.explore,welcome=!forceStory&&!state.started&&!state.explore;
  const audition=explore?state.audition:null,drawTime=audition?Math.max(0,audio.context.currentTime-audition.startedAt):t;
  world.render(drawTime,{audition:audition?.shot,shot:welcome?null:shot,episode,focus:explore?state.focus:null,cameraMode:welcome?'wide':explore?state.camera:'auto',gesture:state.gesture,expression:state.expression,explore:explore||welcome});
  composite(ctx,world.renderer.domElement,{time:t,shot,episode,explore,focus:state.focus,welcome,subtitles:true});
  dirty=false;
}
let playGeneration=0,previewUntil=null;
function pause(){const hadAudition=state.audition;state.audition=null;dirty=true;previewUntil=null;playGeneration++;state.playing=false;audio?.stop();if(episode)updateTransport();if(hadAudition&&world)renderAt(state.ambient);}
async function play(){
  if(!world||state.exporting)return;
  if(state.playing){pause();return;}
  if(state.time>=episode.duration-.05)state.time=0;
  state.audition=null;audio.stop();state.explore=false;state.started=true;const generation=++playGeneration;
  $('#play').disabled=true;
  try{if(state.sound){await audio.prepare();if(generation!==playGeneration)return;await audio.play(state.time);}}
  catch(e){toast(e.message+' Episode diputar tanpa suara.');}
  finally{$('#play').disabled=false;}
  if(generation!==playGeneration){audio.stop();return;}
  state.playing=true;last=performance.now();playStartTime=last;playStartOffset=state.time;updateSelection();updateTransport();
}
function seek(t){const resume=state.playing;pause();state.time=Math.max(0,Math.min(episode.duration,t));state.started=true;state.explore=false;updateSelection();updateTransport();renderAt(state.time);if(resume)play();}
function chooseCast(id){pause();state.explore=true;state.started=true;state.focus=id;state.gesture='idle';state.expression='neutral';state.camera='auto';$('#camera').value='auto';world.resetOrbit();updateSelection();renderAt(state.ambient);}
function saveLocal(){try{localStorage.setItem('projectpintar.studio.v5',JSON.stringify(recipe()));}catch{}}
function recipe(){return {version:2,episode:episode.id,format:state.format,lighting:state.lighting,shots:episode.shots.map(({id,camera,gesture,expression})=>({id,camera,gesture,expression:expression||'directed'}))};}
function applyRecipe(input){const r=validateRecipe(input,original);for(const config of r.shots){Object.assign(episode.shots.find(s=>s.id===config.id),config);}setLighting(r.lighting);setFormat(r.format);updateSelection();saveLocal();}
function setLighting(value){state.lighting=value;world.lighting(value);dirty=true;for(const id of ['sunset','night']){$('#'+id).classList.toggle('selected',id===value);$('#'+id).setAttribute('aria-pressed',String(id===value));}$('#lighting-label').textContent=value==='night'?'MALAM':'SENJA';saveLocal();}
function setFormat(format){if(state.exporting)return;state.format=format;$$('[data-format]').forEach(b=>{b.classList.toggle('selected',b.dataset.format===format);b.setAttribute('aria-pressed',String(b.dataset.format===format));});setSize(540);renderAt(state.explore||!state.started?state.ambient:state.time);saveLocal();}
function buildUI(){
  $('#episode-title').textContent=episode.title;$('#episode-summary').textContent=episode.subtitle||'';$('#scene-count').textContent=episode.shots.length+' adegan';document.title=episode.title+' · Studio Project Pintar';
  $('#scrubber').max=episode.duration;$('#pilot-duration').textContent=episode.publishedPreview?.label||'Arsip edisi sebelumnya'; $('#duration-tag').textContent=`${Math.round(episode.duration)} detik`;
  episode.shots.forEach((s,i)=>{const b=document.createElement('button');b.className='shot';b.dataset.id=s.id;b.setAttribute('aria-label',`Adegan ${i+1}, ${s.speaker}, ${timeText(s.start)}`);b.innerHTML=`<span class="shot-number">${String(i+1).padStart(2,'0')}</span><span class="shot-name">${CAST.find(c=>c.id===s.speaker).name}</span><span class="shot-time">${timeText(s.start)}</span>`;b.onclick=()=>seek(s.start);$('#timeline').append(b);});
  CAST.forEach(c=>{const b=document.createElement('button');b.className='cast-card';b.dataset.id=c.id;b.setAttribute('aria-label',`Lihat ${c.name} dalam 3D`);b.innerHTML=`<div class="cast-portrait"></div><strong>${c.name}</strong><small>${c.trait}</small>`;avatar(c,b.firstElementChild);b.onclick=()=>chooseCast(c.id);$('#cast-strip').append(b);});
  $('#play').onclick=play;$('#restart').onclick=()=>seek(0);$('#scrubber').oninput=e=>seek(Number(e.target.value));
  $('#sound').onclick=async()=>{state.sound=!state.sound;$('#sound').setAttribute('aria-pressed',String(state.sound));$('#sound').setAttribute('aria-label',state.sound?'Matikan suara':'Aktifkan suara');if(!state.sound)audio.stop();else if(state.playing){pause();await play();}toast(state.sound?'Suara aktif':'Suara dimatikan pada pratinjau');};
  $('#explore').onclick=()=>{pause();state.started=true;state.explore=!state.explore;state.focus=null;world.resetOrbit();updateSelection();renderAt(state.explore?state.ambient:state.time);};
  $('#camera').onchange=e=>{const value=e.target.value;world.resetOrbit();if(state.explore){state.camera=value;}else{state.started=true;const s=currentShot();s.camera=value==='auto'?original.shots.find(x=>x.id===s.id).camera:value;state.camera='auto';saveLocal();}renderAt(state.explore?state.ambient:state.time);};
  $('#gesture').onchange=e=>{if(state.explore)state.gesture=e.target.value;else{state.started=true;currentShot().gesture=e.target.value;saveLocal();}renderAt(state.explore?state.ambient:state.time);};
  $('#expression').onchange=e=>{if(state.explore)state.expression=e.target.value;else{currentShot().expression=e.target.value;saveLocal();}renderAt(state.explore?state.ambient:state.time);};
  $('#voice-preview').onclick=async()=>{pause();const id=state.explore?state.focus:currentShot().speaker;
    if(state.explore&&episode.voiceCast?.[id]){
      const shot=episode.voiceCast[id].sample,generation=++playGeneration;
      try{const startedAt=await audio.audition(shot,()=>generation===playGeneration);if(startedAt!==null){state.audition={shot,startedAt};dirty=true;}}
      catch(error){if(generation===playGeneration)toast(error.message);}return;
    }
    const shot=state.explore?episode.shots.find(s=>s.speaker===id):currentShot();if(!shot)return;seek(shot.start);state.sound=true;$('#sound').setAttribute('aria-pressed','true');$('#sound').setAttribute('aria-label','Matikan suara');await play();if(state.playing)previewUntil=shot.start+shot.duration;};
  $('#sunset').onclick=()=>setLighting('sunset');$('#night').onclick=()=>setLighting('night');
  $$('[data-format]').forEach(b=>b.onclick=()=>setFormat(b.dataset.format));
  $('#snapshot').onclick=()=>{if(state.exporting)return;const sample=state.explore||!state.started?state.ambient:state.time;setSize(1080);renderAt(sample);canvas.toBlob(blob=>{if(blob)download(blob,`project-pintar-${state.focus||'rumah-pintar'}.png`);setSize(540);},'image/png');toast('Foto disiapkan dalam resolusi tinggi.');};
  $('#fullscreen').onclick=async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await $('#stage-shell').requestFullscreen();}catch{toast('Layar penuh belum tersedia di browser ini.');}};
  $('#cinema-photo').onclick=showCinemaPhoto;
  $('#studio-tab').onclick=()=>{$('#stage-shell').scrollIntoView({behavior:reduced?'instant':'smooth',block:'start'});};
  $('#cast-tab').onclick=showCast;$('#script-tab').onclick=showScript;$('#help').onclick=showHelp;$('#recipe').onclick=showRecipe;$('#export').onclick=showExport;
  $('#modal .modal-close').onclick=()=>{if(state.exporting){toast('Batalkan render sebelum menutup panel.');return;}$('#modal').close();};
  $('#modal').addEventListener('cancel',e=>{if(state.exporting)e.preventDefault();});
  $('#recipe-file').onchange=async e=>{const f=e.target.files[0];if(!f)return;try{if(f.size>30000)throw new Error('Berkas skenario terlalu besar.');applyRecipe(JSON.parse(await f.text()));toast('Skenario dimuat.');$('#modal').close();}catch(error){toast(error.message);}finally{e.target.value='';}};
  let dragging=null;canvas.addEventListener('pointerdown',e=>{if(!state.explore||state.exporting)return;dragging={x:e.clientX,y:e.clientY};canvas.setPointerCapture(e.pointerId);});
  canvas.addEventListener('pointermove',e=>{if(!dragging)return;world.orbit.yaw-=(e.clientX-dragging.x)*.006;world.orbit.pitch-=(e.clientY-dragging.y)*.004;dragging={x:e.clientX,y:e.clientY};dirty=true;});canvas.addEventListener('pointerup',()=>dragging=null);canvas.addEventListener('pointercancel',()=>dragging=null);
  canvas.addEventListener('wheel',e=>{if(!state.explore)return;e.preventDefault();world.orbit.zoom=Math.max(.65,Math.min(1.8,world.orbit.zoom+e.deltaY*.001));dirty=true;},{passive:false});
  document.addEventListener('keydown',e=>{if(e.code==='Space'&&!$('#modal').open&&!/INPUT|SELECT|TEXTAREA|BUTTON/.test(e.target.tagName)){e.preventDefault();play();}});
  document.addEventListener('visibilitychange',()=>{if(document.hidden&&!state.exporting)pause();});
  world.renderer.domElement.addEventListener('webglcontextlost',e=>{e.preventDefault();pause();exportAbort?.abort();toast('Koneksi grafis terhenti. Muat ulang studio untuk melanjutkan.');});
}
function showCast(){showModal('<p class="eyebrow">KENAL LEBIH DEKAT</p><h2 class="modal-title">Tujuh cara untuk penasaran.</h2><p class="modal-copy">Lima maskot resmi Project Pintar dan dua teman baru. Pilih seorang sahabat untuk melihat gerakannya di panggung.</p><div class="modal-grid" id="cast-grid"></div>');CAST.forEach(c=>{const b=document.createElement('button');b.className='modal-character';b.innerHTML=`<div class="cast-portrait"></div><h3>${c.name}</h3><p>${c.trait}<br>“${c.line}”</p>`;avatar(c,b.firstElementChild);b.onclick=()=>{$('#modal').close();chooseCast(c.id);};$('#cast-grid').append(b);});}
function showScript(){showModal(`<p class="eyebrow">EPISODE 001 · ${Math.round(episode.duration)} DETIK</p><h2 class="modal-title">${escapeHTML(episode.title)}</h2><p class="modal-copy">${escapeHTML(episode.subtitle||'Dialog dan adegan mengikuti rekaman episode.')}</p><div id="script-rows"></div><div class="modal-actions"><button id="srt-download">Unduh subtitle .SRT</button></div>`);episode.shots.forEach(s=>{const b=document.createElement('button');b.className='script-row';b.innerHTML=`<span>${timeText(s.start)}</span><div><strong>${CAST.find(c=>c.id===s.speaker).name}</strong><p>${escapeHTML(s.text)}</p></div>`;b.onclick=()=>{$('#modal').close();seek(s.start);};$('#script-rows').append(b);});$('#srt-download').onclick=()=>download(new Blob([srt(episode)],{type:'text/plain;charset=utf-8'}),episode.id+'.srt');}
function showHelp(){showModal('<p class="eyebrow">SELAMAT DATANG DI STUDIO</p><h2 class="modal-title">Kamu sutradaranya.</h2><ol class="help-list"><li>Tekan <b>Putar</b> untuk melihat cerita dengan suara, musik, dan subtitle. Tombol spasi juga bisa digunakan.</li><li>Pilih kartu adegan untuk melompat. Ubah gerakan tokoh atau kamera; pilihanmu tersimpan di browser ini.</li><li>Pilih salah satu sahabat untuk melihat model 3D dari dekat. Geser panggung untuk memutar kamera, gulir untuk mendekat.</li><li>Pilih senja atau malam dan rasio 9:16, 16:9, atau 1:1. Ambil foto atau buat video dari episode.</li><li>Menu <b>Skenario</b> menyimpan pengaturan adegan sebagai JSON untuk dipakai kembali.</li></ol><p class="modal-copy">Setiap sahabat mempunyai suara tersendiri. Pilih kartu karakter lalu tekan Dengar untuk membandingkan suaranya. Rekaman tersimpan untuk diputar dan dirender ulang. Gerak mulut mengikuti energi suara dan berhenti saat jeda; belum mengikuti setiap fonem. Kelima model maskot mengacu pada karakter resmi Project Pintar.</p>');}
function showRecipe(){showModal('<p class="eyebrow">BAWA CERITAMU</p><h2 class="modal-title">Simpan. Buka. Mainkan lagi.</h2><p class="modal-copy">Skenario menyimpan pilihan gerakan dan kamera tiap adegan, rasio video, serta suasana. Naskah dan suara episode tetap mengikuti paket pilot. Salinan otomatis juga tersimpan di browser ini.</p><div class="modal-actions"><button id="save-recipe">Unduh skenario JSON</button><button id="open-recipe" class="secondary">Buka skenario</button><button id="reset-recipe" class="secondary">Pulihkan bawaan</button></div>');$('#save-recipe').onclick=()=>download(new Blob([JSON.stringify(recipe(),null,2)],{type:'application/json'}),episode.id+'-skenario.json');$('#open-recipe').onclick=()=>$('#recipe-file').click();$('#reset-recipe').onclick=()=>{episode=structuredClone(original);state.camera='auto';$('#camera').value='auto';setLighting('sunset');setFormat('landscape');saveLocal();updateSelection();toast('Pengaturan bawaan dipulihkan.');};}
function showExport(){
  pause();showModal(`<p class="eyebrow">DARI PANGGUNG KE LAYAR</p><h2 class="modal-title">Ceritanya siap dibawa pulang.</h2><p class="modal-copy">Episode lengkap · ${Math.round(episode.duration)} detik · ${state.format==='portrait'?'9:16':state.format==='square'?'1:1':'16:9'}. Video dirender per frame agar gerakan tetap utuh. Biarkan tab terbuka sampai selesai.</p><label class="control-label" for="export-range">Bagian cerita</label><select id="export-range"><option value="all">Episode lengkap</option>${episode.openingRange?`<option value="opening">Pembuka + percakapan · ${episode.openingRange.duration.toFixed(1)} detik</option>`:""}<option value="sample">Potongan acuan · ${(episode.previewRange?.duration||12).toFixed(1)} detik</option><option value="shot">Adegan terpilih</option></select><div class="export-options"><div><label class="control-label" for="export-quality">Resolusi</label><select id="export-quality"><option value="720">HD · 720p</option><option value="1080">Full HD · 1080p</option><option value="480">Ringan · 480p</option><option value="360">Draf · 360p</option></select></div><div><label class="control-label" for="export-sound">Audio</label><select id="export-sound"><option value="yes">Dialog + musik</option><option value="no">Tanpa suara</option></select></div></div><div class="progress-bar"><span id="export-progress"></span></div><p class="export-status" id="export-status">MP4 jika encoder tersedia; WebM menjadi pilihan otomatis bila diperlukan.</p><div class="modal-actions"><button id="start-export">Mulai render</button><button id="cancel-export" class="secondary" hidden>Batalkan</button><a id="download-video" hidden>Unduh video</a></div>`);
  $('#start-export').onclick=runExport;$('#cancel-export').onclick=()=>exportAbort?.abort();
}
async function runExport(){
  if(state.exporting)return;state.exporting=true;pause();exportAbort=new AbortController();
  const status=$('#export-status'),progress=$('#export-progress'),quality=Number($('#export-quality').value),withSound=$('#export-sound').value==='yes';
  $('#start-export').disabled=true;$('#cancel-export').hidden=false;$('#download-video').hidden=true;$('#export-quality').disabled=true;$('#export-sound').disabled=true;
  const selected=$('#export-range').value,shot=currentShot(),range=selected==='shot'?{start:shot.start,duration:shot.duration}:selected==='opening'&&episode.openingRange?episode.openingRange:selected==='sample'?(episode.previewRange||{start:0,duration:Math.min(12,episode.duration)}):{start:0,duration:episode.duration};
  $('#export-range').disabled=true;
  const previousCamera=state.camera;state.camera='auto';setSize(quality);
  try{
    status.textContent='Menyiapkan suara dan encoder…';
    const mixed=withSound?sliceAudio(await audio.prepare(),range.start,range.duration):null;
    const {encodeVideo}=await import('./export.js');
    const result=await encodeVideo({canvas,duration:range.duration,render:t=>renderAt(t+range.start,{forceStory:true}),audio:mixed,signal:exportAbort.signal,onProgress:(p,ext)=>{progress.style.width=`${p*100}%`;status.textContent=`Merender ${ext.toUpperCase()} · ${Math.round(p*100)}%`;}});
    if(downloadURL)URL.revokeObjectURL(downloadURL);downloadURL=URL.createObjectURL(result.blob);
    const a=$('#download-video');a.href=downloadURL;a.download=`${episode.id}-${selected}-${state.format}.${result.extension}`;a.textContent=`Unduh ${result.extension.toUpperCase()} · ${(result.blob.size/1024/1024).toFixed(1)} MB`;a.hidden=false;status.textContent='Selesai. Video sudah berisi subtitle'+(withSound?', dialog, dan musik.':'.');
  }catch(e){status.textContent=e.name==='AbortError'?'Render dibatalkan. Kamu bisa mencoba lagi.':`Belum berhasil: ${e.message}`;}
  finally{state.exporting=false;state.camera=previousCamera;exportAbort=null;setSize(540);renderAt(state.explore?state.ambient:state.time);$('#start-export').disabled=false;$('#cancel-export').hidden=true;$('#export-quality').disabled=false;$('#export-sound').disabled=false;$('#export-range').disabled=false;}
}
function showCinemaPhoto(){
  pause();showModal('<p class="eyebrow">FOTO SINEMATIK</p><h2 class="modal-title">Cahaya yang memantul.</h2><p class="modal-copy">Satu foto dengan path tracing, cahaya langit asli, dan pantulan antarpermukaan. Pratinjau serta video memakai render cepat. Waktu tunggu bergantung pada perangkat.</p><label class="control-label" for="photo-quality">Resolusi</label><select id="photo-quality"><option value="480">480p · coba cepat</option><option value="720" selected>720p</option></select><label class="control-label" for="photo-samples">Kualitas cahaya</label><select id="photo-samples"><option value="16">16 sampel · uji tampilan</option><option value="64" selected>64 sampel · lebih halus</option></select><p id="photo-status" role="status">Foto menggunakan pose dan sudut kamera yang sedang dipilih.</p><div class="modal-actions"><button id="start-photo" class="primary">Render foto PNG</button><button id="cancel-photo" hidden>Batalkan</button><a id="download-photo" hidden>Unduh PNG</a></div>');
  $('#start-photo').onclick=async()=>{
    if(state.exporting)return;
    state.exporting=true;exportAbort=new AbortController();$('#start-photo').disabled=true;$('#cancel-photo').hidden=false;$('#download-photo').hidden=true;$('#photo-quality').disabled=true;$('#photo-samples').disabled=true;
    const t=state.explore||!state.started?state.ambient:state.time;
    $('#cancel-photo').onclick=()=>exportAbort?.abort();
    try{
      setSize(Number($('#photo-quality').value));renderAt(t);$('#photo-status').textContent='Menyiapkan cahaya dan permukaan…';
      const {tracePhoto}=await import('./photo.js');
      const photo=await tracePhoto(world,{samples:Number($('#photo-samples').value),signal:exportAbort.signal,onProgress:p=>$('#photo-status').textContent=`Menghitung pantulan cahaya · ${Math.round(p*100)}%`});
      const output=document.createElement('canvas');output.width=canvas.width;output.height=canvas.height;
      composite(output.getContext('2d'),photo,{time:t,shot:currentShot(t),episode,explore:state.explore,focus:state.focus,welcome:!state.started&&!state.explore,subtitles:true});
      const blob=await new Promise(resolve=>output.toBlob(resolve,'image/png'));if(!blob)throw new Error('Foto belum dapat disimpan.');
      if(downloadURL)URL.revokeObjectURL(downloadURL);downloadURL=URL.createObjectURL(blob);
      const link=$('#download-photo');link.href=downloadURL;link.download='project-pintar-foto-sinematik.png';link.hidden=false;$('#photo-status').textContent='Selesai. Foto PNG siap diunduh.';
    }catch(error){$('#photo-status').textContent=error.name==='AbortError'?'Render foto dibatalkan.':error.message;}
    finally{state.exporting=false;exportAbort=null;setSize(540);renderAt(t);$('#start-photo').disabled=false;$('#cancel-photo').hidden=true;$('#photo-quality').disabled=false;$('#photo-samples').disabled=false;}
  };
}
function frame(now){requestAnimationFrame(frame);const dt=Math.min(.10,(now-last)/1000);last=now;if(!world||state.exporting||document.hidden)return;if(state.playing){state.time=Math.min(episode.duration,playStartOffset+(now-playStartTime)/1000);dirty=true;if(previewUntil!==null&&state.time>=previewUntil){state.time=previewUntil-.001;pause();}else if(state.time>=episode.duration)pause();}if(state.audition){dirty=true;if(audio.context.currentTime-state.audition.startedAt>=state.audition.shot.duration)pause();}if(!reduced||state.playing)state.ambient+=dt;if(now-lastDraw<33)return;lastDraw=now;if(currentShot().id!==lastShot)updateSelection();updateTransport();if(dirty||state.playing||(!reduced&&(state.explore||!state.started)))renderAt(state.explore||!state.started?state.ambient:state.time);}
async function boot(){
  try{
    const response=await fetch('episodes/diskon.json');if(!response.ok)throw new Error('Episode belum dapat dimuat.');episode=normalizeEpisode(await response.json());original=structuredClone(episode);audio=new StudioAudio(episode);
    world=createWorld();await world.ready;buildUI();setSize(540);
    try{const saved=localStorage.getItem('projectpintar.studio.v5');if(saved)applyRecipe(JSON.parse(saved));}catch{toast('Skenario tersimpan tidak cocok. Memakai pengaturan bawaan.');}
    renderAt(0);updateSelection();updateTransport();$('#loading').hidden=true;$('#play').disabled=false;$('#export').disabled=false;
    requestAnimationFrame(frame);
    // Read-only deterministic hooks used by local visual/export acceptance tests.
    window.pintarStudio={state,world,get episode(){return episode;},get audio(){return audio;},pause,play,recipe,applyRecipe,setSize,seek,chooseCast,setFormat,setLighting,renderAt,ready:true};
  }catch(e){$('#loading').innerHTML='<span class="loading-orbit">✦</span><h2>Studio belum bisa dibuka</h2><p></p><button class="primary" onclick="location.reload()">Coba lagi</button>';$('#loading p').textContent=e.message+' Gunakan browser dengan WebGL aktif.';console.error(e);}
}
boot();
