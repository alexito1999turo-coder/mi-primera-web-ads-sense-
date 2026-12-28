// node feed/avatar.cjs → avatar-<fondo>.png a 2160x2160, desde feed/logo.svg
const{chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const d=__dirname,b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1080},deviceScaleFactor:2});
const g=fs.readFileSync(path.join(d,'logo.svg'),'utf8').replace(/^[\s\S]*?<g/,'<g').replace('</svg>','');
const V={blanco:['#ffffff','#0d0d14','#6427d8'],amarillo:['#ffd23c','#0d0d14','#6427d8'],morado:['#6427d8','#ffffff','#ffd23c']};
const svg=([f,t,a])=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240"><rect width="240" height="240" fill="${f}"/><g transform="translate(120 120) scale(1.1) translate(-122.500 -119.600)">${g.replace(/#0d0d14/g,'T').replace(/#6427d8/g,'A').replace(/"T"/g,`"${t}"`).replace(/"A"/g,`"${a}"`)}</g></svg>`;
for(const k in V){await p.setContent('<style>body{margin:0}svg{display:block;width:1080px;height:1080px}</style>'+svg(V[k]));await p.screenshot({path:path.join(d,`avatar-${k}.png`)})}
if(process.argv[2]){await p.setContent('<body style="margin:0;background:#fff">'+['#fff','#121212'].map(c=>`<div style="background:${c};padding:30px;display:flex;gap:40px;align-items:center">`+Object.values(V).map(v=>[230,48].map(n=>`<div style="width:${n}px;height:${n}px;border-radius:50%;overflow:hidden">${svg(v)}</div>`).join('')).join('')+'</div>').join(''));await p.setViewportSize({width:1080,height:580});await p.screenshot({path:process.argv[2]})}
await b.close()})()
