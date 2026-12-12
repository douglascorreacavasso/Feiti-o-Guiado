/* Barra de navegação comum e modo instrução (F1) das telas do Feitiço Guiado V2 (Claude, 01/12/2026) */
(function(){
  const L=[['/','Início'],['/montar','Montar'],['/revisar','Revisar e gerar'],['/praticar','Praticar'],['/diario','Diário'],['/aprendizado','Aprendizado'],
           ['/vozes','Vozes'],['/categorias','Categorias'],['/outra-pessoa','Outra pessoa'],['/configuracoes','Configurações']];
  const p=location.pathname==='/index.html'?'/':location.pathname;
  const n=document.createElement('nav');n.className='topo';
  n.innerHTML='<span class="marca">Feitiço Guiado</span>'+L.map(([h,t])=>`<a href="${h}" class="${h===p?'ativa':''}">${t}</a>`).join('')+
   '<span class="esp"></span><a href="#" id="f1" title="Mostrar ou esconder a ajuda desta tela (F1)">Ajuda (F1)</a><label><input type="checkbox" id="grande"> texto maior</label> <a href="/antigo" target="_blank" style="font-size:13px">Biblioteca (15/11)</a>';
  document.body.prepend(n);
  const g=document.getElementById('grande');
  const ap=()=>document.body.classList.toggle('grande',g.checked);
  g.checked=localStorage.getItem('feitico_grande')==='1';ap();
  g.onchange=()=>{localStorage.setItem('feitico_grande',g.checked?'1':'0');ap();};

  /* modo instrução: até 9 balões numerados sobre os elementos da tela; F1 liga e desliga em qualquer tela */
  const st=document.createElement('style');
  st.textContent='.bal{position:absolute;z-index:40;max-width:300px;background:#f2e2bd;color:#2a1f10;border-radius:10px;padding:8px 12px 8px 40px;font:14px/1.4 "Segoe UI",sans-serif;box-shadow:0 2px 10px #0008}'+
   '.bal b{position:absolute;left:8px;top:8px;width:24px;height:24px;border-radius:50%;background:#7a5a24;color:#fff;text-align:center;line-height:24px;font-size:13px}'+
   '#veuF1{position:fixed;inset:0;background:#0006;z-index:35}';
  document.head.appendChild(st);
  let aberto=false;
  function fechar(){document.querySelectorAll('.bal,#veuF1').forEach(e=>e.remove());aberto=false;}
  function abrir(){
    const lista=(window.INSTRUCAO_TELA&&window.INSTRUCAO_TELA[p])||[];
    const v=document.createElement('div');v.id='veuF1';v.onclick=fechar;document.body.appendChild(v);
    const colocados=[];
    lista.slice(0,9).forEach(([sel,txt],i)=>{
      const el=document.querySelector(sel);if(!el)return;
      const r=el.getBoundingClientRect();
      const b=document.createElement('div');b.className='bal';b.innerHTML='<b>'+(i+1)+'</b>'+txt;
      let top=window.scrollY+Math.max(8,r.top+6),left=Math.max(8,Math.min(window.innerWidth-320,r.left+10));
      b.style.left=left+'px';b.style.top=top+'px';b.onclick=fechar;document.body.appendChild(b);
      for(let k=0;k<40;k++){const q=b.getBoundingClientRect();let bate=false;
        colocados.forEach(o=>{if(!(q.right<o.left||q.left>o.right||q.bottom<o.top||q.top>o.bottom))bate=true;});
        if(!bate)break;top+=q.height+6;b.style.top=top+'px';}
      colocados.push(b.getBoundingClientRect());
    });
    aberto=true;
  }
  function alternar(){aberto?fechar():abrir();}
  document.getElementById('f1').onclick=e=>{e.preventDefault();alternar();};
  document.addEventListener('keydown',e=>{if(e.key==='F1'){e.preventDefault();alternar();}});
  const s=document.createElement('script');s.src='/static/instrucao.js';document.head.appendChild(s);
  if(new URLSearchParams(location.search).get('ajuda'))setTimeout(()=>{if(!aberto)abrir();},2500);   // para prints e demonstração
})();
