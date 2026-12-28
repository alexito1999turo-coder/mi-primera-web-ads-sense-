// Portada de perfil. Uso: node feed/portada-perfil.cjs [ancho] [alto]  → feed/portada-perfil.png (x2). Lo importante va centrado.
const{chromium}=require('playwright'),fs=require('fs'),path=require('path');const R=path.resolve(__dirname,'..'),W=+process.argv[2]||1500,H=+process.argv[3]||750;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:2}),t=path.join(__dirname,'_p.html'),h=H/750;
const im=(n,s)=>`<img src="${R}/hyperframes/assets/m/${n}.png" style="${s}">`;
fs.writeFileSync(t,`<!doctype html><meta charset=utf-8><style>@font-face{font-family:IS;font-weight:400 700;src:url(${R}/hyperframes/assets/instrument-sans-latin.woff2)}*{margin:0;box-sizing:border-box}body{width:${W}px;height:${H}px;overflow:hidden;background:#6725D8;font-family:IS;position:relative}
.e{position:absolute;left:50%;top:50%;width:1500px;height:750px;transform:translate(-50%,-50%) scale(${h})}img{position:absolute;filter:drop-shadow(16px 16px 0 #CDBBFF)}h1{position:absolute;left:0;right:0;top:46%;transform:translateY(-50%);text-align:center;color:#fff;font-size:96px;white-space:nowrap;line-height:.95;letter-spacing:-.055em;font-weight:700}em{font-style:normal;color:#FFD13B}</style>
<div class=e>${im('registradora','width:350px;left:-60px;top:180px')}${im('gorro','width:350px;right:-60px;top:170px')}<h1>¿La IA funciona<br><em>o te lo han contado?</em></h1></div>`);
await p.goto('file://'+t);await p.waitForTimeout(400);await p.screenshot({path:path.join(__dirname,'portada-perfil.png')});fs.unlinkSync(t);await b.close()})()
