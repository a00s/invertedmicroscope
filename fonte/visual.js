import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';

const $ = id => document.getElementById(id);
const keys = [
  ['sample-controls','slideX','U-Slide, X',-22,22,0,1,'mm'],
  ['sample-controls','slideY','U-Slide, Y',-10,10,0,1,'mm'],
  ['image-controls','camera','Calibração da MD500 no carro',72,126,78,1,'mm'],
  ['image-controls','coarse','Altura do carro no trilho',227,264,228,1,'mm'],
  ['image-controls','fine','Curso da roda lateral',-3,3,0,.05,'mm'],
  ['image-controls','yaw','Giro da câmera e do USB',-180,180,0,5,'°'],
  ['light-controls','dia','Altura do diafragma',306,363,307,1,'mm'],
  ['light-controls','low','Altura geral da lente inferior',326,385,330,1,'mm'],
  ['light-controls','lowerFine','Manípulo da lente inferior',-3,3,0,.1,'mm'],
  ['light-controls','high','Lente superior',326,405,362,1,'mm'],
  ['light-controls','led','Suporte do LED',326,419,406,1,'mm'],
];
const fields = {};
for (const [section,key,label,min,max,value,step,unit] of keys) {
  const row = document.createElement('label');
  row.className = 'row';
  const display = document.createElement('output');
  const input = document.createElement('input');
  Object.assign(input,{type:'range',min,max,step,value,defaultValue:value});
  input.setAttribute('aria-label',label);
  row.append(document.createTextNode(label),display,input);
  $(section).appendChild(row);
  fields[key] = {input,display,unit};
}
function bytes(hex) {
  const result = new Uint8Array(hex.length/2);
  for (let i=0;i<result.length;i++) result[i]=parseInt(hex.slice(2*i,2*i+2),16);
  return result.buffer;
}
async function start() {
  const compressed = Uint8Array.from(atob($('geometry').textContent.trim()), c=>c.charCodeAt(0));
  const stream = new Blob([compressed]).stream().pipeThrough(new DecompressionStream('gzip'));
  const geometries = await new Response(stream).json();
  const host = $('viewer');
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x263638);
  const camera = new THREE.PerspectiveCamera(39,1,1,3300);
  camera.up.set(0,0,1);
  const renderer = new THREE.WebGLRenderer({antialias:true});
  renderer.setPixelRatio(Math.min(window.devicePixelRatio,2));
  host.prepend(renderer.domElement);
  const controls = new OrbitControls(camera,renderer.domElement);
  controls.enableDamping = true;
  controls.target.set(0,12,212);
  controls.minDistance=40;
  controls.maxDistance=1700;
  let mode='all';
  const setView = (pos,target=[0,12,212]) => {camera.position.set(...pos);controls.target.set(...target);controls.update();};
  setView([505,-640,463]);

  scene.add(new THREE.HemisphereLight(0xe4f7ff,0x697378,2.1));
  for (const [position,intensity] of [[[140,-190,550],2.65],[[-280,140,300],1.2]]) {
    const light = new THREE.DirectionalLight(0xfaf5e8,intensity);
    light.position.set(...position); scene.add(light);
  }
  const grid = new THREE.GridHelper(520,26,0x526d6f,0x365254);
  grid.rotation.x=Math.PI/2; grid.position.z=-.4; scene.add(grid);
  const objects = geometries.map(spec=>{
    const meshGeo=new THREE.BufferGeometry();
    meshGeo.setAttribute('position',new THREE.BufferAttribute(new Float32Array(bytes(spec.vertices)),3));
    meshGeo.setIndex(new THREE.BufferAttribute(new Uint32Array(bytes(spec.faces)),1));
    meshGeo.computeVertexNormals();
    const material=new THREE.MeshStandardMaterial({color:spec.color,roughness:.72,flatShading:true,
      transparent:spec.group==='usb',opacity:spec.group==='usb'?.58:1});
    const mesh=new THREE.Mesh(meshGeo,material);
    mesh.name=spec.name;
    scene.add(mesh);
    return {mesh,spec};
  });
  const canvas=renderer.domElement;
  const ray = new THREE.Raycaster();
  let selected;
  let down;
  canvas.addEventListener('pointerdown', e=>{down=[e.clientX,e.clientY];});
  canvas.addEventListener('pointerup', e=>{
    if (!down || Math.hypot(e.clientX-down[0], e.clientY-down[1])>4) return;
    const rect=canvas.getBoundingClientRect();
    ray.setFromCamera(new THREE.Vector2((e.clientX-rect.left)/rect.width*2-1,1-(e.clientY-rect.top)/rect.height*2),camera);
    const found=ray.intersectObjects(objects.map(o=>o.mesh).filter(mesh=>mesh.visible))[0]?.object;
    if (selected) selected.material.emissive.set(0);
    selected=found;
    if (selected) selected.material.emissive.set(0x214b45);
    $('part').textContent=selected?.name ?? '';
  });
  function adjust() {
    const a=Object.fromEntries(Object.entries(fields).map(([k,{input,display,unit}])=>{
      const v=Number(input.value);
      display.textContent=v.toLocaleString('pt-BR',{maximumFractionDigits:2})+' '+unit;
      return [k,v];
    }));
    const lens2=$('lens2').checked;
    const carriageZ=a.coarse-228+a.fine;
    const cameraZ=carriageZ+a.camera-78;
    const detached=$('detach').checked;
    const delta={estrutura:[0,0,0],amostra:[a.slideX,a.slideY,0],camera:[0,0,cameraZ],
        camunit:[0,0,cameraZ-(detached?18:0)],camfork:[0,detached?-47:0,cameraZ],
        usb:[0,0,cameraZ],objbase:[0,0,a.coarse-228],wheel:[0,0,a.coarse-228],
        guide:[0,0,0],obj:[0,0,carriageZ],dia:[0,0,a.dia-307],diadisc:[0,0,a.dia-307],lowerbase:[0,0,a.low-330],lowerknob:[0,0,a.low-330+a.lowerFine],lente1:[0,0,a.low-330+a.lowerFine],lente2:[0,0,a.high-362]};
    const ledOffsets={led:0,ledseat:21,ledcontacts:31,ledchip:43,ledcap:64,ledscrews:78};
    for (const group of Object.keys(ledOffsets)) delta[group]=[0,0,a.led-406];
    const tubeGap = 217.5 + delta.obj[2] - (88 + delta.camera[2]);
    const tubeOK = tubeGap >= 113 && tubeGap <= 210;
    for (const {mesh,spec} of objects) {
      mesh.position.set(...spec.position.map((p,i)=>p+delta[spec.group][i]));
      const isLed=Object.hasOwn(ledOffsets,spec.group);
      const isLower=['lowerbase','lowerknob','lente1'].includes(spec.group);
      const isDia=['dia','diadisc'].includes(spec.group);
      if(mode==='led'&&isLed) mesh.position.z+=ledOffsets[spec.group];
      const angle = spec.angle + (spec.group==='usb' ? a.yaw : 0) +
        (spec.group==='wheel' ? -a.fine*360/.8 : 0) +
        (spec.group==='lowerknob' ? a.lowerFine*360/.7 : 0) +
        (spec.group==='diadisc' ? -60*Number($('aperture').value) : 0);
      mesh.rotation.z = THREE.MathUtils.degToRad(angle);
      const focusPart=['obj','objbase','wheel','guide','camera','camunit','camfork','usb'].includes(spec.group) && spec.visibility!=='tubo';
      const cameraPart=['camera','camunit','camfork','usb'].includes(spec.group) && spec.visibility!=='tubo';
      mesh.visible=spec.visibility!=='somente-mesa'&&(spec.visibility!=='segunda'||lens2)&&(spec.visibility!=='tubo'||($('shroud').checked&&tubeOK))
        &&(spec.group!=='lente2'||lens2)&&(spec.visibility!=='ferragens'||$('hardware').checked)
        &&(spec.group!=='usb'||($('usb').checked&&!detached))
        &&(mode==='all'||(mode==='focus'&&focusPart)||(mode==='led'&&isLed)||(mode==='dia'&&isDia)||(mode==='camera'&&cameraPart)||(mode==='lower'&&isLower))
        &&(!isDia||$('diaphragm').checked);
    }
    grid.visible=mode==='all';
    const notices=[];
    if (carriageZ>=1.3) notices.push('A ponta estimada está próxima do U-Slide. Baixe a objetiva antes de deslizar a amostra.');
    if ((lens2 && a.high-a.low<30) || a.led-(lens2?a.high:a.low)<30) notices.push('Os suportes de iluminação se sobrepõem neste ajuste.');
    if ($('diaphragm').checked && (a.low-a.dia<22.1||Math.min(lens2?Math.abs(a.dia-a.high-.5):Infinity,Math.abs(a.dia-a.led-.5))<15.5)) notices.push('Deixe mais espaço entre o diafragma e os outros braços de iluminação.');
    if (mode==='all' && $('shroud').checked&&!tubeOK) notices.push('Tubo recolhido da vista. Este vão excede o curso do encaixe telescópico.');
    const aim = 153.5-(a.camera-78);
    $('status').classList.toggle('warn',notices.length>0);
    $('status').textContent=notices.join(' ') || (mode==='lower'
      ?`Porta-lente inferior: ${(a.low+a.lowerFine).toFixed(1)} mm.`
      :mode==='dia'
      ?`Abertura no eixo: ${$('aperture').selectedOptions[0].textContent}.`
      :detached?'Câmera retirada. A braçadeira continua calibrada.'
      :`Objetiva ao sensor estimado: ${aim.toFixed(1)} mm · Foco fino: ${a.fine.toFixed(2)} mm.`);
  }
  function changeView(next,pos,target) {
    mode=next;
    $('part').textContent='';
    $('viewhint').textContent=next==='focus'?'Use os controles de ¼ de volta e veja a objetiva e a câmera subirem juntas.'
      :next==='camera'?'Marque Retirar câmera para ver a forquilha sair pela frente e a câmera por baixo.'
      :next==='led'?'De baixo para cima: braço, cartucho, contatos, LED, presilha e dois parafusos.'
      :next==='lower'?'Use o controle Manípulo da lente inferior para subir ou baixar a lente.'
      :next==='dia'?'Gire o disco pela borda até o próximo clique. O número junto à lingueta indica a abertura no eixo.'
      :'Arraste para girar · role para aproximar · clique numa peça para identificá-la';
    $('detail-note').textContent=next==='focus'?'A ponte liga a objetiva à câmera. Os dois M4 na braçadeira calibram a distância ao sensor. A roda move o carro inteiro.'
      :next==='camera'?'Pressione a lingueta e puxe a forquilha. Ao recolocar, empurre a câmera até o batente e deslize a forquilha até travar. Os apoios azuis são flexíveis.'
      :next==='led'?'O LED entra no rebaixo com o emissor para baixo. As duas lâminas coloridas indicam onde passam os contatos. A presilha segura a borda da estrela.'
      :next==='lower'?'O M4 sobe o porta-lente pela guia. A altura geral continua ajustável pelo trilho traseiro.'
      :next==='dia'?'A lingueta dianteira encaixa nas seis posições do disco. O manípulo traseiro regula a altura do braço.'
      :'A roda lateral move a objetiva e a câmera juntas. A platina e a iluminação ficam na coluna.';
    adjust();
    setView(pos,target);
  }
  $('iso').onclick = () => changeView('all',[505,-640,463]);
  $('front').onclick = () => changeView('all',[0,-755,218]);
  $('back').onclick = () => changeView('all',[100,760,290]);
  $('ledDetail').onclick = () => {
    const z=448+Number(fields.led.input.value)-406;
    changeView('led',[158,-207,z+123],[0,13,z]);
  };
  $('diaDetail').onclick = () => {
    $('diaphragm').checked=true;
    const z=314+Number(fields.dia.input.value)-307;
    changeView('dia',[136,-172,z+169],[10,12,z]);
  };
  $('cameraDetail').onclick = () => {
    const z=78+Number(fields.camera.input.value)-78+Number(fields.coarse.input.value)-228+Number(fields.fine.input.value);
    changeView('camera',[-129,-190,z+20],[-10,-16,z-12]);
  };
  $('lowerDetail').onclick = () => {
    const z=Number(fields.low.input.value);
    changeView('lower',[147,-140,z+101],[16,23,z]);
  };
  $('focusDetail').onclick = () => {
    const z=160+Number(fields.coarse.input.value)-228;
    changeView('focus',[-215,-367,z+142],[-14,13,z]);
  };
  for (const field of Object.values(fields)) field.input.addEventListener('input',adjust);
  for (const id of ['lens2','shroud','usb','hardware','diaphragm','aperture','detach']) $(id).addEventListener('change',adjust);
  for (const [id,step] of [['focusDown',-.2],['focusUp',.2]]) {
    $(id).onclick=()=> {
      const field=fields.fine.input;
      field.value=Math.min(Number(field.max),Math.max(Number(field.min),Number(field.value)+step)).toFixed(2);
      adjust();
    };
  }
  $('reset').onclick=()=>{
    for (const {input} of Object.values(fields)) input.value=input.defaultValue;
    for (const id of ['lens2','shroud','usb','hardware','diaphragm']) $(id).checked=true;
    $('aperture').value='4';
    $('detach').checked=false;
    changeView('all',[505,-640,463]);
  };
  new ResizeObserver(()=>{
    camera.aspect=host.clientWidth/host.clientHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(host.clientWidth,host.clientHeight,false);
  }).observe(host);
  adjust();
  renderer.setAnimationLoop(()=>{controls.update();renderer.render(scene,camera);});
}
start().catch(e=>{console.error(e);$('part').textContent='O visualizador 3D não pôde iniciar neste navegador.';});
