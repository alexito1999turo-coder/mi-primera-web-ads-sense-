"""Portadas de los reels en el estilo aprobado (propuesta 6: palabra y objeto, una sola cosa).
Uso: python3 feed/portadas.py   →  publicar/<id>-portada.jpg, 1080x1920.
El diseño vive en la franja central 3:4 (y 246-1674), que es lo que se ve en la cuadrícula; arriba y abajo sigue el fondo."""
import re, subprocess
from pathlib import Path
import propuestas as P
AQUI = Path(__file__).resolve().parent; PUB = AQUI.parent / "publicar"
ORDEN = {"tu-color": 5, "duelo-pizza": 6, "hacienda-llama": 7, "factura-sombra": 8, "proposito": 9, "nochevieja": 10, "quien-firma": 11, "seis-platos": 12, "verifactu": 13}
casillas = re.split(r'(?=<div class="t" )', P.fusion())[1:]
css = re.search(r"<style>.*?</style>", P.pagina("f"), re.S).group(0)
for i, k in ORDEN.items():
    c = casillas[k]; fondo = re.search(r"background:(#\w+)", c).group(1)
    (AQUI / f"_{i}.html").write_text(f'<!doctype html><meta charset=utf-8>{css}<style>body{{width:1080px;height:1920px;overflow:hidden;background:{fondo}}}.t{{position:absolute;left:4px;top:246px;overflow:visible!important}}</style>{c}')
(AQUI / "_p.cjs").write_text("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const k of process.argv.slice(2)){const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('requestfailed',r=>console.log('FALTA',r.url()));await p.goto('file://'+__dirname+'/_'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({path:__dirname+'/../publicar/'+k+'-portada.jpg',type:'jpeg',quality:92});await p.close()}await b.close()})()""")
subprocess.run(["node", str(AQUI / "_p.cjs"), *ORDEN], check=True)
for f in AQUI.glob("_*"):
    if f.is_file(): f.unlink()
