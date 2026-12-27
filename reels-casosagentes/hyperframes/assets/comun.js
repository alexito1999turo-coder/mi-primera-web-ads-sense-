// Piezas comunes a todos los carteles: mismo ajuste de texto y mismos objetos en todos los reels.
window.CA={
  // agranda o encoge una línea para que ocupe como mucho `ancho` px
  ajusta(el,max,ancho=880){el.style.fontSize=max+"px";const w=el.scrollWidth;if(w>ancho)el.style.fontSize=Math.floor(max*ancho/w)+"px"},
  // recortes: ancho en px y desplazamiento respecto al centro del disco
  objetos:{telefono:{w:900,x:-460,y:-455},reloj:{w:640,x:-320,y:-470},ordenador:{w:900,x:-450,y:-380},libreta:{w:980,x:-490,y:-330},mesa:{w:920,x:-460,y:-320},camara:{w:860,x:-430,y:-270}},
  pon(cont,nombre){const o=CA.objetos[nombre];cont.innerHTML=`<img src="assets/${nombre}.png" alt="" style="width:${o.w}px;left:${o.x}px;top:${o.y}px">`+(nombre==="reloj"?CA.esfera(o):"")},
  esfera(o){const cx=o.x+o.w*.488,cy=o.y+o.w*.777,r=o.w*.4;let m="";for(let i=0;i<12;i++)m+=`<rect x="-5" y="${-r*.93}" width="10" height="${i%3?22:44}" rx="4" fill="#101014" transform="rotate(${i*30})"/>`;
    return `<svg style="position:absolute;left:${cx-r}px;top:${cy-r}px" width="${2*r}" height="${2*r}" viewBox="${-r} ${-r} ${2*r} ${2*r}">${m}<g class="hora"><rect x="-11" y="${-r*.55}" width="22" height="${r*.62}" rx="11" fill="#101014"/></g><g class="minuto"><rect x="-7" y="${-r*.84}" width="14" height="${r*.94}" rx="7" fill="#6d28d9"/></g><circle r="19" fill="#6d28d9"/></svg>`}
};
