// LEITOR DE VOZ · peça COMUM dos programas do doug (Claude, 06/12/2026) — infraestrutura; nada aqui é aprendizado do Nerael.
// Pedido do doug (06/12): quando o tutorial / modo manual / aula está ligado, o PRÓPRIO programa lê o texto em voz alta com uma voz FEMININA
// (a de melhor nota), sem executor e sem modelo externo; e em algum lugar da tela fica sempre um botão "×1" que, a cada clique, muda
// ×1 → ×1,5 → ×2 → ×2,5 → ×1.
//
// Como funciona (honesto):
//   1) Se o programa tiver uma voz embutida no servidor (ex.: Feitiço: /api/v2/falar = voz do Windows na hora, melhorada para a Nova do HIPNO·LAB
//      quando a placa de vídeo estiver livre), ele entrega isso em `fonteAudio`. O leitor toca o áudio e aplica a velocidade.
//   2) A voz do aparelho (speechSynthesis) NÃO é usada por padrão (o doug reprovou voz robótica, 06/12). Só entra com vozDoAparelho:true no iniciar().
//      Sem clipe pronto, o leitor fica em silêncio e o programa mostra o texto (e põe o clipe na fila da peça comum VOZ_PRONTA).
//
// Uso no programa (3 passos):
//   <script src="/static/leitor_voz.js"></script>
//   LeitorVoz.iniciar({ nome: 'meu_programa', fonteAudio: async (texto, genero) => ({ url, rotulo }) /* opcional */ });
//   LeitorVoz.ler('Texto…');   LeitorVoz.lerLista(['1. …', '2. …']);   LeitorVoz.parar();
// Quando o tutorial mostrar um passo:  LeitorVoz.ler(passo.titulo + '. ' + passo.texto, { proximos: [textoDoPassoSeguinte] })
//
// Regras visuais (conforto do doug): cores suaves, nada pisca. O botão fica fixo no canto de baixo à esquerda.
'use strict';
(() => {
  if (window.LeitorVoz) return;
  const VEL = [1, 1.5, 2, 2.5];
  const rotulo = v => '×' + String(v).replace('.', ',');
  const ls = {
    get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* sem armazenamento */ } },
  };
  let cfg = { nome: 'programa', fonteAudio: null, genero: 'feminina', posicao: 'baixo-esquerda', botoesExtras: true, vozDoAparelho: false };
  let vel = 1, ligado = true, token = 0, tocando = false;
  const audio = new Audio();
  audio.preservesPitch = true;
  const ouvintes = [];
  const chave = k => 'leitor_voz_' + cfg.nome + '_' + k;

  // ---------------------------------------------------------------- texto
  function limpar(t) {
    return String(t == null ? '' : t)
      .replace(/<[^>]+>/g, ' ')
      .replace(/\[\s*pausa[^\]]*\]/gi, ' ')
      .replace(/&nbsp;/g, ' ').replace(/&amp;/g, ' e ').replace(/&lt;|&gt;/g, ' ')
      .replace(/[«»{}#*_`>|]/g, ' ')
      .replace(/\bF1\b/g, 'F um')
      .replace(/×\s*(\d)[,.](\d)/g, 'vezes $1 vírgula $2').replace(/×\s*(\d)/g, 'vezes $1')
      .replace(/\s+/g, ' ').trim();
  }
  // quebra em frases (≤ max letras) para a voz começar logo e dar para pré-carregar a próxima
  function dividir(texto, max) {
    max = max || 300;
    const t = limpar(texto); if (!t) return [];
    const frases = t.match(/[^.!?…:;]+[.!?…:;]*\s*/g) || [t];
    const saida = []; let atual = '';
    frases.forEach(f => {
      if ((atual + f).length > max && atual) { saida.push(atual.trim()); atual = ''; }
      if (f.length > max) { f.split(/,\s*/).forEach(p => { if ((atual + p).length > max && atual) { saida.push(atual.trim()); atual = ''; } atual += p + ', '; }); }
      else atual += f;
    });
    if (atual.trim()) saida.push(atual.trim().replace(/,\s*$/, '.'));
    return saida;
  }

  // ---------------------------------------------------------------- voz do aparelho (reserva): melhor voz feminina em português
  const PREF = [/francisca/i, /vit[óo]ria/i, /maria/i, /luciana/i, /fernanda/i, /camila/i, /google.*portugu[eê]s.*brasil/i, /portugu[eê]s.*brasil/i, /heloisa|helo[íi]sa/i, /raquel|ines|inês/i];
  const MASC = /daniel|antonio|antônio|ricardo|felipe|jo[aã]o|male\b|masc/i;
  function escolherVoz(vozes, genero) {
    const lista = (vozes || []).slice();
    const pt = lista.filter(v => /^pt[-_]br/i.test(v.lang || ''));
    const porLing = pt.length ? pt : lista.filter(v => /^pt/i.test(v.lang || ''));
    if (!porLing.length) return null;
    const querMasc = genero === 'masculina';
    const sexo = porLing.filter(v => querMasc ? MASC.test(v.name) : !MASC.test(v.name));
    const base = sexo.length ? sexo : porLing;
    if (!querMasc) for (const re of PREF) { const v = base.find(x => re.test(x.name)); if (v) return v; }
    return base.find(v => /natural|online/i.test(v.name)) || base[0];
  }

  // ---------------------------------------------------------------- toque
  function tocarUrl(url, meu) {        // devolve true se tocou até o fim, false se o áudio falhou (aí entra a voz do aparelho)
    return new Promise(res => {
      const fim = ok => { audio.removeEventListener('ended', fimOk); audio.removeEventListener('error', fimErro); audio.removeEventListener('pause', pausa); res(ok); };
      const fimOk = () => fim(true), fimErro = () => fim(false);
      const pausa = () => { if (token !== meu) fim(true); };
      audio.addEventListener('ended', fimOk); audio.addEventListener('error', fimErro); audio.addEventListener('pause', pausa);
      audio.src = url; audio.playbackRate = vel;
      audio.play().catch(fimErro);
    });
  }
  function tocarNavegador(texto, meu, genero) {
    return new Promise(res => {
      const ss = window.speechSynthesis;
      if (!ss || typeof SpeechSynthesisUtterance === 'undefined') return res();
      const u = new SpeechSynthesisUtterance(texto);
      const v = escolherVoz(ss.getVoices(), genero);
      if (v) { u.voice = v; u.lang = v.lang; } else u.lang = 'pt-BR';
      u.rate = Math.min(vel, 2.2); u.pitch = 1;
      u.onend = u.onerror = () => res();
      ss.cancel(); ss.speak(u);
      const vigia = setInterval(() => { if (token !== meu) { clearInterval(vigia); try { ss.cancel(); } catch (e) { /* nada */ } res(); } }, 150);
      u.onend = u.onerror = () => { clearInterval(vigia); res(); };
    });
  }
  const cacheUrl = new Map();
  function pedir(texto, genero) {
    const k = genero + '|' + texto;
    if (!cfg.fonteAudio) return Promise.resolve(null);
    if (!cacheUrl.has(k)) cacheUrl.set(k, Promise.resolve().then(() => cfg.fonteAudio(texto, genero)).catch(() => null));
    return cacheUrl.get(k);
  }
  function aviso(txt) { try { if (window.Guia && Guia.aviso) Guia.aviso(txt); } catch (e) { /* nada */ } }
  function atualizarCaixa() {
    const c = document.getElementById('lvCaixa'); if (!c) return;
    c.querySelector('#lvVel').textContent = rotulo(vel);
    c.querySelector('#lvVel').setAttribute('data-dica', 'Velocidade da leitura em voz alta: clique para mudar (×1, ×1,5, ×2, ×2,5 e volta ao ×1). Agora: ' + rotulo(vel));
    const lig = c.querySelector('#lvLig'); lig.textContent = ligado ? '🔊' : '🔇';
    lig.setAttribute('data-dica', ligado ? 'A leitura em voz alta está ligada. Clique para desligar.' : 'A leitura em voz alta está desligada. Clique para ligar.');
    c.classList.toggle('lendo', tocando);
    c.querySelector('#lvPara').style.display = tocando ? '' : 'none';
  }
  function avisarOuvintes() { ouvintes.forEach(f => { try { f(vel, ligado); } catch (e) { /* nada */ } }); atualizarCaixa(); }

  // ---------------------------------------------------------------- API
  async function lerPartes(partes, opc) {
    opc = opc || {};
    if (!ligado && !opc.forcar) return;
    const meu = ++token;
    try { audio.pause(); } catch (e) { /* nada */ }
    try { window.speechSynthesis && speechSynthesis.cancel(); } catch (e) { /* nada */ }
    const genero = opc.genero || cfg.genero;
    const todas = [];
    partes.forEach(p => dividir(p, opc.max).forEach(f => todas.push(f)));
    if (!todas.length) return;
    tocando = true; avisarOuvintes();
    (opc.proximos || []).slice(0, 2).forEach(p => dividir(p, opc.max).slice(0, 1).forEach(f => pedir(f, genero)));       // pré-carrega o início do próximo passo
    for (let i = 0; i < todas.length; i++) {
      if (token !== meu) return;
      if (todas[i + 1]) pedir(todas[i + 1], genero);
      const r = await pedir(todas[i], genero);
      if (token !== meu) return;
      let tocou = false;
      if (r && r.url) tocou = await tocarUrl(r.url, meu);
      if (!tocou && token === meu && cfg.vozDoAparelho) await tocarNavegador(todas[i], meu, genero);      // 06/12: a voz do aparelho (robótica) só entra se o programa pedir; o padrão é ficar em silêncio até o clipe da voz tratada existir
    }
    if (token === meu) { tocando = false; avisarOuvintes(); }
  }
  const LeitorVoz = {
    VEL, limpar, dividir, escolherVoz,
    iniciar(c) {
      cfg = Object.assign(cfg, c || {});
      vel = parseFloat(ls.get(chave('vel'), '1')); if (VEL.indexOf(vel) < 0) vel = 1;
      ligado = ls.get(chave('ligado'), '1') !== '0';
      montarCaixa(); avisarOuvintes();
      return LeitorVoz;
    },
    ler(texto, opc) { return lerPartes([texto], opc); },
    lerLista(lista, opc) { return lerPartes(lista, opc); },
    lerElemento(el, opc) { return el ? lerPartes([el.innerText || el.textContent || ''], opc) : Promise.resolve(); },
    parar() { token++; tocando = false; try { audio.pause(); } catch (e) { /* nada */ } try { window.speechSynthesis && speechSynthesis.cancel(); } catch (e) { /* nada */ } avisarOuvintes(); },
    velocidade() { return vel; },
    definirVelocidade(v) { if (VEL.indexOf(v) < 0) return; vel = v; ls.set(chave('vel'), String(v)); audio.playbackRate = v; avisarOuvintes(); },
    ciclar() { const i = VEL.indexOf(vel); LeitorVoz.definirVelocidade(VEL[(i + 1) % VEL.length]); return vel; },
    rotuloVelocidade() { return rotulo(vel); },
    ativo() { return ligado; },
    ligar(b) { ligado = !!b; ls.set(chave('ligado'), ligado ? '1' : '0'); if (!ligado) LeitorVoz.parar(); avisarOuvintes(); },
    tocando() { return tocando; },
    genero(g) { if (g) cfg.genero = g; return cfg.genero; },
    aoMudar(f) { ouvintes.push(f); },
    audio,
  };
  window.LeitorVoz = LeitorVoz;

  // ---------------------------------------------------------------- caixinha sempre visível: 🔊  ×1  ■  📖
  function montarCaixa() {
    if (document.getElementById('lvCaixa')) return;
    const st = document.createElement('style');
    st.textContent = '#lvCaixa{position:fixed;left:14px;bottom:14px;z-index:9950;display:flex;gap:4px;align-items:center;padding:5px 7px;border-radius:999px;background:rgba(42,33,24,.92);color:#f0e6d2;border:1px solid rgba(201,162,75,.45);box-shadow:0 4px 16px rgba(0,0,0,.45);font:14px/1 "Segoe UI",system-ui,sans-serif}' +
      '#lvCaixa button{font:inherit;color:inherit;background:rgba(240,230,210,.08);border:1px solid rgba(240,230,210,.2);border-radius:999px;padding:6px 10px;cursor:pointer;min-width:34px}' +
      '#lvCaixa button:hover{background:rgba(240,230,210,.18)}#lvCaixa #lvVel{font-weight:600;min-width:46px;color:#e8d29a}#lvCaixa.lendo{border-color:#e8d29a}' +
      '@media (max-width:900px){#lvCaixa{left:8px;bottom:8px;padding:4px 5px}#lvCaixa button{padding:7px 9px}}';
    document.head.appendChild(st);
    const c = document.createElement('div'); c.id = 'lvCaixa'; c.setAttribute('role', 'group'); c.setAttribute('aria-label', 'Leitura em voz alta');
    c.innerHTML = '<button id="lvLig" type="button"></button><button id="lvVel" type="button"></button><button id="lvPara" type="button" style="display:none" data-dica="Parar a leitura">■</button>' +
      (cfg.botoesExtras ? '<button id="lvTela" type="button" data-dica="Ler em voz alta o texto desta tela">📖</button>' : '');
    document.body.appendChild(c);
    c.querySelector('#lvLig').onclick = () => LeitorVoz.ligar(!ligado);
    c.querySelector('#lvVel').onclick = () => LeitorVoz.ciclar();
    c.querySelector('#lvPara').onclick = () => LeitorVoz.parar();
    const t = c.querySelector('#lvTela');
    if (t) t.onclick = () => { const el = document.querySelector('[data-leitura]') || document.querySelector('main') || document.body; LeitorVoz.ler(el.innerText, { forcar: true }); };
  }
})();
