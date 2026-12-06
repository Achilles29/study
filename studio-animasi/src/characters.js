import * as T from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {surfaceMaps,materialSurface} from './surfaces.js';
import {ease,pulse} from './performance.js';

export const CAST = [
  {id:'pijar',name:'Pijar',trait:'Rasa ingin tahu',color:'#2bd5ca',line:'Satu pertanyaan kecil bisa membuka dunia yang besar.',image:'maskot-pijar-v1.webp'},
  {id:'cipta',name:'Cipta',trait:'Berani mencoba',color:'#ffae58',line:'Ide bagus dimulai dari keberanian untuk mencoba.',image:'maskot-cipta-v1.png'},
  {id:'tegar',name:'Tegar',trait:'Terus melangkah',color:'#b0d67e',line:'Pelan-pelan juga sampai. Yang penting, terus belajar.',image:'maskot-tegar-v1.png'},
  {id:'rukun',name:'Rukun',trait:'Tumbuh bersama',color:'#d6a378',line:'Belajar terasa lebih hangat saat kita saling membantu.',image:'maskot-rukun-v1.png'},
  {id:'waskita',name:'Waskita',trait:'Pahami lebih dalam',color:'#eac48d',line:'Bukan hanya tahu jawabannya, pahami juga alasannya.',image:'maskot-waskita-v1.png'},
  {id:'bima',name:'Bima',trait:'Si pencoba',color:'#ffd46b',line:'Kalau kita coba, mungkin ketemu jawabannya!'},
  {id:'nara',name:'Nara',trait:'Si pengamat',color:'#f2a4a4',line:'Tunggu… ada sesuatu yang menarik di sini.'},
];
const materials=new Map(),sphereGeo=new T.SphereGeometry(1,32,24);
export function mat(color,roughness=.86,metalness=0){
  const key=`${color}/${roughness}/${metalness}`;
  if(!materials.has(key))materials.set(key,new T.MeshStandardMaterial({color,roughness,metalness,...surfaceMaps(materialSurface(color))}));
  return materials.get(key);
}
export function ball(parent,color,pos,scale){
  const m=new T.Mesh(sphereGeo,typeof color==='object'?color:mat(color));m.position.set(...pos);m.scale.set(...scale);m.castShadow=Math.max(...scale)>.25;m.receiveShadow=true;parent.add(m);return m;
}
export function box(parent,color,pos,size,r=0){
  const m=new T.Mesh(new T.BoxGeometry(...size),typeof color==='object'?color:mat(color));m.position.set(...pos);m.rotation.y=r;m.castShadow=true;m.receiveShadow=true;parent.add(m);return m;
}
export function tube(parent,color,points,r=.025){
  const m=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(points.map(p=>new T.Vector3(...p))),32,r,8,false),typeof color==='object'?color:mat(color));parent.add(m);return m;
}
export function limb(parent,color,pos,length,width){const g=new T.Group();g.position.set(...pos);parent.add(g);ball(g,color,[0,-length/2,0],[width,length/2+width,width]);return g;}
function articulatedArm(parent,upperColor,skin,pos,upper,lower,width,side){
  const shoulder=limb(parent,upperColor,pos,upper,width),elbow=new T.Group();elbow.position.y=-upper;shoulder.add(elbow);
  ball(elbow,skin,[0,-lower/2,0],[width*.83,lower/2+width*.55,width*.83]);
  ball(elbow,skin,[0,-lower-.06,.025],[width, width*1.05,width*.9]);
  ball(elbow,skin,[-side*width*.72,-lower,.08],[width*.45,width*.55,width*.46]);
  shoulder.userData.elbow=elbow;return shoulder;
}
const CREAM='#fff0d0',INK='#283d40',TEAL='#167d7e';
const depth=(x,y,r)=>typeof r==='function'?r(x,y):r[2]*Math.sqrt(Math.max(.025,1-(x/r[0])**2-(y/r[1])**2));
// A facial mark is a curved, shallow surface on the head, never a stack of eyeballs.
function patch(parent,color,cx,cy,rx,ry,r,lift=.012,shape=null){
  const positions=[0,0,depth(cx,cy,r)+lift],indices=[],rings=8,segments=48;
  for(let ring=1;ring<=rings;ring++)for(let i=0;i<segments;i++){
    const t=i*Math.PI*2/segments,x=Math.cos(t)*rx*ring/rings,y=Math.sin(t)*ry*ring/rings;
    positions.push(x,y,depth(x+cx,y+cy,r)+lift);
    const n=1+(ring-1)*segments+i,next=1+(ring-1)*segments+(i+1)%segments;
    if(ring===1)indices.push(0,n,next);
    else{const inner=n-segments,innerNext=next-segments;indices.push(inner,n,next,inner,next,innerNext);}
  }
  const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(positions,3));geo.setIndex(indices);
  geo.computeVertexNormals();const m=new T.Mesh(geo,typeof color==='object'?color:mat(color));m.position.set(cx,cy,0);parent.add(m);return m;
}
function faceCurve(parent,color,points,r,width=.012,lift=.024){return tube(parent,color,points.map(([x,y])=>[x,y,depth(x,y,r)+lift]),width);}
function eye(head,x,y,size,r,human=false){
  const g=new T.Group();head.add(g);g.position.set(x,y,depth(x,y,r));
  // Local origin at eyelid center keeps blinking attached to the face.
  const add=(color,dx,dy,rx,ry,lift)=>{const p=patch(head,color,x+dx,y+dy,rx,ry,r,lift);head.remove(p);g.add(p);p.position.x-=x;p.position.y-=y;const a=p.geometry.attributes.position;for(let i=0;i<a.count;i++)a.setZ(i,a.getZ(i)-g.position.z);return p;};
  add('#fff9e8',0,0,size,size*1.24,.013);
  const pupil=new T.Group();g.add(pupil);
  for(const item of [
    [human?'#654d3d':'#267c88',-.009,-.012,size*.72,size*1.05,.021],
    [INK,-.008,-.002,size*.56,size*.90,.028],
    ['#ffffff',-size*.26,size*.39,size*.20,size*.23,.036],
  ]){const m=add(...item);g.remove(m);pupil.add(m);}
  const brow=new T.Group(),curve=faceCurve(head,human?'#624534':'#51605a',[[x-size*.8,y+size*1.7],[x-size*.05,y+size*1.90],[x+size*.7,y+size*1.72]],r,human?.014:.016);
  brow.position.set(x,y+size*1.8,depth(x,y+size*1.8,r));head.add(brow);brow.add(curve);curve.position.copy(brow.position).multiplyScalar(-1);brow.userData.home=brow.position.clone();
  return {group:g,pupil,brow};
}
function face(head,{r=[.59,.55,.46],human=false,id='',eyeY=.04,eyeX=.235,eyeSize=.148}={}){
  const eyes=[eye(head,-eyeX,eyeY,eyeSize,r,human),eye(head,eyeX,eyeY,eyeSize,r,human)];
  const mouthY=human?-.225:-.235,half=human?.097:.125;
  const mouth=new T.Group();head.add(mouth);
  const smile=new T.Group();smile.position.set(0,mouthY,depth(0,mouthY,r));mouth.add(smile);
  const curve=faceCurve(smile,human?'#a05b4b':'#7d523d',[[-half,mouthY+.025],[-half*.5,mouthY-.017],[0,mouthY-.03],[half*.55,mouthY-.012],[half,mouthY+.025]],r,.013);curve.position.copy(smile.position).multiplyScalar(-1);
  const open=new T.Group();head.add(open);open.position.set(0,mouthY,depth(0,mouthY,r)+.02);
  const shape=new T.Shape();shape.moveTo(-half,.02);shape.quadraticCurveTo(0,-.006,half,.02);shape.bezierCurveTo(half*.9,-.08,-half*.9,-.08,-half,.02);
  const m=new T.Mesh(new T.ShapeGeometry(shape,20),mat('#854c46'));open.add(m);
  const tongue=ball(open,'#dd9386',[0,-.046,.004],[half*.58,.016,.003]);open.visible=false;
  for(const side of [-1,1])patch(head,human?'#dc9d87':'#eeb18b',side*(eyeX+.12),eyeY-.18,human?.056:.066,.023,r,.014);
  if(id==='waskita'){
    const beak=ball(head,'#eeb74c',[0,-.12,depth(0,-.12,r)+.025],[.084,.103,.075]);beak.rotation.x=-.25;
  }else if(human){ball(head,'#d79e78',[0,-.105,depth(0,-.105,r)+.012],[.041,.052,.032]);}
  else if(['cipta','rukun'].includes(id)){ball(head,'#75472f',[0,-.125,depth(0,-.125,r)+.02],[.071,.048,.04]);}
  else if(id==='tegar'){for(const s of [-1,1])patch(head,'#739f59',s*.06,-.105,.015,.012,r,.016);}
  return {eyes,mouth,smile,open};
}
function feet(body,color){return [-1,1].map(s=>{const l=limb(body,color,[s*.23,.31,0],.16,.13);ball(l,color,[0,-.17,.10],[.18,.115,.25]);return l;});}
function pear(parent,color,y,width,height,depthScale){
  const points=Array.from({length:25},(_,i)=>{const a=i*Math.PI/24;return new T.Vector2(Math.sin(a)*width*(1-.18*Math.cos(a)),y+Math.cos(a)*height);}).reverse();
  const mesh=new T.Mesh(new T.LatheGeometry(points,40),mat(color));mesh.scale.z=depthScale;mesh.castShadow=true;mesh.receiveShadow=true;parent.add(mesh);return mesh;
}
function taperedTail(parent,color,points,radius){
  const curve=new T.CatmullRomCurve3(points.map(p=>new T.Vector3(...p))),geo=new T.TubeGeometry(curve,48,1,14,false),p=geo.attributes.position;
  for(let i=0;i<=48;i++){const c=curve.getPointAt(i/48),rr=radius*(.32+.68*Math.sin(Math.PI*(.08+i/48*.9))**.65);for(let j=0;j<=14;j++){const n=i*15+j;p.setXYZ(n,c.x+(p.getX(n)-c.x)*rr,c.y+(p.getY(n)-c.y)*rr,c.z+(p.getZ(n)-c.z)*rr);}}
  geo.computeVertexNormals();const mesh=new T.Mesh(geo,mat(color));mesh.castShadow=true;parent.add(mesh);return mesh;
}
function mascot(id){
  const root=new T.Group(),body=new T.Group(),head=new T.Group();root.add(body);body.add(head);
  const color={pijar:'#27b8b4',cipta:'#df944e',tegar:'#abd078',rukun:'#b88860',waskita:'#b98b59'}[id];
  const r=id==='tegar'?[.49,.45,.43]:id==='waskita'?[.57,.51,.44]:[.59,.55,.46];
  head.position.set(0,id==='tegar'?1.03:id==='waskita'?1.42:1.53,id==='tegar'?.57:0);
  ball(head,color,[0,0,0],r);
  const extras={},arms=[],legs=[];
  if(id==='tegar'){
    ball(body,'#f4df9d',[0,.42,-.08],[.68,.31,.72]);
    const shell=ball(body,TEAL,[0,.64,-.23],[.74,.56,.83]);
    const rim=new T.Mesh(new T.TorusGeometry(1,.05,8,48),mat('#edcb6a'));rim.rotation.x=Math.PI/2;rim.scale.set(.72,.81,1);rim.position.set(0,.47,-.23);body.add(rim);
    for(const [x,z,s] of [[0,-.3,.25],[-.39,-.3,.19],[.39,-.3,.19],[0,.14,.20],[0,-.72,.19],[-.38,.13,.15],[.38,.13,.15],[-.38,-.65,.15],[.38,-.65,.15]]){
      const y=.64+.56*Math.sqrt(Math.max(.05,1-(x/.74)**2-((z+.23)/.83)**2));const hex=new T.Mesh(new T.CylinderGeometry(s,s,.025,6),mat('#eac66b'));hex.position.set(x,y+.016,z);hex.rotation.z=-x*.7;hex.rotation.x=(z+.23)*.7;body.add(hex);
    }
    for(const x of [-.55,.55])for(const z of [-.65,.36]){const foot=limb(body,color,[x,.39,z],.22,.16);ball(foot,color,[0,-.24,.08],[.19,.12,.23]);for(const q of [-1,0,1])ball(foot,CREAM,[q*.065,-.27,.265],[.037,.047,.026]);legs.push(foot);}
    ball(body,color,[0,.36,-1],[.09,.08,.23]);
    patch(head,'#e9edb0',0,-.19,.37,.17,r,.008);
  }else{
    pear(body,color,.75,id==='waskita'?.54:.43,id==='waskita'?.64:.53,.79);
    const w=id==='waskita'?.54:.43,h=id==='waskita'?.64:.53;
    extras.bellySurface=(x,y)=>{const k=(y-.75)/h,rad=Math.sqrt(Math.max(.02,1-k*k))*w*(1-.18*k);return .79*Math.sqrt(Math.max(.001,rad*rad-x*x));};
    if(id!=='pijar')patch(body,CREAM,0,.72,id==='waskita'?.34:.255,.35,extras.bellySurface,.012);
    arms.push(...[-1,1].map(s=>{const arm=id==='waskita'?limb(body,color,[s*.45,1.04,.02],.32,.18):articulatedArm(body,color,color,[s*.39,1.04,.02],.19,.15,.12,s);arm.rotation.z=s*.15;return arm;}));
    legs.push(...feet(body,id==='waskita'?'#e8b758':color));
  }
  if(['cipta','rukun'].includes(id)){
    patch(head,CREAM,0,-.18,.48,.245,r,.009);
    for(const s of [-1,1]){
      patch(head,CREAM,s*.23,.065,.20,.29,r,.008);
      const ear=ball(head,color,[s*.43,.40,-.06],id==='cipta'?[.155,.24,.115]:[.16,.155,.11]);ear.rotation.z=-s*.16;
      ball(head,CREAM,[s*.43,.41,.035],id==='cipta'?[.093,.15,.028]:[.095,.088,.027]);
    }
    if(id==='cipta'){
      extras.tail=new T.Group();extras.tail.position.set(.13,.36,-.3);body.add(extras.tail);
      const points=[[0,0,0],[.49,.16,-.23],[.93,.68,-.24],[.79,1.28,-.22],[.32,1.53,-.16],[-.04,1.27,-.12],[.13,1.04,-.08]];
      taperedTail(extras.tail,color,points,.43);
      taperedTail(extras.tail,CREAM,[[.62,.40,.035],[.83,.78,.12],[.65,1.24,.15],[.30,1.35,.18],[.13,1.22,.20]],.17);
      for(const s of [-1,1])ball(head,color,[s*.5,-.17,.03],[.17,.09,.1]).rotation.z=s*.3;
      ball(head,color,[.06,.48,-.08],[.12,.2,.10]).rotation.z=-.5;
    }else{
      extras.tail=ball(body,color,[.14,.18,-.43],[.20,.10,.57]);
      const scarf=new T.Mesh(new T.TorusGeometry(.28,.078,10,36),mat(TEAL));scarf.rotation.x=Math.PI/2;scarf.position.y=1.17;body.add(scarf);
      ball(body,TEAL,[.14,.98,.29],[.115,.26,.055]).rotation.z=.28;
      ball(body,TEAL,[.19,1.12,.32],[.092,.08,.06]);
      for(const s of [-1,1])for(let i=0;i<2;i++)faceCurve(head,'#9c7650',[[s*.31,-.20+i*.055],[s*.47,-.2+i*.075],[s*.53,-.19+i*.085]],r,.006);
    }
  }
  if(id==='waskita'){
    for(const s of [-1,1]){
      patch(head,CREAM,s*.21,.0,.275,.385,r,.01);
      const tuft=ball(head,color,[s*.43,.34,-.02],[.11,.21,.075]);tuft.rotation.z=-s*.58;
      for(let i=0;i<3;i++){const f=ball(arms[s<0?0:1],color,[s*.045,-.19-i*.10,.07],[.105,.16,.07]);f.rotation.z=-s*.2;}
    }
    const book=new T.Group();book.position.set(0,.73,.47);body.add(book);book.rotation.x=-.14;
    for(const s of [-1,1]){const page=new T.Group();page.rotation.y=s*.17;book.add(page);box(page,TEAL,[s*.145,0,0],[.29,.43,.065]);box(page,CREAM,[s*.145,.005,.04],[.25,.37,.035]);for(let i=0;i<3;i++)box(page,'#d2bd86',[s*.145,.09-i*.07,.063],[.17,.008,.005]);}box(book,TEAL,[0,0,-.02],[.045,.45,.10]);
  }
  if(id==='pijar'){
    const glow=new T.MeshStandardMaterial({color:'#ffe29a',emissive:'#ffc753',emissiveIntensity:.38,roughness:.8});extras.glow=ball(body,glow,[0,.57,-.21],[.37,.36,.39]);
    patch(body,glow,0,.66,.25,.32,extras.bellySurface,.015);extras.wings=[];
    for(const s of [-1,1]){
      tube(head,'#238f95',[[s*.23,.43,-.02],[s*.31,.74,-.02],[s*.47,.81,.0]],.028);ball(head,glow,[s*.47,.81,0],[.085,.085,.085]);
      const wing=new T.Group();wing.position.set(s*.22,1.0,-.20);body.add(wing);
      const wm=mat('#dcf2df');ball(wing,wm,[s*.34,.25,0],[.48,.25,.042]).rotation.z=s*.65;ball(wing,wm,[s*.29,-.13,0],[.37,.17,.035]).rotation.z=-s*.4;
      tube(wing,'#b4dacd',[[0,0,.025],[s*.28,.25,.048],[s*.6,.43,.03]],.009);extras.wings.push(wing);
    }
  }
  const features=face(head,{r,id,eyeX:id==='tegar'?.195:.235,eyeSize:id==='tegar'?.13:.148});
  return {root,body,head,arms,legs,...features,...extras,focusY:id==='tegar'?.95:1.32};
}
// One continuous cap, with a shaped hairline; no separate cylindrical hair locks.
function hairCap(head,girl){
  const vertices=[],indices=[],rows=22,cols=64;
  for(let i=0;i<=rows;i++)for(let j=0;j<=cols;j++){
    const theta=j/cols*Math.PI*2,front=Math.max(0,Math.cos(theta)),edge=2.0-front*(girl?.91:.91)+front*(.08*Math.sin(theta*3)+.06*Math.cos(theta*5));
    const phi=.001+(edge-.001)*i/rows;
    vertices.push(Math.sin(theta)*Math.sin(phi)*.535,.045+Math.cos(phi)*.58,Math.cos(theta)*Math.sin(phi)*.448-.025);
    if(i<rows&&j<cols){const n=i*(cols+1)+j;indices.push(n,n+cols+1,n+1,n+1,n+cols+1,n+cols+2);}
  }
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(vertices,3));g.setIndex(indices);g.computeVertexNormals();const m=new T.Mesh(g,mat('#45372e'));m.castShadow=true;head.add(m);
}
function human(id){
  const girl=id==='nara',root=new T.Group(),body=new T.Group(),head=new T.Group();root.add(body);body.add(head);head.position.y=2.08;
  const skin=girl?'#e0ae87':'#d8a17b',shirt=girl?'#ce8d7e':'#edc265',pants='#397474';
  pear(body,shirt,1.20,.35,.48,.81);
  const r=[.51,.54,.43];ball(head,skin,[0,0,0],r);
  for(const s of [-1,1])ball(head,skin,[s*.49,-.03,-.01],[.075,.11,.07]);
  ball(body,skin,[0,1.65,0],[.13,.20,.13]);hairCap(head,girl);
  if(girl){
    for(const s of [-1,1]){ball(head,'#45372e',[s*.45,-.16,-.22],[.14,.30,.14]);ball(head,'#d5ad58',[s*.45,-.21,-.10],[.14,.035,.05]);}
    tube(head,'#e7c872',[[-.34,.31,.28],[-.29,.27,.34],[-.23,.24,.38]],.021);
    const bibSurface=(x,y)=>{const k=(y-1.20)/.48,rad=Math.sqrt(Math.max(.02,1-k*k))*.35*(1-.18*k);return .81*Math.sqrt(Math.max(.001,rad*rad-x*x));};
    patch(body,pants,0,1.12,.28,.30,bibSurface,.014);
    box(body,pants,[0,1.32,.265],[.40,.31,.035]);
    for(const s of [-1,1]){tube(body,pants,[[s*.19,1.58,.18],[s*.18,1.43,.26],[s*.18,1.2,.28]],.035);ball(body,'#edc466',[s*.18,1.40,.30],[.025,.025,.012]);}
    faceCurve(head,'#835742',[[-.33,.09],[-.27,.13]],r,.009);
  }else{
    ball(body,shirt,[0,1.54,-.14],[.31,.18,.23]);
    for(const s of [-1,1])tube(body,CREAM,[[s*.10,1.54,.20],[s*.11,1.28,.29]],.011);
    ball(body,'#e2b454',[0,1.04,.26],[.22,.10,.027]);
  }
  const features=face(head,{r,human:true,eyeY:-.015,eyeX:.205,eyeSize:.092});
  const arms=[-1,1].map(s=>articulatedArm(body,shirt,skin,[s*.33,1.48,0],.25,.21,.115,s));
  const legs=[-1,1].map(s=>{const l=limb(body,pants,[s*.17,.86,0],.62,.135);ball(l,CREAM,[0,-.66,.08],[.17,.11,.26]);ball(l,shirt,[0,-.62,.07],[.16,.08,.22]);tube(l,CREAM,[[-.09,-.58,.19],[.09,-.58,.19]],.015);return l;});
  return {root,body,head,arms,legs,...features,focusY:1.68};
}
function mergeStatic(parent,exclude=[]){
  const groups=new Map();
  for(const child of [...parent.children]){if(!child.isMesh||exclude.includes(child))continue;child.updateMatrix();const key=child.material.uuid+child.castShadow;if(!groups.has(key))groups.set(key,{material:child.material,shadow:child.castShadow,parts:[]});let g=child.geometry.clone();if(g.index)g=g.toNonIndexed();if(!g.attributes.uv){const p=g.attributes.position,uv=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){uv[i*2]=p.getX(i)*.5+.5;uv[i*2+1]=p.getY(i)*.5+.5;}g.setAttribute('uv',new T.BufferAttribute(uv,2));}g.applyMatrix4(child.matrix);groups.get(key).parts.push(g);parent.remove(child);}
  for(const {material,shadow,parts} of groups.values()){const g=mergeGeometries(parts,false);for(const p of parts)p.dispose();const m=new T.Mesh(g,material);m.castShadow=shadow;m.receiveShadow=true;parent.add(m);}
}
export function makeCharacter(id){
  const a=['bima','nara'].includes(id)?human(id):mascot(id);a.id=id;a.phase=CAST.findIndex(c=>c.id===id)*1.73;a.headHome=a.head.position.clone();a.legHomes=a.legs.map(l=>l.position.clone());
  for(const p of [a.head,a.body,...a.arms,...a.legs,...a.arms.map(arm=>arm.userData.elbow).filter(Boolean)])mergeStatic(p,[a.tail]);a.root.name=id;return a;
}
const EMOTIONS={neutral:[0,0,1,.7,0],curious:[.02,.16,1.06,.5,-.035],doubt:[.005,-.2,.88,.18,.04],surprised:[.045,.05,1.18,.15,-.045],thinking:[.008,-.12,.9,.2,.06],understood:[.012,0,1,.85,-.02],happy:[.026,.05,.94,1.25,-.025],disappointed:[.005,-.3,.88,-.55,.06]};
export function animateCharacter(a,time,{speaking=false,gesture='idle',energy=0,actions=null,expressions=[{name:'neutral',weight:1}],lookX=0,lookY=0,response=0,accent=0,preparing=0,mouthWidth=1,localTime=time}={}){
  const t=time+a.phase,fly=a.id==='pijar',turtle=a.id==='tegar',owl=a.id==='waskita';
  const breathe=Math.sin(t*1.42)*.0025;
  const facePose=[0,0,0,0,0];let expressionWeight=0;for(const e of expressions){const v=EMOTIONS[e.name]||EMOTIONS.neutral;expressionWeight+=e.weight;v.forEach((n,i)=>facePose[i]+=n*e.weight)}if(expressionWeight>1)facePose.forEach((n,i)=>facePose[i]=n/expressionWeight);
  a.body.position.y=(fly?.12:0)+(fly?Math.sin(t*1.9)*.038:breathe);
  a.body.rotation.set(-response*.025-preparing*.018,lookX*.11,lookX*.01);
  a.body.scale.set(1,1,1);a.head.position.copy(a.headHome);
  a.head.rotation.set(facePose[4]+accent*.035+response*.075,lookX*.34,-lookX*.025);
  const motion=actions||[{gesture,weight:1,time:localTime}];
  const weights={think:0,wave:0,point:0,celebrate:0,walk:0};
  for(const action of motion)if(action.gesture in weights)weights[action.gesture]+=action.weight;
  const beat=accent;
  a.head.rotation.z-=weights.think*.085;
  a.head.rotation.x-=weights.celebrate*.065*pulse(localTime,.75,.7);
  a.body.rotation.z+=weights.celebrate*Math.sin(localTime*2.7)*.025;
  // Asymmetric blink intervals and a brief listener nod, not one shared looping pose.
  const cycle=4.1+(a.phase%1)*2.2,b=((t+.4*Math.sin(t*.17))%cycle+cycle)%cycle;
  const blink=b<.09?1-ease(b/.09):b<.12?0:b<.23?ease((b-.12)/.11):1;
  a.eyes.forEach(({group,pupil,brow},i)=>{group.scale.y=Math.max(.065,blink*facePose[2]);pupil.position.x=lookX*.023;pupil.position.y=lookY*.012;if(brow){brow.position.copy(brow.userData.home);brow.position.y+=facePose[0];brow.rotation.z=(i?-1:1)*facePose[1];}});
  a.smile.scale.y=facePose[3];
  const amount=speaking?T.MathUtils.clamp(energy,0,1):0;
  a.open.visible=amount>.08;a.smile.visible=!a.open.visible;
  a.open.scale.set(mouthWidth,.28+amount*.95,1);
  a.arms.forEach((arm,i)=>{
    const side=i===0?-1:1;arm.rotation.set(owl?-.42:Math.sin(t*.67+i)*.035,lookX*.03,side*(.10+Math.sin(t*.72+i*.7)*.025));
    const elbow=arm.userData.elbow;if(elbow)elbow.rotation.set(-.16,0,side*.03);
    if(speaking){arm.rotation.z+=side*beat*.08;arm.rotation.x-=beat*.07;}
    for(const action of motion){
      const w=action.weight,k=action.time,stroke=pulse(k,.85,.65)+.3*pulse(k,2.0,.5);
      if(action.gesture==='wave'&&i===1){arm.rotation.z+=w*(1.65+Math.sin(k*4.5)*.12);if(elbow){elbow.rotation.x-=w*.4;elbow.rotation.z+=w*.35*Math.sin(k*4.5-.4);}}
      if(action.gesture==='beat'){arm.rotation.x-=w*.22;arm.rotation.z+=side*w*.15;if(elbow)elbow.rotation.x-=w*.35;}
      if(action.gesture==='point'&&!action.target&&i===0){arm.rotation.z-=w*(.45+.18*stroke);arm.rotation.x-=w*.5;if(elbow)elbow.rotation.x-=w*(.7+.18*stroke);}
      if(action.gesture==='think'&&i===1){arm.rotation.z-=w*1.8;arm.rotation.x-=w*.22;if(elbow){elbow.rotation.x-=w*.7;elbow.rotation.z-=w*.28;}}
      if(action.gesture==='celebrate'){arm.rotation.z+=w*side*(owl?.48:.72)*( .65+.35*stroke);if(elbow)elbow.rotation.x-=w*.8;}
    }
  });
  a.legs.forEach((leg,i)=>{
    leg.position.copy(a.legHomes[i]);if(!fly)leg.position.y-=breathe;
    leg.rotation.x=0*Math.sin(t*(turtle?2:3.5)+i*Math.PI)*(turtle?.15:.28);
    leg.position.y+=0*Math.max(0,Math.sin(t*3.5+i*Math.PI))*.06;
  });
  if(a.wings)a.wings.forEach((wing,i)=>{wing.rotation.y=Math.sin(t*14)*(i===0?1:-1)*(.16+.04*Math.sin(t*.8));});
  if(a.tail)a.tail.rotation.y=Math.sin(t*1.25-.55)*.075-lookX*.08;
  if(a.glow)a.glow.material.emissiveIntensity=.32+Math.sin(t*1.5)*.06;
}
