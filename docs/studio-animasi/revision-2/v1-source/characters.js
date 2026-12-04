import * as T from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';

export const CAST = [
  { id:'pijar', name:'Pijar', trait:'Rasa ingin tahu', color:'#2bd5ca', line:'Satu pertanyaan kecil bisa membuka dunia yang besar.', image:'maskot-pijar-v1.webp' },
  { id:'cipta', name:'Cipta', trait:'Berani mencoba', color:'#ffae58', line:'Ide bagus dimulai dari keberanian untuk mencoba.', image:'maskot-cipta-v1.png' },
  { id:'tegar', name:'Tegar', trait:'Terus melangkah', color:'#b0d67e', line:'Pelan-pelan juga sampai. Yang penting, terus belajar.', image:'maskot-tegar-v1.png' },
  { id:'rukun', name:'Rukun', trait:'Tumbuh bersama', color:'#d6a378', line:'Belajar terasa lebih hangat saat kita saling membantu.', image:'maskot-rukun-v1.png' },
  { id:'waskita', name:'Waskita', trait:'Pahami lebih dalam', color:'#eac48d', line:'Bukan hanya tahu jawabannya, pahami juga alasannya.', image:'maskot-waskita-v1.png' },
  { id:'bima', name:'Bima', trait:'Si pencoba', color:'#ffd46b', line:'Kalau kita coba, mungkin ketemu jawabannya!' },
  { id:'nara', name:'Nara', trait:'Si pengamat', color:'#f2a4a4', line:'Tunggu… ada sesuatu yang menarik di sini.' },
];
const materials = new Map();
export function mat(color, roughness=.64, metalness=0){
  const key=`${color}/${roughness}/${metalness}`;
  if(!materials.has(key)) materials.set(key,new T.MeshStandardMaterial({color,roughness,metalness}));
  return materials.get(key);
}
const sphereGeo = new T.SphereGeometry(1,24,16);
export function ball(parent,color,pos,scale){
  const m=new T.Mesh(sphereGeo,typeof color==='object'?color:mat(color));m.position.set(...pos);m.scale.set(...scale);m.castShadow=Math.max(...scale)>.22;m.receiveShadow=true;parent.add(m);return m;
}
export function box(parent,color,pos,size,r=0){
  const m=new T.Mesh(new T.BoxGeometry(...size),typeof color==='object'?color:mat(color));m.position.set(...pos);m.rotation.y=r;m.castShadow=true;m.receiveShadow=true;parent.add(m);return m;
}
export function tube(parent,color,points,r=.025){
  const curve=new T.CatmullRomCurve3(points.map(p=>new T.Vector3(...p)));
  const m=new T.Mesh(new T.TubeGeometry(curve,24,r,7,false),typeof color==='object'?color:mat(color));m.castShadow=true;parent.add(m);return m;
}
export function limb(parent,color,pos,length,width){
  const g=new T.Group();g.position.set(...pos);parent.add(g);
  ball(g,color,[0,-length/2,0],[width,length/2+width,width]);return g;
}
function eye(head,x,y,z,size=.18){
  const g=new T.Group();g.position.set(x,y,z);head.add(g);
  ball(g,'#fff8df',[0,0,0],[size,size*1.23,size*.46]);
  ball(g,'#237780',[0,-.006,size*.36],[size*.67,size*.84,size*.31]);
  ball(g,mat('#102b37',.2),[0,0,size*.57],[size*.44,size*.65,size*.21]);
  ball(g,'#ffffff',[-size*.16,size*.29,size*.76],[size*.19,size*.23,size*.08]);
  ball(g,'#ffffff',[size*.22,-size*.24,size*.75],[size*.08,size*.09,size*.05]);
  tube(head,'#4c3a32',[[x-size*.7,y+size*1.4,z-.02],[x,y+size*1.65,z],[x+size*.7,y+size*1.4,z-.02]],.025);
  g.traverse(o=>{if(o.isMesh)o.castShadow=false;});
  return g;
}
function face(head,{color,wide=.54,eyeY=.03,eyeZ=.46,eyeSize=.18,human=false}){
  const eyes=[eye(head,-wide/2,eyeY,eyeZ,eyeSize),eye(head,wide/2,eyeY,eyeZ,eyeSize)];
  const nose=ball(head,human?'#c8835c':'#3e3430',[0,eyeY-.17,eyeZ+.04],human?[.075,.09,.10]:[.07,.05,.055]);
  const mouth=new T.Group();head.add(mouth);mouth.position.set(0,eyeY-.29,eyeZ+.015);
  const smile=tube(mouth,'#54392f',[[-.12,.045,0],[-.07,-.005,.02],[0,-.027,.025],[.08,0,.02],[.12,.045,0]],.018);
  const open=ball(mouth,'#5a2c2d',[0,-.015,0],[.105,.10,.035]);open.visible=false;
  const tongue=ball(open,'#f9a0a0',[0,-.35,.9],[.65,.26,.3]);
  for(const side of [-1,1]) ball(head,human?'#e8987c':'#eea18a',[side*(wide/2+.12),eyeY-.17,eyeZ-.035],[.075,.035,.018]);
  return {eyes,mouth,smile,open,nose};
}
function smallFeet(root,color){
  return [-1,1].map(s=>{const leg=limb(root,color,[s*.22,.39,0],.22,.13);ball(leg,color,[0,-.25,.12],[.18,.12,.27]);return leg;});
}
function mascot(id){
  const root=new T.Group(),body=new T.Group(),head=new T.Group();root.add(body);body.add(head);head.position.y=1.48;
  let color={pijar:'#1bb8b6',cipta:'#e48c3b',tegar:'#9bc974',rukun:'#9e6a44',waskita:'#b5814e'}[id];
  const cream='#fff0c9',teal='#167f7c';
  ball(body,color,[0,.8,0],[.43,.55,.35]);
  ball(body,id==='pijar'?'#75d9bf':cream,[0,.77,.29],[.29,.38,.09]);
  ball(head,color,[0,0,0],[.58,.53,.47]);
  if(id==='cipta'||id==='rukun'){
    for(const s of [-1,1]){
      ball(head,color,[s*.43,.4,-.03],id==='cipta'?[.16,.26,.14]:[.19,.19,.12]);
      ball(head,'#dbb284',[s*.43,.42,.08],[.1,id==='cipta'?.16:.11,.035]);
      ball(head,cream,[s*.27,-.21,.25],[.32,.21,.23]);
    }
  }
  if(id==='waskita'){
    for(const s of [-1,1]){
      ball(head,cream,[s*.24,0,.30],[.30,.40,.20]);
      const tuft=ball(head,color,[s*.43,.4,0],[.13,.3,.15]);tuft.rotation.z=-s*.4;
    }
  }
  if(id==='tegar')ball(head,'#c0e49a',[0,-.23,.12],[.5,.26,.39]);
  const features=face(head,{color,wide:id==='pijar'?.48:.49,eyeZ:id==='waskita'?.48:.43,eyeSize:id==='pijar'?.20:.18});
  const arms=[-1,1].map(s=>{const arm=limb(body,color,[s*.42,1.02,.02],.38,.13);arm.rotation.z=s*.22;ball(arm,color,[0,-.41,.02],[.16,.16,.13]);return arm;});
  const legs=smallFeet(body,id==='waskita'?'#e8b54c':color);
  const extras={};
  if(id==='pijar'){
    const glow=new T.MeshStandardMaterial({color:'#ffe286',emissive:'#ffb521',emissiveIntensity:.9,roughness:.36});
    extras.glow=ball(body,glow,[0,.6,-.32],[.35,.42,.39]);
    ball(body,glow,[0,.63,.31],[.27,.25,.13]);
    extras.wings=[];
    for(const s of [-1,1]){
      tube(head,teal,[[s*.22,.4,0],[s*.31,.75,0],[s*.46,.85,.02]],.038);
      ball(head,glow,[s*.46,.85,.02],[.11,.11,.11]);
      const wing=new T.Group();wing.position.set(s*.23,1.04,-.23);body.add(wing);
      const wm=new T.MeshStandardMaterial({color:'#e2fff3',transparent:true,opacity:.76,roughness:.3,side:T.DoubleSide});
      const w=ball(wing,wm,[s*.35,.17,0],[.55,.25,.055]);w.rotation.z=s*.45;
      ball(wing,wm,[s*.24,-.12,0],[.39,.18,.045]).rotation.z=-s*.35;
      extras.wings.push(wing);
    }
  }
  if(id==='cipta'){
    extras.tail=new T.Group();extras.tail.position.set(.25,.55,-.3);body.add(extras.tail);
    tube(extras.tail,color,[[0,0,0],[.65,.05,-.15],[.92,.6,-.12],[.71,1.18,-.08],[.2,1.36,-.1],[-.02,1.04,-.05],[.19,.83,.02]],.29);
    tube(extras.tail,cream,[[.56,.16,.07],[.82,.57,.12],[.65,1.1,.16],[.26,1.19,.14],[.13,1.01,.18]],.075);
    for(const s of [-1,1])ball(head,color,[s*.54,-.19,.03],[.15,.08,.12]).rotation.z=s*.3;
    ball(head,color,[.06,.51,0],[.13,.18,.12]).rotation.z=-.4;
  }
  if(id==='tegar'){
    ball(body,teal,[0,.74,-.23],[.57,.64,.39]);
    for(let i=0;i<6;i++){const a=i*Math.PI/3;ball(body,'#dcb65a',[Math.sin(a)*.42,.75+Math.cos(a)*.45,-.50],[.13,.14,.06]);}
    ball(body,'#e0bb60',[0,.75,-.62],[.18,.21,.035]);
  }
  if(id==='rukun'){
    const scarf=new T.Mesh(new T.TorusGeometry(.31,.09,8,32),mat(teal));scarf.rotation.x=Math.PI/2;scarf.position.y=1.14;body.add(scarf);
    const flap=ball(body,teal,[.19,.96,.32],[.13,.27,.07]);flap.rotation.z=.35;
    for(const s of [-1,1])for(let n=0;n<2;n++)tube(head,'#634c38',[[s*.28,-.23+n*.05,.46],[s*.56,-.25+n*.10,.43]],.009);
    const teeth=box(head,'#fff8e3',[0,-.23,.49],[.12,.09,.03]);
    extras.tail=ball(body,color,[.1,.24,-.45],[.20,.12,.55]);
  }
  if(id==='waskita'){
    features.nose.scale.set(.095,.14,.1);features.nose.material=mat('#e4af3b');
    const book=new T.Group();book.position.set(0,.73,.43);book.rotation.x=-.2;body.add(book);
    box(book,'#167f7c',[0,0,0],[.55,.42,.11]);box(book,cream,[0,.02,.065],[.48,.35,.04]);
    box(book,'#167f7c',[0,0,.1],[.55,.42,.025]);box(book,'#e8c980',[-.21,0,.12],[.025,.36,.01]);
    tube(book,'#e8c980',[[-.09,.07,.12],[0,.1,.12],[.09,.07,.12]],.012);
    for(const s of [-1,1])for(let i=0;i<3;i++)ball(body,cream,[s*(.18+i*.025),.58-i*.11,.29],[.07,.09,.04]);
  }
  return {root,body,head,arms,legs,...features,...extras};
}
function human(id){
  const girl=id==='nara',root=new T.Group(),body=new T.Group(),head=new T.Group();root.add(body);body.add(head);head.position.y=2.27;
  const skin=girl?'#dba177':'#d8a075',hair='#39302c',shirt=girl?'#c57872':'#edb844',pants='#30565c';
  ball(body,shirt,[0,1.35,0],[.40,.54,.25]);
  if(girl){box(body,'#236b68',[0,1.26,.21],[.51,.54,.07]);for(const s of [-1,1])box(body,'#236b68',[s*.19,1.59,.22],[.075,.4,.055]);}
  else {tube(body,'#f8dc8a',[[-.12,1.69,.22],[-.13,1.4,.27]],.015);tube(body,'#f8dc8a',[[.12,1.69,.22],[.14,1.4,.27]],.015);ball(body,'#d8a03e',[0,1.13,.23],[.25,.12,.06]);}
  ball(head,skin,[0,0,0],[.51,.56,.43]);
  const hairCap=ball(head,hair,[0,.17,-.08],[.54,.46,.43]);
  for(const s of [-1,1]){ball(head,skin,[s*.49,-.06,0],[.10,.15,.10]);ball(head,hair,[s*.45,.12,-.09],[.10,.30,.24]);}
  for(let i=0;i<5;i++){const x=-.35+i*.16;const lock=ball(head,hair,[x,.37-Math.sin(i*.75)*.08,.27],[.15,.22,.16]);lock.rotation.z=-.4;}
  if(girl){for(const s of [-1,1]){ball(head,hair,[s*.51,-.15,-.19],[.20,.44,.21]);ball(head,'#f3cb65',[s*.51,.03,-.18],[.22,.055,.22]);}ball(head,'#e6b648',[-.35,.32,.41],[.14,.035,.035]).rotation.z=.4;}
  const features=face(head,{color:skin,wide:.41,eyeY:-.035,eyeZ:.387,eyeSize:.115,human:true});
  const arms=[-1,1].map(s=>{const arm=limb(body,shirt,[s*.37,1.65,0],.52,.13);ball(arm,skin,[0,-.61,.01],[.14,.17,.13]);return arm;});
  const legs=[-1,1].map(s=>{const l=limb(body,pants,[s*.20,.94,0],.70,.15);ball(l,'#fff2d9',[0,-.75,.08],[.19,.12,.30]);ball(l,shirt,[0,-.69,.13],[.18,.07,.26]);return l;});
  return {root,body,head,arms,legs,...features};
}
export function makeCharacter(id){
  const a=['bima','nara'].includes(id)?human(id):mascot(id);a.id=id;a.phase=CAST.findIndex(c=>c.id===id)*1.73;
  // Static facial/body pieces share draw calls; animated joints remain separate.
  for(const parent of [a.head,a.body]){
    const batches=new Map();
    for(const child of [...parent.children]){
      if(!child.isMesh||child===a.tail)continue;
      child.updateMatrix();const key=child.material.uuid+child.castShadow;
      if(!batches.has(key))batches.set(key,{material:child.material,shadow:child.castShadow,parts:[]});
      batches.get(key).parts.push(child.geometry.clone().applyMatrix4(child.matrix));parent.remove(child);
    }
    for(const {material,shadow,parts} of batches.values()){
      const m=new T.Mesh(mergeGeometries(parts,false),material);for(const p of parts)p.dispose();m.castShadow=shadow;m.receiveShadow=true;parent.add(m);
    }
  }
  a.root.name=id;
  return a;
}
export function animateCharacter(a,time,{speaking=false,gesture='idle',energy=1}={}){
  const t=time+a.phase,fly=a.id==='pijar',human=['bima','nara'].includes(a.id);
  a.body.position.y=(fly?.18:0)+Math.sin(t*(fly?2.4:1.8))*(fly?.09:.016);
  a.body.rotation.z=Math.sin(t*1.4)*.018;
  const hop=gesture==='celebrate'?Math.max(0,Math.sin(t*5))*.15:0;a.body.position.y+=hop;
  a.head.rotation.z=Math.sin(t*.9)*.045+(gesture==='think'?.14:0);
  a.head.rotation.y=Math.sin(t*.65)*.09;
  a.head.rotation.x=speaking?Math.sin(t*6)*.035:Math.sin(t*.7)*.018;
  a.eyes.forEach(e=>{const blink=((t%4.7)+4.7)%4.7;e.scale.y=blink<.13?.12:1;});
  a.smile.visible=!speaking;a.open.visible=speaking;
  a.open.scale.y=speaking?.04+Math.abs(Math.sin(t*16))*.07:.01;
  a.arms.forEach((arm,i)=>{
    const s=i===0?-1:1;
    arm.rotation.set(Math.sin(t*2+i)*.05,0,s*.15);
    if(speaking)arm.rotation.z=s*(.25+Math.sin(t*3+i)*.13);
    if(gesture==='wave'&&i===1){arm.rotation.z=2.3+Math.sin(t*9)*.3;arm.rotation.x=-.2;}
    if(gesture==='point'&&i===0){arm.rotation.z=-1.15;arm.rotation.x=-.65;}
    if(gesture==='think'&&i===1){arm.rotation.z=1.5;arm.rotation.x=-1.4;}
    if(gesture==='celebrate'){arm.rotation.z=s*(2.4+Math.sin(t*7)*.2);}
    if(a.id==='waskita'&&gesture==='idle')arm.rotation.x=-.6;
  });
  a.legs.forEach((l,i)=>{l.rotation.x=gesture==='walk'?Math.sin(t*6+i*Math.PI)*.5:0;});
  if(a.wings)a.wings.forEach((w,i)=>{w.rotation.y=Math.sin(t*27)*(i===0?1:-1)*.5;});
  if(a.tail){a.tail.rotation.y=Math.sin(t*2)*.15;}
  if(a.glow)a.glow.material.emissiveIntensity=.7+Math.sin(t*2)*.25;
}
