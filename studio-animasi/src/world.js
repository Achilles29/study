import * as T from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {HDRLoader} from 'three/addons/loaders/HDRLoader.js';
import {actorPerformance,speechAt,ease} from './performance.js';
import {cameraAt} from './direction.js';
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
  function render(time,{shot=null,episode=null,focus=null,cameraMode='auto',gesture='idle',expression='neutral',explore=false,audition=null}={}){
    const format=width/height<.8?'portrait':width/height>1.3?'landscape':'square';
    const index=episode?.shots.indexOf(shot)??-1,previous=episode?.shots[index-1],next=episode?.shots[index+1];
    const posFor=(a,s)=>new T.Vector3(...(s?.actors?.[a.id]?.position||episode?.staging?.[a.id]||a.home.toArray()));
    const dir=explore?{type:focus&&cameraMode==='auto'?'close':cameraMode==='auto'?'wide':cameraMode,focus}:cameraAt(shot,time,format,cameraMode);
    const pose=(direction,s)=>{
      const f=direction.focus||s?.speaker||CAST[0].id,a=actors.get(f)||actors.values().next().value;
      const actor=posFor(a,s),portrait=format==='portrait',square=format==='square';
      let target=new T.Vector3(0,1.6,1),pos=new T.Vector3(0,3.4,portrait?9.5:square?10:11),lens=portrait?28:square?33:38;
      if(['close','reaction'].includes(direction.type)){
        target.copy(actor).add(new T.Vector3(0,a.headHome.y-.12,0));
        pos.copy(target).add(new T.Vector3(actor.x<0?.12:-.12,.02,portrait?3.0:square?3.5:4.0));lens=portrait?40:square?44:48;
        // Lift face into the upper half, leaving a fixed subtitle safe area.
        target.y-=portrait?.18:square?.10:.08;
        if(a.wings){target.y=actor.y+a.headHome.y-.1;pos.copy(target).add(new T.Vector3(0,.04,portrait?3.8:square?4.2:5.2));lens=portrait?36:square?38:34;}
      }else if(direction.type==='two'){
        const ids=[s?.speaker,s?.listener].filter(id=>actors.has(id));const points=ids.map(id=>posFor(actors.get(id),s));
        if(points.length)target.copy(points.reduce((n,p)=>n.add(p),new T.Vector3()).multiplyScalar(1/points.length));
        target.y=portrait?1.8:square?1.95:2.2;target.z=1.1;
        pos.copy(target).add(new T.Vector3(0,.08,portrait?4.3:square?4.3:4.8));lens=portrait?32:square?38:45;
      }else if(direction.type==='detail'){
        target.set(0,1.9,1);pos.set(0,2.2,9);lens=35;
      }else if(direction.type==='eye'){
        target.set(0,1.95,1);pos.set(0,1.95,12);lens=22;
      }else if(direction.type==='top'){
        target.set(0,.4,1);pos.set(0,13,5);lens=30;
      }
      if(direction.position)pos.set(...direction.position);if(direction.target)target.set(...direction.target);if(direction.lens)lens=direction.lens;
      return {pos,target,lens};
    };
    let {pos,target,lens}=pose(dir,shot);
    // Only author-selected moves interpolate the camera. Actor roots never slide.
    const local=shot?time-shot.start:0;
    if(!explore&&previous&&shot.transition?.type==='move'&&local<shot.transition.duration){
      const before=pose(cameraAt(previous,previous.start+previous.duration-.001,format),previous),u=ease(local/shot.transition.duration);
      pos=before.pos.lerp(pos,u);target=before.target.lerp(target,u);lens=T.MathUtils.lerp(before.lens,lens,u);
    }
    if(!explore&&dir.transition==='move'&&dir.atTime>0&&local-dir.atTime<dir.duration){const before=pose(cameraAt(shot,shot.start+dir.atTime-.0001,format,cameraMode),shot),u=ease((local-dir.atTime)/dir.duration);pos=before.pos.lerp(pos,u);target=before.target.lerp(target,u);lens=T.MathUtils.lerp(before.lens,lens,u);}
    if(explore){const spherical=new T.Spherical().setFromVector3(pos.clone().sub(target));spherical.theta+=orbit.yaw;spherical.phi=T.MathUtils.clamp(spherical.phi+orbit.pitch,.18,1.68);spherical.radius*=orbit.zoom;pos.copy(target).add(new T.Vector3().setFromSpherical(spherical));}
    camera.position.copy(pos);camera.setFocalLength(lens);camera.lookAt(target);
    for(const a of actors.values()){
      a.root.position.copy(posFor(a,shot));a.root.rotation.y=a.baseYaw;
      const close=['close','reaction'].includes(dir.type),two=dir.type==='two';
      a.root.visible=dir.cast&&!dir.cast.includes(a.id)?false:explore&&focus?a.id===focus:dir.type==='detail'?false:close?a.id===dir.focus:two?[shot?.speaker,shot?.listener].includes(a.id):true;
    }
    for(const [id,a] of actors){
      const performance=explore?{gesture:id===focus?gesture:'idle',expressions:[{name:expression,weight:1}],localTime:time,...(audition&&id===focus?speechAt(audition,time):{})}:actorPerformance(id,time,shot,previous,next);
      const targetActor=actors.get(performance.lookAt),prop=episode?.props?.find(p=>p.id===performance.lookAt);
      const gaze=targetActor?targetActor.root.position.clone().add(new T.Vector3(0,targetActor.headHome.y,targetActor.headHome.z)):prop?.position?new T.Vector3(...prop.position):performance.lookAt==='camera'?camera.position:null;
      const eye=a.root.position.clone().add(new T.Vector3(0,a.headHome.y,a.headHome.z));
      const lookX=gaze?T.MathUtils.clamp((gaze.x-eye.x)/1.5,-1,1):0,lookY=gaze?T.MathUtils.clamp((gaze.y-eye.y),-.6,.6):0;
      animateCharacter(a,time,{...performance,lookX:explore?0:lookX,lookY});
      const pointing=performance.actions?.find(x=>x.gesture==='point'&&x.target&&x.weight>.001),object=episode?.props?.find(p=>p.id===pointing?.target);
      if(object?.position&&a.arms.length){
        a.root.updateMatrixWorld(true);const side=object.position[0]>=a.root.position.x?1:0,arm=a.arms[side]||a.arms[0];
        const aim=arm.parent.worldToLocal(new T.Vector3(...object.position)).sub(arm.position).normalize();
        const q=new T.Quaternion().setFromUnitVectors(new T.Vector3(0,-1,0),aim);arm.quaternion.slerp(q,pointing.weight);
        if(arm.userData.elbow)arm.userData.elbow.rotation.x=-.12;
      }
    }
    dust.visible=explore;renderer.render(scene,camera);
  }
  resize(width,height);
  return {renderer,scene,camera,actors,ready,resize,render,lighting,orbit,resetOrbit(){orbit.yaw=0;orbit.pitch=0;orbit.zoom=1;},dispose(){sky?.dispose();scene.traverse(o=>{o.geometry?.dispose();});renderer.dispose();}};
}
