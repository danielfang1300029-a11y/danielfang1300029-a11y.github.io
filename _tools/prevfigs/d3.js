/* ---------- P1 orbits and P2 re-entry (previous syllabus) — figures ---------- */
(function(){
  const RE=6370e3, MU=9.81*RE*RE, RD=180/Math.PI;
  /* canvas set-up shared by the orbit pictures: equal scales, centred on the world point (cx,cy), half-height h (m) */
  function stage(cv){const dpr=window.devicePixelRatio||1,W=cv.clientWidth,H=cv.clientHeight;if(!W||!H)return null;
    cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);const g=cv.getContext('2d');g.setTransform(dpr,0,0,dpr,0,0);
    g.fillStyle=css('--card');g.fillRect(0,0,W,H);g.font='12px Inter, system-ui, sans-serif';return {g,W,H};}
  function view(S,cx,cy,half){const k=Math.min(S.W,S.H)/2/half;return {X:x=>S.W/2+(x-cx)*k,Y:y=>S.H/2-(y-cy)*k,k};}
  function earth(S,v){const g=S.g;g.beginPath();g.arc(v.X(0),v.Y(0),RE*v.k,0,7);g.fillStyle=css('--accent-soft');g.fill();g.strokeStyle=css('--accent');g.lineWidth=1.2;g.stroke();}
  function poly(S,v,pts,color,w,dash){const g=S.g;g.strokeStyle=color;g.lineWidth=w||2;g.setLineDash(dash||[]);g.beginPath();pts.forEach((p,i)=>i?g.lineTo(v.X(p[0]),v.Y(p[1])):g.moveTo(v.X(p[0]),v.Y(p[1])));g.stroke();g.setLineDash([]);}
  function dot(S,v,x,y,color,lbl,dx,dy,al){const g=S.g;g.beginPath();g.arc(v.X(x),v.Y(y),4.5,0,7);g.fillStyle=color;g.fill();
    if(lbl){g.fillStyle=color;g.font='600 12px Inter, system-ui, sans-serif';g.textAlign=al||'left';g.textBaseline='middle';g.fillText(lbl,v.X(x)+(dx||8),v.Y(y)+(dy||0));g.font='12px Inter, system-ui, sans-serif';}}
  function arrowPx(g,x1,y1,x2,y2,color,w){g.strokeStyle=color;g.fillStyle=color;g.lineWidth=w||2.2;const a=Math.atan2(y2-y1,x2-x1);
    g.beginPath();g.moveTo(x1,y1);g.lineTo(x2-7*Math.cos(a),y2-7*Math.sin(a));g.stroke();g.beginPath();g.moveTo(x2,y2);g.lineTo(x2-10*Math.cos(a)+4*Math.sin(a),y2-10*Math.sin(a)-4*Math.cos(a));g.lineTo(x2-10*Math.cos(a)-4*Math.sin(a),y2-10*Math.sin(a)+4*Math.cos(a));g.closePath();g.fill();}
  const km=v=>fmt(v/1000,0)+' km';

  /* P1 Newton's cannon */
  if($('cv-orb')){
    function draw(){const S=stage($('cv-orb'));if(!S)return;const H=+$('orbH').value*1000,qs=+$('orbV').value,q=Math.abs(qs-Math.SQRT2)<0.005?Math.SQRT2:qs,r0=RE+H,Vc=Math.sqrt(MU/r0),V0=q*Vc,h=r0*V0;
      const e=r0*V0*V0/MU-1,p=h*h/MU; // r(θ) = p / (1 + e cosθ), θ from the burnout point (burnout at the top of the picture)
      const ae=Math.abs(e);let pts=[],crash=false,open=e>=1-1e-9;
      const lim=open?Math.acos(-1/e)-0.02:Math.PI;
      for(let i=-1200;i<=1200;i++){const th=lim*i/1200,den=1+e*Math.cos(th);if(den<=1e-6)continue;const r=p/den;if(open&&r>12*r0)continue;
        pts.push([r*Math.sin(th),r*Math.cos(th),th,r]);}
      // a crash: cut the path where it meets the surface (going forwards from burnout only)
      let fw=pts.filter(q=>q[2]>=0),bw=pts.filter(q=>q[2]<=0).reverse();
      const cut=a=>{const i=a.findIndex(q=>q[3]<RE);if(i>=0){crash=true;return a.slice(0,i+1);}return a;};
      fw=cut(fw);bw=crash?[]:cut(bw);
      const all=fw.concat(bw),R=Math.max(r0*1.15,...all.map(q=>Math.hypot(q[0],q[1])));
      let cx=0,cy=0,half=R*1.05;
      if(!open&&!crash){const ra=p/(1-ae),rp=p/(1+ae),mid=(e>0?-(ra-rp)/2:(ra-rp)/2);cy=mid;half=Math.max((ra+rp)/2*1.14,r0*1.15);}
      if(open){cy=-r0*1.5;half=Math.max(r0*3.2,RE*2);}
      const v=view(S,cx,cy,half);
      earth(S,v);
      poly(S,v,fw.map(q=>[q[0],q[1]]),css('--c2'),2.4);if(bw.length)poly(S,v,bw.map(q=>[q[0],q[1]]),css('--c2'),2.4);
      dot(S,v,0,r0,css('--ink'),'burnout',8,-10);
      arrowPx(S.g,v.X(0),v.Y(r0),v.X(0)+46,v.Y(r0),css('--c3'));
      let kind;
      if(crash)kind='sub-orbital: it hits the Earth';else if(Math.abs(q-1)<0.005)kind='circle';else if(open)kind=q===Math.SQRT2?'parabola (exactly escape speed)':'hyperbola (escape with speed to spare)';else kind='ellipse';
      let s=`V<sub>c</sub> = ${fmt(Vc,0)} m/s · V₀ = <b>${fmt(V0,0)} m/s</b> · ε = <b>${fmt(e,3)}</b> → <b>${kind}</b>`;
      if(!open&&!crash){const ra=p/(1-ae),rp=p/(1+ae),T=2*Math.PI*Math.sqrt(Math.pow((ra+rp)/2,3)/MU);
        s+=`<br>perigee altitude ${km(rp-RE)} · apogee altitude ${km(ra-RE)} · period ${fmt(T/3600,2)} h`+(e<-1e-6?' (burnout point is the apogee)':'');}
      if(open)s+=`<br>escape speed here √2·V<sub>c</sub> = ${fmt(Math.SQRT2*Vc,0)} m/s`;
      $('orb-out').innerHTML=s;}
    ['orbH','orbV'].forEach(i=>$(i).addEventListener('input',draw));redraws.push(draw);draw();
  }

  /* P1 anatomy of an ellipse, with equal-time sectors */
  if($('cv-ell')){
    function draw(){const S=stage($('cv-ell'));if(!S)return;const e=0.55,a=1,b=a*Math.sqrt(1-e*e),c=a*e,g=S.g;
      const k=Math.min((S.W-40)/(2*a),(S.H-84)/(2*b)),X=x=>S.W/2+x*k,Y=y=>S.H/2-14-y*k; // ellipse centre at origin, focus O at (+c,0)
      const pos=E=>[a*Math.cos(E),b*Math.sin(E)];
      const Efrom=M=>{let E=M;for(let i=0;i<30;i++)E-=(E-e*Math.sin(E)-M)/(1-e*Math.cos(E));return E;};
      const sector=(M1,M2,col)=>{g.beginPath();g.moveTo(X(c),Y(0));for(let i=0;i<=40;i++){const p=pos(Efrom(M1+(M2-M1)*i/40));g.lineTo(X(p[0]),Y(p[1]));}g.closePath();g.fillStyle=col;g.globalAlpha=.35;g.fill();g.globalAlpha=1;};
      // perigee is at (+a,0) (near focus +c); mean anomaly measured from perigee: E=0 there
      sector(-0.35,0.35,css('--c2'));sector(Math.PI-0.35,Math.PI+0.35,css('--accent'));
      g.strokeStyle=css('--ink');g.lineWidth=2;g.beginPath();for(let i=0;i<=200;i++){const p=pos(2*Math.PI*i/200);i?g.lineTo(X(p[0]),Y(p[1])):g.moveTo(X(p[0]),Y(p[1]));}g.stroke();
      g.strokeStyle=css('--muted');g.setLineDash([4,4]);g.lineWidth=1;g.beginPath();g.moveTo(X(-a),Y(0));g.lineTo(X(a),Y(0));g.stroke();g.setLineDash([]);
      g.beginPath();g.arc(X(c),Y(0),9,0,7);g.fillStyle=css('--accent-soft');g.fill();g.strokeStyle=css('--accent');g.stroke();
      const lab=(x,y,s,col,al,dy)=>{g.fillStyle=col||css('--ink');g.textAlign=al||'center';g.textBaseline='middle';g.font='600 12px Inter, system-ui, sans-serif';g.fillText(s,X(x),Y(y)+(dy||0));};
      lab(c,0,'O',css('--accent'),'center',-17);
      g.beginPath();g.arc(X(a),Y(0),4.5,0,7);g.fillStyle=css('--c2');g.fill();lab(a,0,'P',css('--c2'),'left',-12);
      g.beginPath();g.arc(X(-a),Y(0),4.5,0,7);g.fillStyle=css('--c2');g.fill();lab(-a,0,'A',css('--c2'),'right',-12);
      const dim=(x1,x2,y,s)=>{g.strokeStyle=css('--muted');g.fillStyle=css('--muted');g.lineWidth=1;g.beginPath();g.moveTo(X(x1),Y(y));g.lineTo(X(x2),Y(y));g.stroke();
        [[x1,1],[x2,-1]].forEach(([x,d])=>{g.beginPath();g.moveTo(X(x),Y(y));g.lineTo(X(x)+7*d,Y(y)-3.5);g.lineTo(X(x)+7*d,Y(y)+3.5);g.closePath();g.fill();});
        g.font='12px Inter, system-ui, sans-serif';g.textAlign='center';g.textBaseline='top';g.fillText(s,X((x1+x2)/2),Y(y)+3);};
      dim(c,a,-0.08,'rₚ');dim(-a,c,-0.08,'rₐ');dim(-a,a,-b-0.1,'2a = rₚ + rₐ');
      g.font='12px Inter, system-ui, sans-serif';g.fillStyle=css('--muted');g.textAlign='left';g.textBaseline='bottom';
      g.fillText('equal times:',X(0.55),Y(b*0.95));g.fillStyle=css('--c2');g.fillText('fast, near P',X(0.62),Y(b*0.78));g.fillStyle=css('--accent');g.textAlign='right';g.fillText('slow, near A',X(-0.62),Y(b*0.78));}
    redraws.push(draw);draw();
  }

  /* P1 Hohmann transfer */
  if($('cv-hoh')){
    function draw(){const S=stage($('cv-hoh'));if(!S)return;const r1=RE+300e3,r2=RE+(+$('hohH').value)*1000,vex=+$('hohV').value*1000,at=(r1+r2)/2;
      const v1=Math.sqrt(MU/r1),v2=Math.sqrt(MU/r2),vp=Math.sqrt(MU*(2/r1-1/at)),va=Math.sqrt(MU*(2/r2-1/at)),d1=vp-v1,d2=v2-va,dv=d1+d2,T=Math.PI*Math.sqrt(at*at*at/MU);
      const v=view(S,0,0,r2*1.12);earth(S,v);
      const circ=(r,col,w,dash)=>poly(S,v,Array.from({length:181},(_,i)=>[r*Math.cos(i*Math.PI/90),r*Math.sin(i*Math.PI/90)]),col,w,dash);
      circ(r1,css('--accent'),1.8);circ(r2,css('--ink'),1.8);
      const ae=(r2-r1)/(r2+r1),pp=r1*(1+ae);
      poly(S,v,Array.from({length:121},(_,i)=>{const th=Math.PI*i/120,r=pp/(1+ae*Math.cos(th));return [r*Math.cos(th),r*Math.sin(th)];}),css('--c2'),2.2,[7,5]);
      dot(S,v,r1,0,css('--c2'),'P (burn 1)',8,14);dot(S,v,-r2,0,css('--c2'),'A (burn 2)',8,16,'left');
      $('hoh-out').innerHTML=`burn 1 at P: Δv₁ = ${fmt(vp,0)} − ${fmt(v1,0)} = <b>${fmt(d1,0)} m/s</b> · burn 2 at A: Δv₂ = ${fmt(v2,0)} − ${fmt(va,0)} = <b>${fmt(d2,0)} m/s</b><br>`+
        `total Δv = <b>${fmt(dv,0)} m/s</b> · trip time (half the transfer period) = ${fmt(T/3600,2)} h · propellant = 1 − e<sup>−Δv/v<sub>ex</sub></sup> = <b>${fmt(100*(1-Math.exp(-dv/vex)),1)} %</b> of the starting mass`;}
    ['hohH','hohV'].forEach(i=>$(i).addEventListener('input',draw));redraws.push(draw);draw();
  }

  /* simple plot with altitude upwards: series are lists of [x, y] points */
  function vplot(cv,o){const S=stage(cv);if(!S)return;const g=S.g,W=S.W,H=S.H,pl=44,pr=14,pt=24,pb=44;
    const X=x=>pl+(x-o.xmin)/(o.xmax-o.xmin)*(W-pl-pr),Y=y=>pt+(o.ymax-y)/(o.ymax-o.ymin)*(H-pt-pb);
    g.strokeStyle=css('--grid');g.lineWidth=1;o.xticks.forEach(([x])=>{g.beginPath();g.moveTo(X(x),pt);g.lineTo(X(x),H-pb);g.stroke();});o.yticks.forEach(([y])=>{g.beginPath();g.moveTo(pl,Y(y));g.lineTo(W-pr,Y(y));g.stroke();});
    g.strokeStyle=css('--axis');g.lineWidth=1.2;g.beginPath();g.moveTo(pl,pt);g.lineTo(pl,H-pb);g.lineTo(W-pr,H-pb);g.stroke();
    g.fillStyle=css('--muted');g.font='11px Inter, system-ui, sans-serif';g.textAlign='center';g.textBaseline='top';o.xticks.forEach(([x,l])=>g.fillText(l,X(x),H-pb+6));
    g.textAlign='right';g.textBaseline='middle';o.yticks.forEach(([y,l])=>g.fillText(l,pl-6,Y(y)));
    g.textAlign='right';g.textBaseline='bottom';g.fillText(o.xlabel,W-pr,H-3);g.textAlign='left';g.textBaseline='bottom';g.fillText(o.ylabel,pl-30,pt-6);
    g.save();g.beginPath();g.rect(pl,pt,W-pl-pr,H-pt-pb);g.clip();
    o.series.forEach(s=>{g.strokeStyle=s.color;g.lineWidth=s.width||2.4;g.setLineDash(s.dash||[]);g.beginPath();s.pts.forEach((p,i)=>i?g.lineTo(X(p[0]),Y(p[1])):g.moveTo(X(p[0]),Y(p[1])));g.stroke();g.setLineDash([]);});
    (o.hl||[]).forEach(h=>{g.strokeStyle=h.color;g.lineWidth=1;g.setLineDash([3,4]);g.beginPath();g.moveTo(pl,Y(h.y));g.lineTo(W-pr,Y(h.y));g.stroke();g.setLineDash([]);});
    g.restore();
    (o.dots||[]).forEach(d=>{g.beginPath();g.arc(X(d.x),Y(d.y),4.5,0,7);g.fillStyle=d.color;g.fill();if(d.label){g.font='600 11px Inter, system-ui, sans-serif';g.textAlign=d.align||'left';g.textBaseline='middle';g.fillText(d.label,X(d.x)+(d.align==='right'?-8:8),Y(d.y)+(d.dy||0));}});}

  /* P2.2 air density against altitude */
  if($('cv-rho')){
    const rho0=1.225,Hs=7.25;
    function draw(){const lg=$('rhoLog').checked,ys=Array.from({length:241},(_,i)=>i*0.5);
      if(lg){vplot($('cv-rho'),{xmin:-7,xmax:0.5,ymin:0,ymax:120,xticks:[-7,-6,-5,-4,-3,-2,-1,0].map(k=>[k,k===0?'1':'10'+'⁻'+'¹²³⁴⁵⁶⁷'[-k-1]]),yticks:[0,20,40,60,80,100,120].map(y=>[y,String(y)]),
          xlabel:'ρ (kg/m³, log)',ylabel:'altitude y (km)',series:[{pts:ys.map(y=>[Math.log10(rho0*Math.exp(-y/Hs)),y]),color:css('--accent')}],
          dots:[{x:Math.log10(1.24e-3),y:50,color:css('--c2'),label:'50 km: 1.24×10⁻³'},{x:Math.log10(1.25e-6),y:100,color:css('--c2'),label:'100 km: 1.25×10⁻⁶'}]});}
      else{vplot($('cv-rho'),{xmin:0,xmax:1.3,ymin:0,ymax:120,xticks:[0,0.2,0.4,0.6,0.8,1.0,1.2].map(x=>[x,fmt(x,1)]),yticks:[0,20,40,60,80,100,120].map(y=>[y,String(y)]),
          xlabel:'ρ (kg/m³)',ylabel:'altitude y (km)',series:[{pts:ys.map(y=>[rho0*Math.exp(-y/Hs),y]),color:css('--accent')}],
          dots:[{x:1.24e-3,y:50,color:css('--c2'),label:'50 km'},{x:1.25e-6,y:100,color:css('--c2'),label:'100 km'}]});}}
    $('rhoLog').addEventListener('change',draw);redraws.push(draw);draw();
  }

  /* P2.4 straight entry path */
  if($('fig-p2-path')){
    const psi=55/RD,px=46,L=3.2,ux=Math.sin(psi),uy=-Math.cos(psi),C=[ux*1.6,uy*1.6+3.0];
    const ar=(x1,y1,x2,y2,k,lbl,dx,dy)=>({t:'force',x:x1,y:y1,at:'tail',ang:Math.atan2(y2-y1,x2-x1)*RD,len:Math.hypot(x2-x1,y2-y1)*px,k,lbl,dx,dy});
    const tx=(x,y,s,cls,anchor)=>({t:'text',x,y,s,cls:cls||'it',anchor});
    const A=[0,3.0],B=[ux*L,uy*L+3.0],ds=0.95,D1=[C[0]+ux*ds,C[1]+uy*ds];
    FBD.draw('fig-p2-path',{x0:-1.0,x1:3.6,y0:-0.5,y1:3.6,px,pad:8,maxw:300},[
      {t:'line',p:[A,B],cls:'ink'},{t:'line',p:[[0,3.4],[0,0.6]],cls:'faint'},
      {t:'line',p:Array.from({length:13},(_,i)=>{const a=(-90+ (psi*RD)*i/12)/RD;return [0.75*Math.cos(a),3.0+0.75*Math.sin(a)];}),cls:'ink'},tx(0.28,2.0,'ψ'),
      {t:'line',p:[[-0.9,0],[3.5,0]],cls:'ink'},tx(3.45,0.22,'ground','lbl-dim','end'),
      {t:'dot',x:C[0],y:C[1],k:'force',r:5},
      ar(C[0],C[1],C[0]+ux*1.0,C[1]+uy*1.0,'dim','v',-4,14),ar(C[0],C[1],C[0]-ux*0.9,C[1]-uy*0.9,'force','F_D',20,-2),
      {t:'line',p:[C,[D1[0],C[1]]],cls:'faint'},{t:'line',p:[[D1[0],C[1]],D1],cls:'faint'},
      {t:'vdim',x:D1[0]+0.35,y1:D1[1],y2:C[1],lbl:'ds cos ψ'},tx((C[0]+D1[0])/2-0.25,(C[1]+D1[1])/2-0.12,'ds','it','end'),
      {t:'vdim',x:-0.55,y1:0,y2:C[1],lbl:'y'}]);
  }

  /* P2.4–2.5 speed and deceleration against altitude */
  if($('cv-re')){
    const rho0=1.225,Hs=7250,g0=9.81;
    function draw(){const psi=+$('reP').value/RD,Am=+$('reA').value/1000,v0=+$('reV').value*1000,B=rho0*Am*Hs/Math.cos(psi);
      const ys=Array.from({length:301},(_,i)=>i*0.4),u=y=>B*Math.exp(-y*1000/Hs),vv=y=>v0*Math.exp(-u(y)),aa=y=>v0*v0*Math.cos(psi)/Hs*u(y)*Math.exp(-2*u(y))/g0;
      const amax=Math.cos(psi)/(2*Math.E)*v0*v0/Hs/g0,ypk=Hs*Math.log(2*B)/1000,xmax=Math.max(v0/1000,amax)*1.1,step=xmax>60?20:xmax>24?5:xmax>12?2:1;
      vplot($('cv-re'),{xmin:0,xmax,ymin:0,ymax:120,xticks:Array.from({length:Math.floor(xmax/step)+1},(_,i)=>[i*step,String(i*step)]),yticks:[0,20,40,60,80,100,120].map(y=>[y,String(y)]),
        xlabel:'v (km/s) · |a|/g',ylabel:'altitude y (km)',
        series:[{pts:ys.map(y=>[vv(y)/1000,y]),color:css('--accent')},{pts:ys.map(y=>[aa(y),y]),color:css('--c2'),dash:[7,5]}],
        hl:ypk>0?[{y:ypk,color:css('--muted')}]:[],
        dots:ypk>0?[{x:0.607*v0/1000,y:ypk,color:css('--accent'),label:'0.607 v₀',dy:-12,align:'right'},{x:amax,y:ypk,color:css('--c2'),label:fmt(amax,1)+' g',dy:10}]:[]});
      $('re-out').innerHTML=`B = C<sub>D</sub>ρ₀AH/(m cos ψ) = <b>${fmt(B,1)}</b> · peak deceleration |a|<sub>max</sub> = cos ψ·v₀²/(2eH) = <b>${fmt(amax,1)} g</b>`+
        (ypk>0?` at <b>${fmt(ypk,1)} km</b> (= H ln 2B), where v = 0.607 v₀ = ${fmt(0.607*v0/1000,2)} km/s`:' (2B &lt; 1: the peak would be below ground)');}
    ['reP','reA','reV'].forEach(i=>$(i).addEventListener('input',draw));redraws.push(draw);draw();
  }
})();
