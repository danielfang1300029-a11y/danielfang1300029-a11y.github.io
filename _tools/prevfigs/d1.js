/* ---------- P1 · free vibration (previous syllabus) — figures ---------- */
(function(){
  const DR=FBD.draw, PN=FBD.panels;
  const tx=(x,y,s,cls,anchor)=>({t:'text',x,y,s,cls:cls||'it',anchor});
  const ar=(x1,y1,x2,y2,px,k,lbl,dx,dy)=>({t:'force',x:x1,y:y1,at:'tail',ang:Math.atan2(y2-y1,x2-x1)*180/Math.PI,len:Math.max(Math.hypot(x2-x1,y2-y1)*px,14),k:k||'force',lbl,dx,dy});
  /* vertical zig-zag spring from (x,ytop) down to (x,ybot) */
  function spring(x,ytop,ybot,w,n){w=w||0.22;n=n||7;const L=ytop-ybot,lead=Math.min(0.18,L*0.12),body=L-2*lead,p=[[x,ytop],[x,ytop-lead]];
    for(let i=0;i<n;i++){const y=ytop-lead-body*(i+0.5)/n;p.push([x+(i%2?-w:w),y]);}
    p.push([x,ybot+lead],[x,ybot]);return {t:'line',p,cls:'ink'};}
  const ceil=(x,y)=>({t:'fixed',x,y,side:'top',len:60});
  const box=(x,y,w,h,cls)=>({t:'rect',x:x-w/2,y,w,h,cls:cls||'member2'});

  /* model: natural length / static equilibrium / displaced + FBD */
  if($('fig-p1-model')){
    const o={x0:-1.3,x1:1.3,y0:-0.2,y1:4.3,px:40,pad:8};
    PN('fig-p1-model',[
      {o:Object.assign({},o,{y0:1.6}),cap:'natural length',items:[ceil(0,4.1),spring(0,4.1,2.3),{t:'line',p:[[-0.9,2.3],[0.9,2.3]],cls:'faint'},tx(-1.0,2.45,'end','lbl-dim','start')]},
      {o,cap:'static equilibrium',items:[ceil(0,4.1),spring(0,4.1,1.75),box(0,1.05,0.9,0.7),tx(0,1.4,'m'),{t:'line',p:[[-1.1,2.3],[1.1,2.3]],cls:'faint'},
        {t:'vdim',x:0.85,y1:1.75,y2:2.3,lbl:'δ_st'},{t:'line',p:[[-1.1,1.05],[1.1,1.05]],cls:'cut'},tx(-1.15,0.85,'equilibrium','lbl-good','start')]},
      {o,cap:'displaced y, with its FBD',items:[ceil(-0.5,4.1),spring(-0.5,4.1,1.25),box(-0.5,0.55,0.9,0.7),tx(-0.5,0.9,'m'),{t:'line',p:[[-1.2,1.05],[0.1,1.05]],cls:'cut'},
        {t:'vdim',x:0.25,y1:0.55,y2:1.05,lbl:'y'},
        {t:'rect',x:0.75,y:1.6,w:0.4,h:0.4,cls:'member2'},ar(0.95,2.0,0.95,3.3,40,'react','k(δ_st+y)',0,-2),ar(0.95,1.6,0.95,0.35,40,'force','mg'),ar(-1.15,3.3,-1.15,2.5,40,'good','y (+)',0,12)]}
    ]);
  }

  /* vibration graph */
  if($('cv-p1')){
    function draw(){const k=+$('p1k').value,m=+$('p1m').value,y0=+$('p1y').value/1000,v0=+$('p1v').value;
      const w=Math.sqrt(k/m),T=2*Math.PI/w,A=Math.hypot(y0,v0/w),Amm=A*1000,ym=Math.max(10,Amm*1.3);
      const y=t=>(y0*Math.cos(w*t)+v0/w*Math.sin(w*t))*1000, tmax=3*T, st=Math.pow(10,Math.floor(Math.log10(tmax/4)));
      const xs=[1,2,5,10].map(s=>s*st).find(s=>tmax/s<=6)||st*10;
      plot($('cv-p1'),{xmin:0,xmax:tmax,ymin:-ym,ymax:ym,xstep:xs,ystep:ym>60?20:ym>30?10:5,xlabel:'t (s)',ylabel:'y (mm, down +)',pl:38,
        curves:[{f:t=>Amm,color:css('--c2'),dash:[6,4],width:1.4},{f:t=>-Amm,color:css('--c2'),dash:[6,4],width:1.4},{f:y,color:css('--accent')}],
        pts:[{x:0,y:y0*1000,color:css('--c3')}]});
      const g=9.81;
      $('p1-out').innerHTML=`ω<sub>n</sub> = √(k/m) = <b>${fmt(w,2)} rad/s</b> · f = ${fmt(w/2/Math.PI,2)} Hz · T = ${fmt(T,3)} s<br>amplitude ŷ = √(y₀² + (ẏ₀/ω<sub>n</sub>)²) = <b>${fmt(Amm,1)} mm</b> · static deflection δ<sub>st</sub> = mg/k = ${fmt(m*g/k*1000,1)} mm`;}
    ['p1k','p1m','p1y','p1v'].forEach(i=>$(i).addEventListener('input',draw));redraws.push(draw);draw();
  }

  /* lift cage on a cable, and its FBD */
  if($('fig-p1-lift')){
    DR('fig-p1-lift',{x0:-1.4,x1:1.6,y0:-0.3,y1:4.4,px:40,pad:8,maxw:150},[
      {t:'circle',x:0,y:3.85,r:0.35,cls:'member'},{t:'hinge',x:0,y:3.85},tx(0.55,4.2,'drum (jams)','lbl-dim','start'),
      {t:'line',p:[[0.35,3.85],[0.35,3.3]],cls:'ink'},spring(0.35,3.3,1.9,0.16,6),{t:'line',p:[[0.35,1.9],[0.35,1.6]],cls:'ink'},
      tx(0.7,2.6,'k','it','start'),box(0.35,0.3,1.3,1.3),tx(0.35,0.95,'500 kg','lbl-dim'),ar(-0.6,1.5,-0.6,0.4,40,'good','1.2 m/s',-26,0)]);
    DR('fig-p1-liftfbd',{x0:-1.2,x1:1.6,y0:-0.3,y1:4.4,px:40,pad:8,maxw:140},[
      box(0,1.5,1.1,1.1),ar(0,2.6,0,3.9,40,'react','T',12,0),ar(0,1.5,0,0.2,40,'force','mg',14,0),ar(1.1,3.6,1.1,2.8,40,'good','y (+)',18,0)]);
  }

  /* dropped sensor on foam, after impact */
  if($('fig-p1-drop')){
    DR('fig-p1-drop',{x0:-1.8,x1:2.2,y0:-0.4,y1:3.2,px:44,pad:8,maxw:240},[
      {t:'fixed',x:0,y:-0.15,side:'bottom',len:150},
      {t:'poly',pts:[[-1.2,-0.15],[1.2,-0.15],[1.2,2.8],[1.0,2.8],[1.0,0.05],[-1.0,0.05],[-1.0,2.8],[-1.2,2.8]],cls:'member'},
      tx(-1.55,1.4,'case','lbl-dim'),spring(0,0.05,1.45,0.2,6),tx(-0.3,0.75,'foam','lbl-dim','end'),tx(0.3,0.75,'k','it','start'),
      box(0,1.45,0.9,0.7),tx(0,1.8,'m'),ar(1.65,2.6,1.65,1.8,44,'good','y (+)',18,0),tx(1.6,-0.05,'floor','lbl-dim','start')]);
  }

  /* springs in parallel and in series */
  if($('fig-p1-springs')){
    const o={x0:-1.3,x1:1.3,y0:-0.2,y1:4.3,px:40,pad:8};
    PN('fig-p1-springs',[
      {o,cap:'parallel: same stretch, forces add',items:[ceil(0,4.1),spring(-0.5,4.1,1.6,0.18,6),spring(0.5,4.1,1.6,0.18,6),{t:'beam',x1:-0.8,x2:0.8,y:1.55,h:7},
        box(0,0.55,0.9,0.9),tx(0,1.0,'m'),{t:'line',p:[[0,1.5],[0,1.45]],cls:'ink'},tx(-0.85,2.9,'k₁','it','end'),tx(0.85,2.9,'k₂','it','start')]},
      {o,cap:'series: same force, stretches add',items:[ceil(0,4.1),spring(0,4.1,2.6,0.18,5),{t:'beam',x1:-0.25,x2:0.25,y:2.6,h:6},spring(0,2.6,1.1,0.18,5),
        box(0,0.2,0.9,0.9),tx(0,0.65,'m'),tx(0.35,3.35,'k₁','it','start'),tx(0.35,1.85,'k₂','it','start')]}
    ]);
  }
})();
