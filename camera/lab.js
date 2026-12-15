const el=id=>document.getElementById(id), map=el('map'), pen=map.getContext('2d')
function fields(box,defs){
 for(let [key,label,value] of defs){
  el(box).insertAdjacentHTML('beforeend','<label>'+label+'<input type="number" step="any" id="'+key+'" value="'+value+'"></label>')
 }
}
fields('coords',[['x','X · px',233],['y','Y · px',233],['r','Raio · px',30]])
fields('more',[['inner','Raio int.',10],['w','Espessura',5],['angle','Início °',0],['end','Fim °',90],['rot','Rotação °',0],['n','Pontos',16],['step','Passo px',12],['R','R',255],['G','G',255],['B','B',255],['speed','Passo ms',300]])
fields('geometry',[['cx','Centro X',232.5],['cy','Centro Y',232.5],['h','Altura mm',''],['pitch','mm/px ≈',0.07795],['na','NA',.25],['index','Índice',1]])
const val=id=>Number(el(id).value)
let i=0,timer,waiting=false,pending,armed=false,lastKeep=0
function pattern(){
 let p={k:val('kind'),level:val('level'),mask:el('mask').value,i}
 for(let f of document.querySelectorAll('#coords input,#more input'))p[f.id]=Number(f.value)
 return p
}
async function post(path,p={}){
 let r=await fetch('/'+path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(p)})
 let v=await r.json()
 if(v.error)throw Error(v.error)
 return v
}
function overlay(){
 let x=val('cx'),y=val('cy'),h=val('h'),p=val('pitch'),n=val('index'),na=val('na')
 let d=Math.hypot(val('x')-x,val('y')-y)*p
 pen.strokeStyle='#ffae54';pen.strokeRect(228,232,10,1);pen.strokeRect(233,227,1,10)
 pen.strokeStyle='#63fadd';pen.beginPath();pen.arc(x+.5,y+.5,4,0,Math.PI*2);pen.stroke()
 if(!(h>0&&n>na&&na>0&&p>0)){el('model').textContent='Informe a distância da superfície emissora à amostra. Centro inicial nominal.';return}
 let lim=h*Math.tan(Math.asin(na/n)),a=Math.atan2(d,h),s=val('r')*p
 pen.setLineDash([6,5]);pen.beginPath();pen.arc(x+.5,y+.5,lim/p,0,Math.PI*2);pen.stroke();pen.setLineDash([])
 el('model').textContent='Centro do disco · θ '+(a*180/Math.PI).toFixed(2)+'° · NA '+(n*Math.sin(a)).toFixed(3)+' · abertura radial '+((Math.atan2(d+s,h)-Math.atan2(d-s,h))*180/Math.PI).toFixed(1)+'° · limite '+lim.toFixed(2)+' mm'
}
async function update(send=el('auto').checked){
 el('out').value=val('level')
 pending={...pattern(),send}
 if(waiting)return
 waiting=true
 while(pending){
  let p=pending;pending=null
  try{
   let {preview,info}=await post('pattern',p)
   const img=new Image();img.src='data:image/png;base64,'+preview;await img.decode()
   pen.drawImage(img,0,0);overlay()
   if(info.id)armed=p.k!==1
   el('msg').textContent=info.id?'QSPI concluído · '+info.total_ms.toFixed(0)+' ms · #'+info.id:'Prévia local · sem envio'
  }catch(e){el('msg').textContent=e.message;el('auto').checked=false;stopMotion()}
 }
 waiting=false
}
function stopMotion(){clearInterval(timer);timer=null;el('animate').textContent='Animar'}
el('animate').onclick=()=>{
 if(timer)return stopMotion()
 timer=setInterval(()=>{if(waiting)return;i++;if(val('kind')===19)el('rot').value=(val('rot')+5)%360;update()},Math.max(80,val('speed')))
 el('animate').textContent='Parar'
}
el('on').onclick=()=>update(true)
el('off').onclick=()=>{stopMotion();el('kind').value=1;sourceDefaults();update(true)}
for(let [label,k] of [['Disco',5],['Branco',2],['R',25],['G',26],['B',27]]){
 let b=document.createElement('button');b.textContent=label;b.onclick=()=>{el('kind').value=k;sourceDefaults();update()};el('quick').append(b)
}
document.querySelectorAll('aside input,#kind').forEach(f=>f.oninput=()=>update())
function move(x,y){
 if([1,2,25,26,27].includes(val('kind')))el('kind').value=5
 for(let [key,v] of [['x',x],['y',y]])el(key).value=Math.max(0,Math.min(465,Math.floor(v)))
 update()
}
map.onpointerdown=e=>{map.focus();map.setPointerCapture(e.pointerId);map.onpointermove(e)}
map.onpointermove=e=>{if(map.hasPointerCapture(e.pointerId)){let a=map.getBoundingClientRect();move((e.clientX-a.left)*466/a.width,(e.clientY-a.top)*466/a.height)}}
map.onwheel=e=>{e.preventDefault();el('r').value=Math.min(466,Math.max(1,val('r')-Math.sign(e.deltaY)*2));update()}
map.onkeydown=e=>{
 let v={ArrowUp:[0,-1],ArrowDown:[0,1],ArrowLeft:[-1,0],ArrowRight:[1,0]}[e.key]
 if(v){e.preventDefault();move(val('x')+v[0],val('y')+v[1])}
}
let presets=JSON.parse(localStorage.mdPresets||'{}')
for(let key of Object.keys(presets))el('saved').add(new Option(key,key))
el('preset').onclick=()=>{
 let key=prompt('Nome do padrão')
 if(!key)return
 if(!presets[key])el('saved').add(new Option(key,key))
 presets[key]=pattern();localStorage.mdPresets=JSON.stringify(presets)
}
el('saved').onchange=e=>{
 let p=presets[e.target.value];if(!p)return
 for(let key in p)if(el(key))el(key).value=p[key]
 el('kind').value=p.k;i=p.i;update()
}
let times=[],mini=document.createElement('canvas');mini.width=216;mini.height=162
const m=mini.getContext('2d',{willReadFrequently:true})
let brightField=false
window.measure=img=>{
 m.drawImage(img,0,0,216,162)
 let a=m.getImageData(0,0,216,162).data,h=new Uint32Array(256),sum=0
 for(let j=0;j<a.length;j+=4){let b=Math.round(.299*a[j]+.587*a[j+1]+.114*a[j+2]);h[b]++;sum+=b}
 // Red retains detail under the bright, blue-biased bench LED.
 let clipped=0,usable=0
 for(let j=0;j<a.length;j+=4){
  if(a[j+1]>=248 && a[j+2]>=248)clipped++
  if(a[j]<250)usable++
 }
 const focus=clipped>(brightField ? .25 : .5)*a.length/4 && usable>a.length/40
 if(focus!==brightField){brightField=focus;refreshBoost()}
 let c=el('hist').getContext('2d');c.clearRect(0,0,180,45);c.fillStyle='#73e8c1'
 for(let j=0;j<256;j++)c.fillRect(j*180/256,45,1,-Math.log1p(h[j])*4.2)
 times.push(performance.now());if(times.length>16)times.shift()
 el('counts').textContent=(times.length>1?((times.length-1)*1000/(times.at(-1)-times[0])).toFixed(2):'…')+' FPS · média relativa '+(sum*4/a.length).toFixed(1)+'/255'
}
async function status(){
 try{
  let s=await (await fetch('/status')).json(),c=s.camera
  el('usb').textContent=s.panel.status
  el('cam').textContent=(c.exposure/10).toFixed(1)+' ms '+(c.auto===1?'manual':'auto')+' · ganho '+c.gain
  if(!el('kind').length){s.names.forEach((v,j)=>el('kind').add(new Option((j+1)+' · '+v,j+1)));el('kind').value=5;update(false)}
  if(armed)await post('keep')
  if(window.labStatus)labStatus(s)
 }catch{el('usb').textContent='Servidor indisponível'}
}
status();setInterval(status,1800)
let shown='', activePoint=null, changingColor=false
const colorButtons=document.querySelectorAll('#pixelColors button')
function showColor(a){
 activePoint=a.connected&&a.p?.k===3?a:null
 const p=activePoint?.p
 el('pixelPosition').textContent=p?'X '+p.x+' · Y '+p.y+(a.expired?' · apagado':''):'Selecione um pixel'
 for(const b of colorButtons){
  b.disabled=!p||changingColor||busy||adjusting
  b.setAttribute('aria-pressed',String(!!p&&!a.expired&&[...'RGB'].every(k=>(p[k]??255)===(b.dataset.color.includes(k)?255:0))))
 }
}
for(const button of colorButtons)button.onclick=async()=>{
 if(!activePoint||changingColor||busy||adjusting)return
 stopMotion()
 changingColor=true
 const point=activePoint
 showColor(point)
 try{
  const result=await post('pixel-color',{id:point.id,color:button.dataset.color})
  armed=true
  const p=result.pattern
  el('kind').value=3
  for(const key of ['x','y','level','R','G','B'])el(key).value=p[key]
  el('r').value=0
  showColor({connected:true,id:result.id,p})
  await update(false)
  el('msg').textContent='Pixel '+p.x+', '+p.y+' · '+button.textContent
 }catch(e){el('msg').textContent=e.message}
 finally{changingColor=false;if(activePoint)showColor(activePoint)}
}
async function watchPanel(){
 try{
  const a=await (await fetch('/panel')).json()
  if(!changingColor)showColor(a)
  const key=[a.id,a.expired,a.connected].join()
  singlePixel=a.connected&&!a.expired&&a.p?.k===3;refreshBoost()
  if(key!==shown){
   const c=el('actual').getContext('2d')
   const text=el('actualText')
   if(!a.connected||!a.p||a.expired){
    c.clearRect(0,0,466,466)
    text.textContent=!a.connected?'Desconectado':!a.p?'Sem comando confirmado':'Tempo de segurança esgotado'
   }else{
    const p=a.p,res=await post('pattern',{...p,send:false})
    let img=new Image();img.src='data:image/png;base64,'+res.preview;await img.decode()
    c.clearRect(0,0,466,466)
    if(p.level!==0)c.drawImage(img,0,0)
    const name=el('kind').options[p.k-1]?.textContent||p.k
    text.textContent=name+(p.x!=null?' · '+p.x+', '+p.y:'')+(p.r!=null&&p.k===5?' · r '+p.r:'')+' · brilho '+(p.k===1?0:p.level??80)+' · '+Math.round(a.ms)+' ms'
   }
   shown=key
  }
 }catch{el('actualText').textContent='Sem confirmação';shown=''}
 finally{setTimeout(watchPanel,220)}
}
watchPanel()
// Start narrow sources at maximum brightness, while retaining manual adjustment.
let previousLevel=105,narrow=false
function sourceDefaults(){
 const small=val('kind')===3||([17,18].includes(val('kind'))&&val('w')===1)
 if(small&&!narrow){previousLevel=val('level');el('level').value=255}
 if(!small&&narrow)el('level').value=previousLevel
 narrow=small
}
for(const field of ['kind','w'])el(field).oninput=()=>{sourceDefaults();update()}
let singlePixel=false
function refreshBoost(){
 const mode=el('boost').value
 const factor=mode==='auto'?(singlePixel?6:1):Number(mode)
 const focus=mode==='focus'||(mode==='auto'&&!singlePixel&&brightField)
 canvas.style.filter=focus?'url(#ledContrast)':factor===1?'none':'brightness('+factor+')'
 el('boostValue').textContent=focus?'Cinza · canal R':mode==='auto'?factor+'×':''
}
el('boost').onchange=refreshBoost
