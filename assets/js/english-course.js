(() => {
 'use strict';
 document.querySelectorAll('[data-word-count]').forEach(input=>{
  const target=document.getElementById(input.dataset.wordCount);
  const update=()=>{if(target)target.textContent=`${input.value.trim()?input.value.trim().split(/\s+/u).length:0} kata · Draf belum dikirim.`;};
  input.addEventListener('input',update);update();
 });
 let dirty=false;
 document.querySelectorAll('.ec-answer-form').forEach(form=>{
  form.addEventListener('input',()=>{dirty=true;});
  form.addEventListener('submit',()=>{dirty=false;});
 });
 window.addEventListener('beforeunload',event=>{if(dirty){event.preventDefault();event.returnValue='';}});
 document.querySelectorAll('audio').forEach(player=>player.addEventListener('play',()=>{document.querySelectorAll('audio').forEach(other=>{if(other!==player)other.pause();});}));
})();

// Presentation preferences are local to this browser. They never mark a lesson complete.
(() => {
 'use strict';
 const root=document.querySelector('.ec-learner[data-english-experience]');
 if(!root)return;
 const read=key=>{try{return localStorage.getItem(key);}catch{return null;}};
 const save=(key,value)=>{try{localStorage.setItem(key,value);}catch{/* Reading still works without storage. */}};
 const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
 const motion=root.querySelector('[data-ec-motion]');
 let motionChoice=read('pp-english-motion');
 const setMotion=()=>{
  const on=!reduced.matches&&motionChoice!=='off';root.dataset.motion=on?'on':'off';
  if(motion){motion.hidden=false;motion.setAttribute('aria-pressed',String(on));motion.querySelector('span').textContent=on?'Gerak maskot: aktif':'Gerak maskot: mati';motion.querySelector('i').className='bi '+(on?'bi-pause-circle':'bi-play-circle');motion.disabled=reduced.matches;motion.title=reduced.matches?'Mengikuti pengaturan kurangi gerakan pada perangkat.':'';}
 };
 setMotion();motion?.addEventListener('click',()=>{motionChoice=root.dataset.motion==='on'?'off':'on';save('pp-english-motion',motionChoice);setMotion();});
 reduced.addEventListener?.('change',setMotion);
 const sizes=['comfortable','large','largest'],sizeNames=['Nyaman','Besar','Ekstra besar'];
 let size=Math.max(0,sizes.indexOf(read('pp-english-reading-size')));
 const controls=root.querySelector('[data-ec-text-controls]');
 const setSize=()=>{
  root.dataset.readingSize=sizes[size];if(!controls)return;
  controls.hidden=false;controls.querySelector('[data-ec-text-label]').textContent=sizeNames[size];
  controls.querySelector('[data-ec-text="smaller"]').disabled=size===0;controls.querySelector('[data-ec-text="larger"]').disabled=size===sizes.length-1;
 };
 setSize();controls?.querySelectorAll('[data-ec-text]').forEach(button=>button.addEventListener('click',()=>{size=Math.max(0,Math.min(sizes.length-1,size+(button.dataset.ecText==='larger'?1:-1)));save('pp-english-reading-size',sizes[size]);setSize();}));
 root.querySelectorAll('.ec-nav,.ec-level-nav').forEach(nav=>{const active=nav.querySelector('[aria-current=page]');if(active&&nav.scrollWidth>nav.clientWidth)nav.scrollLeft=Math.max(0,active.offsetLeft-12);});
 const header=document.querySelector('.site-header-member');
 const measureHeader=()=>root.style.setProperty('--ec-header-height',(header?Math.ceil(header.getBoundingClientRect().height):0)+'px');
 measureHeader();if(header&&'ResizeObserver' in window)new ResizeObserver(measureHeader).observe(header);
 const lesson=root.querySelector('[data-ec-lesson]');
 if(lesson){
  const panes=[...lesson.querySelectorAll('[data-lesson-step]')],nav=lesson.querySelector('.ec-steps'),links=[...nav.querySelectorAll('a')];
  const footer=lesson.querySelector('[data-ec-step-footer]'),prev=footer.querySelector('[data-ec-prev]'),next=footer.querySelector('[data-ec-next]'),finish=footer.querySelector('[data-ec-finish]');
  const titles=['Pahami','Dengarkan','Latihan','Terapkan'];let active=0;
  const show=(index,focus=false)=>{
   active=index;
   panes.forEach((pane,i)=>{pane.hidden=i!==index;if(pane.hidden)pane.querySelectorAll('audio').forEach(audio=>audio.pause());});
   links.forEach((link,i)=>{if(i===index)link.setAttribute('aria-current','step');else link.removeAttribute('aria-current');});
   footer.hidden=false;prev.disabled=index===0;next.hidden=index===panes.length-1;finish.hidden=index!==panes.length-1;
   if(!next.hidden)next.textContent='Lanjut: '+titles[index+1]+' →';
   footer.querySelector('[data-ec-step-status]').textContent='Langkah '+(index+1)+' dari '+panes.length;
   if(focus){nav.scrollIntoView({block:'start',behavior:'auto'});panes[index].querySelector('section')?.focus({preventScroll:true});}
  };
  const choose=index=>{const hash='#'+panes[index].dataset.lessonStep;if(location.hash!==hash)history.pushState(null,'',hash);show(index,true);};
  links.forEach((link,i)=>link.addEventListener('click',event=>{if(event.ctrlKey||event.metaKey||event.shiftKey||event.altKey||event.button!==0)return;event.preventDefault();choose(i);}));
  prev.addEventListener('click',()=>choose(Math.max(0,active-1)));next.addEventListener('click',()=>choose(Math.min(panes.length-1,active+1)));
  const fromHash=(focus=false)=>{const index=panes.findIndex(p=>p.dataset.lessonStep===location.hash.slice(1));if(index!==-1)show(index,focus);else if(!location.hash)show(0,focus);};
  show(0);fromHash(true);window.addEventListener('hashchange',()=>fromHash(true));
 }
 root.querySelectorAll('.ec-answer-form[data-ec-exercise]').forEach(form=>{
  const questions=[...form.querySelectorAll('fieldset.eh-question')],status=form.querySelector('[data-ec-answer-status]');
  if(!status)return;
  const update=()=>{const count=questions.filter(q=>[...q.querySelectorAll('input')].some(input=>input.type==='radio'?input.checked:input.value.trim()!=='')).length;const text=count+' dari '+questions.length+' soal terisi. Jawaban belum dikirim.';if(status.textContent!==text)status.textContent=text;};
  form.addEventListener('input',update);update();
 });
})();
