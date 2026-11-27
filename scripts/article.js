(()=>{
  const dialog=document.getElementById('figure-dialog');
  const content=document.getElementById('dialog-content');
  const title=document.getElementById('dialog-title');
  const zoom=document.getElementById('zoom-level');
  let svg=null, trigger=null;
  function resize(){
    if(!svg)return;
    const vb=svg.viewBox.baseVal;
    const width=zoom.value==='fit'?Math.min(vb.width,document.getElementById('dialog-viewport').clientWidth-44):vb.width*Number(zoom.value);
    svg.style.width=Math.max(280,width)+'px';svg.style.height='auto';
  }
  document.querySelectorAll('[data-figure]').forEach(button=>button.addEventListener('click',()=>{
    trigger=button;
    const figure=document.getElementById(button.dataset.figure);
    svg=figure.querySelector('svg').cloneNode(true);
    const map=new Map();
    svg.querySelectorAll('[id]').forEach(el=>{const old=el.id;const fresh='zoom-'+old;map.set(old,fresh);el.id=fresh;});
    [svg,...svg.querySelectorAll('*')].forEach(el=>[...el.attributes].forEach(attr=>{
      let value=attr.value;
      value=value.replace(/url\(#([^)]+)\)/g,(m,id)=>map.has(id)?'url(#'+map.get(id)+')':m);
      if((attr.name==='href'||attr.name==='xlink:href')&&value.startsWith('#')&&map.has(value.slice(1)))value='#'+map.get(value.slice(1));
      if(attr.name==='aria-labelledby')value=value.split(' ').map(id=>map.get(id)||id).join(' ');
      if(value!==attr.value)el.setAttribute(attr.name,value);
    }));
    content.replaceChildren(svg);title.textContent=figure.querySelector('figcaption span').textContent;
    zoom.value='fit';dialog.showModal();document.body.classList.add('dialog-open');resize();
  }));
  zoom.addEventListener('change',resize);
  document.getElementById('dialog-close').addEventListener('click',()=>dialog.close());
  dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close();});
  dialog.addEventListener('close',()=>{document.body.classList.remove('dialog-open');content.replaceChildren();svg=null;if(trigger)trigger.focus();});
  window.addEventListener('resize',resize);
})();
