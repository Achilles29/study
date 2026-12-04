import * as T from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {makeCharacter,animateCharacter,ball,box,tube,mat,CAST} from './characters.js';

function cyl(parent,color,pos,top,bottom,height,segments=48){const m=new T.Mesh(new T.CylinderGeometry(top,bottom,height,segments),mat(color));m.position.set(...pos);m.castShadow=true;m.receiveShadow=true;parent.add(m);return m;}
function textTexture(text,sub='',bg='#14675e',fg='#fff0cc',width=1024,height=384){
  const c=document.createElement('canvas');c.width=width;c.height=height;const x=c.getContext('2d');x.fillStyle=bg;x.fillRect(0,0,width,height);x.strokeStyle='#d9b562';x.lineWidth=5;x.strokeRect(16,16,width-32,height-32);x.fillStyle=fg;x.textAlign='center';x.font=`bold ${height*.27}px Georgia`;x.fillText(text,width/2,height*.49);x.font=`${height*.10}px sans-serif`;x.fillText(sub,width/2,height*.76);const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;return tx;
}
function sign(parent,text,sub,pos,width=3,height=1,bg){
  const b=box(parent,'#774d37',pos,[width+.13,height+.13,.13]);
  const plane=new T.Mesh(new T.PlaneGeometry(width,height),new T.MeshStandardMaterial({map:textTexture(text,sub,bg),roughness:.8}));plane.position.set(pos[0],pos[1],pos[2]+.075);parent.add(plane);return plane;
}
function plant(parent,x,z,size=1){
  const g=new T.Group();g.position.set(x,.1,z);g.scale.setScalar(size);parent.add(g);
  cyl(g,'#ce8661',[0,.24,0],.31,.22,.48,16);cyl(g,'#e6aa7e',[0,.46,0],.34,.34,.10,16);
  for(let i=0;i<6;i++){const a=i*2.4;const leaf=ball(g,i%2?'#3a8062':'#64a578',[Math.cos(a)*.18,.77+i*.045,Math.sin(a)*.18],[.16,.38,.09]);leaf.rotation.z=Math.cos(a)*.7;leaf.rotation.x=Math.sin(a)*.5;}
}
function tree(parent,x,z,s=1){
  const g=new T.Group();g.position.set(x,0,z);g.scale.setScalar(s);parent.add(g);
  cyl(g,'#7c5a3e',[0,1.4,0],.14,.26,2.8,10);
  tube(g,'#7c5a3e',[[0,1.3,0],[-.6,2.2,0],[-.65,2.8,0]],.10);
  ball(g,'#467b55',[0,3.0,0],[1.15,1.3,1.02]);ball(g,'#62925a',[-.68,2.9,.15],[.8,.85,.78]);ball(g,'#79a36a',[.65,3.22,.1],[.77,.93,.77]);
  for(let i=0;i<4;i++)ball(g,'#f2bb58',[Math.sin(i*2.2)*.83,2.8+Math.cos(i*1.2)*.48,.7],[.11,.12,.11]);
}
function mergeScenery(root){
  root.updateMatrixWorld(true);const batches=new Map();
  root.traverse(o=>{if(!o.isMesh)return;const key=o.material.uuid;if(!batches.has(key))batches.set(key,{material:o.material,parts:[]});batches.get(key).parts.push(o.geometry.clone().applyMatrix4(o.matrixWorld));});
  root.clear();
  for(const {material,parts} of batches.values()){const geometry=mergeGeometries(parts,false);for(const p of parts)p.dispose();const m=new T.Mesh(geometry,material);m.castShadow=true;m.receiveShadow=true;root.add(m);}
}
function house(parent){
  const g=new T.Group();g.position.set(-2,0,-4.1);parent.add(g);
  box(g,'#e6cba1',[0,1.8,0],[5.8,3.6,3.1]);
  box(g,'#40786d',[0,.28,1.65],[6.6,.55,1.4]);
  for(let i=0;i<2;i++)box(g,'#cbb98b',[0,.1+i*.14,2.1-i*.3],[3.3,.2,.8]);
  box(g,'#e3b876',[0,3.5,.1],[6.1,.2,3.5]);
  const roof=new T.Mesh(new T.ConeGeometry(4.6,1.65,4),mat('#c57450'));roof.position.set(0,4.3,0);roof.rotation.y=Math.PI/4;roof.scale.z=.66;roof.castShadow=true;g.add(roof);
  for(const side of [-1,1]){
    box(g,'#23685d',[side*1.83,1.91,1.59],[1.03,1.5,.12]);
    box(g,new T.MeshStandardMaterial({color:'#ffdaa0',emissive:'#ffc273',emissiveIntensity:.42}),[side*1.83,1.91,1.67],[.82,1.29,.05]);
    box(g,'#23685d',[side*1.83,1.91,1.72],[.065,1.32,.06]);box(g,'#23685d',[side*1.83,1.91,1.72],[.86,.065,.06]);
    box(g,'#38765f',[side*1.83,1.03,1.87],[1.26,.22,.48]);
    for(let i=0;i<4;i++){ball(g,'#78a56b',[side*1.83-.43+i*.28,1.22,1.86],[.19,.18,.18]);ball(g,i%2?'#edc85d':'#e5a18b',[side*1.83-.43+i*.28,1.38,1.87],[.08,.07,.08]);}
    cyl(g,'#e2c39a',[side*2.7,1.8,2.1],.085,.085,3,12);
  }
  box(g,'#2d6359',[0,1.5,1.60],[1.22,2.5,.14]);box(g,'#3d7b6e',[0,1.5,1.69],[1.03,2.3,.06]);ball(g,'#e6c55c',[.35,1.4,1.77],[.055,.055,.055]);
  sign(g,'Rumah Pintar','BELAJAR · COBA · PAHAMI',[0,3.12,1.78],2.8,.65);
  plant(g,-2.6,2.2,.8);plant(g,2.6,2.2,.8);
}
export function createWorld(){
  const renderer=new T.WebGLRenderer({antialias:true,alpha:false,powerPreference:'high-performance',preserveDrawingBuffer:true});
  renderer.setPixelRatio(1);renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;renderer.outputColorSpace=T.SRGBColorSpace;renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.15;
  const scene=new T.Scene();scene.background=new T.Color('#b5cec1');scene.fog=new T.Fog('#b5cec1',24,65);
  const camera=new T.PerspectiveCamera(38,16/9,.1,100);camera.position.set(10,7,16);
  scene.add(new T.HemisphereLight('#ffeac8','#607b65',2.1));
  const sun=new T.DirectionalLight('#ffe1b1',3.4);sun.position.set(-7,12,7);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);sun.shadow.camera.left=-12;sun.shadow.camera.right=12;sun.shadow.camera.top=12;sun.shadow.camera.bottom=-12;sun.shadow.normalBias=.035;sun.shadow.bias=-.0001;scene.add(sun);
  const fill=new T.DirectionalLight('#aadad5',1.4);fill.position.set(6,5,-4);scene.add(fill);
  const ground=new T.Group();scene.add(ground);
  cyl(ground,'#8b9b6f',[0,-.45,0],11,10.3,.9,80);cyl(ground,'#a4b883',[0,-.04,0],10.8,10.8,.1,80);
  // Layered horizon makes the little set feel like part of a larger world.
  for(let i=0;i<7;i++)ball(scene,i%2?'#819e80':'#98ad8a',[(i-3)*9,-2,-16-Math.sin(i)*3],[8,4+i%3,5]);
  for(let i=0;i<10;i++){const a=i*.47;ball(ground,i%2?'#e0d7b9':'#d3c9a8',[Math.sin(a)*2.7,.02,4+i*.52],[.43,.08,.25]);}
  house(ground);
  tree(ground,-7,-3,1.5);tree(ground,6.7,-3.5,1.7);tree(ground,-8,3,1);tree(ground,8,3,.9);
  for(let i=0;i<17;i++){const a=i*2.4;const radius=8.5+(i%3)*.35;ball(ground,i%2?'#749762':'#88a96b',[Math.cos(a)*radius,.25,Math.sin(a)*radius],[.5,.5,.5]);}
  // A circular, reusable performance stage.
  cyl(ground,'#82745a',[0,.13,1],5.9,6.0,.28,80);cyl(ground,'#d8c9a4',[0,.29,1],5.8,5.8,.10,80);
  const ring=new T.Mesh(new T.TorusGeometry(5.35,.022,6,100),mat('#ad9769'));ring.rotation.x=Math.PI/2;ring.position.set(0,.35,1);ground.add(ring);
  // Book corner and a tiny experiment table.
  const shelf=box(ground,'#78644a',[4.2,1.1,-3.15],[2.3,2.2,.65]);
  for(let row=0;row<3;row++){
    box(ground,'#c09c68',[4.2,.3+row*.7,-2.77],[2.3,.07,.06]);
    for(let i=0;i<7;i++)box(ground,['#c77e62','#669a89','#dfbf66','#c6c8aa'][i%4],[3.25+i*.27,.54+row*.7,-2.77],[.18,.43+(i%2)*.1,.36],Math.sin(i)*.1);
  }
  sign(ground,'Pojok ide','SATU PERTANYAAN SETIAP HARI',[4.2,2.7,-2.95],2.3,.65);
  plant(ground,5.8,-1,1.1);plant(ground,-5.5,-.6,1.2);
  for(const x of [-6,6])cyl(ground,'#73644b',[x,2.6,.0],.06,.08,5.2,10);
  const wire=[];for(let i=0;i<=20;i++){const x=-6+i*.6;wire.push([x,4.45+Math.pow(x/6,2)*.7,0]);}tube(ground,'#5a6150',wire,.015);
  const glow=new T.MeshStandardMaterial({color:'#ffe4a0',emissive:'#ffc256',emissiveIntensity:1.6});
  for(let i=0;i<=12;i++){const x=-6+i;ball(ground,glow,[x,4.33+Math.pow(x/6,2)*.7,0],[.055,.075,.055]);}
  mergeScenery(ground);
  const actors=new Map();
  const placements={bima:[-2.5,.35,.0,-.08],nara:[2.5,.35,.0,.08],pijar:[-3.9,1.0,1.3,.12],cipta:[-1.25,.35,1.9,.05],tegar:[0,.35,2.6,0],rukun:[1.5,.35,2,.03],waskita:[3.8,.35,1.4,-.08]};
  for(const c of CAST){const a=makeCharacter(c.id);const p=placements[c.id];a.root.position.set(...p.slice(0,3));a.root.rotation.y=p[3];a.home=a.root.position.clone();scene.add(a.root);actors.set(c.id,a);}
  const demo=new T.Group();demo.position.set(0,.35,1);scene.add(demo);demo.visible=false;
  const panel=box(demo,'#185e56',[0,2.95,-.1],[4.8,3.8,.17]);
  const demoLabel=sign(demo,'100 keping','HARGA AWAL: Rp100.000',[0,4.55,.02],4.4,.63);
  const demoLabels={100:demoLabel.material.map,50:textTexture('50 keping','SETELAH POTONGAN PERTAMA'),40:textTexture('40 keping','HARGA AKHIR: Rp40.000')};
  const coins=[];
  for(let i=0;i<100;i++){
    const mesh=new T.Mesh(new T.CylinderGeometry(.115,.115,.055,16),mat('#edc46b',.36,.2));
    mesh.rotation.x=Math.PI/2;mesh.scale.setScalar(.88);mesh.position.set(-1.50+(i%10)*.333,4.05-Math.floor(i/10)*.21,.06);mesh.castShadow=true;demo.add(mesh);coins.push({mesh,home:mesh.position.clone()});
  }
  const dust=new T.Group();scene.add(dust);for(let i=0;i<25;i++)ball(dust,new T.MeshBasicMaterial({color:'#fff1b5',transparent:true,opacity:.6}),[Math.sin(i*3.7)*9,1+(i%7)*.7,Math.cos(i*2.2)*7],[.018,.018,.018]);
  let orbit={yaw:0,pitch:0,zoom:1},mode='sunset',width=1280,height=720;
  function resize(w,h){width=w;height=h;renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();}
  function lighting(value){
    mode=value;const night=value==='night';scene.background.set(night?'#193d44':'#b5cec1');scene.fog.color.copy(scene.background);sun.intensity=night?.65:3.4;fill.intensity=night?1.0:1.4;renderer.toneMappingExposure=night?1.05:1.15;scene.children.find(n=>n.isHemisphereLight).intensity=night?.9:2.1;
  }
  function render(time,{shot=null,focus=null,cameraMode='auto',gesture='idle',explore=false}={}){
    if(!explore&&cameraMode==='auto'&&shot?.camera==='top')cameraMode='top';
    const portrait=width/height<.8;
    const teaching=!!shot?.demo;
    demo.visible=teaching;
    for(const [id,a] of actors){
      a.root.position.copy(a.home);
      if(teaching){const side=a.home.x<0?-1:1;a.root.position.x=side*(3.0+Math.abs(a.home.x)*.48);if(id==='tegar')a.root.position.set(-1.2,.35,3.8);if(id==='rukun')a.root.position.set(1.25,.35,3.8);}
      if(teaching&&portrait){
        const companion=shot.speaker==='rukun'?'tegar':'rukun';
        if(id===shot.speaker)a.root.position.set(-1.5,id==='pijar'?.15:.35,4.8);
        else if(id===companion)a.root.position.set(1.5,.35,4.8);
        else a.root.position.x=a.home.x<0?-7:7;
      }
      const active=explore?id===focus:id===shot?.speaker;
      const local=shot?time-shot.start:0;
      animateCharacter(a,time,{speaking:!explore&&active&&local>.18&&local<shot.voiceDuration+.18,gesture:active?(explore?gesture:shot?.gesture||'idle'):'idle'});
      if(explore&&focus&&id!==focus)a.root.scale.setScalar(.9);else a.root.scale.setScalar(1);
    }
    if(teaching){
      const local=time-shot.start,keep=shot.demo===100?100:shot.demo===50?50:40;
      const prior=shot.id==='shot-5'||keep===40?50:100;
      demoLabel.material.map=demoLabels[local<1.7?prior:keep];
      coins.forEach(({mesh,home},i)=>{mesh.position.copy(home);const removed=i>=keep;const progress=T.MathUtils.clamp((local-.3-(i-keep)*.015)/.65,0,1);mesh.visible=i<prior&&(!removed||progress<1);mesh.scale.setScalar(.88*(removed?Math.max(.001,1-progress):1));if(removed)mesh.position.y-=progress*.5;});
    }
    dust.children.forEach((m,i)=>{m.position.y=1+(i%7)*.7+Math.sin(time*.7+i)*.12;});
    let target=new T.Vector3(0,1.9,1),pos=new T.Vector3(9.5,7,16.5),fov=38;
    const active=focus||shot?.speaker;
    if(cameraMode==='top'){pos.set(0,17,8);target.set(0,0,0);}
    else if((explore&&focus)||(cameraMode==='close')||(!explore&&cameraMode==='auto'&&shot?.camera==='close')){
      const a=actors.get(active)||actors.get('pijar');target.copy(a.root.position).add(new T.Vector3(0,['bima','nara'].includes(a.id)?1.8:1.3,0));pos.copy(target).add(new T.Vector3(1.0,1,portrait?6.2:6.6));
    }else if(teaching&&cameraMode==='auto'){
      target.set(0,2.35,1);pos.set(.25,4.2,portrait?16.5:12.5);fov=portrait?43:42;
    }else{
      pos.set(7+Math.sin(time*.07)*.6,6.7,portrait?29:18);target.set(0,1.9,0);fov=portrait?44:38;
    }
    if(explore){
      const diff=pos.clone().sub(target);const spherical=new T.Spherical().setFromVector3(diff);spherical.theta+=orbit.yaw;spherical.phi=T.MathUtils.clamp(spherical.phi+orbit.pitch,.18,1.48);spherical.radius*=orbit.zoom;pos.copy(target).add(new T.Vector3().setFromSpherical(spherical));
    }else{pos.x+=Math.sin(time*.18)*.10;}
    camera.position.copy(pos);camera.fov=fov;camera.updateProjectionMatrix();camera.lookAt(target);renderer.render(scene,camera);
  }
  resize(width,height);
  return {renderer,scene,camera,actors,resize,render,lighting,orbit,resetOrbit(){orbit.yaw=0;orbit.pitch=0;orbit.zoom=1;},dispose(){scene.traverse(o=>{o.geometry?.dispose();});renderer.dispose();}};
}
