/* ---------- P1 · gears and gear trains (previous syllabus) — figures ---------- */
(function(){
  const DR=FBD.draw, PN=FBD.panels, RD=180/Math.PI;
  {const st=document.createElement('style');st.textContent='.fbd polyline.react,.fbd polyline.force{fill:none;stroke-width:2.4}';document.head.appendChild(st);}
  const tx=(x,y,s,cls,anchor,dx,dy)=>({t:'text',x,y,s,cls:cls||'it',anchor,dx,dy});
  const ar=(x1,y1,x2,y2,px,k,lbl,dx,dy)=>({t:'force',x:x1,y:y1,at:'tail',ang:Math.atan2(y2-y1,x2-x1)*RD,len:Math.max(Math.hypot(x2-x1,y2-y1)*px,12),k:k||'force',lbl,dx,dy});
  const circ=(cx,cy,r,a0,a1,n)=>{a0=a0||0;a1=a1===undefined?360:a1;n=n||90;const p=[];for(let i=0;i<=n;i++){const a=(a0+(a1-a0)*i/n)/RD;p.push([cx+r*Math.cos(a),cy+r*Math.sin(a)]);}return p;};
  /* split a polyline into the pieces inside a box (for circles larger than the view) */
  function clip(pts,b,cls){const out=[];let cur=[];pts.forEach(q=>{const ins=q[0]>=b[0]&&q[0]<=b[1]&&q[1]>=b[2]&&q[1]<=b[3];if(ins)cur.push(q);else{if(cur.length>1)out.push({t:'line',p:cur,cls});cur=[];}});if(cur.length>1)out.push({t:'line',p:cur,cls});return out;}
  /* toothed outline: external (teeth out) or internal (teeth in), pitch radius r, N teeth, phase in rad */
  function teeth(cx,cy,r,N,ph,internal){const m=2*r/N,ra=internal?r-0.85*m:r+0.85*m,rr=internal?r+1.15*m:r-1.15*m,p=2*Math.PI/N,pts=[];
    for(let k=0;k<N;k++){const c=ph+k*p;[[c-0.5*p,rr],[c-0.24*p,rr],[c-0.11*p,ra],[c+0.11*p,ra],[c+0.24*p,rr]].forEach(([a,R])=>pts.push([cx+R*Math.cos(a),cy+R*Math.sin(a)]));}
    pts.push(pts[0]);return pts;}

  /* P1.2 meshing pair, pitch circles, pitch point, line of action */
  if($('fig-p1-mesh')){
    const r1=1.4,r2=2.1,phi=20/RD,px=48;
    const O1=[-r1,0],O2=[r2,0];
    const e=[Math.sin(phi),Math.cos(phi)], L=1.9;
    DR('fig-p1-mesh',{x0:-3.3,x1:4.6,y0:-2.6,y1:2.7,px,pad:8,maxw:380},[
      {t:'poly',pts:teeth(O1[0],O1[1],r1,14,0),cls:'member2'},
      {t:'poly',pts:teeth(O2[0],O2[1],r2,21,Math.PI+Math.PI/21),cls:'member'},
      {t:'line',p:circ(O1[0],O1[1],r1),cls:'faint'},{t:'line',p:circ(O2[0],O2[1],r2),cls:'faint'},
      {t:'line',p:[[O1[0]-0.3,0],[O2[0]+0.3,0]],cls:'cut'},
      {t:'line',p:[[-e[0]*L,-e[1]*L],[e[0]*L,e[1]*L]],cls:'ink'},
      {t:'line',p:[[0,-1.9],[0,1.9]],cls:'faint'},
      {t:'line',p:circ(0,0,0.9,90-20,90,12),cls:'ink'},tx(-0.05,1.15,'φ','lbl-dim','end'),
      {t:'hinge',x:O1[0],y:O1[1]},{t:'hinge',x:O2[0],y:O2[1]},{t:'dot',x:0,y:0,k:'force'},
      tx(O1[0],-0.35,'O₁'),tx(O2[0],-0.35,'O₂'),tx(0.18,-0.28,'P','it','start'),
      tx(e[0]*L+0.1,e[1]*L,'line of action','lbl-dim','start'),
      tx(O1[0],r1+0.55,'N₁ = 14','lbl-dim'),tx(O2[0],-r2-0.45,'N₂ = 21','lbl-dim'),
      {t:'line',p:[O1,[O1[0]-r1*0.71,r1*0.71]],cls:'ink'},tx(O1[0]-0.62,0.38,'r₁','it','end')]);
  }

  /* P1.4 try it: involute flanks in contact, velocities at the contact */
  if($('fig-p1-inv')){
    const r1=60,r2=90,phi=20/RD,w1=1,w2=-w1*r1/r2,rb1=r1*Math.cos(phi),rb2=r2*Math.cos(phi);
    const O1=[0,r1],O2=[0,-r2],e=[Math.cos(phi),-Math.sin(phi)];
    const T1=[-r1*Math.sin(phi)*Math.cos(phi),r1*Math.sin(phi)**2],T2=[r2*Math.sin(phi)*Math.cos(phi),-r2*Math.sin(phi)**2];
    /* involute of the base circle (centre O, radius rb) that passes through C with its generating line tangent at T;
       drawn from the base circle out to radius rmax (the tooth tip) */
    function invol(O,rb,T,C,rmax){const bT=Math.atan2(T[1]-O[1],T[0]-O[0]),L1=Math.hypot(C[0]-T[0],C[1]-T[1]),d=[(C[0]-T[0])/L1,(C[1]-T[1])/L1];
      const t0=[-Math.sin(bT),Math.cos(bT)],s=(t0[0]*d[0]+t0[1]*d[1])>0?1:-1,pts=[];
      for(let L=0;L<=200;L+=0.5){const b=bT-s*(L-L1)/rb,Q=[O[0]+rb*Math.cos(b),O[1]+rb*Math.sin(b)],t=[s*-Math.sin(b),s*Math.cos(b)],P=[Q[0]+L*t[0],Q[1]+L*t[1]];
        if(Math.hypot(P[0]-O[0],P[1]-O[1])>rmax)break;pts.push(P);}
      return pts;}
    const sc=1/40; // world scale: 1 unit = 40 mm
    const BX=[-1.0,1.25,-0.8,0.8];
    const W=p=>[p[0]*sc,p[1]*sc];
    function draw(){
      const f=+$('p1c').value,C=[T1[0]+f*(T2[0]-T1[0]),T1[1]+f*(T2[1]-T1[1])];
      const vC1=[-w1*(C[1]-O1[1]),w1*(C[0]-O1[0])],vC2=[-w2*(C[1]-O2[1]),w2*(C[0]-O2[0])];
      const vs=0.0085, px=160, Cw=W(C);
      const tip=v=>[Cw[0]+v[0]*vs,Cw[1]+v[1]*vs];
      const vt=w1*rb1;
      const it=[
        ...clip(circ(O1[0]*sc,O1[1]*sc,rb1*sc,0,360,240),BX,'ink'),...clip(circ(O2[0]*sc,O2[1]*sc,rb2*sc,0,360,240),BX,'ink'),
        ...clip(circ(O1[0]*sc,O1[1]*sc,r1*sc,0,360,240),BX,'faint'),...clip(circ(O2[0]*sc,O2[1]*sc,r2*sc,0,360,240),BX,'faint'),
        {t:'line',p:[W(T1),W(T2)],cls:'cut'},
        {t:'line',p:invol(O1,rb1,T1,C,Math.max(r1+7,Math.hypot(C[0]-O1[0],C[1]-O1[1])+2)).map(W),cls:'react'},
        {t:'line',p:invol(O2,rb2,T2,C,Math.max(r2+7,Math.hypot(C[0]-O2[0],C[1]-O2[1])+2)).map(W),cls:'force'},
        ...clip([W(O1),W(T1)].length?[W(O1),[W(O1)[0]+(W(T1)[0]-W(O1)[0])*0.5,W(O1)[1]+(W(T1)[1]-W(O1)[1])*0.5],W(T1)]:[],BX,'faint'),
        ...clip([W(O2),[W(O2)[0]+(W(T2)[0]-W(O2)[0])*0.5,W(O2)[1]+(W(T2)[1]-W(O2)[1])*0.5],W(T2)],BX,'faint'),
        {t:'line',p:[[0,0],[0,BX[3]]],cls:'faint'},{t:'line',p:[[0,0],[0,BX[2]]],cls:'faint'},{t:'dot',x:0,y:0,k:'dim',r:3},
        tx(0.04,BX[3]-0.05,'↑ to O₁','lbl-dim','start'),tx(0.04,BX[2]+0.05,'↓ to O₂','lbl-dim','start'),
        {t:'dot',x:W(T1)[0],y:W(T1)[1],k:'good',r:3.5},{t:'dot',x:W(T2)[0],y:W(T2)[1],k:'good',r:3.5},
        ar(...W(T1),W(T1)[0]+e[0]*vt*vs,W(T1)[1]+e[1]*vt*vs,px,'good'),ar(...W(T2),W(T2)[0]+e[0]*vt*vs,W(T2)[1]+e[1]*vt*vs,px,'good'),
        ar(...Cw,...tip(vC1),px,'react','v_C1',8,16),ar(...Cw,...tip(vC2),px,'force','v_C2',8,-14),
        {t:'dot',x:Cw[0],y:Cw[1],k:'force',r:4},
        tx(0.04,0.09,'P','it','start'),
        tx(W(T1)[0]-0.05,W(T1)[1]+0.07,'T₁','it','end'),tx(W(T2)[0]+0.03,W(T2)[1]-0.09,'T₂','it','start'),tx(Cw[0]-0.06,Cw[1]-0.1,'C','it','end')];
      DR('fig-p1-inv',{x0:BX[0],x1:BX[1],y0:BX[2],y1:BX[3],px,pad:6,maxw:400},it);
      const PC=Math.hypot(C[0],C[1])*Math.sign(f-0.5),slide=(Math.abs(w1)+Math.abs(w2))*Math.abs(PC);
      $('p1c-out').innerHTML=`r₁ = 60 mm, r₂ = 90 mm, φ = 20°, ω₁ = 1 rad/s ⇒ ω₂ = −0.667 rad/s<br>`+
        `PC = <b>${fmt(Math.abs(PC),1)} mm</b> ${Math.abs(PC)<0.5?'(at the pitch point)':PC<0?'(before P)':'(after P)'} · |v<sub>C1</sub>| = ${fmt(Math.hypot(...vC1),1)} mm/s · |v<sub>C2</sub>| = ${fmt(Math.hypot(...vC2),1)} mm/s<br>`+
        `along the line of action both = ${fmt(vt,1)} mm/s · sliding velocity = (|ω₁|+|ω₂|)·PC = <b>${fmt(slide,1)} mm/s</b>`;}
    $('p1c').addEventListener('input',draw);redraws.push(draw);draw();
  }

  /* P1.5 simple/idler and compound trains */
  if($('fig-p1-trains')){
    const o={x0:-0.4,x1:6.6,y0:-1.9,y1:2.0,px:30,pad:8};
    const ml=(x,y,sense,lbl)=>({t:'moment',x,y,r:14,sense,k:'good',lbl,dx:0,dy:0});
    PN('fig-p1-trains',[
      {o,cap:'simple train with an idler: A → B → C',items:[
        {t:'poly',pts:teeth(0.9,0,0.9,12,0),cls:'member2'},{t:'poly',pts:teeth(2.7,0,0.9,12,Math.PI/12),cls:'member'},{t:'poly',pts:teeth(5.0,0,1.4,18,0),cls:'member2'},
        {t:'hinge',x:0.9,y:0},{t:'hinge',x:2.7,y:0},{t:'hinge',x:5.0,y:0},
        tx(0.9,-1.45,'A (in)','lbl-dim'),tx(2.7,-1.45,'B idler','lbl-dim'),tx(5.0,-1.75,'C (out)','lbl-dim'),
        ml(0.9,0,'ccw'),ml(2.7,0,'cw'),ml(5.0,0,'ccw')]},
      {o,cap:'compound train: B and C share one shaft',items:[
        {t:'poly',pts:teeth(0.8,0,0.8,10,0),cls:'member2'},{t:'poly',pts:teeth(3.0,0,1.4,18,Math.PI/18),cls:'member'},
        {t:'poly',pts:teeth(3.0,0,0.6,8,0),cls:'member2'},{t:'poly',pts:teeth(4.95,0,1.35,17,0),cls:'member'},
        {t:'hinge',x:0.8,y:0},{t:'hinge',x:3.0,y:0},{t:'hinge',x:4.95,y:0},
        tx(0.8,-1.35,'A (in)','lbl-dim'),tx(2.3,-1.75,'B (big)','lbl-dim'),tx(3.0,0.95,'C','it'),tx(5.0,-1.75,'D (out)','lbl-dim'),
        ml(0.8,0,'ccw'),ml(4.95,0,'ccw')]}
    ]);
  }

  /* P1.6 try it: planetary set, animated */
  if($('fig-p1-epi')){
    const NS=24,NP=18,NA=60,m=0.1,rS=NS*m/2,rP=NP*m/2,rA=NA*m/2,rc=rS+rP,px=58;
    const NSV='http://www.w3.org/2000/svg';
    const host=$('fig-p1-epi');host.innerHTML='';
    const W=(rA+0.6)*2*px,svg=document.createElementNS(NSV,'svg');svg.setAttribute('viewBox',`${-W/2} ${-W/2} ${W} ${W}`);svg.setAttribute('class','fbd');
    svg.setAttribute('role','img');svg.setAttribute('aria-label','planetary gear set animation');svg.style.maxWidth='340px';svg.style.margin='0 auto';svg.style.display='block';host.appendChild(svg);
    const mk=(tag,a,par)=>{const e=document.createElementNS(NSV,tag);for(const k in a)e.setAttribute(k,a[k]);(par||svg).appendChild(e);return e;};
    const path=(pts)=>'M'+pts.map(p=>(p[0]*px).toFixed(1)+','+(-p[1]*px).toFixed(1)).join('L')+'Z';
    const ringG=mk('g',{}),sunG=mk('g',{}),plG=[0,1,2].map(()=>mk('g',{})),armG=mk('g',{});
    mk('circle',{cx:0,cy:0,r:(rA+0.45)*px,class:'ink'},ringG);mk('path',{d:path(teeth(0,0,rA,NA,0,true)),class:'ink',style:'fill:none'},ringG);
    mk('path',{d:path(teeth(0,0,rS,NS,0)),class:'member2'},sunG);mk('circle',{cx:0,cy:0,r:4,class:'sup'},sunG);
    plG.forEach(g=>{mk('path',{d:path(teeth(0,0,rP,NP,0)),class:'member'},g);mk('line',{x1:0,y1:0,x2:0,y2:-rP*0.7*px,class:'ink'},g);mk('circle',{cx:0,cy:0,r:3.5,class:'sup'},g);});
    [0,1,2].forEach(i=>{const a=i*2*Math.PI/3;mk('line',{x1:0,y1:0,x2:(rc*Math.cos(a)*px).toFixed(1),y2:(-rc*Math.sin(a)*px).toFixed(1),style:'stroke:var(--warm);stroke-width:6;stroke-linecap:round;opacity:.85'},armG);});
    mk('circle',{cx:(rc*px).toFixed(1),cy:0,r:7,style:'fill:var(--warm)'},armG);
    /* phases chosen so the teeth interleave (assembly condition (24+60)/3 = 28 holds) */
    const pS=2*Math.PI/NS,pP=2*Math.PI/NP,pA=2*Math.PI/NA;
    let aS=0,aC=0,aA=0,aP0=0,t0=null,run=!matchMedia('(prefers-reduced-motion: reduce)').matches;
    // planet i at angle psi_i: contact with sun at direction psi+pi from planet; tooth/gap alignment
    function planetPhase(psi){return (psi+Math.PI)+((psi-aS)*NS/NP)-pP/2;} // planet gap faces sun tooth
    aA=(function(){const psi=0,ap=planetPhase(psi);return psi-((psi-ap)*NP/NA)-pA/2;})();
    const rel=[0,1,2].map(i=>{const psi=i*2*Math.PI/3;return planetPhase(psi);});
    function speeds(){const fix=$('p1fix').value,win=+$('p1w').value;let S,C,A;
      if(fix==='ring'){S=win;A=0;C=S*NS/(NS+NA);}else if(fix==='arm'){S=win;C=0;A=-S*NS/NA;}else{C=win;S=0;A=C*(1+NS/NA);}
      const P=C-(NS/NP)*(S-C);return {S,C,A,P};}
    let sp=speeds(), relP=[0,0,0];
    function place(){sunG.setAttribute('transform',`rotate(${(-aS*RD).toFixed(2)})`);ringG.setAttribute('transform',`rotate(${(-aA*RD).toFixed(2)})`);armG.setAttribute('transform',`rotate(${(-aC*RD).toFixed(2)})`);
      plG.forEach((g,i)=>{const psi=aC+i*2*Math.PI/3,cx=rc*Math.cos(psi)*px,cy=-rc*Math.sin(psi)*px,ap=rel[i]+relP[i];g.setAttribute('transform',`translate(${cx.toFixed(1)},${cy.toFixed(1)}) rotate(${(-ap*RD).toFixed(2)})`);});}
    const K=2*Math.PI/60*0.01; // display: 1 rpm shown as 0.01 rpm
    function frame(ts){if(t0===null)t0=ts;const dt=Math.min(0.05,(ts-t0)/1000);t0=ts;
      if(run){aS+=sp.S*K*dt;aC+=sp.C*K*dt;aA+=sp.A*K*dt;relP=relP.map(v=>v+sp.P*K*dt);place();}
      requestAnimationFrame(frame);}
    const lab=v=>Math.abs(v)<0.05?'0 (held)':`${fmt(Math.abs(v),1)} rpm ${v>0?'anticlockwise':'clockwise'}`;
    function out(){sp=speeds();const fix=$('p1fix').value;
      $('p1e-out').innerHTML=`sun: <b>${lab(sp.S)}</b> · arm: <b>${lab(sp.C)}</b> · ring: <b>${lab(sp.A)}</b><br>planet (absolute): ${lab(sp.P)} · planet relative to arm: ${lab(sp.P-sp.C)}`+
        (fix==='ring'?'<br>arm ÷ sun = 24/84: a 3.5 : 1 reduction':fix==='arm'?'<br>ring = −0.4 × sun: an ordinary reversing train':'<br>ring = 1.4 × arm: a speed-up');}
    $('p1fix').addEventListener('change',out);$('p1w').addEventListener('input',out);
    $('p1play').textContent=run?'Pause':'Play';
    $('p1play').addEventListener('click',()=>{run=!run;$('p1play').textContent=run?'Pause':'Play';});
    out();place();requestAnimationFrame(frame);
  }

  /* Worked example 4: compound planets, half section */
  if($('fig-p1-cpd')){
    const yP=4.0,px=34;
    DR('fig-p1-cpd',{x0:-4.4,x1:5.4,y0:-0.7,y1:6.3,px,pad:8,maxw:380},[
      {t:'line',p:[[-4.2,0],[5.2,0]],cls:'faint'},tx(5.2,-0.4,'axis','lbl-dim','end'),
      {t:'rect',x:-4.2,y:0,w:3.6,h:0.45,cls:'member'},tx(-3.2,0.85,'input','lbl-dim'),
      {t:'rect',x:-0.6,y:0,w:0.7,h:2.5,cls:'member2'},tx(-0.25,1.3,'S','it'),
      {t:'rect',x:-0.6,y:2.5,w:0.7,h:3.0,cls:'member'},tx(-0.8,4.9,'P₁ (30)','lbl-dim','end'),
      {t:'rect',x:0.2,y:3.0,w:0.6,h:2.0,cls:'member'},tx(1.0,3.35,'P₂ (20)','lbl-dim','start'),
      {t:'rect',x:0.2,y:5.0,w:0.6,h:0.4,cls:'member'},{t:'fixed',x:0.5,y:5.4,side:'top',len:60},tx(1.2,5.2,'A (100), fixed','lbl-dim','start'),
      {t:'line',p:[[-0.8,yP],[2.4,yP],[2.4,0.45]],cls:'ink'},{t:'hinge',x:-0.25,y:yP},{t:'hinge',x:0.5,y:yP},
      {t:'rect',x:2.4,y:0,w:2.8,h:0.45,cls:'member2'},tx(3.8,0.9,'arm → output','lbl-good')]);
  }
})();
