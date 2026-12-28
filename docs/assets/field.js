'use strict';
/* Three drawings of the same set of samples. No audio or sensor access. */
function field(mode=0) {
  const points=[];
  const tau=Math.PI*2;
  const cos=Math.cos,sin=Math.sin;
  for(let ring=0;ring<64;ring++){
    const t=ring/63;
    for(let i=0;i<175;i++){
      const u=i/174;
      const a=tau*u,b=tau*t;
      let x,y,z,c;
      if (mode===0) {
        const f=0.14+0.93*Math.pow(sin(Math.PI*u),1.05);
        const r=f*(76+31*cos(a*2-.25)+14*sin(3*a+b));
        x=33+558*u+f*24*sin(b+.88*a);
        y=206+f*(68*sin(1.94*a+.32)+42*cos(a+1.3))+r*cos(b+a*2.4);
        z=sin(b+a*2.4);
        c=t>.735?1:0;
      } else if(mode===1) {
        const k=(ring%16)/15;
        const r=100+63*k+20*sin(3*a+k*2);
        x=316+r*cos(a)*1.16+21*sin(a*2)-Math.floor(ring/16)*9;
        y=122+Math.floor(ring/16)*56+r*sin(a)*.43-24*cos(2*a+k)-x*.068+23;
        z=sin(a);c=ring>=32 && ring<48?1:0;
      } else {
        const k=ring%32/31,side=ring<32?1:-1;
        const r=102+k*55+11*sin(3*a+2.7*k);
        x=312+side*93+cos(a)*r+17*sin(2*a+4*k);
        y=201+sin(a)*r*.91+side*29*cos(a)-26*cos(2*a+side*4*k);
        z=cos(2*a+.5*k);c=ring<32?0:1;
      }
      points.push([x,y,1.0+.52*(1+z)/2,.23+(z+1)*.265,c]);
    }
  }
  return points;
}
if(typeof module!=='undefined')module.exports=field;
if(typeof window!=='undefined'){
  const canvas=document.getElementById('field');
  if(canvas){
    const ctx=canvas.getContext('2d');
    const opts=[...document.querySelectorAll('.modes button')];
    let state=0,loop=0,points=field(0);
    const motion=window.matchMedia('(prefers-reduced-motion: reduce)');
    function draw(p){
      const factor=canvas.width/626;
      ctx.setTransform(factor,0,0,factor,0,0);ctx.clearRect(0,0,626,410);
      for(const [x,y,r,alpha,color] of p){
        ctx.fillStyle=color?'#fc5623':'#183ad4';ctx.globalAlpha=alpha;
        ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.fill();
      }
      ctx.globalAlpha=1;
    }
    function resize(){
      canvas.width=Math.ceil(Math.min(3,Math.max(2,window.devicePixelRatio||1))*canvas.clientWidth);
      canvas.height=Math.ceil(canvas.width*410/626);draw(points);
    }
    resize();
    window.addEventListener('resize',resize);
    function show(next){
      if(state===next)return;
      cancelAnimationFrame(loop);
      state=next;
      opts.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===next)));
      document.querySelector('#caption').textContent=opts[next].dataset.copy;
      const src=points,dst=field(next),start=performance.now();
      function tick(now){
        const u=motion.matches?1:Math.min(1,Math.max(0,(now-start)/590));
        const v=(1-Math.cos(u*Math.PI))/2;
        points=u===1?dst:src.map((a,i)=>[a[0]+(dst[i][0]-a[0])*v,a[1]+(dst[i][1]-a[1])*v,a[2]+(dst[i][2]-a[2])*v, a[3]+(dst[i][3]-a[3])*v,u<.5?a[4]:dst[i][4]]);
        draw(points);
        if(u<1)loop=requestAnimationFrame(tick);
      }
      tick(start);
    }
    opts.forEach((b,i)=>b.addEventListener('click',()=>show(i)));
  }
}
