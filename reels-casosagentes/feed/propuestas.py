from pathlib import Path
A=(Path(__file__).resolve().parent.parent/'hyperframes/assets').as_uri()+'/'
def img(n,x,y,w,css=''): 
    p='' if n in('telefono','reloj','libreta','ordenador') else 'm/'
    return f'<img src="{A}{p}{n}.png" style="left:{x}px;top:{y}px;width:{w}px;{css}">'
def t(txt,x,y,s,c,css=''): return f'<p style="left:{x}px;top:{y}px;font-size:{s}px;color:{c};{css}">{txt}</p>'
def disc(x,y,d,c): return f'<i style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:{c}"></i>'
def box(x,y,w,h,c,css=''): return f'<i style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c};{css}"></i>'
K='#101014'; W='#ffffff'
# ---------- A · Cartelera ----------
def cartelera():
    T=[]
    def p(bg,*x): T.append(f'<div class="t st" style="background:{bg}">'+''.join(x)+'</div>')
    p('#6d28d9',disc(330,560,980,'#8f54f0'),img('maletin',230,690,960,'rotate:-8deg'),t('4 IA.<br>1 abogado.',70,80,206,W))
    p('#f3e3d0',box(0,0,470,1440,'#8c1c3c'),img('espejo-mano',40,-30,560,'rotate:-9deg'),t('1.192',530,880,186,K),t('citas por<br>WhatsApp',535,1090,98,'#8c1c3c'))
    p('#ff9a1f',box(-200,880,1500,900,'#e2590c','rotate:-9deg'),img('herramientas',60,470,980,'rotate:6deg'),t('Pregúntale<br>al taller',66,80,172,K))
    p('#00b8a0',disc(-260,-200,1080,'#07917f'),'<div style="left:470px;top:60px;width:470px;height:950px;rotate:9deg">'+img('movil',0,0,470)+box(60,190,250,110,'#d9f5f0','border-radius:40px')+box(170,340,240,110,'#00b8a0','border-radius:40px')+box(60,490,300,150,'#d9f5f0','border-radius:40px')+box(150,680,260,110,'#00b8a0','border-radius:40px')+'</div>',t('Cierra.',62,980,220,W),t('Y contesta.',68,1200,164,K))
    p('#ffd21f',box(0,720,1080,720,'#101014'),img('lapiz',30,310,1080,'rotate:-14deg'),t('Corrige',66,70,236,K),t('la IA.',70,1130,240,'#ffd21f'))
    p('#ff8fc7',disc(180,560,1000,'#ffb7db'),img('maniqui-mostaza',420,400,560),t('Fatal.',50,70,350,W))
    p('#ff4a2b',box(-100,-260,1300,760,K,'rotate:-8deg'),img('guantes',230,330,620,'rotate:7deg'),t('¿Quién',70,60,230,W),t('gana?',66,1160,250,W))
    p('#c4d8ff',disc(60,520,960,'#1c3fd6'),img('detective',-30,610,1140,'rotate:-7deg'),t('Llama<br>Hacienda',60,70,206,'#1c3fd6'))
    p('#c8ff2e',img('registradora',100,540,880),t('3.284&nbsp;$',52,90,240,K),t('su tope: 100 $',66,340,124,K,'font-weight:500'))
    p('#cdf3d9',disc(-160,620,900,'#0a7d4b'),img('robot',420,440,620,'rotate:9deg'),t('No la<br>contrates',60,70,200,'#0a7d4b'))
    p('#0b1233',disc(120,430,1000,'#f3b52f'),img('campana',230,480,760,'rotate:9deg'),t('73 %',60,60,350,'#f5efe4'))
    p('#e5311d',box(0,1010,1080,430,'#f5efe4'),img('sello',250,330,570,'rotate:7deg'),t('48 de 68',58,80,226,'#f5efe4'),t('sin cifra',62,1185,222,'#e5311d'))
    return ''.join(T)
# ---------- B · El hilo: cada semana, una fila panorámica ----------
def hilo():
    F=[]
    def f(bg,sh,x): F.append(f'<div class="fila" style="background:{bg}">{sh}{x}</div>')
    f('#cbb8ff',disc(690,250,1860,'#b196ff'),img('lupa',560,420,1060,'rotate:-6deg')+img('maletin',1640,500,1060,'rotate:5deg')+t('Pregúntale<br>al taller',80,90,162,K)+t('1.192 citas<br>por WhatsApp',1150,90,150,K)+t('4 IA,<br>1 abogado',2400,90,176,K))
    f('#ff5b3a',box(0,820,3240,620,'#e8431f'),img('telefono',560,60,1080,'rotate:-5deg')+img('maniqui',1920,-60,500)+t('Cierra.<br>Y contesta',80,1050,176,W)+t('Corrige<br>la IA',1330,1050,176,W)+t('Este color,<br>fatal',2330,1050,176,W))
    f('#f1efe9',disc(1240,470,1800,'#e0dbcf'),img('guantes',680,430,800,'rotate:-6deg')+img('registradora',1700,470,930)+t('¿Quién<br>gana?',80,90,200,K)+t('Llama<br>Hacienda',1160,90,190,K)+t('3.284 $',2270,90,236,'#e8431f'))
    f('#ffc83d',disc(420,-620,1400,'#ffb000')+disc(1700,520,1400,'#ffb000'),img('robot',800,20,570,'rotate:7deg')+img('sello',1890,30,620,'rotate:-7deg')+t('No la<br>contrates',80,1050,176,K)+t('73 %',1330,1070,300,K)+t('48 de 68,<br>sin cifra',2390,1050,170,K))
    # hilo que entra y sale siempre por los mismos puntos
    def rizo(x,y,n,dx=62,r=74): return ''.join(f' c {r*.9:.0f} {-r*1.5:.0f}, {-r*.9+dx:.0f} {-r*1.5:.0f}, {dx} 0' if 0 else f' a {r} {r} 0 1 1 {dx} 1' for _ in range(n))
    d='M -60 1000 C 300 1300, 700 1350, 1000 1180'+f' S 1500 1000, 1560 1180'+rizo(0,0,7)+' S 2900 1300, 3060 1000 S 3240 1500, 2900 1660 C 2500 1850, 2300 1950, 1800 1800'+rizo(0,0,0)+' C 1500 1710, 1500 2000, 1400 2100 C 1200 2250, 730 2150, 720 2330 C 690 2480, 1010 2380, 1010 2620 S 960 3000, 1010 3200 S 800 3700, 900 3820 S 1500 4150, 1580 4080'+rizo(0,0,7)+' S 2800 4200, 3000 4000 S 3300 4400, 2950 4620 S 2100 5000, 1700 4760 S 900 5250, 300 5000 S -60 5300, -80 5300'
    return f'<div class="mural">{"".join(F)}<svg viewBox="0 0 3240 5760" style="position:absolute;inset:0;width:3240px;height:5760px"><path d="{d}" fill="none" stroke="{K}" stroke-width="24" stroke-linecap="round"/></svg>'+'<div class="encima">'+''.join(F).replace('class="fila" style="background:','class="fila solo" style="x:')+'</div>'+''.join(f'<i style="left:{x}px;top:0;width:12px;height:5760px;background:#fff"></i>' for x in(1074,2154))+''.join(f'<i style="left:0;top:{y}px;width:3240px;height:12px;background:#fff"></i>' for y in(1434,2874,4314))+'</div>'
# ---------- C · El archivo: objeto y cifra, en damero ----------
def archivo():
    T=[]; P='#f2f2f4'; V='#6d28d9'
    def o(n,w,y,eti,tit,css=''): T.append(f'<div class="t" style="background:{P}">'+t(eti,70,64,50,'#75757f','font-weight:500;letter-spacing:-.01em')+f'<b class="sombra" style="left:{540-w*.42:.0f}px;width:{w*.84:.0f}px;top:1075px"></b>'+img(n,540-w/2,y,w,css)+t(tit,66,1200,130,K)+'</div>')
    def c(bg,col,big,s,x,y,pie,cp=None): T.append(f'<div class="t" style="background:{bg}">'+t(big,x,y,s,col,'letter-spacing:-.055em;line-height:.8')+t(pie,66,1150 if '<br>' in pie else 1200,130,cp or col,'')+'</div>')
    o('maletin',860,390,'Abogados','4 IA, 1 abogado')
    c(K,W,'<span style="display:block;rotate:-90deg;transform-origin:0 0">1.192</span>',470,300,1130,'por WhatsApp','#a98bf5')
    o('herramientas',800,320,'Taller','El taller lo sabe')
    c(V,W,'24<br>h',660,30,90,'Cierra, y contesta','#e0d2ff')
    o('gorro',760,370,'Hostelería','¿Quién gana?')
    c(K,W,'No.',640,20,330,'Ese color, no','#a98bf5')
    o('detective',900,420,'Autónomos','Llama Hacienda')
    c('#dccfff',K,'100<br>$',600,20,100,'era su tope',V)
    o('robot',440,200,'Consejo','No la contrates')
    c(K,W,'73<br>%',660,30,90,'sin camarero','#a98bf5')
    o('sello',620,150,'Dato propio','¿Quién firma?')
    c(V,W,'7',1280,150,90,'días con libreta','#e0d2ff')
    return ''.join(T)
# ---------- D · Doble impresión (diseño de ChatGPT, con sus medidas) ----------
from PIL import Image as _I
def doble():
    M,AM,ME,CO,MA,LA='#6725D8','#FFD447','#82E2C4','#FF8068','#F5F1E8','#D0BEFF'; T=[]
    def p(bg,n,cx,cy,esc,rot,lineas,arriba,maxh=880,dx=0):
        ruta=A.replace('file://','')+('m/' if n!='telefono' else '')+n+'.png'; w,h=_I.open(ruta).size
        k=min(esc/100*1080/w,maxh/h); W2,H2=w*k,h*k; ink='#FFFCF5' if bg==M else K; som='#C9B1FF' if bg==M else M
        tx=''.join(f'<span style="display:block;font-size:{z}px">{x}</span>' for x,z in lineas)
        pos='top:86px' if arriba else 'bottom:92px'
        T.append(f'<div class="t" style="background:{bg}"><div style="inset:0;filter:drop-shadow(28px 32px 0 {som})">'+img(n,cx*10.8-W2/2,cy*14.4-H2/2,W2,f'height:{H2}px;rotate:{rot}deg')+f'</div><div class="ti" style="left:72px;{pos};color:{ink}">{tx}</div></div>')
    p(M,'maletin',56,73,91,-8,[('Abogado',158),('compara',158),('4 IA',250)],1,760)
    p(AM,'espejo-mano',50,28,66,16,[('1.192',280),('citas por',150),('WhatsApp',150)],0,800)
    p(ME,'llave',51,70,96,-16+16,[('Pregunta',158),('a tus datos',158)],1,860)
    p(CO,'fonendo',53,27,79,9,[('Clínica',146),('cerrada.',146),('Responde.',190)],0,760)
    p(MA,'lapiz-hoja',52,72,88,-6,[('Academia:',158),('la IA',158),('corrige',158)],1,800)
    p(M,'maniqui',50,30,62,-5,[('Ese color,',150),('mejor no',206)],0,830)
    p(AM,'pizza-pala',50,74,104,8,[('ChatGPT',176),('vs. maestro',132),('pizzero',220)],1,780)
    p(LA,'auricular',50,27,84,-6,[('¿Hacienda?',164),('¿Por el',146),('chatbot?',146)],0,760)
    p(CO,'registradora-abierta',54,74,82,4,[('Tope: 100 $',146),('Cobro:',146),('3.284 $',250)],1,760)
    p(ME,'robot',48,28,61,11,[('¿Contratar IA?',132),('Todavía no.',176)],0,860)
    p(M,'campana-auricular',50,74,84,-6,[('73 %',280),('resueltas',146),('sin humanos',146)],1,740)
    p(MA,'sello',55,25,64,14,[('48/68',280),('no publican',146),('cifras',146)],0,720)
    return ''.join(T)
# ---------- E · Objetos imposibles ----------
def imposibles():
    M,AM,ME,CO,MA,LA='#6725D8','#FFD13B','#86E0C3','#FF7357','#F6F2E9','#CDBBFF'; T=[]
    def p(bg,n,x,y,w,rot,lineas,arriba):
        ink='#FFFCF5' if bg==M else K; som='#C6ADFF' if bg==M else M
        tx=''.join(f'<span style="display:block;font-size:{z}px;margin-top:{m}px">{x_}</span>' for x_,z,m in lineas)
        T.append(f'<div class="t" style="background:{bg}"><div style="inset:0;filter:drop-shadow(30px 30px 0 {som})">'+img(n,x,y,w,f'rotate:{rot}deg')+f'</div><div class="ti" style="left:66px;{"top:74px" if arriba else "bottom:84px"};color:{ink}">{tx}</div></div>')
    p(M,'balanza4',150,590,780,-3,[('Un abogado',138,0),('compara',138,0),('4 IA',290,-10)],1)
    p(AM,'espejo-chat',425,4,425,6,[('Un salón:',138,0),('1.192',306,-8),('citas por',138,-8),('WhatsApp',138,0)],0)
    p(ME,'llave-duda',480,545,500,9,[('Un taller',150,0),('consulta',150,0),('sus datos',196,0)],1)
    p(CO,'fonendo-luna',170,20,720,-6,[('Clínica',146,0),('cerrada.',146,0),('Y contesta.',180,2)],0)
    p(MA,'lapiz-visto',90,560,870,2,[('Una academia',118,0),('corrige',200,0),('con IA',200,10)],1)
    p(M,'maniqui-abanico',215,24,630,0,[('Ese color,',150,0),('mejor no.',204,0)],0)
    p(AM,'pizza-chip',90,470,910,-14,[('¿ChatGPT',168,0),('o pizzero?',196,0)],1)
    p(LA,'telefono-duda',190,8,700,4,[('¿Hacienda?',174,0),('¿Por su chatbot?',118,6)],0)
    p(CO,'caja-tiburon',140,580,775,-3,[('Tope: 100 $',134,0),('Cobro:',134,0),('3.284 $',256,-6)],1)
    p(ME,'robot-espera',270,36,520,0,[('¿Contratar IA?',134,0),('Todavía no.',174,4)],0)
    p(M,'campana-cascos',150,690,790,-6,[('Restaurante:',124,0),('73 %',262,-8),('de llamadas',124,-6),('resueltas por IA',124,0)],1)
    p(MA,'megafono-corcho',70,40,910,-7,[('48 de 68',226,0),('casos no',146,0),('publican cifras',132,2)],0)
    return ''.join(T)
# ---------- F · Palabra y objeto, una sola cosa ----------
def fusion():
    M,AM,ME,CO,MA,LA='#6725D8','#FFD13B','#86E0C3','#FF7357','#F6F2E9','#CDBBFF'; B='#FFFCF5'; T=[]
    def x(tx,l,y,z,c,css=''): return f'<p style="left:{l}px;top:{y}px;font-size:{z}px;color:{c};line-height:.94;letter-spacing:-.04em;{css}">{tx}</p>'
    def ob(bg,n,l,y,w,rot=0): return f'<div style="inset:0;filter:drop-shadow(30px 30px 0 {"#C6ADFF" if bg==M else M})">'+img(n,l,y,w,f'rotate:{rot}deg')+'</div>'
    def p(bg,*z): T.append(f'<div class="t" style="background:{bg}">'+''.join(z)+'</div>')
    cen='width:240px;text-align:center;'
    p(M,x('Un abogado',66,74,146,B),x('compara 4 IA',62,212,158,B),ob(M,'balanza4',16,410,1040),*[x('IA',q-120,892,150,AM,cen) for q in(124,336,728,945)])
    p(AM,ob(AM,'espejo-limpio',40,-128,990,-13),x('1.192',150,212,316,K,'rotate:-6deg'),x('citas por<br>WhatsApp<br>en un salón',62,1020,118,K))
    p(ME,x('¿Cómo se',66,74,150,K),x('repara',62,214,196,K),ob(ME,'llave-duda',588,262,455,6),x('El taller<br>consulta<br>a su IA',66,970,140,K))
    p(CO,ob(CO,'fonendo-luna',190,-50,800,-6),x('Clínica<br>cerrada.',66,916,150,K),x('Y contesta.',62,1196,184,K))
    p(MA,ob(MA,'lapiz-visto',-10,440,1090,2),x('Una academia',66,74,124,K),x('corrige',62,190,250,K),x('con IA',62,420,196,K))
    p(M,ob(M,'maniqui-abanico',146,-14,780,0).replace('rotate:0deg','clip-path:polygon(0 0,100% 0,100% 71%,92% 75.5%,80% 78.500%,66% 80.300%,50% 80.800%,34% 80.300%,20% 78.500%,8% 75.500%,0 71%)'),x('La IA dice:',66,952,124,B),x('ese color,',64,1070,150,AM),x('mejor no.',62,1204,200,B))
    p(AM,x('ChatGPT',62,70,196,K),x('contra un',66,256,136,K),ob(AM,'pizza-chip',250,376,620,-14),x('maestro',62,1024,150,K),x('pizzero',58,1156,232,K))
    p(LA,x('¿Hacienda',60,70,178,K),x('la llamó por<br>su chatbot',66,250,150,K),ob(LA,'telefono-duda',180,548,710,3))
    p(CO,x('Le cobraron',66,74,142,K),x('3.284 $',60,196,272,K),ob(CO,'caja-tiburon',6,430,1060,0),box(196,1050,640,366,B,'clip-path:polygon(0 0,100% 0,97% 82%,86% 100%,70% 90%,52% 99%,34% 89%,17% 100%,3% 84%)'),x('Su tope:',282,1092,112,K),x('100 $',262,1188,214,K),img('caja-tiburon',6,430,1060,'clip-path:inset(0 0 39.5% 0)'))
    p(ME,ob(ME,'robot-espera',478,36,628,0),x('¿Contratar<br>una IA?',62,78,112,K),x('Todavía no.',58,1196,190,K))
    p(M,x('Restaurante',66,74,146,B),ob(M,'cascos-num',-74,226,1220,0),x('73%',0,524,352,B,'width:1072px;text-align:center'),x('de llamadas<br>resueltas por IA',66,1112,134,B))
    p(MA,ob(MA,'megafono-corcho',-40,-50,1160,-7),x('48 de 68',58,930,238,K),x('casos no<br>publican cifras',66,1152,132,K))
    p(MA,x('El teléfono',62,70,176,K),x('suena.',58,234,206,K),ob(MA,'torre-platos',330,350,800,0),x('Lleva<br>seis<br>platos.',62,800,122,K))
    p(CO,ob(CO,'robot-burro',250,40,830,0),x('6 IA.',60,74,216,K),x('Una fecha.',62,1046,150,K),x('Seis fallos.',58,1184,196,B))
    return ''.join(T)
C={'f':(fusion,['#F6F2E9']*4,W),'e':(imposibles,['#FF7357','#86E0C3','#FFD13B','#6725D8'],W),'d':(doble,['#FF8068','#82E2C4','#FFD447','#6725D8'],W),'a':(cartelera,['#ff4a2b','#00b8a0','#ffd21f','#6d28d9'],W),'b':(hilo,['#cbb8ff','#ff5b3a','#f1efe9','#ffc83d'],K),'c':(archivo,['#f2f2f4',K,'#6d28d9','#f2f2f4'],K)}
ic=lambda d,s=24,w=1.9:f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="#0f1419" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
REEL='<rect x="3" y="3" width="18" height="18" rx="5"/><path d="M3 8.5h18M8.5 3l3 5.5M14 3l3 5.5"/><path d="M10 12v5.5l5-2.75z"/>'
def pagina(k):
    fn,hc,_=C[k]; g=fn(); hl=[('Hostelería','campana'),('Salud','muela'),('Comercio','maniqui'),('Consejos','lapiz')] if k not in 'ef' else [('Hostelería','campana-cascos'),('Salud','fonendo-luna'),('Comercio','caja-tiburon'),('Consejos','robot-espera')]
    hc=['#F6F2E9']*4 if k in 'ef' else hc
    hs=''.join(f'<div class="hl"><span style="background:{c}"><img src="{A}m/{n}.png"{chr(32)+chr(115)+"tyle=filter:drop-shadow(2.5px_2.5px_0_#6725D8)".replace("_"," ").replace("=","=\"")+"\"" if k in "ef" else ""}></span>{x}</div>' for (x,n),c in zip(hl,hc))
    reels=''.join(f'<svg class="rl" style="left:{(i%3)*143.33+121}px;top:{(i//3)*191.1+8}px" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4">{REEL}</svg>' for i in range(12))
    return f'''<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:IS;font-weight:400 700;src:url({A}instrument-sans-latin.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:430px;background:#fff;font:400 14px/1.32 IS;color:#0f1419}}
header{{display:flex;align-items:center;justify-content:space-between;height:52px;padding:0 16px;font-weight:700;font-size:20px;letter-spacing:-.02em}}
.pf{{display:flex;align-items:center;gap:26px;padding:8px 16px 0}}.pf>img{{width:86px;height:86px;border-radius:50%;border:1px solid #dedee2}}.st3{{display:flex;gap:24px}}.st3 b{{display:block;font-size:17px}}
.bio{{padding:10px 16px 0}}.bio a{{color:#23408e;font-weight:600}}.bt{{display:flex;gap:6px;padding:14px 16px 0}}.bt b{{flex:1;height:34px;border-radius:9px;background:#eff0f2;display:grid;place-items:center;font-size:14px;font-weight:600}}
.hs{{display:flex;gap:18px;padding:16px 16px 4px;font-size:12px}}.hl{{text-align:center;width:70px}}.hl span{{display:grid;place-items:center;width:66px;height:66px;margin:0 auto 5px;border-radius:50%;box-shadow:0 0 0 2.5px #fff,0 0 0 3.5px #d5d6da}}.hl img{{width:auto;height:auto;max-width:42px;max-height:44px}}
nav{{display:flex;justify-content:space-around;height:44px;align-items:center;border-bottom:1px solid #e3e4e8;position:relative}}nav:after{{content:"";position:absolute;left:36px;width:72px;bottom:-1px;height:1.5px;background:#0f1419}}
.g{{position:relative;width:430px;height:764.4px;overflow:hidden}}.z{{position:absolute;left:0;top:0;width:3240px;height:5760px;transform:scale(.132716);transform-origin:0 0}}.rejilla{{display:grid;grid-template-columns:1072px 1072px 1072px;grid-auto-rows:1428px;gap:12px}}
.t{{position:relative;overflow:hidden;width:1072px;height:1428px}}.t>*,.t div>*,.fila>*,.mural>i{{position:absolute;display:block}}p{{font-weight:700;letter-spacing:-.048em;line-height:.9;white-space:nowrap}}
.st img{{filter:drop-shadow(9px 0 0 #fff) drop-shadow(-9px 0 0 #fff) drop-shadow(0 9px 0 #fff) drop-shadow(0 -9px 0 #fff)}}
.t .ti{{line-height:.94;font-weight:700;letter-spacing:-.035em;white-space:nowrap}}.t .ti span{{position:static}}.sombra{{height:46px;border-radius:50%;background:#101014;opacity:.16;filter:blur(18px)}}
.mural{{position:relative;width:3240px;height:5760px;overflow:hidden}}.fila{{position:relative;width:3240px;height:1440px;overflow:hidden}}.encima{{position:absolute;inset:0}}.solo>i{{display:none}}.rl{{position:absolute;filter:drop-shadow(0 0 2px rgba(0,0,0,.55))}}
footer{{display:flex;justify-content:space-around;align-items:center;height:52px;border-top:1px solid #e3e4e8}}footer img{{width:26px;height:26px;border-radius:50%;border:1px solid #cfd0d5}}
</style><header><span>casosagentes</span><span style="display:flex;gap:20px">{ic('<rect x="3" y="3" width="18" height="18" rx="5"/><path d="M12 8v8M8 12h8"/>')}{ic('<path d="M4 7h16M4 12h16M4 17h16"/>')}</span></header>
<div class="pf"><img src="logo.png"><div class="st3"><span><b>28</b>publicaciones</span><span><b>3</b>seguidores</span><span><b>49</b>seguidos</span></div></div>
<div class="bio"><b>CasosAgentes | IA en negocios</b><br>🇪🇸 Casos reales de IA en negocios españoles<br>🔎 Herramientas, resultados y fuentes<br>👇 Ideas para tu negocio<br><a>casosagentes.es</a></div>
<div class="bt"><b>Editar perfil</b><b>Compartir perfil</b></div><div class="hs">{hs}</div>
<nav>{ic('<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M9 3v18M15 3v18M3 9h18M3 15h18"/>')}{ic(REEL)}{ic('<rect x="4" y="4" width="16" height="16" rx="3"/><circle cx="12" cy="11" r="2.6"/><path d="M7.5 18c.8-2.4 2.4-3.4 4.5-3.4s3.700 1 4.500 3.400"/>')}</nav>
<div class="g"><div class="z {"" if k=="b" else "rejilla"}">{g}</div>{reels}</div>
<footer>{ic('<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>')}{ic('<circle cx="11" cy="11" r="7"/><path d="M16.500 16.500L21 21"/>')}{ic(REEL)}{ic('<path d="M21 4L3 10l7 3 3 7z"/>')}<img src="logo.png"></footer>'''
for k in C: open(f'{k}.html','w').write(pagina(k))
