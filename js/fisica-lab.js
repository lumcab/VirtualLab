/* Aula de Física: laboratorios interactivos y cuestionario.
   Dibuja los simuladores en SVG a partir de js/fisica-modelos.js y respeta
   la preferencia de movimiento reducido. */
(() => {
  'use strict';

  // ── Utilidades: formato numérico y piezas SVG ──
  const M = window.FisicaModelos;
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const fmt = (x,d=2) => new Intl.NumberFormat('es-CO',{maximumFractionDigits:d}).format(Math.abs(x)<1e-9?0:x);
    const line=(x1,y1,x2,y2,color='#719895',width=2,extra='')=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${color}" stroke-width="${width}" ${extra}/>`;
  const text=(x,y,s,extra='')=>`<text x="${x}" y="${y}" ${extra}>${s}</text>`;
  const ball=(x,y,r=12,color='#e2a155')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${color}"/>`;
  // ── Configuración de cada laboratorio (texto, controles y métricas) ──
  const config={
    rampa:{title:'La rampa de las preguntas',intro:'Cambia solo la inclinación o la longitud. El bloque se suelta desde el reposo.',controls:[['angulo','Inclinación','°',5,45,1,20],['longitud','Longitud de rampa','m',1,5,.5,2]],model:'Bloque que desliza sin rozamiento, sin resistencia del aire y sin girar. g = 9,8 m/s². La reproducción está ralentizada; el tiempo calculado es el del modelo.',metrics:['Aceleración','Tiempo de llegada'],button:'Soltar bloque'},
    regla:{title:'Una regla, dos lecturas',intro:'Mueve el lápiz y cambia su longitud. Comprueba qué significa medir desde una marca distinta del cero.',controls:[['inicio','Marca inicial','cm',0,10,1,2],['longitud','Longitud','cm',2,15,1,12]],model:'Regla virtual con divisiones de 1 cm. La longitud se obtiene restando las dos lecturas. El dibujo representa una escala; no mide objetos reales sobre tu pantalla.',metrics:['Lectura final','Longitud','Equivalencia']},
    densidad:{title:'¿Flota o se hunde?',intro:'Construye un bloque virtual con la masa y el volumen que elijas. Predice antes de sumergirlo.',controls:[['masa','Masa','g',20,400,10,100],['volumen','Volumen','cm³',20,400,10,200]],model:'Agua de densidad 1 g/cm³; bloque homogéneo que no absorbe agua ni se disuelve. Tamaño del dibujo simbólico. La animación muestra el estado final, no calcula la trayectoria real ni las corrientes del agua.',metrics:['Densidad','Comparación','Resultado'],button:'Probar en agua'},
    movimiento:{title:'Un viaje de ida y vuelta',intro:'Elige los dos tramos y la rapidez constante de cada uno. La posición inicial es 0 m.',controls:[['ida','Ida hacia la derecha','m',1,12,1,6],['vuelta','Regreso a la izquierda','m',0,12,1,4],['rapidez','Rapidez en ambos tramos','m/s',1,5,.5,2]],model:'Recorrido rectilíneo, sin pausas. La rapidez tiene igual magnitud en ambos tramos; el cambio de sentido se idealiza como instantáneo. La animación usa una escala temporal para poder observarla.',metrics:['Distancia','Desplazamiento','Tiempo total','Rapidez promedio','Velocidad promedio'],button:'Recorrer la ruta'},
    fuerzas:{title:'El carrito de los dos equipos',intro:'Combina dos fuerzas opuestas. Puedes comenzar desde el reposo o con una velocidad inicial.',controls:[['derecha','Fuerza a la derecha','N',0,20,1,12],['izquierda','Fuerza a la izquierda','N',0,20,1,4],['masa','Masa del carrito','kg',1,10,1,2],['inicial','Velocidad inicial','m/s',-4,4,1,0]],model:'Carrito sin rozamiento en una pista horizontal. Fuerzas constantes durante 2 s; el peso y la fuerza normal se equilibran. El dibujo adapta la escala de posición, así que compara los valores numéricos entre pruebas.',metrics:['Fuerza neta','Aceleración','Velocidad a los 2 s','Posición a los 2 s'],button:'Observar 2 segundos'},
    onda:{title:'Una señal que vibra',intro:'Compara la frecuencia y la amplitud por separado. No se reproduce audio.',controls:[['frecuencia','Frecuencia ilustrada','Hz',1,5,1,2],['amplitud','Amplitud relativa','',1,4,1,2]],model:'Gráfica de una señal periódica frente al tiempo: el eje horizontal abarca 1 s. La animación desplaza esa ventana durante 1 s del modelo, mostrado en 6 s de pantalla. Las frecuencias de 1–5 Hz se usan para contar oscilaciones, no como tonos audibles. El sonido en el aire es longitudinal: esta curva no es la trayectoria de las partículas.',metrics:['Frecuencia','Amplitud relativa'],button:'Animar la señal'},
    luz:{title:'El espejo de los ángulos',intro:'Inclina el rayo que llega al espejo. Los ángulos se miden desde la normal, la línea perpendicular al espejo.',controls:[['angulo','Ángulo de incidencia','°',10,70,5,30]],model:'Reflexión especular en un espejo plano. El punto luminoso ilustra el camino; no representa la rapidez real de la luz.',metrics:['Ángulo de incidencia','Ángulo de reflexión'],button:'Seguir el rayo'},
    circuito:{title:'Cierra el camino',intro:'Combina una pila ideal con un resistor. El interruptor decide si hay una trayectoria cerrada.',controls:[['voltaje','Voltaje','V',1,12,1,6],['resistencia','Resistencia','Ω',1,12,1,3]],model:'Pila ideal y resistor óhmico; cables sin resistencia. No incluye calentamiento ni límites de los componentes. Los puntos indican corriente convencional y no la velocidad real de electrones. Usa solo este laboratorio virtual para estos valores.',metrics:['Corriente','Potencia en el resistor'],button:'Mostrar corriente'},
    observar:{title:'La rampa de las preguntas',intro:'Cambia la inclinación y observa cómo se mueve el bloque. No hay fórmulas: describe lo que ves y compara.',controls:[['angulo','Inclinación','°',5,45,1,20]],model:'Modelo cualitativo para observar. No se calculan aceleración ni tiempo; el dibujo exagera el movimiento para que puedas comparar.',metrics:['Inclinación','Observación'],button:'Soltar bloque'},
    globos:{title:'Un globo que atrae papelitos',intro:'Frota el globo y acércalo despacio a los papelitos. Predice antes de probar.',controls:[['frotar','Frotar el globo','',0,5,1,0],['acercar','Acercar a los papelitos','',0,5,1,0]],model:'Experiencia cualitativa de electricidad estática. No se calcula carga ni fuerza; solo se representa atracción de papelitos ligeros.',metrics:['Globo','¿Qué ocurre?'],button:'Probar'},
    empujes:{title:'El carrito de los dos equipos',intro:'Cambia la fuerza de cada equipo y observa si el carrito se mueve o se queda quieto.',controls:[['izquierda','Equipo izquierdo','',0,10,1,6],['derecha','Equipo derecho','',0,10,1,0]],model:'Comparación cualitativa de fuerzas opuestas. No se calcula aceleración ni velocidad; solo se representa el equilibrio o el sentido del movimiento.',metrics:['Fuerzas','Movimiento'],button:'Observar'},
    calor:{title:'Calor y cambios de estado',intro:'Aumenta el calor de la fuente y observa cómo cambia el agua. Sin fórmulas: describe lo que ves.',controls:[['calor','Calor de la fuente','',0,5,1,0]],model:'Experiencia cualitativa de transferencia de calor. No se calcula calor específico ni calor latente; la calorimetría se estudia en 10.º.',metrics:['Estado','Temperatura'],button:'Aplicar calor'}
  };
  // ── Construye un laboratorio dentro de su contenedor [data-lab] ──
  function makeLab(host){
    const type=host.dataset.lab,c=config[type]; if(!c || !M)return;
    let state={},progress=0,playing=false,raf=0,start=0,elapsed=0;
    host.innerHTML=`<div class="ph-lab-head"><h3>${c.title}</h3><p>${c.intro}</p></div><div class="ph-lab-grid"><div class="ph-view"><svg class="ph-svg" viewBox="0 0 600 260" role="img" aria-label="${c.title}: representación visual; resultados numéricos debajo"></svg><div class="ph-readout">${c.metrics.map(label=>`<div class="ph-metric"><span>${label}</span><strong>—</strong></div>`).join('')}</div><div class="ph-buttons">${c.button?`<button type="button" class="ph-btn" data-action="play">${c.button}</button><button type="button" class="ph-btn ph-secondary" data-action="pause" disabled>Pausar</button>`:''}<button type="button" class="ph-btn ph-secondary" data-action="reset">Restablecer</button></div><p class="ph-status" role="status" aria-live="polite"></p></div><div class="ph-controls">${c.controls.map(([key,label,unit,min,max,step,value])=>`<label class="ph-control" for="${type}-${key}"><span>${label} <output for="${type}-${key}" data-value="${key}">${value} ${unit}</output></span><input id="${type}-${key}" name="${key}" type="range" min="${min}" max="${max}" step="${step}" value="${value}" data-unit="${unit}"></label>`).join('')}${type==='circuito'?'<label class="ph-control" for="circuito-cerrado">Interruptor<select id="circuito-cerrado" name="cerrado"><option value="1">Cerrado</option><option value="0">Abierto</option></select></label>':''}</div></div><p class="ph-model"><strong>Cómo leer este modelo:</strong> ${c.model}</p>`;
    const notebook=document.createElement('section');
    notebook.className='ph-notebook';
    notebook.innerHTML='<h4>Tu cuaderno de pruebas</h4><p>Guarda hasta seis combinaciones y compara los cálculos del modelo. Estos registros duran mientras esta página siga abierta; no son mediciones reales.</p><div class="ph-buttons"><button type="button" class="ph-btn ph-secondary" data-record>Registrar esta prueba</button><button type="button" class="ph-btn ph-secondary" data-clear-records disabled>Vaciar cuaderno</button></div><p class="ph-notes-status" role="status" aria-live="polite">Todavía no has registrado pruebas.</p><ol class="ph-records"></ol>';
    host.append(notebook);
    const records=notebook.querySelector('.ph-records'),record=notebook.querySelector('[data-record]'),clear=notebook.querySelector('[data-clear-records]'),notesStatus=notebook.querySelector('.ph-notes-status');
    record.addEventListener('click',()=>{
      if(records.children.length>=6)return;
      const row=document.createElement('li'),label=document.createElement('strong'),settings=document.createElement('p'),results=document.createElement('p');
      label.textContent=`Prueba ${records.children.length+1}`;
      const settingsTitle=document.createElement('small');settingsTitle.textContent='Condiciones';settings.append(settingsTitle);
      const settingText=c.controls.map(([key,label,unit])=>`${label}: ${fmt(state[key])} ${unit}`).join(' · ')+(type==='circuito'?` · Interruptor: ${state.cerrado?'cerrado':'abierto'}`:'');
      settings.append(document.createTextNode(settingText));
      const resultsTitle=document.createElement('small');resultsTitle.textContent='Resultados calculados';results.append(resultsTitle);
      results.append(document.createTextNode(c.metrics.map((name,i)=>`${name}: ${readouts[i].textContent}`).join(' · ')));
      row.append(label,settings,results);records.append(row);clear.disabled=false;record.disabled=records.children.length===6;
      notesStatus.textContent=record.disabled?'Cuaderno completo: compara las seis pruebas. Puedes vaciarlo para comenzar otra serie.':`Prueba ${records.children.length} guardada. Cambia una sola variable y registra otra.`;
    });
    clear.addEventListener('click',()=>{records.replaceChildren();record.disabled=false;clear.disabled=true;notesStatus.textContent='Cuaderno vacío. Puedes iniciar otra comparación.';});
    const svg=host.querySelector('svg'),status=host.querySelector('.ph-status'),pause=host.querySelector('[data-action=pause]'),play=host.querySelector('[data-action=play]');
    const readouts=[...host.querySelectorAll('.ph-metric strong')];
    const setMetrics=(...values)=>values.forEach((value,i)=>{readouts[i].textContent=value;});
    function read(){for(const input of host.querySelectorAll('input,select')){state[input.name]=Number(input.value);const out=host.querySelector(`[data-value="${input.name}"]`);if(out)out.textContent=`${fmt(state[input.name])} ${input.dataset.unit}`;}}
    function draw(p=0){
      const s=state;let shape='';
      if(type==='rampa'){
        const r=M.rampa(s.angulo,s.longitud),rad=s.angulo*Math.PI/180,dx=280*Math.cos(rad),dy=280*Math.sin(rad),x=65,y=235-dy;
        const f=p*p,cx=x+dx*f,cy=y+dy*f;
        shape=`<path d="M${x} ${y}L${x+dx} 235H${x}Z" fill="#d8e7df"/>`+line(x,y,x+dx,235,'#306c68',4)+`<rect x="${cx-13}" y="${cy-26}" width="26" height="26" rx="4" fill="#8b6ab3" transform="rotate(${s.angulo} ${cx} ${cy})"/>`+text(65,248,`Rampa de ${fmt(s.longitud)} m · ${s.angulo}°`)+text(350,30,`t = ${fmt(r.tiempo*p)} s`);
        setMetrics(`${fmt(r.a)} m/s²`,`${fmt(r.tiempo)} s`);
      }else if(type==='regla'){
        const r=M.regla(s.inicio,s.longitud),x0=45,scale=20;
        shape=`<rect x="${x0}" y="130" width="510" height="60" rx="6" fill="#f8e4be"/>`;
        for(let i=0;i<=25;i++)shape+=line(x0+i*scale,130,x0+i*scale,i%5?147:155,'#855c2c',1.5)+(i%5?'':text(x0+i*scale,179,i,'text-anchor="middle"'));
        shape+=`<path d="M${x0+s.inicio*scale} 95H${x0+r.final*scale-10}L${x0+r.final*scale} 106L${x0+r.final*scale-10} 117H${x0+s.inicio*scale}Z" fill="#8a6db0"/>`+line(x0+s.inicio*scale,85,x0+s.inicio*scale,132,'#146b70',2)+line(x0+r.final*scale,85,x0+r.final*scale,132,'#146b70',2)+text(45,45,`${fmt(r.final)} cm − ${fmt(s.inicio)} cm = ${fmt(s.longitud)} cm`)+text(45,225,'Lee las dos marcas, no el borde de la regla.');
        setMetrics(`${fmt(r.final)} cm`,`${fmt(r.longitud)} cm`,`${fmt(r.mm)} mm`);
      }else if(type==='densidad'){
        const r=M.densidad(s.masa,s.volumen),target=r.rho<1?110-60*(1-r.fraccion):r.estado==='Suspendido'?145:175,y=15+(target-15)*p;
        shape=`<path d="M140 50V240H460V50" fill="none" stroke="#639f9c" stroke-width="5"/><rect x="143" y="110" width="314" height="127" fill="#c0e4ea"/><rect x="270" y="${y}" width="60" height="60" rx="6" fill="#8b6ab3" stroke="#654a91" stroke-width="2"/>`+line(143,110,457,110,'#3e909e',2)+text(160,222,'Agua: 1 g/cm³')+text(480,35,p===0?'Bloque listo':r.estado,'text-anchor="middle"');
        setMetrics(`${fmt(r.rho)} g/cm³`,r.rho===1?'Igual al agua':r.rho<1?'Menor que el agua':'Mayor que el agua',r.estado);
      }else if(type==='movimiento'){
        const r=M.movimiento(s.ida,s.vuelta,s.rapidez),d=r.distancia*p,x=d<=s.ida?d:2*s.ida-d,origin=300,scale=18,tBreak=s.ida/r.distancia;
        shape=line(60,85,540,85,'#9bbab4',3);
        for(const val of [-10,-5,0,5,10])shape+=line(origin+val*scale,78,origin+val*scale,93)+text(origin+val*scale,115,`${val} m`,'text-anchor="middle"');
        shape+=line(origin,65,origin+s.ida*scale,65,'#8c6ab2',4)+line(origin+s.ida*scale,45,origin+(s.ida-s.vuelta)*scale,45,'#b7742e',4)+ball(origin+x*scale,67,13)+text(35,25,`Posición actual: ${fmt(x)} m`);
        const y=v=>190-v*4;
        shape+=line(60,190,540,190,'#a8bdb7',1)+line(60,135,60,240,'#a8bdb7',1)+`<path d="M60 190L${60+480*tBreak} ${y(s.ida)}L540 ${y(r.desplazamiento)}" fill="none" stroke="#327e79" stroke-width="3"/>`+ball(60+480*p,y(x),6,'#b7742e')+text(70,151,'Posición')+text(460,249,'Tiempo →');
        setMetrics(`${fmt(r.distancia)} m`,`${fmt(r.desplazamiento)} m`,`${fmt(r.tiempo)} s`,`${fmt(r.rapidez)} m/s`,`${fmt(r.velocidad)} m/s`);
      }else if(type==='fuerzas'){
        const r=M.fuerzas(s.derecha,s.izquierda,s.masa,s.inicial,2),now=M.fuerzas(s.derecha,s.izquierda,s.masa,s.inicial,2*p),turn=r.a?-s.inicial/r.a:0,turnX=turn>0&&turn<2?M.fuerzas(s.derecha,s.izquierda,s.masa,s.inicial,turn).posicion:0,scale=190/Math.max(1,Math.abs(r.posicion),Math.abs(turnX)),cx=300+now.posicion*scale;
        shape=line(35,210,565,210,'#8fb1a5',3)+line(300,170,300,226,'#9eb4ae',1,'stroke-dasharray="4 4"')+text(300,246,'Origen','text-anchor="middle"')+`<rect x="${cx-30}" y="150" width="60" height="42" rx="8" fill="#8a6ab0"/>`+ball(cx-18,198,10,'#294c53')+ball(cx+18,198,10,'#294c53');
        if(s.derecha)shape+=line(cx+35,145,cx+35+s.derecha*2,145,'#176f74',4)+`<path d="M${cx+35+s.derecha*2} 145l-9 -5v10Z" fill="#176f74"/>`;
        if(s.izquierda)shape+=line(cx-35,145,cx-35-s.izquierda*2,145,'#b37732',4)+`<path d="M${cx-35-s.izquierda*2} 145l9 -5v10Z" fill="#b37732"/>`;
        shape+=text(35,35,`← ${s.izquierda} N`)+text(565,35,`${s.derecha} N →`,'text-anchor="end"')+text(300,80,`t = ${fmt(p*2)} s · v = ${fmt(now.velocidad)} m/s`,'text-anchor="middle"');
        setMetrics(`${fmt(r.neta)} N`,`${fmt(r.a)} m/s²`,`${fmt(r.velocidad)} m/s`,`${fmt(r.posicion)} m`);
      }else if(type==='onda'){
        let points='';for(let x=30;x<=570;x+=3){const y=130-s.amplitud*18*Math.sin(2*Math.PI*(s.frecuencia*((x-30)/540-p)));points+=`${x===30?'M':'L'}${x} ${y}`;}
        shape=line(30,130,570,130,'#b4c9c3',1)+`<path d="${points}" fill="none" stroke="#7458a1" stroke-width="4"/>`+text(30,30,`${s.frecuencia} oscilaciones en la ventana de 1 s`)+text(30,235,'Altura: amplitud · Ciclos por segundo: frecuencia');
        setMetrics(`${s.frecuencia} Hz`,`${s.amplitud}`);
      }else if(type==='luz'){
        const angle=s.angulo*Math.PI/180,dx=150*Math.sin(angle),dy=150*Math.cos(angle),left=300-dx,right=300+dx,top=195-dy;
        shape=line(95,198,505,198,'#719895',7)+line(300,20,300,220,'#9eb5b3',2,'stroke-dasharray="6 6"')+line(left,top,300,195,'#b87e25',3)+line(300,195,right,top,'#7458a1',3)+text(310,28,'Normal')+text(270,235,'Espejo');
        let cx,cy;if(p<.5){cx=left+dx*p*2;cy=top+dy*p*2;}else{cx=300+dx*(p-.5)*2;cy=195-dy*(p-.5)*2;}
        shape+=ball(cx,cy,7,'#cc9934');setMetrics(`${s.angulo}°`,`${s.angulo}°`);
      }else if(type==='circuito'){
        const r=M.circuito(s.voltaje,s.resistencia,s.cerrado);
        shape=`<path d="M120 110V55H480V210H120V133" fill="none" stroke="#477c77" stroke-width="5"/>`+line(98,110,142,110,'#75569c',5)+line(105,133,135,133,'#75569c',5)+text(30,125,`${s.voltaje} V`)+`<rect x="447" y="100" width="66" height="65" rx="10" fill="${s.cerrado?'#f3cf84':'#dce5e0'}" stroke="#a78040" stroke-width="2"/>`+text(480,140,'R','text-anchor="middle"')+text(480,190,`${s.resistencia} Ω`,'text-anchor="middle"')+`<rect x="252" y="44" width="96" height="25" fill="#f1f7f6"/>`+ball(260,55,5,'#477c77')+ball(340,55,5,'#477c77')+line(260,55,340,s.cerrado?55:25,'#477c77',4)+text(240,242,s.cerrado?'Circuito cerrado':'Circuito abierto');
        if(s.cerrado&&p>0){const perimeter=1030;for(let k=0;k<8;k++){let d=(k*perimeter/8+p*perimeter*2)%perimeter,x,y;if(d<360){x=120+d;y=55;}else if(d<515){x=480;y=55+d-360;}else if(d<875){x=480-(d-515);y=210;}else{x=120;y=210-(d-875);}shape+=ball(x,y,4,'#6e5197');}}
        setMetrics(`${fmt(r.corriente)} A`,`${fmt(r.potencia)} W`);
      }else if(type==='observar'){
        const rad=s.angulo*Math.PI/180,dx=300*Math.cos(rad),dy=300*Math.sin(rad)*0.55,x=70,y=220-Math.min(100,dy),cx=x+dx*p,cy=y+dy*p;
        shape=`<path d="M${x} ${y}L${x+dx} 220H${x}Z" fill="#d8e7df"/>`+line(x,y,x+dx,220,'#306c68',4)+`<rect x="${cx-14}" y="${cy-28}" width="28" height="28" rx="5" fill="#8b6ab3" transform="rotate(${s.angulo} ${cx} ${cy})"/>`+text(55,35,`Inclinación: ${s.angulo}°`)+text(55,60,s.angulo<20?'Baja despacio':s.angulo<35?'Baja más rápido':'Baja muy rápido');
        setMetrics(`${s.angulo}°`,s.angulo<20?'Baja despacio':s.angulo<35?'Baja más rápido':'Baja muy rápido');
      }else if(type==='globos'){
        const hay=s.frotar>=2,acerca=s.acercar>=2,by=hay?95+ (5-s.acercar)*12:95,bx=acerca?250-s.acercar*12:170;
        shape=`<rect x="70" y="205" width="450" height="8" rx="4" fill="#b7cfc8"/>`+`<circle cx="${bx}" cy="${by}" r="45" fill="#c8a3e6" stroke="#7d5a9a" stroke-width="3"/>`+`<path d="M${bx} ${by+45}l-8 25" stroke="#7d5a9a" stroke-width="3"/>`;
        for(let i=0;i<7;i++){const px=400+i*18,py=198-(hay&&acerca?10*Math.sin((i+1)*1.5):0);shape+=`<rect x="${px}" y="${py}" width="10" height="6" rx="2" fill="#f3d08a"/>`;}
        if(hay&&acerca)shape+=text(340,178,'Los papelitos se acercan →');
        shape+=text(60,32,hay?'Globo frotado: con carga':'Globo sin frotar: sin carga');
        setMetrics(hay?'Con carga':'Sin carga',hay&&acerca?'Atrae papelitos':'No pasa nada');
      }else if(type==='empujes'){
        const neta=s.derecha-s.izquierda,dir=neta>0?1:neta<0?-1:0,cx=300+dir*70*p;
        shape=line(45,210,555,210,'#8fb1a5',3)+`<rect x="${cx-35}" y="155" width="70" height="45" rx="8" fill="#8a6ab0"/>`+ball(cx-20,206,10,'#294c53')+ball(cx+20,206,10,'#294c53');
        if(s.derecha)shape+=line(cx+40,145,cx+40+s.derecha*4,145,'#176f74',4)+`<path d="M${cx+40+s.derecha*4} 145l-8 -5v10Z" fill="#176f74"/>`;
        if(s.izquierda)shape+=line(cx-40,145,cx-40-s.izquierda*4,145,'#b37732',4)+`<path d="M${cx-40-s.izquierda*4} 145l8 -5v10Z" fill="#b37732"/>`;
        shape+=text(55,35,`← ${s.izquierda}`)+text(545,35,`${s.derecha} →`,'text-anchor="end"');
        setMetrics(neta===0?'Se equilibran':neta>0?'Gana la derecha':'Gana la izquierda',neta===0?'Se queda quieto':neta>0?'Se mueve a la derecha':'Se mueve a la izquierda');
      }else if(type==='calor'){
        const c=s.calor,estado=c<=0?'Sólido':c===1?'Sólido':c===2?'Sólido y líquido':c===3?'Líquido':c===4?'Líquido y gas':'Gas';
        const temp=c<=1?'Fría':c<=3?'Tibia':'Caliente',nivel=c/5;
        shape=`<rect x="180" y="70" width="180" height="150" rx="12" fill="#e6f6f8" stroke="#639f9c" stroke-width="4"/>`;
        if(c<=2){for(let i=0;i<5;i++)shape+=`<rect x="${200+i*28}" y="${120+ (i%2)*12}" width="24" height="24" rx="4" fill="#c9ecff" stroke="#6bb7d6"/>`;}
        if(c>=2&&c<=4)shape+=`<rect x="184" y="145" width="172" height="72" rx="8" fill="#8dd2ef" fill-opacity=".75"/>`;
        if(c>=4){for(let i=0;i<5;i++)shape+=`<path d="M${210+i*28} 100 q8 -18 0 -34" fill="none" stroke="#b8d8e6" stroke-width="4" opacity=".8"/>`;}
        shape+=`<rect x="220" y="220" width="100" height="12" rx="6" fill="${c>0?'#e58b4a':'#a9b5b0'}"/>`+text(245,250,'Fuente de calor')+text(385,98,`Temperatura: ${temp}`);
        setMetrics(estado,temp);
      }
      svg.innerHTML=shape;
    }
    function stop(){playing=false;cancelAnimationFrame(raf);if(pause)pause.disabled=true;if(play)play.disabled=false;}
    function tick(time){if(!playing)return;const duration=type==='onda'||type==='circuito'?6000:3500;progress=Math.min((time-start+elapsed)/duration,1);draw(progress);if(progress<1){raf=requestAnimationFrame(tick);}else{stop();elapsed=0;status.textContent='Exploración terminada. Cambia una variable y compara los resultados.';}}
    function reset(){stop();progress=0;elapsed=0;for(const input of host.querySelectorAll('input'))input.value=input.defaultValue;const select=host.querySelector('select');if(select)select.value='1';read();draw();status.textContent='Controles restablecidos. Haz una predicción antes de probar.';}
    host.addEventListener('input',event=>{if(!event.target.matches('input,select'))return;stop();progress=0;elapsed=0;read();draw();status.textContent='Valores listos. Compara los resultados y prueba tu predicción.';});
    host.querySelector('[data-action=reset]').addEventListener('click',reset);
    if(play){play.addEventListener('click',()=>{if(reduce.matches){stop();draw(1);status.textContent='Resultado mostrado sin animación, según tu preferencia de movimiento reducido.';return;}if(type==='circuito'&&!state.cerrado){status.textContent='El circuito está abierto: no circula corriente. Cierra el interruptor para explorar.';return;}if(progress>=1){progress=0;elapsed=0;}playing=true;play.disabled=true;pause.disabled=false;start=performance.now();status.textContent='Exploración en curso. Puedes pausarla para observar.';raf=requestAnimationFrame(tick);});pause.addEventListener('click',()=>{elapsed=progress*(type==='onda'||type==='circuito'?6000:3500);stop();status.textContent='En pausa. El botón de exploración permite continuar.';});}
    document.addEventListener('visibilitychange',()=>{if(document.hidden&&playing){elapsed=progress*(type==='onda'||type==='circuito'?6000:3500);stop();status.textContent='Exploración en pausa al salir de la página.';}});
    reduce.addEventListener('change',()=>{if(reduce.matches&&playing){stop();draw(1);status.textContent='Resultado mostrado sin animación.';}});
    read();draw();status.textContent=type==='regla'?'Mueve los controles y compara las lecturas.':'Prepara una predicción y pulsa el botón para explorar.';
  }
  document.querySelectorAll('[data-lab]').forEach(makeLab);

  // ── Cuestionario de cinco preguntas ──
  document.querySelectorAll('[data-physics-quiz]').forEach(host=>{
    const questions=JSON.parse(document.getElementById(host.dataset.physicsQuiz).textContent);let index=0,score=0,answered=false;
    function render(){answered=false;const q=questions[index];host.innerHTML=`<p class="ph-quiz-count">Pregunta ${index+1} de ${questions.length} · Sin límite de tiempo</p><div class="ph-progress" role="progressbar" aria-label="Preguntas completadas" aria-valuemin="0" aria-valuemax="${questions.length}" aria-valuenow="${index}"><span style="width:${100*index/questions.length}%"></span></div><fieldset><legend>${q.q}</legend><div class="ph-options">${q.options.map((o,i)=>`<button type="button" class="ph-option" data-option="${i}"><strong aria-hidden="true">${'ABC'[i]}.</strong><span>${o}</span></button>`).join('')}</div></fieldset><div class="ph-feedback" role="status" hidden></div><div class="ph-buttons"><button class="ph-btn" data-next hidden>${index===questions.length-1?'Ver mi resultado':'Siguiente pregunta →'}</button></div>`;
      host.querySelectorAll('[data-option]').forEach(button=>button.addEventListener('click',()=>{if(answered)return;answered=true;const chosen=Number(button.dataset.option);if(chosen===q.answer)score++;host.querySelectorAll('[data-option]').forEach(b=>{b.disabled=true;if(Number(b.dataset.option)===q.answer)b.dataset.state='correct';else if(b===button)b.dataset.state='wrong';});const feedback=host.querySelector('.ph-feedback');feedback.hidden=false;feedback.textContent=(chosen===q.answer?'¡Bien razonado! ':'Todavía puedes aprender de esta respuesta. ')+q.why;host.querySelector('[data-next]').hidden=false;}));
      host.querySelector('[data-next]').addEventListener('click',()=>{if(++index<questions.length){render();host.querySelector('[data-option]').focus();}else{host.innerHTML=`<div class="ph-quiz-complete" tabindex="-1"><p class="ph-kicker">RETO COMPLETADO</p><div class="ph-score">${score} / ${questions.length}</div><h3>${score===questions.length?'¡Conexiones logradas!':'Cada intento te enseña algo.'}</h3><p>${score>=4?'Explica una respuesta con tus propias palabras y cambia un dato del ejemplo.':'Vuelve a los ejemplos, experimenta y prueba otra vez. No hay límite de intentos.'}</p><button type="button" class="ph-btn" data-retry>Volver a intentarlo</button></div>`;host.querySelector('.ph-quiz-complete').focus();host.querySelector('[data-retry]').addEventListener('click',()=>{index=0;score=0;render();host.querySelector('[data-option]').focus();});}});
    }render();
  });
})();
