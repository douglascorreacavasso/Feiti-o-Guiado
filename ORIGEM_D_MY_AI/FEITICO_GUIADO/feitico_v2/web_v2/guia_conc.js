/* GUIA DE CONCENTRAÇÃO do Feitiço Guiado (Claude, 06/12/2026) — pedido do doug:
   • a mandala ocupa a tela (tela cheia no computador; no celular, quase a tela inteira) para a pessoa focar e olhar;
   • o guia FAZ o que a instrução manda: «diga três vezes» vira a frase dita três vezes, devagar, uma por vez;
   • PAUSAR e CONTINUAR do mesmo ponto (parar não volta ao início), marca visual de onde parou, e RECOMEÇAR desde o começo só quando a pessoa pede;
   • cores suaves, nada piscando. A velocidade da leitura é a do botão ×1 (peça comum LEITOR_VOZ). */
(function(){
  'use strict';
  const $=id=>document.getElementById(id);
  const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const css=document.createElement('style');
  css.textContent=`
#gd{position:fixed;inset:0;z-index:9400;display:none;flex-direction:column;align-items:center;gap:8px;padding:10px 12px 12px;background:radial-gradient(circle at 50% 38%,#2a2448 0%,#141325 72%);color:#ece4d2;overflow:hidden}
#gd.on{display:flex}
#gd .topoG{display:flex;width:100%;align-items:center;gap:10px;justify-content:space-between;font-size:14px;color:#b7b0c9}
#gd .topoG b{color:#f0dfb6;font-family:"Cormorant Garamond",Georgia,serif;font-size:22px;font-weight:500}
#gd .palcoG{flex:1;min-height:0;width:100%;display:flex;align-items:center;justify-content:center;gap:28px}
#gd .mandG{flex:none;display:flex;align-items:center;justify-content:center;cursor:zoom-in}
#gd .mandG img{width:min(68vh,92vw);height:min(68vh,92vw);border-radius:50%;object-fit:cover;box-shadow:0 0 0 1px rgba(255,255,255,.15),0 16px 60px rgba(0,0,0,.6);animation:girarG 200s linear infinite}
@keyframes girarG{to{transform:rotate(360deg)}}
body.sem-movimento #gd .mandG img{animation:none}
#gd .textoG{flex:1;min-width:0;max-width:640px;text-align:center}
#gd .rotG{color:#e2c98f;font-size:15px;letter-spacing:.06em;text-transform:uppercase;min-height:20px}
#gd .falaG{font-family:"Cormorant Garamond",Georgia,serif;font-size:clamp(22px,3.4vh,34px);line-height:1.35;color:#f6ecd2;margin:8px 0;text-shadow:0 0 18px rgba(226,201,143,.4);min-height:3.2em;transition:opacity .6s}
#gd .vezG{color:#b9a7e6;font-size:15px;min-height:20px}
#gd .etapasG{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin:6px 0}
#gd .etapasG i{font-style:normal;min-width:30px;height:30px;padding:0 6px;border-radius:15px;display:flex;align-items:center;justify-content:center;font-size:13px;background:rgba(255,255,255,.08);border:1px solid transparent;cursor:pointer}
#gd .etapasG i.feita{background:rgba(159,203,173,.3);color:#d7efe0}
#gd .etapasG i.atual{border-color:#e2c98f;background:rgba(226,201,143,.22);color:#f6ecd2}
#gd .etapasG i.parou{border-color:#b9a7e6;background:rgba(185,167,230,.3)}
#gd .parouG{display:none;color:#c9bbf0;font-size:15px;margin-top:4px}
#gd.pausado .parouG{display:block}
#gd .ctlG{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;align-items:center;padding-bottom:6px}
#gd .ctlG button{font:inherit;font-size:16px;color:#ece4d2;background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.22);border-radius:12px;padding:10px 16px;min-height:46px;cursor:pointer}
#gd .ctlG button:hover{background:rgba(255,255,255,.18)}
#gd .ctlG button.pri{background:rgba(226,201,143,.25);border-color:#e2c98f;min-width:150px}
#gd .vozG{font-size:12.5px;color:#9d96b3;text-align:center;min-height:16px}
@media (max-width:900px) and (orientation:portrait){
  #gd{padding:8px 10px 62px;gap:4px}
  #gd .topoG{flex-wrap:wrap;gap:4px}#gd .topoG b{font-size:19px}
  #gd .vozG{order:3;width:100%;font-size:11px;line-height:1.25}
  #gd .palcoG{flex:1 1 auto;flex-direction:column;gap:4px;justify-content:flex-start}
  #gd .mandG img{width:min(94vw,44vh);height:min(94vw,44vh)}
  #gd .textoG{flex:none;width:100%}
  #gd .falaG{font-size:clamp(18px,2.7vh,24px);min-height:3.4em;margin:4px 0}
  #gd .etapasG i{height:26px;min-width:26px}
  #gd .ctlG{gap:6px}#gd .ctlG button{padding:8px 10px;min-height:42px;font-size:14px}#gd .ctlG button.pri{min-width:120px}
  #gd .topoG .btn{padding:6px 9px;font-size:13px}
}
@media (max-height:560px) and (orientation:landscape){
  #gd{padding:6px 10px 6px;gap:4px}
  #gd .topoG{font-size:12px}#gd .topoG b{font-size:17px}
  #gd .palcoG{gap:14px}
  #gd .mandG img{width:min(80vh,44vw);height:min(80vh,44vw)}
  #gd .falaG{font-size:clamp(17px,4.2vh,24px);min-height:2.6em;margin:2px 0}
  #gd .ctlG button{padding:6px 12px;min-height:38px;font-size:14px}
  #gd .ctlG{padding-left:130px}#gd .vozG{font-size:10.5px;line-height:1.2;max-width:46vw}
  #gd .etapasG i{height:24px;min-width:24px;font-size:11px}
}
#mandTela{position:fixed;inset:0;z-index:9390;display:none;align-items:center;justify-content:center;background:#0d0b19;cursor:zoom-out}
#mandTela.on{display:flex}
#mandTela img{width:min(96vh,96vw);height:min(96vh,96vw);border-radius:50%;object-fit:cover}
.mandBtn{position:absolute;right:6px;bottom:6px;background:rgba(20,19,37,.75);color:#f0dfb6;border:1px solid rgba(240,223,182,.4);border-radius:10px;padding:6px 10px;font-size:14px;cursor:pointer}
.mand{position:relative}
`;
  document.head.appendChild(css);

  const G={cat:null,et:[],i:0,j:0,estado:'parado',token:0,genero:'feminina',marcou:null,pa:null};
  const audio=new Audio();audio.preservesPitch=true;
  const vel=()=>(window.LeitorVoz?LeitorVoz.velocidade():1);
  const dorme=ms=>new Promise(z=>setTimeout(z,ms));

  /* ---- tela cheia: do guia (clique na mandala ou ⛶) e da mandala sozinha (botão ⛶ na página do livro) */
  function pedirTelaCheia(el){try{if(el.requestFullscreen)return el.requestFullscreen().catch(()=>{});if(el.webkitRequestFullscreen)el.webkitRequestFullscreen();}catch(e){}}
  function sairTelaCheia(){try{if(document.fullscreenElement)document.exitFullscreen().catch(()=>{});}catch(e){}}
  function alternarTelaCheia(){if(document.fullscreenElement)sairTelaCheia();else pedirTelaCheia($('gd'));}
  function mandalaSozinha(src){
    let t=$('mandTela');if(!t){t=document.createElement('div');t.id='mandTela';t.innerHTML='<img alt="mandala em tela cheia">';document.body.appendChild(t);
      t.onclick=()=>{t.classList.remove('on');sairTelaCheia();};document.addEventListener('keydown',e=>{if(e.key==='Escape')t.classList.remove('on');});}
    t.querySelector('img').src=src;t.classList.add('on');pedirTelaCheia(t);
  }

  /* ---- voz: um clipe por fala (a voz do próprio programa; a Nova quando a placa estiver livre) */
  const clipes=new Map();
  function clipe(f){
    const k=(f.frase?'L|':'')+f.texto;
    if(!clipes.has(k))clipes.set(k,(async()=>{
      const r=await (await fetch('/api/v2/falar',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({texto:f.texto,genero:G.genero,lento:!!f.frase})})).json();
      if(r.erro)throw new Error(r.erro);
      let s=r;
      for(let n=0;n<720&&s.estado!=='pronta'&&G.cat!==null&&$('gd').classList.contains('on');n++){        // até ~1 h: a voz tratada está sendo feita em segundo plano
        $('gdVoz').textContent='Preparando a voz ('+(s.voz||'')+'): '+(s.na_fila||'?')+' trechos na fila. Esta parte fala assim que ficar pronta.';
        await dorme(5000);s=await (await fetch('/api/v2/falar/'+r.id)).json();
      }
      if(s.estado!=='pronta')throw new Error('a voz ainda não ficou pronta');
      return {url:'/api/v2/falar/'+r.id+'/audio?t='+(s.neural?'n':'w'),neural:!!s.neural,voz:s.voz};
    })().catch(e=>{clipes.delete(k);throw e;}));
    return clipes.get(k);
  }
  function seguintes(n){const out=[];let i=G.i,j=G.j+1;while(out.length<n&&i<G.et.length){const fs=G.et[i].falas;if(j>=fs.length){i++;j=0;continue;}out.push(fs[j]);j++;}return out;}

  function tocar(url,meu){
    return new Promise(res=>{
      const fim=ok=>{audio.removeEventListener('ended',a);audio.removeEventListener('error',b);res(ok);};
      const a=()=>fim(true),b=()=>fim(false);
      audio.addEventListener('ended',a);audio.addEventListener('error',b);
      audio.src=url;audio.playbackRate=vel();audio.play().catch(()=>{if(G.estado!=='tocando')return;b();});
      G.cancela=()=>{audio.removeEventListener('ended',a);audio.removeEventListener('error',b);res(false);};
    });
  }
  async function espera(seg,meu){        // só conta enquanto está tocando; pausar congela a espera no ponto exato
    let resta=seg*1000/vel();
    while(resta>0){if(G.token!==meu)return false;if(G.estado==='tocando')resta-=100;await dorme(100);}
    return G.token===meu;
  }

  /* ---- tela */
  function desenhar(){
    const e=G.et[G.i];if(!e)return;
    $('gdRot').textContent=e.rotulo+(G.estado==='fim'?'':'');
    const f=e.falas[G.j]||e.falas[0];
    $('gdFala').textContent=f?f.texto:'';
    const reps=e.falas.filter(x=>x.frase).length;
    $('gdVez').textContent=reps>1&&f&&f.frase?('vez '+(e.falas.slice(0,G.j+1).filter(x=>x.frase).length)+' de '+reps+' — devagar'):'';
    $('gdEtapas').innerHTML=G.et.map((x,k)=>`<i class="${k<G.i?'feita':''} ${k===G.i?'atual':''} ${G.estado==='pausado'&&k===G.i?'parou':''}" data-k="${k}" data-dica="${esc(x.rotulo)}">${k<G.i?'✓':(k+1)}</i>`).join('');
    $('gdEtapas').querySelectorAll('i').forEach(i=>i.onclick=()=>irPara(+i.dataset.k));
    $('gd').classList.toggle('pausado',G.estado==='pausado');
    $('gdParou').textContent='⏸ Parou aqui: '+e.rotulo+(reps>1?(' · vez '+(e.falas.slice(0,G.j+1).filter(x=>x.frase).length)+' de '+reps):'')+'. Aperte Continuar para seguir do mesmo ponto.';
    const pp=$('gdPlay');pp.textContent=G.estado==='tocando'?'⏸ Pausar':(G.estado==='pausado'?'▶ Continuar':(G.estado==='fim'?'▶ Ouvir de novo':'▶ Começar'));
  }

  async function rodar(){
    const meu=++G.token;G.estado='tocando';desenhar();
    try{
      for(;G.i<G.et.length;G.i++,G.j=0){
        const fs=G.et[G.i].falas;
        for(;G.j<fs.length;G.j++){
          if(G.token!==meu)return;
          const f=fs[G.j];desenhar();
          seguintes(2).forEach(x=>clipe(x).catch(()=>{}));
          let c;try{c=await clipe(f);}catch(e){$('gdVoz').textContent='Não consegui preparar a voz: '+e.message;G.estado='pausado';desenhar();return;}
          while(G.estado==='pausado'&&G.token===meu)await dorme(120);
          if(G.token!==meu)return;
          $('gdVoz').textContent='Voz: '+(c.voz||'voz ajustada do HIPNO·LAB');
          const ok=await tocar(c.url,meu);
          if(G.token!==meu)return;
          if(!(await espera(f.pausa_depois??2.5,meu)))return;
        }
        if(window.Aula)Aula.missao('ouviu');
      }
      G.i=G.et.length-1;G.j=0;G.estado='fim';desenhar();$('gdFala').textContent='Pronto. Respire fundo e abra os olhos quando quiser.';$('gdRot').textContent='Fim';
    }catch(e){/* nada */}
  }
  function pausar(){if(G.estado!=='tocando')return;G.estado='pausado';audio.pause();desenhar();}
  function continuar(){
    if(G.estado==='fim'){G.i=0;G.j=0;return rodar();}
    if(G.estado==='parado'){return rodar();}
    if(G.estado!=='pausado')return;
    G.estado='tocando';desenhar();
    if(audio.src&&!audio.ended&&audio.currentTime>0)audio.play().catch(()=>{});     // volta do mesmo ponto da frase
  }
  function recomecar(){G.token++;try{audio.pause();}catch(e){}if(G.cancela)G.cancela();G.i=0;G.j=0;rodar();}
  function irPara(k){if(k<0||k>=G.et.length)return;G.token++;try{audio.pause();}catch(e){}if(G.cancela)G.cancela();G.i=k;G.j=0;rodar();}
  function fechar(){G.token++;G.estado='parado';try{audio.pause();}catch(e){}if(G.cancela)G.cancela();$('gd').classList.remove('on');sairTelaCheia();}

  function montar(){
    if($('gd'))return;
    if(window.LeitorVoz)LeitorVoz.aoMudar(v=>{audio.playbackRate=v;});
    const d=document.createElement('div');d.id='gd';
    d.innerHTML=`<div class="topoG"><b id="gdTit"></b><span id="gdVoz" class="vozG"></span><span><button class="btn" id="gdTC" data-dica="Tela cheia (também clicando na mandala)">⛶ Tela cheia</button> <button class="btn" id="gdX" data-dica="Sair do guia">✕ Sair</button></span></div>
     <div class="palcoG"><div class="mandG" id="gdMand" data-dica="Clique para ampliar para a tela cheia"><img id="gdImg" alt="mandala"></div>
      <div class="textoG"><div class="rotG" id="gdRot"></div><div class="falaG" id="gdFala"></div><div class="vezG" id="gdVez"></div><div class="etapasG" id="gdEtapas"></div><div class="parouG" id="gdParou"></div></div></div>
     <div class="ctlG"><button id="gdAnt" data-dica="Voltar para a etapa anterior">⏮ Anterior</button><button class="pri" id="gdPlay"></button><button id="gdProx" data-dica="Pular para a próxima etapa">Próxima ⏭</button>
      <button id="gdRec" data-dica="Voltar ao começo e ouvir tudo de novo">⟲ Recomeçar do início</button></div>`;
    document.body.appendChild(d);
    $('gdX').onclick=fechar;$('gdTC').onclick=alternarTelaCheia;$('gdMand').onclick=alternarTelaCheia;
    $('gdPlay').onclick=()=>{if(G.estado==='tocando')pausar();else continuar();};
    $('gdRec').onclick=recomecar;$('gdAnt').onclick=()=>irPara(G.i-1);$('gdProx').onclick=()=>irPara(G.i+1);
    document.addEventListener('keydown',e=>{if(!$('gd').classList.contains('on'))return;
      if(e.key===' '||e.key==='k'){e.preventDefault();$('gdPlay').click();}else if(e.key==='ArrowRight')$('gdProx').click();else if(e.key==='ArrowLeft')$('gdAnt').click();
      else if(e.key==='Escape'&&!document.fullscreenElement)fechar();});
    document.addEventListener('visibilitychange',()=>{});
  }

  async function abrir(cat,genero,estilo,paleta){
    montar();G.cat=cat;G.genero=genero||'feminina';
    const g=await (await fetch('/api/v2/guia/'+encodeURIComponent(cat))).json();
    G.et=g.etapas;G.i=0;G.j=0;G.estado='parado';G.token++;
    $('gdTit').textContent=g.rotulo;
    const est=[estilo||g.estilo,paleta||g.paleta];
    $('gdImg').src='/api/v2/mandala?estilo='+encodeURIComponent(est[0])+'&paleta='+encodeURIComponent(est[1])+'&tam=1000';
    $('gd').classList.add('on');
    if(window.LeitorVoz)LeitorVoz.parar();
    desenhar();
    pedirTelaCheia($('gd'));      // no computador abre em tela cheia; no celular o navegador pode recusar e a mandala já ocupa quase tudo
    continuar();
  }
  window.GuiaConc={abrir,pausar,continuar,recomecar,fechar,mandalaSozinha,estado:()=>({...G,et:G.et.length})};
})();
