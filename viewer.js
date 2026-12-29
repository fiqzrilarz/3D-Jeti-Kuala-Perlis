import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {createIcons, MapPin, Info, Download, ChevronDown, Boxes, Building2, Ship, Box, Package, Layers, Plus, Minus, RotateCcw, Maximize, Minimize, Mouse, DoorOpen, Armchair, Anchor, Orbit, X} from 'lucide'
const icons={MapPin, Info, Download, ChevronDown, Boxes, Building2, Ship, Box, Package, Layers, Plus, Minus, RotateCcw, Maximize, Minimize, Mouse, DoorOpen, Armchair, Anchor, Orbit, X}
createIcons({icons})
const $=s=>document.querySelector(s), V=(...p)=>new T.Vector3(...p)
const renderer=new T.WebGLRenderer({antialias:true,alpha:false,preserveDrawingBuffer:false})
$('#stage').appendChild(renderer.domElement)
renderer.shadowMap.enabled=true
renderer.shadowMap.type=T.PCFSoftShadowMap
renderer.shadowMap.autoUpdate=false
const scene=new T.Scene(),camera=new T.PerspectiveCamera(36,innerWidth/innerHeight,.09,3400)
const controls=new OrbitControls(camera,renderer.domElement)
controls.enableDamping=true;controls.dampingFactor=.119;controls.minDistance=1.6;controls.maxDistance=1300
controls.maxPolarAngle=Math.PI*.522
controls.autoRotateSpeed=.84
scene.background=new T.Color(0xd2e9ed)
scene.fog=new T.FogExp2(0xd4e9ec,.00042)
const sun=new T.DirectionalLight(0xfff1d8,2.48)
sun.position.set(-140,145,55);sun.target.position.set(-43,0,-20)
sun.castShadow=true;sun.shadow.mapSize.set(3072,3072)
Object.assign(sun.shadow.camera,{left:-137,right:137,top:118,bottom:-118,near:5,far:390})
sun.shadow.normalBias=.044;sun.shadow.bias=-.00013
const hemi=new T.HemisphereLight(0xedf7ff,0xbac7cb,1.67)
scene.add(hemi,sun,sun.target)
const sky=new T.Mesh(new T.SphereGeometry(1700,42,24),new T.ShaderMaterial({
 side:T.BackSide,depthWrite:false,vertexShader:'varying vec3 v; void main(){v=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`varying vec3 v;void main(){float y=max(0.,normalize(v).y);gl_FragColor=vec4(mix(vec3(.84,.93,.94),vec3(.29,.66,.89),smoothstep(.0,.45,y)),1.);}`}))
scene.add(sky)
const waterGeo=new T.PlaneGeometry(3000,3000).rotateX(-Math.PI/2)
const water=new T.Mesh(waterGeo,new T.ShaderMaterial({
 uniforms:{boat:{value:1}},
 vertexShader:`varying vec3 p;void main(){p=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
 fragmentShader:`
 varying vec3 p;uniform float boat;
 float hash(vec2 a){vec3 q=fract(a.xyx*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
 float noise(vec2 a){vec2 f=fract(a);a=floor(a);f=f*f*(3.-2.*f);
 return mix(mix(hash(a),hash(a+vec2(1,0)),f.x),mix(hash(a+vec2(0,1)),hash(a+1.),f.x),f.y);}
 float rect(vec2 a,vec2 b){vec2 d=abs(a)-b;return length(max(d,0.))+min(max(d.x,d.y),0.);}
 void main(){
 vec2 q=p.xz;
 float d=min(rect(q-vec2(0.,8.),vec2(34.,42.)),rect(q+vec2(50.,57.5),vec2(101.,23.77)));
 float df=rect(q+vec2(75.,87.15),vec2(17.,4.35));
 float a=noise(q*.03)*.53+noise(q*.091)*.25+noise(q*.015)*.32;
 float b=noise(q*vec2(.84,2.3)+a*4.)*.57+noise(q*vec2(1.5,5.))*.43;
 float t=smoothstep(0.,75.,d+20.*(a-.5));
 vec3 col=mix(vec3(.22,.64,.65),vec3(.52,.777,.78),t);
 col+=.11*(a-.5)+.061*(b-.5);
 col+=.21*smoothstep(.75,.97,b);
 float k=min(d,mix(500.,df,boat));
 col*=.67+.33*smoothstep(-.8,5.,k-1.8*a);
 col+=.19*(1.-smoothstep(0.,1.6,k))*b;
 col+=.37*smoothstep(.6,.9,b)*(1.-smoothstep(0.,4.,k));
 float dist=distance(p,cameraPosition);
 col=mix(col,vec3(.84,.93,.94),smoothstep(540.,1500.,dist));
 gl_FragColor=vec4(col,1.);}`
}))
water.position.y=-2.05;scene.add(water)
const shadow=new T.Mesh(waterGeo,new T.ShadowMaterial({opacity:.26,color:0x0d464d}))
shadow.position.y=-2.034;shadow.receiveShadow=true;scene.add(shadow)
const tabs=[...document.querySelectorAll('nav button')]
let active=0,model,tween,dirty=true
const views=[
 [[-43,1,-29],[-.54,.83,-1],0,33],
 [[0,4.55,34],[5.9,2.25,68],1,36],
 [[0,2.28,-1],[1.45,2.42,25],1,66],
 [[-18,2,-73],[32,17,-132],1,41],
 [[-76,1,-86],[-109,13,-116],1,41]]
function pose(i){
 const [to,eye,absolute,fov]=views[i],t=V(...to),u=V(...eye)
 if(!absolute){
  if(camera.aspect<.88)u.set(-1,.71,-.035)
  u.normalize()
  let a=V().crossVectors(V(0,1,0),u).normalize(),b=V().crossVectors(u,a),bounds=[]
  for(const [l,r,f,h] of [[-151,51,-81,-34],[-34,34,-34,50],[-96,-57,-92,-81]])for(let x of [l,r])for(let z of [f,h])for(let y of [-3,10])bounds.push(V(x,y,z))
  const vf=Math.tan(fov*Math.PI/360),hf=vf*camera.aspect
  for(let j=0;j<4;j++){
   const d=Math.max(...bounds.map(p=>{const v=p.clone().sub(t);return v.dot(u)+Math.max(Math.abs(v.dot(a))/(hf*(innerWidth>850?.84:.88)),Math.abs(v.dot(b))/(vf*.686))}))
   let xs=[],ys=[]
   for(let p of bounds){let v=p.clone().sub(t),k=d-v.dot(u);xs.push(v.dot(a)/k);ys.push(v.dot(b)/k)}
   t.addScaledVector(a,d*(Math.max(...xs)+Math.min(...xs))*.5)
   t.addScaledVector(b,d*((Math.max(...ys)+Math.min(...ys))*.5-.015))
   if(j===3)return [t,u.multiplyScalar(d).add(t),fov]
  }
 }
 if(camera.aspect<1&&i!==2)u.sub(t).multiplyScalar(Math.min(2.6,1.12/camera.aspect)).add(t)
 return [t,u,fov]
}
function navigate(i,animate=true){
 active=i;tabs.forEach((el,n)=>{el.classList.toggle('active',n===i);el.setAttribute('aria-pressed',n===i)})
 if(i===4) toggle('Feri',true)
 if(i===2) toggle('Dalaman',true)
 const [t,p,f]=pose(i)
 fly(t,p,f,animate)
}
function fly(t,p,f,animate=true){
 controls.autoRotate=false;$('#spin').setAttribute('aria-pressed','false')
 if(!animate){tween=null;camera.position.copy(p);controls.target.copy(t);camera.fov=f;camera.updateProjectionMatrix();controls.update();dirty=true;return}
 tween={t,p,f,start:performance.now(),from:camera.position.clone(),look:controls.target.clone(),old:camera.fov}
}
function resize(){
 camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix()
 renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.setSize(innerWidth,innerHeight)
 navigate(active,false);dirty=true
}
addEventListener('resize',resize);resize()
controls.addEventListener('start',()=>{tween=null})
controls.addEventListener('change',()=>dirty=true)
tabs.forEach((el,i)=>el.onclick=()=>navigate(i))
function zoom(k){const t=controls.target.clone(),u=camera.position.clone().sub(t);fly(t,u.multiplyScalar(k).add(t),camera.fov);tween.fast=true}
$('#plus').onclick=()=>zoom(.72);$('#minus').onclick=()=>zoom(1.39)
$('#reset').onclick=()=>navigate(0)
$('#spin').onclick=()=>{tween=null;controls.autoRotate=!controls.autoRotate;$('#spin').setAttribute('aria-pressed',controls.autoRotate)}
$('#compass').onclick=()=>{const t=controls.target.clone(),s=new T.Spherical().setFromVector3(camera.position.clone().sub(t));s.theta=-.47124;fly(t,V().setFromSpherical(s).add(t),camera.fov)}
const popups=['files','options']
function close(){for(let id of popups)$('#'+id).hidden=true}
for(let [button,popup] of [['download','files'],['layers','options']])$('#'+button).onclick=()=>{let open=$('#'+popup).hidden;close();$('#'+popup).hidden=!open}
document.addEventListener('pointerdown',e=>{if(!e.target.closest('aside,#download,#layers'))close()})
$('#info').onclick=()=>$('#about').showModal()
$('.close').onclick=()=>$('#about').close()
$('#about').onclick=e=>{if(e.target===$('#about')&&e.target.getBoundingClientRect().left>e.clientX)$('#about').close()}
if(!document.fullscreenEnabled)$('#full').parentElement.hidden=true
$('#full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()
document.addEventListener('fullscreenchange',()=>{$('#full').innerHTML='<i data-lucide="'+(document.fullscreenElement?'minimize':'maximize')+'"></i>';createIcons({icons})})
addEventListener('keydown',e=>{if($('#about').open)return;if(e.key==='Escape')close();if(e.key.toLowerCase()==='r')navigate(0);if(e.key==='+')zoom(.72);if(e.key==='-')zoom(1.39)})
const layers={Bumbung:'Bumbung',Dalaman:'Kelengkapan dalaman',Feri:'Feri',Kenderaan:'Kenderaan',Landskap:'Landskap'}
function toggle(k,checked){
 if(!model)return
 for(let o of model.children)if(o.name.includes(k))o.visible=checked
 if(k==='Feri')water.material.uniforms.boat.value=checked?1:0
 $('#opt'+k).checked=checked;renderer.shadowMap.needsUpdate=true;dirty=true
}
for(let [k,name] of Object.entries(layers)){
 const label=document.createElement('label');label.innerHTML=name+'<input type="checkbox" checked id="opt'+k+'">';$('#options').append(label)
 label.lastChild.onchange=e=>toggle(k,e.target.checked)
}
renderer.domElement.ondblclick=e=>{
 if(!model)return
 const ray=new T.Raycaster();ray.setFromCamera(new T.Vector2(2*e.clientX/innerWidth-1,1-2*e.clientY/innerHeight),camera)
 const hit=ray.intersectObjects(model.children.filter(o=>o.visible),true)[0]
 if(hit)fly(hit.point,camera.position.clone().lerp(hit.point,.59),camera.fov)
}
new GLTFLoader().load('Kuala-Perlis.glb',g=>{
 model=g.scene
 model.traverse(o=>{
  if(!o.isMesh)return
  o.castShadow=o.receiveShadow=true
  if(o.material.map)o.material.map.anisotropy=8
 })
 scene.add(model)
 for(let k in layers)toggle(k,$('#opt'+k).checked)
 $('#loading').hidden=true
 dirty=true
},undefined,()=>$('#loading').textContent='Model gagal dimuatkan. Muat semula halaman.')
function frame(now){
 requestAnimationFrame(frame)
 if(tween){
  let {t,p,f,start,from,look,old,fast}=tween
  let k=Math.min(1,(now-start)/(fast?245:980));k=k*k*(3-2*k)
  camera.position.lerpVectors(from,p,k);controls.target.lerpVectors(look,t,k)
  camera.fov=old+(f-old)*k;camera.updateProjectionMatrix()
  if(k===1)tween=null
  dirty=true
 }
 controls.update()
 if(!dirty)return
 dirty=false;sky.position.copy(camera.position)
 $('#compass svg').style.transform='rotate('+(controls.getAzimuthalAngle()+.47124)+'rad)'
 renderer.render(scene,camera)
}
requestAnimationFrame(frame)
