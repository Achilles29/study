import * as T from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {HDRLoader} from 'three/addons/loaders/HDRLoader.js';
import {actorPerformance,ease} from './performance.js';
import {makeCharacter,animateCharacter,box,tube,mat,CAST} from './characters.js';

// Background props need fewer segments than the close-up character faces.
const scenerySphere=new T.SphereGeometry(1,20,14);
function ball(parent,color,pos,scale){
  const mesh=new T.Mesh(scenerySphere,typeof color==='object'?color:mat(color));
  mesh.position.set(...pos);mesh.scale.set(...scale);mesh.castShadow=Math.max(...scale)>.25;mesh.receiveShadow=true;parent.add(mesh);return mesh;
}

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
  renderer.setPixelRatio(1);renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;renderer.outputColorSpace=T.SRGBColorSpace;renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.06;
  const scene=new T.Scene();scene.background=new T.Color('#b5cec1');scene.fog=new T.Fog('#b5cec1',24,65);
  const camera=new T.PerspectiveCamera(38,16/9,.1,100);camera.position.set(10,7,16);
  const ambient=new T.HemisphereLight('#fff2dd','#657365',.45);scene.add(ambient);
  const sun=new T.DirectionalLight('#ffe8cb',2.3);sun.position.set(-7,12,7);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);sun.shadow.camera.left=-12;sun.shadow.camera.right=12;sun.shadow.camera.top=12;sun.shadow.camera.bottom=-12;sun.shadow.normalBias=.035;sun.shadow.bias=-.0001;scene.add(sun);
  // One directional sun for real-time shadows; the HDR supplies sky illumination.
  sun.intensity=1.7;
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
  const placements={bima:[-1.65,.35,1.1,.10],nara:[1.65,.35,1.1,-.10],pijar:[0,.8,.45,0],cipta:[-3.9,.35,-.1,.15],tegar:[-2.35,.35,-1.0,.10],rukun:[3.0,.35,-.9,-.12],waskita:[4.15,.35,-.1,-.15]};
  for(const c of CAST){const a=makeCharacter(c.id);const p=placements[c.id];a.root.position.set(...p.slice(0,3));a.root.rotation.y=p[3];a.home=a.root.position.clone();a.baseYaw=p[3];scene.add(a.root);actors.set(c.id,a);}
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
  let sky=null;
  function lighting(value){
    mode=value;const night=value==='night';
    scene.background=night?new T.Color('#18303b'):(sky||new T.Color('#b5cec1'));
    scene.fog.color.set(night?'#18303b':'#c6d7d2');
    scene.environmentIntensity=night?.12:.68;scene.backgroundIntensity=night?.15:.75;
    sun.intensity=night?.15:1.7;ambient.intensity=sky?(night?.17:.08):.65;
    renderer.toneMappingExposure=night?1.05:1.0;
  }
  const ready=new HDRLoader().loadAsync('assets/environment/sky-1k.hdr').then(texture=>{
    texture.mapping=T.EquirectangularReflectionMapping;sky=texture;scene.environment=texture;scene.backgroundBlurriness=.12;
    scene.environmentRotation.y=.7;scene.backgroundRotation.y=.7;lighting(mode);return true;
  }).catch(error=>{console.warn('Sky environment unavailable:',error.message);return false;});
  function render(time,{shot=null,episode=null,focus=null,cameraMode='auto',gesture='idle',explore=false}={}){
    const shotIndex=episode?.shots.findIndex(s=>s.id===shot?.id)??-1;
    const previous=shotIndex>0?episode.shots[shotIndex-1]:null,next=episode?.shots[shotIndex+1];
    const local=shot?time-shot.start:0,blend=previous?ease(local/.65):1;
    const portrait=width/height<.8,teaching=!!shot?.demo;
    const modeFor=s=>cameraMode==='auto'?(s?.camera||'wide'):cameraMode;
    const close=!!(explore&&focus)||modeFor(shot)==='close';
    demo.visible=teaching;
    const positionFor=(a,s)=>{
      const p=a.home.clone();
      if(s?.demo){
        const side=a.home.x<0?-1:1;p.x=side*(3.0+Math.abs(a.home.x)*.48);
        if(a.id==='tegar')p.set(-2.2,.35,3.8);if(a.id==='rukun')p.set(2.2,.35,3.8);
        const companion=s.listener||(s.speaker==='bima'?'nara':'bima');
        if(a.id===s.speaker||a.id===companion){
          const partner=actors.get(a.id===s.speaker?companion:s.speaker);
          // Preserve the pair's left/right relationship when the speaker changes.
          p.set(a.home.x<(partner?.home.x??0)?-1.5:1.5,a.id==='pijar'?.45:.35,4.7);
        }
        else if(portrait)p.x=a.home.x<0?-7:7;
      }
      return p;
    };
    for(const [id,a] of actors){
      const dest=positionFor(a,shot),from=positionFor(a,previous);a.root.position.copy(previous&&!explore?from.lerp(dest,blend):dest);
      a.root.rotation.y=a.baseYaw;
      const listeners=[shot?.speaker,shot?.listener||(shot?.speaker==='bima'?'nara':'bima')];
      if(previous&&local<.65)listeners.push(previous.speaker,previous.listener);
      a.root.visible=explore&&focus?id===focus:!close||listeners.includes(id);
      const performance=explore?{gesture:id===focus?gesture:'idle',localTime:time}:actorPerformance(id,time,shot,previous,next);
      const targetActor=actors.get(performance.lookAt);
      let lookX=targetActor?T.MathUtils.clamp((targetActor.home.x-a.home.x)/3,-1,1):0;
      if(previous&&!explore){
        const old=actorPerformance(id,previous.start+previous.duration-.001,previous),oldTarget=actors.get(old.lookAt);
        const oldLook=oldTarget?T.MathUtils.clamp((oldTarget.home.x-a.home.x)/3,-1,1):0;
        lookX=T.MathUtils.lerp(oldLook,lookX,blend);
      }
      animateCharacter(a,time,{...performance,lookX:explore?0:lookX,lookY:targetActor?Math.sign(targetActor.focusY-a.focusY)*.3:0});
      a.root.scale.setScalar(1);
    }
    if(teaching){
      const keep=shot.demo===100?100:shot.demo===50?50:40;
      const prior=shot.id==='shot-5'||keep===40?50:100;
      demoLabel.material.map=demoLabels[local<1.0?prior:keep];
      coins.forEach(({mesh,home},i)=>{mesh.position.copy(home);const removed=i>=keep,progress=ease((local-.18-(i-keep)*.008)/.55);mesh.visible=i<prior&&(!removed||progress<1);mesh.scale.setScalar(.88*(removed?Math.max(.001,1-progress):1));if(removed)mesh.position.y-=progress*.4;});
    }
    dust.children.forEach((m,i)=>{m.position.y=1+(i%7)*.7+Math.sin(time*.7+i)*.12;});
    const cameraPose=s=>{
      const view=modeFor(s),target=new T.Vector3(0,1.95,1),pos=new T.Vector3(.4,1.95,portrait?16:13),lens=22;
      if(view==='top'){pos.set(0,17,8);target.set(0,0,0);return {pos,target,lens:30};}
      if((explore&&focus&&cameraMode==='auto')||view==='close'){
        const a=actors.get(focus||s?.speaker)||actors.get('pijar');target.copy(positionFor(a,s)).add(new T.Vector3(0,a.focusY+.12,0));
        target.x*=.84;pos.copy(target).add(new T.Vector3(a.home.x<0?-.25:.25,.02,portrait?6.4:6.8));return {pos,target,lens:portrait?43:42};
      }
      if(s?.demo&&view!=='eye'){
        target.set(0,2.35,1);pos.set(.10,3.25,portrait?15.7:13.3);return {pos,target,lens:portrait?30:34};
      }
      return {pos,target,lens};
    };
    let {pos,target,lens}=cameraPose(shot);
    if(previous&&!explore&&cameraMode==='auto'){
      const before=cameraPose(previous);pos=before.pos.lerp(pos,blend);target=before.target.lerp(target,blend);lens=T.MathUtils.lerp(before.lens,lens,blend);
    }
    if(explore){
      const diff=pos.clone().sub(target),spherical=new T.Spherical().setFromVector3(diff);spherical.theta+=orbit.yaw;spherical.phi=T.MathUtils.clamp(spherical.phi+orbit.pitch,.18,1.68);spherical.radius*=orbit.zoom;pos.copy(target).add(new T.Vector3().setFromSpherical(spherical));
    }else pos.x+=Math.sin(time*.16)*.035;
    camera.position.copy(pos);camera.setFocalLength(lens);camera.lookAt(target);renderer.render(scene,camera);
  }
  resize(width,height);
  return {renderer,scene,camera,actors,ready,resize,render,lighting,orbit,resetOrbit(){orbit.yaw=0;orbit.pitch=0;orbit.zoom=1;},dispose(){sky?.dispose();scene.traverse(o=>{o.geometry?.dispose();});renderer.dispose();}};
}
