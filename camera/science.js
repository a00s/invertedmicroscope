el('science').innerHTML=`
<details open><summary>Aquisição · MD500</summary>
<div class="grid" id="timing"></div>
<select id="mode">
<option value="test">Teste óptico · 7 posições</option>
<option value="photo">Auto Photometric Calibration</option>
<option value="center">Auto Detect Optical Center</option>
<option value="auto">AUTO CALIBRATE · fundo até centro</option>
<option value="orientation">Auto Detect Orientation · experimental</option>
<option value="angular3d">3D experimental · 38 padrões</option>
<option value="circle">Multiangular · circular</option>
<option value="grid">Grade</option><option value="spiral">Espiral</option>
<option value="rgb">RGB sequencial</option><option value="dpc">DPC · experimental</option></select>
<p id="guide"></p>
<div class="row"><button id="run">Iniciar</button><button id="hold">Pausar</button><button id="cancel">Cancelar</button></div>
<p id="stage"></p><progress id="progress"></progress>
<canvas id="heat" width="466" height="466" hidden style="width:100%;background:#000"></canvas>
<pre id="report"></pre></details>
<details><summary>ROI e sequência</summary><div id="sequence" class="grid"></div>
<label><input type="checkbox" id="median">Mediana</label>
<label><input type="checkbox" id="reverse">Inverter ordem</label>
<p>Raio do ponto e cor usam o padrão atual. Medição em RGB8 relativo. Tempo de exposição em unidades de 0,1 ms.</p></details>
<details><summary>Orientação · perfil manual</summary>
<p>Informe M a partir de um alvo conhecido. +X para a direita e +Y para baixo. Posição da fonte, oposta à propagação.</p>
<div class="grid" id="matrix"></div>
<label><input id="verified" type="checkbox">Validei orientação, abertura e sincronização</label>
<div id="directions" class="row"></div><button id="store">Salvar perfil</button><select id="profiles"><option>Perfil</option></select></details>
<details><summary>Histórico e processamento</summary>
<select id="history"></select>
<div id="links"></div>
<button id="process">Reprocessar DPC</button><div id="compare"></div>
<p>Contraste relativo. Sem interpretação de altura ou espessura.</p></details>
<details open><summary>Histórico 2D / 3D</summary><div id="volumes"></div><p>Disparidade aparente em pixels. Altura física, fase e tomografia pendentes.</p></details>`
fields('timing',[['exposure','Exp. ×0,1 ms',500],['gain','Ganho',0],['settle','Espera ms',1100],['discard','Descartar',2],['frames','Quadros',1],['radius','Pupila px',100]])
fields('sequence',[['left','ROI X',1264],['top','ROI Y',940],['width','Largura',64],['height','Altura',64],['positions','Posições',16],['rings','Raios',1],['rmin','Mínimo',30],['rmax','Máximo',90],['repeat','Repetições',1]])
fields('matrix',[['a','a',1],['b','b',0],['c','c',0],['d','d',1]])
let settings=()=>Object.fromEntries([...document.querySelectorAll('#geometry input,#timing input,#sequence input,#matrix input')].map(e=>[e.id,+e.value]))
const profiles=JSON.parse(localStorage.mdProfiles||'{}')
for(let key in profiles)el('profiles').add(new Option(key,key))
el('store').onclick=()=>{
 let key=prompt('Objetiva e montagem')
 if(!key)return
 if(!profiles[key])el('profiles').add(new Option(key,key))
 profiles[key]=settings();localStorage.mdProfiles=JSON.stringify(profiles)
}
el('profiles').onchange=()=>{
 for(let [k,v] of Object.entries(profiles[el('profiles').value]||{}))el(k).value=v
 el('verified').checked=false;update(false)
}
for(let [dir,u,v] of [['←',-1,0],['→',1,0],['↑',0,-1],['↓',0,1]]){
 let b=document.createElement('button');b.textContent=dir;b.onclick=()=>{
  if(!el('verified').checked)return alert('Confirme a calibração primeiro')
  let {a,b,c,d,rmax,cx,cy}=settings(),det=a*d-b*c
  if(!det)return alert('Matriz singular')
  let dx=(u*d-v*b)/det,dy=(v*a-u*c)/det,s=rmax/Math.hypot(dx,dy)
  el('kind').value=5;move(cx+dx*s,cy+dy*s)
 };el('directions').append(b)
}
el('mode').onchange=()=>el('guide').textContent=({angular3d:'Localize o alvo antes. Recorte 512 × 512, discos de 5 pixels, cores e semicírculos. Usa brilho, exposição, ganho e quadros acima. Mantenha o foco fixo.',test:'LED desligado. Compara preto, branco, preto, centro, direita, esquerda e preto.',photo:'Região transparente, sem mover a tela. Cinco níveis por cor.',center:'Selecione no histórico uma fotometria da mesma montagem e ROI.',auto:'Região transparente. Ao final, insira um alvo assimétrico e execute orientação separadamente.',orientation:'Alvo estático texturizado. Desfoque levemente em sentido conhecido. Repita no sentido oposto para validar o sinal.',dpc:'Abertura e orientação validadas. Amostra imóvel. Quatro semicírculos e fundo.'})[el('mode').value]||'Mantenha a amostra estática durante a série.'
el('mode').onchange()
el('greenOnly').onchange=()=>{el('scan3d').textContent=el('greenOnly').checked?'Varrer 3D · verde':'Varrer 3D · 38 padrões'}
el('scan3d').onclick=async()=>{
 if(busy||adjusting||waiting)return
 el('scan3d').disabled=true
 try{
  const s=await (await fetch('/status')).json(),f=s.job.center
  if(!f?.target||s.job.token!==locatedToken||s.job.running||targetJob!==locatedToken||!target)
   throw Error('Localize novamente o alvo no AMOLED.')
  if(!s.panel.connected||!s.camera.exposure)throw Error('Confira a câmera e o AMOLED.')
  const p=s.panel.last.pattern
  if(p?.k!==3||p.x!==Math.round(f.cx)||p.y!==Math.round(f.cy)||!p.level)
   throw Error('O ponto foi alterado. Localize novamente o alvo.')
  el('mode').value='angular3d';el('mode').onchange()
  for(const key of ['exposure','gain'])el(key).value=s.camera[key]
  for(const key of ['cx','cy'])el(key).value=f[key]
  el('level').value=el('out').value=p.level
  await el('run').onclick()
 }catch(e){alert(e.message)}
}
el('run').onclick=async()=>{
 stopMotion();el('auto').checked=false;armed=false
 const s=settings()
 if(el('mode').value==='angular3d'){
  if(!target||!targetJob||targetJob!==locatedToken)return alert('Localize novamente o alvo no AMOLED.')
  Object.assign(s,{green_only:el('greenOnly').checked,target,left:Math.max(0,Math.min(2080,target.x-256)),top:Math.max(0,Math.min(1432,target.y-256)),width:512,height:512,positions:38,rings:1,repeat:1})
 }
 try{const result=await post('run',{...s,M:[[s.a,s.b],[s.c,s.d]],pattern:pattern(),mode:el('mode').value,profile:el('history').value,median:el('median').checked,reverse:el('reverse').checked,verified:el('verified').checked})
  if(s.target){targetJob=result.token;busy=true;stopState(true);el('scan3d').disabled=true}
 }catch(e){alert(e.message)}
}
el('hold').onclick=()=>post('pause')
let stopping=false
function stopState(running){
 if(!running)stopping=false
 el('stopSearch').disabled=!running||stopping
 el('stopSearch').textContent=stopping?'Parando…':'Parar busca'
}
el('stopSearch').onclick=el('cancel').onclick=async()=>{
 if(stopping)return
 stopping=true;stopState(true)
 try{await post('cancel');await status()}
 catch(e){stopping=false;stopState(busy);alert(e.message)}
}
el('history').onchange=()=>{
 el('links').replaceChildren()
 for(let f of ['metadata','calibration','acquisition']){
  let a=document.createElement('a');a.textContent=f+' ';a.href='/results/'+el('history').value+'/'+f+'.json';a.target='_blank';el('links').append(a)
 }
}
el('process').onclick=async()=>{
 try{
 let name=el('history').value,r=await post('process',{name})
 el('compare').replaceChildren()
 for(let k of ['horizontal','vertical','magnitude','direction','valid']){
  let img=new Image();img.src='/results/'+name+'/processed/'+r.result+'/'+k+'.png';img.width=145;img.title=k;el('compare').append(img)
 }
 }catch(e){alert(e.message)}
}
let locatedToken='', shownVolumes='', previous='',applied=''
window.labStatus=async s=>{
 const latest=s.explorations?.[0]
 if(latest){
  const link=el('latestMap')
  link.hidden=false
  link.href='/results/'+latest+'/reconstruction/explore/index.html'
 }
 let j=s.job
 if(!j)return
 const saved=s.reports||[]
 const key=JSON.stringify(saved)
 if(shownVolumes!==key){
  shownVolumes=key
  el('volumes').replaceChildren()
  for(const entry of saved){
   const link=document.createElement('a')
   link.href=entry.url
   link.target='_blank';link.textContent=entry.label
   link.style.cssText='display:block;color:#77ebcf;margin:8px 0'
   el('volumes').append(link)
  }
 }
 if(s.history.join()!=previous){
  previous=s.history.join();el('history').replaceChildren()
  s.history.forEach(n=>el('history').add(new Option(n,n)));el('history').onchange()
 }
 busy=!!j.running;stopState(busy)
 document.querySelector('aside').classList.toggle('scanning',busy)
 for(let k of ['side','ledFocus','light','resetTarget','adjust'])el(k).disabled=busy||adjusting
 el('locate').disabled=busy||!target
 const ready=!busy&&j.stage==='Concluído'&&j.center?.target&&j.profiles
 if(ready&&!target&&applied!==j.id){
  target=j.center.target;targetJob=j.token
  el('left').value=j.center.roi[0];el('top').value=j.center.roi[1]
  el('width').value=j.center.roi[2]-j.center.roi[0]
  el('height').value=j.center.roi[3]-j.center.roi[1]
  mark()
 }
 el('greenOnly').disabled=busy
 const scan=el('scan3d')
 scan.disabled=!!(adjusting||!ready||!target||targetJob!==j.token)
 const angular=busy&&(j.stage.startsWith('Multiangular')||j.stage.startsWith('Processando disparidade')||j.stage==='angular3d')
 scan.textContent=angular?'Varredura · '+j.progress+'/'+(j.total||'…'):el('greenOnly').checked?'Varrer 3D · verde':'Varrer 3D · 38 padrões'
 if(angular)el('stopSearch').textContent=stopping?'Parando…':'Parar varredura'
 const link=el('open3d')
 link.hidden=busy||!s.volumes?.includes(j.id)
 if(!link.hidden){
  link.href=saved.find(r=>r.name===j.id)?.url||'/results/'+j.id+'/reconstruction/angular-v2/index.html'
  link.textContent=j.stage!=='Concluído'?'Explorar imagens 2D':j.warning?'Explorar · sem validação':'Explorar resultado'
 }
 if(!j.stage)return
 if(busy&&!targetJob&&j.id!==attached){
  attached=j.id
  try{
   const meta=await (await fetch('/results/'+j.id+'/metadata.json')).json()
   if(meta.config.target){target=meta.config.target;targetJob=j.token}
  }catch{attached=''}
 }
 if(targetJob&&targetJob===j.token){
  el('targetlabel').textContent=busy?j.stage+' · '+j.progress+'/'+j.total:j.center?'Alvo → AMOLED '+j.center.cx.toFixed(1)+', '+j.center.cy.toFixed(1):j.stage
 }
 el('stage').textContent=j.stage+' · '+j.progress+'/'+(j.total||'?')+(j.running?' · ≈ '+(j.remaining||'…')+' s':'')+(j.warning||'')
 el('progress').max=j.total||1;el('progress').value=j.progress
 el('run').disabled=j.running;el('hold').textContent=s.paused?'Retomar':'Pausar'
 if(j.search?.seed){
  const {seed,axes}=j.search
  el('stage').textContent+=' · início em ('+seed.x+', '+seed.y+') '+Object.entries(axes).map(([k,v])=>k.toUpperCase()+' '+v).join(' · ')
 }
 let info=j.readings.slice(-7).map(([k,l,m,clip])=>s.names[k-1]+' '+l+' → '+m+' · '+(100*clip).toFixed(1)+'% sat.').join('\n')
 if(j.edge)info+='\nBorda X, Y, raio, sinal · '+j.edge.join(' · ')
 if(j.points.length){
  let h=el('heat'),c=h.getContext('2d');h.hidden=false;c.clearRect(0,0,466,466)
  let max=Math.max(1,...j.points.map(a=>a[2]))
  for(let [x,y,z] of j.points){c.fillStyle='hsl('+(240-240*Math.max(0,z/max))+' 85% 50%)';c.fillRect(x-9,y-9,18,18)}
  c.strokeStyle='white';c.strokeRect(228,228,9,9)
  if(j.center){
   let {cx,cy,radius,rms,boundary}=j.center
   c.beginPath();c.arc(cx,cy,radius,0,7);c.stroke()
   c.fillStyle='white';for(let [x,y] of boundary)c.fillRect(x,y,2,2)
   info+='\nCentro '+cx.toFixed(1)+', '+cy.toFixed(1)+' · Δ '+(cx-232.5).toFixed(1)+', '+(cy-232.5).toFixed(1)+' px\nR '+radius.toFixed(1)+' · RMS '+rms.toFixed(2)+' px'
   if(applied!==j.id&&(!target||j.token===targetJob)){applied=j.id;
   el('kind').value=5;el('x').value=Math.round(cx);el('y').value=Math.round(cy);el('r').value=j.center.spot_radius||6;for(let key of ['cx','cy','radius'])el(key).value=j.center[key].toFixed(2);el('verified').checked=false;update(false)}
  }
 }else el('heat').hidden=true
 if(j.neighborhood){
  info+='\nAlvo escuro · estimativa pela vizinhança 512 × 512 px'
  if(targetJob===j.token){
   el('targetlabel').textContent+=' · vizinhança 512 px'
   el('left').value=j.neighborhood[0];el('top').value=j.neighborhood[1]
   el('width').value=el('height').value=512;mark()
  }
 }
 if(j.thresholds)info+='\nLimiar relativo · '+Object.entries(j.thresholds).map(([axis,v])=>axis.toUpperCase()+' '+v.toFixed(2)).join(' · ')
 if(j.profiles){
  let h=el('heat'),c=h.getContext('2d');h.hidden=false;c.clearRect(0,0,466,466)
  for(let [axis,rows] of Object.entries(j.profiles)){
   let base=axis==='y'?205:435,peak=Math.max(1,...rows.map(a=>a[1]))
   c.fillStyle=axis==='y'?'#6aebcb':'#ffb96f';c.font='19px system-ui'
   c.fillText(axis.toUpperCase()+' · '+rows[0][0]+' a '+rows.at(-1)[0]+' px · pico '+peak.toFixed(1),15,base-164)
   rows.forEach(([pos,v],i)=>c.fillRect(15+21*i,base,16,-Math.max(1,145*v/peak)))
  }
  if(j.center){
   const f=j.center
   info+='\nCentro X '+f.cx.toFixed(1)+' · Y '+f.cy.toFixed(1)+'\nLargura a meia altura '+f.axes.x.width.toFixed(1)+' × '+f.axes.y.width.toFixed(1)+' px'
   if(applied!==j.id&&(!target||targetJob===j.token)){
    applied=j.id
    for(let k of ['cx','cy','radius'])el(k).value=f[k].toFixed(2)
    el('verified').checked=false
    el('kind').value=3;el('x').value=Math.round(f.cx);el('y').value=Math.round(f.cy)
    sourceDefaults();el('r').value=0;el('level').value=f.level
    if(targetJob===j.token){armed=true;locatedToken=j.token}
    update(false)
   }
  }
 }
 if(j.photo)info+='\nNíveis úteis RGBW '+[25,26,27,2].map(k=>j.photo.channels[k].useful.join(',')).join(' / ')
 if(j.candidate)info+='\n'+JSON.stringify(j.candidate,null,1)
 el('report').textContent=info
}
let target=null,targetJob='',busy=false,attached=''
function bounds(){
 const a=canvas.getBoundingClientRect(),s=Math.min(a.width/canvas.width,a.height/canvas.height)
 return {s,left:a.left+(a.width-canvas.width*s)/2,top:a.top+(a.height-canvas.height*s)/2}
}
function mark(){
 const box=el('marker')
 box.hidden=!target
 if(!target)return
 const main=canvas.parentElement,rect=main.getBoundingClientRect(),q=bounds()
 const x=val('left'),y=val('top'),w=val('width'),h=val('height')
 Object.assign(box.style,{left:q.left-rect.left+main.scrollLeft+x*q.s+'px',top:q.top-rect.top+main.scrollTop+y*q.s+'px',width:w*q.s+'px',height:h*q.s+'px'})
 box.style.setProperty('--x',(target.x+.5-x)*q.s-2+'px')
 box.style.setProperty('--y',(target.y+.5-y)*q.s-2+'px')
}
new ResizeObserver(mark).observe(canvas)
function selectTarget(x,y){
 if(busy||x<0||y<0||x>=2592||y>=1944)return
 const w=val('side')
 el('scan3d').disabled=true;el('open3d').hidden=true
 target={x,y,frame:last,selected:new Date().toISOString()}
 targetJob=''
 el('left').value=Math.min(2592-w,Math.max(0,x-w/2))
 el('top').value=Math.min(1944-w,Math.max(0,y-w/2))
 el('width').value=el('height').value=w
 el('verified').checked=false
 el('targetlabel').textContent='Alvo X '+x+' · Y '+y
 el('locate').disabled=false
 el('verified').checked=false
 mark()
}
canvas.onclick=e=>{
 const q=bounds()
 selectTarget(Math.floor((e.clientX-q.left)/q.s),Math.floor((e.clientY-q.top)/q.s))
}
el('side').onchange=()=>{if(target)selectTarget(target.x,target.y)}
el('resetTarget').onclick=()=>{
 if(busy)return
 el('scan3d').disabled=true
 target=null;targetJob='';mark();el('locate').disabled=true
 el('targetlabel').textContent='Clique na célula na imagem'
 el('side').value=64;Object.entries({left:1264,top:940,width:64,height:64}).forEach(([k,v])=>el(k).value=v)
}
let adjusting=false
async function adjust(focus,led=false){
 if(busy||adjusting||waiting)return
 stopMotion()
 if(paused)el('pause').click()
 adjusting=true
 el('ledFocus').disabled=el('adjust').disabled=el('light').disabled=true
 el('meter').textContent='Medindo luz…'
 el('boost').value='auto';refreshBoost()
 try{
  if(focus){
   el('kind').value=2;sourceDefaults();el('level').value=255
   await update(true)
   if(!el('msg').textContent.startsWith('QSPI'))throw Error(el('msg').textContent)
  }
  const r=await post('adjust',{led})
  el('meter').textContent=(r.warning||'Ajustado')+' · '+r.exposure+' ms · '+(100*r.clip).toFixed(1)+'% sat.'
 }catch(e){el('meter').textContent=e.message}
 finally{adjusting=false;el('ledFocus').disabled=el('adjust').disabled=el('light').disabled=busy}
}
el('light').onclick=()=>adjust(true)
el('adjust').onclick=()=>adjust(false)
el('locate').onclick=async()=>{
 if(!target||busy)return
 stopMotion();el('auto').checked=false;armed=false
 if(paused)el('pause').click()
 const s=settings()
 busy=true;el('locate').disabled=true
 try{
  const result=await post('run',{...s,mode:'target',target,pattern:pattern(),discard:Math.max(1,s.discard)})
  targetJob=result.token;stopState(true)
 }catch(e){busy=false;el('locate').disabled=false;alert(e.message)}
}

el('ledFocus').onclick=()=>adjust(false,true)
