const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const M = require('../js/fisica-modelos.js');
function close(a,b){assert.ok(Math.abs(a-b)<1e-9,`${a} != ${b}`);}
close(M.rampa(30,2).a,4.9);
assert.ok(M.rampa(30,2).tiempo < M.rampa(10,2).tiempo);
close(M.rampa(20,4).tiempo/M.rampa(20,1).tiempo,2);
assert.deepEqual(M.regla(5,12),{inicio:5,final:17,longitud:12,mm:120});
assert.equal(M.densidad(100,200).estado,'Flota');
assert.equal(M.densidad(200,200).estado,'Suspendido');
assert.equal(M.densidad(400,200).estado,'Se hunde');
close(M.densidad(100,200).rho,M.densidad(200,400).rho);
const trip=M.movimiento(6,4,2);assert.deepEqual(trip,{distancia:10,desplazamiento:2,tiempo:5,rapidez:2,velocidad:.4});
assert.equal(M.movimiento(6,6,2).desplazamiento,0);
assert.equal(M.movimiento(3,6,2).velocidad,-2/3);
assert.deepEqual(M.fuerzas(12,4,2,0,2),{neta:8,a:4,velocidad:8,posicion:8});
assert.deepEqual(M.fuerzas(4,4,2,3,2),{neta:0,a:0,velocidad:3,posicion:6});
assert.equal(M.fuerzas(4,12,2,0,2).a,-4);
const estatico = M.rozamientoHorizontal(20,10,.3,0);
assert.deepEqual(estatico,{rozamiento:-20,neta:0,aceleracion:0});
close(M.rozamientoHorizontal(40,10,.3,0).aceleracion,1.06);
close(M.rozamientoHorizontal(0,10,.3,1).aceleracion,-2.94);
close(M.rozamientoHorizontal(0,10,.3,-1).aceleracion,2.94);
assert.equal(M.circuito(6,3,true).corriente,2);
assert.equal(M.circuito(6,6,true).corriente,1);
assert.deepEqual(M.circuito(6,3,false),{corriente:0,potencia:0});
const root=path.resolve(__dirname,'..');
const lessons=JSON.parse(fs.readFileSync(path.join(root,'datos/fisica-lecciones.json'),'utf8'));
assert.equal(Object.keys(lessons).length,9);
for(const [id,l] of Object.entries(lessons)){
 assert.equal(l.questions.length,5);
 for(const q of l.questions){assert.ok(q.answer>=0&&q.answer<q.options.length);assert.ok(q.why.trim());}
 const html=fs.readFileSync(path.join(root,'fisica',`${id}.html`),'utf8');
 assert.ok(html.includes('data-physics-quiz'));assert.ok(html.includes('data-lab='));assert.ok(html.includes('id="prueba"'));
}
console.log('Modelos: unidades, extremos, ida/vuelta, equilibrio y circuito abierto correctos. Nueve lecciones con 45 preguntas y laboratorios.');

// Resultados recalculados con las magnitudes y unidades de cada enunciado.
const challenges=JSON.parse(fs.readFileSync(path.join(root,'datos/fisica-retos.json'),'utf8'));
const expected={
 'introduccion-a-la-fisica':.28*100,'magnitudes-unidades-y-vectores':Math.hypot(6,8),
 cinematica:2*6,'dinamica-y-equilibrio':2*3,'trabajo-y-energia':10*5,'impulso-y-gravitacion':2*(4-1),
 hidrostatica:1000*10*2,hidrodinamica:.02/.01,'ecuacion-de-bernoulli':.5*1000*(2**2-1**2),
 'temperatura-y-calor':.2*4180*10,'calorimetria-y-cambios-de-fase':.1*334000,termodinamica:500-200,
 'movimiento-armonico-simple':1/2,'ondas-y-sonido':340/170,'sismica-y-ondas-sismicas':60/3-60/6,
 'naturaleza-de-la-luz':2+2,'refraccion-e-instrumentos-opticos':300/1.5,
 electrostatica:9e9*2e-6*3e-6/(3**2),electrodinamica:12/6,magnetismo:2e-6*30000*.5,
 electromagnetismo:100*.02/.5,'materia-y-fisica-moderna':800/(2**3)
};
assert.deepEqual(Object.keys(challenges).sort(),Object.keys(expected).sort());
for(const [id,answer] of Object.entries(expected)){
 close(challenges[id].respuesta,answer);
 const html=fs.readFileSync(path.join(root,'fisica',id+'.html'),'utf8');
 assert.equal((html.match(/id="reto-aplicacion"/g)||[]).length,1);
 assert.ok(html.includes(`data-ph-answer="${answer}"`) || Math.abs(Number(html.match(/data-ph-answer="([^"]+)"/)[1])-answer)<1e-9);
}
// Comprueba las rutas HTTP y archivo local sin depender de la red de YouTube.
const vm=require('node:vm');
const videoScript=fs.readFileSync(path.join(root,'js/fisica-video.js'),'utf8');
for(const protocol of ['http:','https:','file:']){
 let click;
 const button={hidden:true,addEventListener:(event,handler)=>{click=handler;}};
 const iframe={focus(){this.focused=true;}};
 const frame={hidden:true,querySelector:()=>iframe,classList:{add(){}}};
 const help={};
 const wrap={dataset:{videoId:'wcHoWdWvceY'},parentElement:{querySelector:()=>help},querySelector:selector=>selector==='button'?button:frame};
 vm.runInNewContext(videoScript,{window:{location:{protocol}},document:{querySelectorAll:()=>[wrap]}});
 if(protocol==='file:'){assert.equal(wrap.hidden,true);assert.ok(help.textContent.includes('archivo local'));assert.equal(click,undefined);}
 else {assert.equal(button.hidden,false);click();assert.equal(button.hidden,true);assert.equal(frame.hidden,false);assert.ok(iframe.src.includes('/embed/wcHoWdWvceY?'));assert.equal(iframe.focused,true);}
}
for (const protocol of ['https:', 'file:']) {
 let click;
 const trigger = {hidden: false, addEventListener: (event, handler) => {click = handler;}};
 const iframe = {focus() {this.focused = true;}};
 const frame = {hidden: true, querySelector: () => iframe, classList: {add() {}}};
 const help = {};
 const wrap = {
  dataset: {videoId: 'wcHoWdWvceY', videoPreview: ''},
  parentElement: {querySelector: () => help},
  querySelector: selector => selector === 'a.ph-video-preview' ? trigger : frame
 };
 vm.runInNewContext(videoScript, {window: {location: {protocol}}, document: {querySelectorAll: () => [wrap]}});
 if (protocol === 'file:') {
  assert.equal(click, undefined);
  assert.equal(trigger.hidden, false);
  assert.ok(help.textContent.includes('archivo local'));
 } else {
  let prevented = false;
  const event = {preventDefault: () => {prevented = true;}};
  click({...event, ctrlKey: true});
  assert.equal(prevented, false);
  assert.equal(iframe.src, undefined);
  click(event);
  assert.equal(prevented, true);
  assert.ok(iframe.src.includes('/embed/wcHoWdWvceY?'));
  assert.equal(trigger.hidden, true);
  assert.equal(frame.hidden, false);
  assert.equal(iframe.focused, true);
 }
}
console.log('22 retos recalculados; video por HTTP/HTTPS y alternativa para archivo local correctos.');
