// Lo común a todos los reels: tipografía, logo, márgenes y entradas de texto. Color, objetos y mecánica los pone cada mundo.
const tl=gsap.timeline({paused:true}),INK="#101014",CREMA="#f5efe4";
const fits=[];const fit=()=>fits.forEach(([e,s,w])=>{e.style.fontSize=s+"px";const r=e.scrollWidth;if(r>w)e.style.fontSize=Math.floor(s*w/r)+"px"});
const raiz=document.getElementById("escena");
const caja=(p,css,html="")=>{const d=document.createElement("div");d.style.cssText="position:absolute;"+css;d.innerHTML=html;p.appendChild(d);return d};
// lo oculto se oculta ya, para que el fotograma 0 salga limpio
const ver=(e,t)=>{gsap.set(e,{autoAlpha:0});tl.set(e,{autoAlpha:1},t)},fuera=(e,t)=>tl.set(e,{autoAlpha:0},t);
const sc=(bg,t0,t1,z=1)=>{const d=caja(raiz,`inset:0;overflow:hidden;background:${bg};z-index:${z};box-shadow:0 0 0 90px ${bg}`);if(t0>0)ver(d,t0);if(t1)fuera(d,t1);return d};
const ENTRA={
  sube:(e,t)=>tl.fromTo(e,{y:110},{y:0,duration:.26,ease:"back.out(1.8)"},t),
  golpe:(e,t)=>tl.fromTo(e,{scale:1.28},{scale:1,duration:.15,ease:"power4.in"},t),
  izq:(e,t)=>tl.fromTo(e,{x:-260},{x:0,duration:.24,ease:"power4.out"},t),
  der:(e,t)=>tl.fromTo(e,{x:500},{x:0,duration:.26,ease:"power4.out"},t),
  crece:(e,t)=>tl.fromTo(e,{scale:.3},{scale:1,duration:.26,ease:"back.out(2.2)"},t),
  cae:(e,t)=>tl.fromTo(e,{y:-420,rotation:-6},{y:0,rotation:0,duration:.4,ease:"bounce.out"},t)};
const mete=(e,t,como="sube")=>{if(t>0){ver(e,t);ENTRA[como](e,t)}return e};
// texto: x, y, tamaño máximo, color; se encoge solo si no cabe hasta x=960
const T=(p,txt,x,y,s,c,o={})=>{const e=caja(p,`left:${x}px;top:${y}px;color:${c};font-weight:${o.w||700};letter-spacing:${(o.w||700)>600?-.06:-.045}em;line-height:.94;word-spacing:.08em;white-space:nowrap;transform-origin:0 50%;${o.css||""}`,txt);fits.push([e,s,o.max||(960-x)]);if(o.at!==undefined)mete(e,o.at,o.como);if(o.out)fuera(e,o.out);return e};
const I=(p,n,x,y,w,o={})=>{const e=document.createElement("img");e.src=`assets/m/${n}.png`;e.style.cssText=`left:${x}px;top:${y}px;width:${w}px;max-width:none;${o.css||""}`;p.appendChild(e);if(o.at!==undefined)mete(e,o.at,o.como);if(o.out)fuera(e,o.out);return e};
const marca=(p,txt,c)=>caja(p,`left:80px;top:196px;display:flex;align-items:center;gap:20px;font:500 27px 'Geist Mono';letter-spacing:.06em;white-space:nowrap;color:${c}`,`<b style="display:grid;place-items:center;width:58px;height:58px;border:3px solid currentColor;font-size:25px;letter-spacing:0">CA</b>${txt}`);
const nota=(p,txt,x,y,c,at)=>{const e=caja(p,`left:${x}px;top:${y}px;width:${900-x+40}px;color:${c};font:500 29px/1.4 'Geist Mono'`,txt);if(at)mete(e,at);return e};
const boton=(p,txt,y,bg,c,at,x=80)=>mete(caja(p,`left:${x}px;top:${y}px;height:124px;padding:0 44px;display:flex;align-items:center;border-radius:62px;background:${bg};color:${c};font-weight:700;font-size:54px;letter-spacing:-.035em;white-space:nowrap;transform-origin:0 50%`,txt),at,"crece");
const cuenta=(e,a,b,t,d,suf="",ease="power1.inOut")=>{const o={v:a};tl.to(o,{v:b,duration:d,ease,onUpdate:()=>{e.textContent=Math.round(o.v)+suf}},t);e.textContent=a+suf};
const tiembla=(e,t,f=14)=>{for(let k=0;k<6;k++)tl.to(e,{x:(k%2?-1:1)*f*(1-k/6),y:(k%3-1)*f*.6,duration:.035,ease:"none"},t+k*.035);tl.to(e,{x:0,y:0,duration:.03},t+.21)};
const az=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(4242);   // azar fijo: cada render sale igual
const fin=(id)=>{fit();document.fonts.ready.then(fit);window.__timelines=window.__timelines||{};window.__timelines[id]=tl};
// si se regraba una frase, corre los tiempos ya escritos: pares [antes, ahora], con interpolación entre ellos
const desplaza=A=>{const f=t=>{if(typeof t!=="number"||t<0.001)return t;let k=A.findIndex(a=>a[0]>t);if(k<0){const u=A[A.length-1];return t+u[1]-u[0]}if(k===0)return t;const p=A[k-1],q=A[k];return p[1]+(t-p[0])*(q[1]-p[1])/(q[0]-p[0])};
for(const m of["to","set","fromTo"]){const o=tl[m].bind(tl),n=m==="fromTo"?3:2;tl[m]=(...a)=>{if(typeof a[n]==="number")a[n]=f(a[n]);return o(...a)}}};
