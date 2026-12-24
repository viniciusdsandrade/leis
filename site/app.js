/* Consulta ao acervo de legislação: navegação, busca e leitura, sem servidor.
 *
 * Os dados vêm de scripts/catalogo_site.py: dados/atual.json aponta a versão publicada e
 * dados/<versão>/ traz estado.json, arvore.json, p/<pasta>.json.gz (normas de cada pasta) e o índice
 * de busca, b/<prefixo>.json.gz e t/<termo>.json.gz. O texto de cada norma é lido do
 * raw.githubusercontent.com, no commit do catálogo, e renderizado com o markdown-it (vendor/).
 *
 * Rotas, no hash: #/ · #/p/<pasta>[?filtro=…&ordem=…] · #/d/<arquivo.md>[?art=N ou ?sec=<id>] ·
 * #/busca?q=…&em=<pasta>&ordem=…&de=<ano>&ate=<ano>&vigor=1&tipo=<classe>&pag=…
 * O buscador não lê o que vem depois do "#": as normas mais procuradas têm também página própria, em
 * /<caminho sem .md>#art-N, escrita por scripts/paginas_site.py. É dela o link que se copia daqui.
 *
 * Fica só no navegador (localStorage, chaves "leis:…"): o tema escolhido, as normas e as buscas
 * recentes, as notas de alteração ocultas e o atalho de teclado desligado.
 */
(function () {
  'use strict';

  var SEM_VIGOR = 1, INICIO_DO_TEXTO = 2, OCR = 4, PENDENTE = 8, TEM_PAGINA = 16, EM_MAIUSCULAS = 32;
  var VERSAO_TERMOS = 2;          // a de scripts/catalogo_site.py
  var POR_PAGINA = 30;            // resultados de busca por página
  var PASSO_LISTA = 100;          // normas exibidas por vez numa pasta
  var TEXTO_GRANDE = 1500000;     // acima disso o texto só é renderizado a pedido
  var MAX_EXPANSAO = 200;         // termos de um prefixo (termo*)
  var MAX_RECENTES = 8;           // normas e buscas lembradas no navegador
  var SUMARIO_ABERTO = 60;        // entradas do sumário visíveis antes de recolher os níveis de baixo
  var MIN_ARTIGOS = 8;            // a partir daí a norma ganha o campo "Ir para o art."
  var LONGO = 4000;               // caracteres a partir dos quais a norma ganha o "Procurar no texto" (TEXTO_LONGO, em paginas_site.py)
  var MIN_EXTENSO = 400;          // parágrafos a partir dos quais o texto é tratado como extenso
  var MAX_MEMORIA = 120;          // respostas JSON guardadas; passando disso, sai a usada há mais tempo
  // Num texto extenso o navegador pode calcular o leiaute só dos parágrafos perto da janela
  // (content-visibility: auto). Isso exige a ancoragem de rolagem, que segura o trecho em leitura
  // quando a altura estimada de um parágrafo acima dele é corrigida. O WebKit 27 declara a ancoragem
  // mas deixa passar parte das correções (o texto salta uma ou duas linhas ao rolar para cima), por
  // isso fica com o leiaute inteiro.
  var SOB_DEMANDA = !!(window.CSS && CSS.supports && CSS.supports('content-visibility', 'auto') &&
    CSS.supports('overflow-anchor', 'auto')) && navigator.vendor !== 'Apple Computer, Inc.';

  var app = document.getElementById('app');
  var campoTopo = document.getElementById('q-topo');
  var estado = null, arvore = null, base = '';
  var folhas = [], inicios = [];  // pastas com normas próprias, em ordem de id
  var porCaminho = new Map();     // caminho da pasta -> nó da árvore
  var memoria = new Map();        // url -> Promise do JSON
  var prontos = new Map();        // url -> JSON já lido, para montar a tela sem esperar
  var stop = new Set();
  var md = null;
  var rota = 0;                   // cada navegação ganha um número; respostas antigas são descartadas
  var ultimaBusca = null;         // resultado da última consulta, para refinar e paginar sem refazer
  var limpezas = [];              // o que desfazer ao sair da tela (ouvintes de rolagem, observadores)
  var telaAtual = null;           // {estado()} da tela em exibição: o que a volta do histórico repõe
  var contexto = null;            // pasta da tela em exibição: a busca do topo oferece buscar só nela
  var docAberto = null;           // norma em exibição: ir a outro artigo ou seção só rola a página

  // ---------------------------------------------------------------- utilidades

  function el(tag, props) {
    var e = document.createElement(tag);
    if (props) {
      Object.keys(props).forEach(function (k) {
        var v = props[k];
        if (v == null || v === false) return;
        if (k === 'class') e.className = v;
        else if (k.slice(0, 2) === 'on') e.addEventListener(k.slice(2), v);
        else e.setAttribute(k, v === true ? '' : v);
      });
    }
    for (var i = 2; i < arguments.length; i++) anexar(e, arguments[i]);
    return e;
  }

  function anexar(pai, filho) {
    if (filho == null || filho === false) return;
    if (Array.isArray(filho)) { filho.forEach(function (f) { anexar(pai, f); }); return; }
    pai.appendChild(typeof filho === 'object' ? filho : document.createTextNode(String(filho)));
  }

  // troca o conteúdo de alvo; aceita listas e ignora null (replaceChildren escreveria "null")
  function trocar(alvo) {
    alvo.textContent = '';
    for (var i = 1; i < arguments.length; i++) anexar(alvo, arguments[i]);
  }

  // Ícones de traço, 24 × 24. Sempre decorativos: o texto ao lado, ou o aria-label do botão, diz o que é.
  var ICONES = {
    lupa: '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/>',
    'seta-dir': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'seta-esq': '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    filtros: '<path d="M4 7.5h9M18 7.5h2M4 16.5h2M11 16.5h9"/><circle cx="15.5" cy="7.5" r="2.5"/><circle cx="8.5" cy="16.5" r="2.5"/>',
    compartilhar: '<path d="M12 15V4M8 7.5 12 3.5l4 4"/><path d="M8 11H6.5A1.5 1.5 0 0 0 5 12.5v6A1.5 1.5 0 0 0 6.5 20h11a1.5 1.5 0 0 0 1.5-1.5v-6a1.5 1.5 0 0 0-1.5-1.5H16"/>',
    mais: '<circle cx="5.5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="18.5" cy="12" r="1"/>',
    externo: '<path d="M14 5h5v5M19 5l-8 8"/><path d="M11 7H6.5A1.5 1.5 0 0 0 5 8.5v9A1.5 1.5 0 0 0 6.5 19h9a1.5 1.5 0 0 0 1.5-1.5V13"/>',
    link: '<path d="M10 14a4 4 0 0 0 5.7 0l3-3A4 4 0 0 0 13 5.3l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    citar: '<path d="M10 7H6.5A1.5 1.5 0 0 0 5 8.5V12h5V7zM10 12c0 2.6-1.2 4.2-3.5 5M19 7h-3.5A1.5 1.5 0 0 0 14 8.5V12h5V7zM19 12c0 2.6-1.2 4.2-3.5 5"/>',
    imprimir: '<path d="M7 9V4h10v5"/><path d="M7 17H5.5A1.5 1.5 0 0 1 4 15.5v-5A1.5 1.5 0 0 1 5.5 9h13a1.5 1.5 0 0 1 1.5 1.5v5a1.5 1.5 0 0 1-1.5 1.5H17"/><path d="M7 14h10v6H7z"/>',
    sumario: '<path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/>',
    fechar: '<path d="M6 6l12 12M18 6 6 18"/>',
    alerta: '<path d="M12 4 2.8 19.5h18.4z"/><path d="M12 10v4.5M12 17.2v.01"/>',
    info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v5.5M12 7.8v.01"/>',
    'sem-vigor': '<circle cx="12" cy="12" r="9"/><path d="m5.7 5.7 12.6 12.6"/>',
    ocr: '<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16M8 12h8"/>',
    incompleto: '<circle cx="12" cy="12" r="9"/><path d="M9.6 9.5a2.5 2.5 0 1 1 3.6 2.2c-.8.4-1.2 1-1.2 1.8M12 16.8v.01"/>',
    relogio: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    pasta: '<path d="M3 7.5A1.5 1.5 0 0 1 4.5 6H9l2 2h8.5A1.5 1.5 0 0 1 21 9.5v8a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 17.5z"/>',
    documento: '<path d="M14 3H7.5A1.5 1.5 0 0 0 6 4.5v15A1.5 1.5 0 0 0 7.5 21h9a1.5 1.5 0 0 0 1.5-1.5V7z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
    check: '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    chevron: '<path d="m9 6 6 6-6 6"/>',
    escudo: '<path d="M12 3 5 6v5.5c0 4.3 2.9 7.6 7 9.5 4.1-1.9 7-5.2 7-9.5V6z"/><path d="m9 12 2.2 2.2L15 10.5"/>',
    ramo: '<circle cx="6.5" cy="6" r="2"/><circle cx="6.5" cy="18" r="2"/><circle cx="17.5" cy="9" r="2"/><path d="M6.5 8v8M17.5 11c0 3-4 3.5-11 4"/>'
  };

  function icone(nome, classe) {
    var svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('viewBox', '0 0 24 24');
    svg.setAttribute('class', 'icone' + (classe ? ' ' + classe : ''));
    svg.setAttribute('aria-hidden', 'true');
    svg.setAttribute('focusable', 'false');
    svg.innerHTML = ICONES[nome];
    return svg;
  }

  // link que sai do site: abre em outra aba e avisa disso, para quem vê e para quem ouve
  function externo(href, rotuloLink, classe) {
    return el('a', { class: classe || null, href: href, target: '_blank', rel: 'noopener noreferrer' },
      rotuloLink, icone('externo'), el('span', { class: 'visualmente-oculto' }, ' (abre em outra aba)'));
  }

  // As listas das pastas, as relações e o índice da busca vêm em gzip: abertos, ocupariam mais da metade do 1 GB que o GitHub Pages aceita por site.
  // Quem decide são os dois primeiros bytes, porque há servidor que já as entrega abertas (Content-Encoding).
  function descompactar(r) {
    return r.arrayBuffer().then(function (b) {
      var bytes = new Uint8Array(b);
      if (bytes[0] !== 0x1f || bytes[1] !== 0x8b) return b;
      if ('DecompressionStream' in window) return new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
      return carregarScript('inflar.js').then(function () { return window.inflar(bytes); });
    }).then(function (b) { return JSON.parse(new TextDecoder().decode(b)); });
  }

  var scripts = {};               // arquivo -> Promise: o que só é carregado quando alguém precisa

  function carregarScript(arquivo) {
    if (!scripts[arquivo]) {
      scripts[arquivo] = new Promise(function (pronto, falhou) {
        document.head.appendChild(el('script', { src: arquivo, onload: pronto, onerror: function () { delete scripts[arquivo]; falhou(new Error(arquivo + ' não carregou')); } }));
      });
    }
    return scripts[arquivo];
  }

  function obterJSON(url, semCache) {
    if (!semCache && memoria.has(url)) {
      var guardada = memoria.get(url);
      memoria.delete(url);  // volta para o fim: o Map guarda a ordem de uso
      memoria.set(url, guardada);
      return guardada;
    }
    var p = fetch(url, semCache ? { cache: 'no-store' } : undefined).then(function (r) {
      if (!r.ok) { var e = new Error('HTTP ' + r.status + ' em ' + url); e.status = r.status; throw e; }
      return /\.gz$/.test(url) ? descompactar(r) : r.json();
    });
    if (!semCache) {
      memoria.set(url, p);
      if (memoria.size > MAX_MEMORIA) {
        var antiga = memoria.keys().next().value;
        memoria.delete(antiga);
        prontos.delete(antiga);
      }
      p.then(function (dados) { if (memoria.get(url) === p) prontos.set(url, dados); }, function () { if (memoria.get(url) === p) memoria.delete(url); });
    }
    return p;
  }

  function tem(objeto, chave) { return Object.prototype.hasOwnProperty.call(objeto, chave); }

  function numeroBR(n) { return Number(n).toLocaleString('pt-BR'); }

  function plural(n, um, varios) { return numeroBR(n) + ' ' + (n === 1 ? um : varios); }

  function dataBR(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})/.exec(s || '');
    return m ? m[3] + '/' + m[2] + '/' + m[1] : (s || '');
  }

  function codificar(caminho) { return caminho.split('/').map(encodeURIComponent).join('/'); }

  function decodificar(caminho) {
    try { return caminho.split('/').map(decodeURIComponent).join('/'); } catch (e) { return caminho; }
  }

  // Caminho de uma norma do acervo: termina em .md e não tem trecho vazio, "." nem "..", que no
  // endereço do texto sairiam do repositório e do commit publicados
  function semSaltos(caminho) {
    return caminho.split('/').every(function (p) { return p && p !== '.' && p !== '..'; });
  }

  function caminhoValido(caminho) { return typeof caminho === 'string' && /\.md$/.test(caminho) && semSaltos(caminho); }

  // Endereço da tela sem a query que redes sociais e buscadores penduram antes do # (?fbclid=…);
  // semParametros tira também os da rota (?art=…)
  function enderecoDaTela(semParametros) {
    return location.origin + location.pathname + (semParametros ? location.hash.split('?')[0] : location.hash);
  }

  // o endereço da norma aberta para passar adiante: o da página própria, com o artigo pedido, ou o desta tela
  function enderecoDaNorma(caminho, marcas, semArtigo) {
    if (!(marcas & TEM_PAGINA)) return enderecoDaTela(semArtigo);
    var parametros = new URLSearchParams(location.hash.split('?')[1] || ''), artigo = semArtigo ? null : idDoArtigo(parametros.get('art'));
    return location.origin + location.pathname + codificar(caminho.replace(/\.md$/, '')) + (artigo ? '#art-' + artigo : '');
  }

  // Onde a norma se lê: na página própria, se o catálogo diz que ela tem uma, ou aqui no leitor.
  function linkDeLeitura(caminho, marcas, artigo) {
    if (marcas & TEM_PAGINA) return codificar(caminho.replace(/\.md$/, '')) + (artigo ? '#art-' + artigo : '');
    return '#/d/' + codificar(caminho) + (artigo ? '?art=' + artigo : '');
  }

  function urlTexto(caminho) {
    return 'https://raw.githubusercontent.com/' + estado.repo + '/' + estado.commit + '/' + codificar(caminho);
  }

  function urlGithub(caminho, tipo) {
    return 'https://github.com/' + estado.repo + '/' + (tipo || 'blob') + '/' + estado.commit + '/' + codificar(caminho);
  }

  function arquivoPasta(pasta) { return base + 'p/' + (pasta ? codificar(pasta) : '_raiz') + '.json.gz'; }

  function arquivoRelacoes(pasta) { return base + 'r/' + codificar(pasta) + '.json.gz'; }

  function rotulo(no) { return no.r || no.n || 'Acervo'; }

  function caminhoDe(pasta, arquivo) { return pasta ? pasta + '/' + arquivo : arquivo; }

  var TITULO_DA_CAPA = document.title;

  function definirTitulo(t) { document.title = t ? t + ' · Legislação brasileira' : TITULO_DA_CAPA; }

  // Ementas e resumos que vieram da fonte com HTML (<a class="…">, &nbsp;): fica só o texto. O
  // <template> não executa nem carrega nada do que recebe.
  var ETIQUETA = /<\/?[a-z][a-z0-9]*(?:\s[^<>]*)?\/?>/i, ENTIDADE = /&(?:[a-z]+|#\d+|#x[0-9a-f]+);/i, ETIQUETA_CORTADA = /<[a-z][^<>]*$/i;
  var modeloTexto = document.createElement('template');

  function semMarcas(s) {
    s = s == null ? '' : String(s);
    if (s.indexOf('<') < 0 && s.indexOf('&') < 0) return s;
    if (!ETIQUETA.test(s) && !ENTIDADE.test(s)) return s;
    modeloTexto.innerHTML = s.replace(ETIQUETA_CORTADA, '');
    return modeloTexto.content.textContent.replace(/\s+/g, ' ').trim();
  }

  // texto todo em maiúsculas (com ao menos `minimo` letras): na tela ele sai menor e mais espaçado
  function caixaAlta(s, minimo) {
    var maiusculas = 0, minusculas = 0;
    for (var i = 0; i < s.length; i++) {
      var c = s[i];
      if (c !== c.toLowerCase()) maiusculas++; else if (c !== c.toUpperCase()) minusculas++;
    }
    return maiusculas >= (minimo || 14) && minusculas <= maiusculas * 0.2;
  }

  function slug(s) { return semAcento(String(s).toLowerCase()).replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, ''); }

  function ler(chave, padrao) {
    try { var v = localStorage.getItem('leis:' + chave); return v == null ? padrao : JSON.parse(v); } catch (e) { return padrao; }
  }

  function gravar(chave, valor) {
    try {
      if (valor == null) localStorage.removeItem('leis:' + chave);
      else localStorage.setItem('leis:' + chave, JSON.stringify(valor));
    } catch (e) { /* navegação privada ou armazenamento cheio: segue sem lembrar */ }
  }

  // O histórico guardado pode ter sido escrito por outra versão da página, ou à mão: só entra o
  // que tem o formato esperado
  function buscasGuardadas() {
    var v = ler('buscas', []);
    return Array.isArray(v) ? v.filter(function (b) { return typeof b === 'string' && b.trim(); }) : [];
  }

  function recentesGuardados() {
    var v = ler('recentes', []), saida = [];
    if (!Array.isArray(v)) return saida;
    v.forEach(function (r) {
      if (r && caminhoValido(r.c) && typeof r.t === 'string' && r.t) saida.push({ c: r.c, t: r.t, e: typeof r.e === 'string' ? r.e : '', p: r.p ? 1 : 0 });
    });
    return saida;
  }

  // Região de status criada com a página: quem usa leitor de tela ouve contagens e avisos sem perder o foco.
  var regiaoAnuncio = document.getElementById('anuncio'), tempoAnuncio = 0;

  function anunciar(texto) {
    clearTimeout(tempoAnuncio);
    regiaoAnuncio.textContent = '';
    tempoAnuncio = setTimeout(function () { regiaoAnuncio.textContent = texto; }, 80);
  }

  var regiaoRecados = document.getElementById('recados'), tempoRecado = 0;

  function recado(texto, falhou) {
    var r = el('div', { class: 'recado' }, icone(falhou ? 'alerta' : 'check'), el('span', null, texto));
    trocar(regiaoRecados, r);
    clearTimeout(tempoRecado);
    tempoRecado = setTimeout(function () { r.remove(); }, 5000);
  }

  function copiar(texto) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(texto).then(function () { return true; }, function () { return copiarPelaSelecao(texto); });
    }
    return Promise.resolve(copiarPelaSelecao(texto));
  }

  function copiarPelaSelecao(texto) {
    var t = el('textarea', { class: 'visualmente-oculto', readonly: true, 'aria-hidden': 'true', tabindex: '-1' });
    var antes = document.activeElement, ok = false;
    t.value = texto;
    document.body.appendChild(t);
    t.select();
    try { ok = document.execCommand('copy'); } catch (e) { /* sem permissão */ }
    t.remove();
    if (antes && antes.isConnected && antes.focus) antes.focus({ preventScroll: true });  // select() levou o foco
    return ok;
  }

  // copia e confirma; se o navegador não deixar, mostra o texto para copiar à mão
  function copiarComAviso(texto, confirmacao, tituloDaCaixa, gatilho) {
    return copiar(texto).then(function (ok) {
      if (ok) { recado(confirmacao); return; }
      var campo = el('textarea', { class: 'para-copiar', readonly: true, rows: '5', 'aria-label': tituloDaCaixa });
      campo.value = texto;
      abrirFolha(tituloDaCaixa, [el('p', null, 'O navegador não permitiu copiar sozinho. Selecione o texto abaixo e copie.'), campo], null, gatilho);
      campo.focus();
      campo.select();
    });
  }

  // Caixa modal: o <dialog> prende o foco, fecha no Esc e devolve o foco a quem abriu.
  // gatilho é o botão que abriu a caixa: ao fechar, o foco volta para ele. O navegador já faz isso
  // quando o botão estava em foco, mas o Safari não põe o foco no botão que recebe um clique.
  function abrirFolha(titulo, conteudo, aoFechar, gatilho) {
    var d = el('dialog', { class: 'folha', 'aria-labelledby': 'folha-titulo' },
      el('div', { class: 'folha-cabeca' }, el('h2', { id: 'folha-titulo' }, titulo),
        el('button', { class: 'icone-botao', type: 'button', 'aria-label': 'Fechar', onclick: function () { d.close(); } }, icone('fechar'))),
      el('div', { class: 'folha-corpo' }, conteudo));
    d.addEventListener('close', function () {
      if (aoFechar) aoFechar();
      d.remove();
      // se a tela já pôs o foco em outro lugar (a seção escolhida no sumário), ele fica lá; solto no
      // corpo da página ou na área de conteúdo (onde o Safari o deixa), volta para o botão
      var ativo = document.activeElement;
      if (gatilho && gatilho.isConnected && (!ativo || ativo === document.body || ativo.id === 'conteudo')) gatilho.focus({ preventScroll: true });
    });
    // clique fora da caixa: o botão tem de ter sido apertado lá também, senão a seleção de texto
    // arrastada para além da borda fecharia a caixa
    var apertouFora = false;
    d.addEventListener('pointerdown', function (ev) { apertouFora = ev.target === d; });
    d.addEventListener('click', function (ev) {
      if (ev.target === d && apertouFora) d.close();
      apertouFora = false;
    });
    document.body.appendChild(d);
    if (typeof d.showModal === 'function') d.showModal();
    else {  // navegador sem <dialog> (anterior a 2022): a caixa abre por cima da página, sem prender o foco
      d.close = function () { d.dispatchEvent(new Event('close')); };
      d.setAttribute('open', '');
      d.classList.add('sem-modal');
    }
    return d;
  }

  function fecharFolhas() {
    document.querySelectorAll('dialog.folha[open]').forEach(function (d) { d.close(); });
  }

  function aviso(tipo, conteudo, props) {
    var p = { class: 'aviso' + (tipo ? ' ' + tipo : '') };
    if (props) Object.keys(props).forEach(function (k) { p[k] = props[k]; });
    return el('div', p, icone(tipo === 'perigo' ? 'sem-vigor' : tipo === 'info' ? 'info' : 'alerta'), el('div', null, conteudo));
  }

  function erro(alvo, mensagem, e, tentarDeNovo, dica) {
    var semRede = navigator.onLine === false;
    trocar(alvo, el('div', { class: 'aviso perigo', role: 'alert' }, icone('alerta'), el('div', null,
      el('p', null, el('strong', null, mensagem)),
      el('p', null, dica || (semRede ? 'Você parece estar sem conexão. Reconecte e tente de novo.' :
        'Pode ser uma falha passageira da rede ou do GitHub, de onde vêm os dados. Tente de novo em instantes.')),
      tentarDeNovo ? el('div', { class: 'acoes-aviso' }, el('button', { class: 'botao', type: 'button', onclick: function () {
        segurarFoco();  // o botão sai da página com a nova tentativa
        tentarDeNovo();
      } }, 'Tentar de novo')) : null,
      e ? el('details', { class: 'tecnico' }, el('summary', null, 'Detalhe técnico'), el('p', null, String(e.message || e))) : null)));
  }

  // Antes de tirar da página o botão que está em foco: o foco passa para o título da tela (ou para a
  // área de conteúdo, se ainda não há título) em vez de cair no <body>, de onde o Tab recomeça do topo
  function segurarFoco() {
    if (app.querySelector('h1')) focarTitulo();
    else document.getElementById('conteudo').focus({ preventScroll: true });
  }

  // "Tentar de novo" numa tela inteira: desfaz o que a tentativa anterior ligou (o observador do
  // campo de busca, ouvintes de rolagem) e deixa a tela refeita levar o foco ao título
  function refazer(tela) {
    return function () {
      limpezas.splice(0).forEach(function (desfazer) { desfazer(); });
      document.body.classList.remove('busca-na-pagina', 'rolou');
      telaAtual = null;
      nav.focado = false;
      nav.inicial = false;
      tela();
    };
  }

  // Marcador de espera: só aparece se a resposta demorar (o CSS atrasa a entrada) e, se demorar
  // mais, o leitor de tela também é avisado.
  function esqueleto(rotuloEspera, blocos) {
    var caixa = el('div', { class: 'esqueleto' }, el('p', { class: 'esqueleto-rotulo' }, rotuloEspera));
    for (var k = 0; k < (blocos || 3); k++) {
      caixa.appendChild(el('div', { 'aria-hidden': 'true' }, el('i', { class: 'titulo' }), el('i', { class: 'longa' }), el('i', { class: 'media' })));
    }
    setTimeout(function () { if (caixa.isConnected) anunciar(rotuloEspera); }, 1500);
    return caixa;
  }

  // 404 nos dados: se houve publicação com a página aberta, a versão em uso saiu do ar e a
  // página recarrega (uma vez por versão nova) para usar a atual. A conferência tem intervalo
  // mínimo, porque a busca também recebe 404 quando nenhuma palavra do acervo tem o prefixo pedido.
  var versaoConferida = 0;        // quando dados/atual.json foi relido pela última vez

  function talvezVersaoNova(e) {
    if (!e || e.status !== 404 || !estado || Date.now() - versaoConferida < 60000) return;
    versaoConferida = Date.now();
    obterJSON('dados/atual.json', true).then(function (atual) {
      if (atual.versao === estado.versao) return;
      try {
        if (sessionStorage.getItem('versao-recarregada') === atual.versao) return;
        sessionStorage.setItem('versao-recarregada', atual.versao);
      } catch (x) { /* sem sessionStorage: recarrega mesmo assim */ }
      location.reload();
    }).catch(function () { versaoConferida = 0; });
  }

  // ---------------------------------------------------------------- termos (espelho de termos() em scripts/catalogo_site.py)

  var MESES = 'janeiro|fevereiro|marco|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro';
  var DATA_NUMERICA = /\b\d{1,2}[\/.-]\d{1,2}[\/.-](\d{4})\b/g;
  var DATA_EXTENSO = new RegExp('\\b\\d{1,2}[o\\u00ba\\u00b0]? ?de (?:' + MESES + ') de (\\d{4})\\b', 'g');
  var PONTO_MILHAR = /(\d)\.(?=\d{3}(?!\d))/g;

  function semAcento(s) { return s.normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }

  function normalizar(s) {
    return semAcento(s.toLowerCase()).replace(/\s+/g, ' ').trim()
      .replace(DATA_NUMERICA, '$1').replace(DATA_EXTENSO, '$1').replace(PONTO_MILHAR, '$1');
  }

  function semPontuacao(s) { return normalizar(s).replace(/[^a-z0-9]+/g, ' ').trim(); }

  // [{termo, prefixo}] de uma consulta; "termo*" (3 letras ou mais) busca o começo das palavras
  function analisarConsulta(consulta) {
    var vistos = new Set(), itens = [];
    normalizar(consulta).split(/[^a-z0-9*]+/).forEach(function (p) {
      var prefixo = /^[a-z0-9]{3,}\*+$/.test(p);
      p = p.replace(/\*/g, '');
      if (!p) return;
      if (/^\d+$/.test(p)) p = p.replace(/^0+(?=\d)/, '');
      else if (!prefixo && (p.length < 2 || stop.has(p))) return;
      var chave = p + (prefixo ? '*' : '');
      if (vistos.has(chave)) return;
      vistos.add(chave);
      itens.push({ termo: p, prefixo: prefixo });
    });
    return itens;
  }

  // Formas de singular e plural do português. Todas as regras que casam geram candidatos (de "leis"
  // saem "lel" e "lei"); só contam os que existem no índice, no mesmo arquivo do termo.
  var FLEXOES = [
    [/coes$/, 'cao'], [/oes$/, 'ao'], [/aes$/, 'ao'], [/ais$/, 'al'], [/eis$/, 'el'], [/ois$/, 'ol'], [/uis$/, 'ul'],
    [/ns$/, 'm'], [/([rzs])es$/, '$1'], [/s$/, ''],
    [/cao$/, 'coes'], [/ao$/, 'oes'], [/ao$/, 'aes'], [/ao$/, 'aos'], [/al$/, 'ais'], [/el$/, 'eis'], [/ol$/, 'ois'],
    [/ul$/, 'uis'], [/m$/, 'ns'], [/([rzs])$/, '$1es'], [/([aeiou])$/, '$1s']
  ];

  function variantes(t) {
    var v = [t];
    if (/^\d+$/.test(t) || t.length < 3) return v;
    FLEXOES.forEach(function (r) { if (r[0].test(t)) v.push(t.replace(r[0], r[1])); });
    return v.filter(function (x, k) { return x.length >= 2 && v.indexOf(x) === k; });
  }

  // ---------------------------------------------------------------- CPF (espelho de ocultar_cpf() em scripts/marcacao_site.py)

  // O texto vem do GitHub como a fonte o publicou; as listas e as páginas já chegam assim. Sem (?<!…), que o Safari só lê desde a versão 16.4.
  var CPF = /(^|[^\d.])(\d{3})\.(\d{3})\.(\d{3})(\s?[-–\/]\s?)(\d{2})(?!\d)/g,
    CPF_DE_OUTRO_JEITO = /(\bC\.?P\.?F\b\D{0,20})(\d{3})([. ]?\d{3}[. ]?\d{3}\s?[-–\/.]?\s?)(\d{2})(?!\d)/gi,
    INVISIVEIS = /[\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff\u{e0000}-\u{e007f}]/gu;   // o mesmo de marcacao_site.py: letras que só um agente lê

  function cpfValido(numero) {
    return [9, 10].every(function (k) {
      for (var i = 0, soma = 0; i < k; i++) soma += numero[i] * (k + 1 - i);
      return soma * 10 % 11 % 10 === Number(numero[k]);
    });
  }

  function ocultarCpf(s) {
    return s.replace(CPF, function (tudo, antes, a, b, c, traco, fim, onde) {
      var inicio = onde + antes.length;
      if (!cpfValido(a + b + c + fim) && !/\bc\.?p\.?f\b/i.test(s.slice(Math.max(0, inicio - 40), inicio))) return tudo;
      return antes + '•••.' + b + '.' + c + traco + '••';
    }).replace(CPF_DE_OUTRO_JEITO, '$1•••$3••');
  }

  // ---------------------------------------------------------------- árvore

  function indexarArvore() {
    (function visitar(no, caminho, pai) {
      no.caminho = caminho;
      no.pai = pai;
      porCaminho.set(caminho, no);
      if (no.q) folhas.push(no);
      (no.s || []).forEach(function (f) { visitar(f, caminho ? caminho + '/' + f.n : f.n, no); });
    })(arvore, '', null);
    folhas.sort(function (a, b) { return a.i - b.i; });
    inicios = folhas.map(function (f) { return f.i; });
    folhas.forEach(function (f) { f.ano = anoDe(f); f.peso = pesoDaPasta(f); f.classe = classeDaPasta(f); });
  }

  // a pasta (nó com normas próprias) que contém o id
  function folhaDe(id) {
    var lo = 0, hi = inicios.length - 1;
    while (lo < hi) {
      var meio = (lo + hi + 1) >> 1;
      if (inicios[meio] <= id) lo = meio; else hi = meio - 1;
    }
    var f = folhas[lo];
    return f && id >= f.i && id < f.i + f.q ? f : null;
  }

  function ehAno(no) { return /^\d{4}$/.test(no.n); }

  function anoDe(no) { return ehAno(no) ? Number(no.n) : 0; }

  function trilha(no, final) {
    var nos = [];
    for (var n = no; n; n = n.pai) nos.unshift(n);
    var itens = [el('li', null, el('a', { href: '#/' }, 'Início'))];
    nos.slice(1).forEach(function (n) {
      itens.push(el('li', null, el('a', { href: '#/p/' + codificar(n.caminho) }, rotulo(n))));
    });
    if (final) itens.push(el('li', null, el('span', { 'aria-current': 'page' }, final)));
    // em tela estreita, de um caminho longo ficam o início e os dois últimos níveis
    if (itens.length > 3) {
      for (var k = 1; k < itens.length - 2; k++) itens[k].className = 'meio';
      itens.splice(1, 0, el('li', { class: 'reticencias', 'aria-hidden': 'true' }, '…'));
    }
    return el('nav', { class: 'trilha', 'aria-label': 'Caminho no acervo' }, el('ol', null, itens));
  }

  function nomeDaPasta(no) {
    var nomes = [];
    for (var n = no; n && n.pai; n = n.pai) nomes.unshift(rotulo(n));
    return nomes.join(' › ');
  }

  // "Leis ordinárias de 1990", e não só "1990"
  function tituloDaPasta(no) {
    if (no.pai && no.pai.caminho === 'jurisprudencia' && nomeDoTribunal(rotulo(no))) return nomeDoTribunal(rotulo(no)) + ' (' + rotulo(no) + ')';
    return ehAno(no) && no.pai && no.pai.pai ? rotulo(no.pai) + ' de ' + no.n : rotulo(no);
  }

  // ---------------------------------------------------------------- histórico, rolagem e foco
  //
  // Cada entrada do histórico ganha uma chave em history.state. Ao sair de uma tela ficam guardados
  // a rolagem, o link que estava em foco e o que a tela tinha aberto ("mostrar mais"); o Voltar do
  // navegador repõe os três. Em navegação nova, o foco vai para o título da tela (h1).

  var posicoes = new Map();       // chave da entrada -> {y, foco, extra}
  var chaveAtual = null;
  var nav = { restaurar: null, focado: false, inicial: true };
  var proximoFoco = null;         // seletor a focar na próxima tela, no lugar do título
  var manterFoco = false;         // a próxima ida a um artigo não tira o foco de onde está: é quem procura no texto que a pede
  var focoSilencioso = false;     // foco posto pela página, não pela pessoa: o campo de busca não abre as sugestões
  var ultimoLink = null;          // href do último link usado na tela (o Safari não põe o foco no link clicado)

  function novaChave() { return Date.now().toString(36) + Math.random().toString(36).slice(2, 8); }

  function guardarPosicao() {
    if (!chaveAtual) return;
    var ativo = document.activeElement;
    var foco = ativo && ativo.tagName === 'A' && app.contains(ativo) ? ativo.getAttribute('href') : ultimoLink;
    ultimoLink = null;
    posicoes.delete(chaveAtual);  // volta para o fim: o Map guarda a ordem de uso
    posicoes.set(chaveAtual, { y: Math.round(window.scrollY), foco: foco, extra: telaAtual && telaAtual.estado ? telaAtual.estado() : null });
    if (posicoes.size > 50) posicoes.delete(posicoes.keys().next().value);
  }

  function prepararHistorico() {
    try { history.scrollRestoration = 'manual'; } catch (e) { /* navegador antigo: rola por conta própria */ }
    try {
      JSON.parse(sessionStorage.getItem('leis:rolagem') || '[]').forEach(function (par) { posicoes.set(par[0], par[1]); });
    } catch (e) { /* sem sessionStorage */ }
    var st = history.state;
    chaveAtual = st && st.k ? st.k : novaChave();
    if (!st || !st.k) { try { history.replaceState({ k: chaveAtual }, ''); } catch (e) { /* segue sem chave */ } }
    nav = { restaurar: posicoes.get(chaveAtual) || null, focado: false, inicial: true };
    app.addEventListener('click', function (ev) {
      var a = ev.target && ev.target.closest ? ev.target.closest('a[href]') : null;
      ultimoLink = a ? a.getAttribute('href') : null;
    }, true);
    window.addEventListener('pagehide', function () {
      guardarPosicao();
      try { sessionStorage.setItem('leis:rolagem', JSON.stringify(Array.from(posicoes.entries()).slice(-30))); } catch (e) { /* sem sessionStorage */ }
    });
  }

  function aoMudarHash() {
    guardarPosicao();
    var st = history.state;
    if (st && st.k) chaveAtual = st.k;
    else {
      chaveAtual = novaChave();
      try { history.replaceState({ k: chaveAtual }, ''); } catch (e) { /* segue sem chave */ }
    }
    nav = { restaurar: st && st.k ? posicoes.get(st.k) || null : null, focado: false, inicial: false };
    rotear();
  }

  function focarTitulo() {
    var h = app.querySelector('h1');
    if (!h) return;
    h.setAttribute('tabindex', '-1');
    h.focus({ preventScroll: true });
  }

  function focarLink(href) {
    var links = app.querySelectorAll('a[href]');
    for (var k = 0; k < links.length; k++) {
      if (links[k].getAttribute('href') === href) { links[k].focus({ preventScroll: true }); return true; }
    }
    return false;
  }

  // o título da tela já está na página (o conteúdo pode ainda estar a caminho; com final, já chegou)
  function cabecaPronta(minha, final) {
    if (minha !== rota || nav.inicial || nav.focado || nav.restaurar) return;
    var alvo = proximoFoco ? app.querySelector(proximoFoco) : null;
    if (proximoFoco && !alvo && !final) return;  // o alvo do foco chega com o conteúdo
    nav.focado = true;
    proximoFoco = null;
    if (!alvo) { focarTitulo(); return; }
    focoSilencioso = true;
    alvo.focus({ preventScroll: true });
    focoSilencioso = false;
  }

  // o conteúdo da tela está na página: repõe a rolagem e o foco de quem voltou pelo histórico
  function telaPronta(minha) {
    if (minha !== rota) return;
    var r = nav.restaurar;
    if (!r) { cabecaPronta(minha, true); return; }
    window.scrollTo(0, r.y);
    if (nav.inicial || nav.focado) return;
    nav.focado = true;
    if (!(r.foco && focarLink(r.foco))) focarTitulo();
  }

  // ---------------------------------------------------------------- busca: perguntas do dia a dia
  //
  // As mesmas da página /direitos, em direitos.json, que só é pedido quando alguém vai buscar. `chaves` traz os jeitos de perguntar: a de uma
  // palavra ("férias") vale quando a consulta é só ela, e a de várias, quando estão todas na consulta e respondem por metade dela ou mais.

  var perguntas = [];
  var LIGACAO = new Set('a o as os e de da do das dos em no na nos nas num numa um uma uns umas por para pra pro pelo pela pelos pelas com sem que se ao aos'.split(' '));
  var DE_PERGUNTA = new Set(('lei direito quem qual quai quanto quanta quando como onde porque posso pode podem poder tenho tem ter devo deve preciso precisa ser sou esta eu ' +
    'ele ela voce meu minha seu sua fazer existe').split(' '));

  function palavrasDaPergunta(texto) {
    return normalizar(texto).replace(/(\d) ?(?:x|por) ?(\d)/g, '$1x$2').split(/[^a-z0-9]+/).filter(function (p) { return p && !LIGACAO.has(p); }).map(function (p) {
      return p.length < 4 ? p : p.replace(/[oa]es$/, 'ao').replace(/([aeou])is$/, '$1l').replace(/ns$/, 'm').replace(/([rz])es$/, '$1').replace(/s$/, '');
    });
  }

  function prepararPergunta(p) {
    p.jeitos = p.chaves.map(palavrasDaPergunta);
    p.palavras = [p.pergunta, p.chaves.join(' ')].map(function (t) { return ' ' + semPontuacao(t); });  // para as sugestões
  }

  function obterPerguntas() {
    return obterJSON('direitos.json').then(function (d) {
      if (perguntas.length) return;
      perguntas = d.perguntas;
      perguntas.forEach(prepararPergunta);
    }).catch(function () { /* sem elas, a busca segue igual */ });
  }

  // as perguntas que respondem à consulta, a mais próxima primeiro
  function responder(consulta, escopo) {
    var palavras = new Set(palavrasDaPergunta(consulta)), notas = new Map();
    var fortes = Array.from(palavras).filter(function (p) { return !DE_PERGUNTA.has(p); });
    perguntas.forEach(function (p) {
      if (escopo !== arvore && p.link.indexOf(escopo.caminho + '/') !== 0) return;
      p.jeitos.forEach(function (jeito) {
        if (!jeito.every(function (x) { return palavras.has(x); })) return;
        var nota = fortes.filter(function (x) { return jeito.indexOf(x) >= 0; }).length / fortes.length;
        if (nota >= (jeito.length > 1 ? .5 : 1) && nota > (notas.get(p) || 0)) notas.set(p, nota);
      });
    });
    return Array.from(notas.keys()).sort(function (a, b) { return notas.get(b) - notas.get(a); }).slice(0, 2);
  }

  function cartaoDaPergunta(p) {
    return el('section', { class: 'resposta', 'aria-label': 'O que a lei diz' },
      el('p', { class: 'melhor-rotulo' }, 'O que a lei diz'),
      el('h2', null, el('a', { href: 'direitos#' + p.slug }, p.pergunta)),
      el('p', null, el('strong', null, p.resposta), ' ' + p.texto),
      el('p', { class: 'direito-fonte' }, el('a', { href: p.link }, p.fonte)));
  }

  // ---------------------------------------------------------------- busca: campo e sugestões
  //
  // O campo segue o padrão "combobox" da WAI-ARIA: as setas percorrem as sugestões, Enter abre a
  // escolhida (ou busca o que foi digitado) e Esc fecha a lista. As sugestões saem do que já está
  // no navegador: códigos e leis mais citados, pastas do acervo e o histórico local.

  var CODIGOS = [];               // de site/destaques.json, por estado.json; quem não tem sigla consagrada entra pelo número
  var apelidos = new Map();       // consulta normalizada -> código ("cdc", "codigo civil", "lei 8078"…)

  function prepararCodigos() {
    CODIGOS = (estado.codigos || []).map(function (c) { return { sigla: c[0], nome: c[1], ref: c[2], caminho: c[3], apelidos: c[4] }; });
    CODIGOS.forEach(function (c) {
      var corte = c.caminho.lastIndexOf('/');
      c.existe = porCaminho.has(corte >= 0 ? c.caminho.slice(0, corte) : '') && (corte >= 0 || !!arvore.q);
      if (!c.existe) return;
      var ref = semPontuacao(c.ref), semAnoRef = ref.replace(/ \d{4}$/, ''), numero = /\d{3,}/.exec(semAnoRef);
      c.chave = semPontuacao(c.sigla + ' ' + c.nome);
      c.numero = numero ? numero[0] : '';
      [semPontuacao(c.sigla), c.chave, semPontuacao(c.nome), ref, semAnoRef, c.numero.length > 3 && c.numero].concat(c.apelidos.map(semPontuacao)).forEach(function (a) {
        if (a && !apelidos.has(a)) apelidos.set(a, c);
      });
    });
  }

  var indicePastas = null;        // pastas que não são de ano, com o texto em que a sugestão procura

  function pastasParaSugerir() {
    if (indicePastas) return indicePastas;
    if (!arvore) return [];  // o catálogo ainda não chegou: nada a guardar
    indicePastas = [];
    porCaminho.forEach(function (no) {
      if (!no.pai || ehAno(no)) return;
      indicePastas.push({ no: no, nome: semPontuacao(rotulo(no)), chave: semPontuacao(nomeDaPasta(no) + ' ' + no.caminho), prof: no.caminho.split('/').length });
    });
    return indicePastas;
  }

  // o que foi digitado fica como está; o que a sugestão acrescenta vai em negrito
  function completar(texto, palavras) {
    var norm = '', mapa = [];
    for (var i = 0; i < texto.length; i++) {
      var c = semAcento(texto[i].toLowerCase());
      for (var k = 0; k < c.length; k++) { norm += c[k]; mapa.push(i); }
    }
    mapa.push(texto.length);
    var marcado = new Uint8Array(texto.length);
    palavras.forEach(function (p) {
      var re = new RegExp('(^|[^a-z0-9])' + p.replace(/[^a-z0-9]/g, ''), 'g'), m;
      while ((m = re.exec(norm))) {
        for (var j = mapa[m.index + m[1].length]; j < mapa[m.index + m[0].length]; j++) marcado[j] = 1;
        if (!m[0].length) re.lastIndex++;
      }
    });
    var partes = [], ini = 0;
    for (var x = 1; x <= texto.length; x++) {
      if (x === texto.length || marcado[x] !== marcado[ini]) {
        partes.push(marcado[ini] ? texto.slice(ini, x) : el('b', null, texto.slice(ini, x)));
        ini = x;
      }
    }
    return partes;
  }

  function sugerir(texto, pasta) {
    var digitado = (texto || '').trim(), q = semPontuacao(digitado), saida = [];
    var palavras = q ? q.split(' ') : [];
    var limite = window.innerWidth < 720 ? 6 : 8;
    if (!palavras.length) {
      buscasGuardadas().slice(0, 5).forEach(function (b) {
        saida.push({ icone: 'relogio', nome: b, extra: 'Busca recente', href: '#/busca?q=' + encodeURIComponent(b) });
      });
      recentesGuardados().slice(0, 3).forEach(function (r) {
        saida.push({ icone: 'documento', nome: r.t, extra: 'Vista há pouco', href: linkDeLeitura(r.c, r.p && TEM_PAGINA) });
      });
      return saida.slice(0, limite);
    }
    if (pasta && pasta !== arvore) {
      saida.push({ icone: 'lupa', classe: 'de-escopo', nome: ['Buscar “' + digitado + '” só em ', el('b', null, tituloDaPasta(pasta))],
        href: linkBusca(digitado, pasta), busca: digitado });
    }
    var comeca = palavras.map(function (p) { return new RegExp('(?:^| )' + p); });
    var exato = apelidos.get(q), codigos = [], soNumero = /^\d{3,}$/.test(q);
    CODIGOS.forEach(function (c) {
      if (!c.existe) return;
      if (c === exato || comeca.every(function (re) { return re.test(c.chave); }) || (soNumero && c.numero.indexOf(q) === 0)) codigos.push(c);
    });
    codigos.sort(function (a, b) { return (b === exato) - (a === exato); });
    codigos.slice(0, 3).forEach(function (c) {
      saida.push({ icone: 'documento', nome: completar(c.nome, palavras), extra: c.ref, fim: c.sigla, href: linkDeLeitura(c.caminho, TEM_PAGINA) });
    });
    var raizes = palavrasDaPergunta(digitado);
    if (q.length > 2 && raizes.some(function (r) { return !DE_PERGUNTA.has(r); })) {
      var naPergunta = function (p) { return raizes.filter(function (r) { return p.palavras[0].indexOf(' ' + r) >= 0; }).length; };
      perguntas.filter(function (p) { return raizes.every(function (r) { return p.palavras.some(function (t) { return t.indexOf(' ' + r) >= 0; }); }); })
        .sort(function (x, y) { return naPergunta(y) - naPergunta(x); }).slice(0, 2).forEach(function (p) {
          saida.push({ icone: 'incompleto', nome: completar(p.pergunta, palavras), extra: p.resposta, href: 'direitos#' + p.slug });
        });
    }
    var pastas = pastasParaSugerir().filter(function (p) { return comeca.every(function (re) { return re.test(p.chave); }); });
    var primeira = comeca[0];
    pastas.sort(function (a, b) {
      return primeira.test(b.nome) - primeira.test(a.nome) || a.prof - b.prof || b.no.t - a.no.t;
    });
    pastas.slice(0, 4).forEach(function (p) {
      saida.push({ icone: 'pasta', nome: completar(rotulo(p.no), palavras), extra: p.no.pai && p.no.pai.pai ? nomeDaPasta(p.no.pai) : 'Pasta do acervo',
        fim: numeroBR(p.no.t), href: '#/p/' + codificar(p.no.caminho) });
    });
    buscasGuardadas().filter(function (b) { return semPontuacao(b).indexOf(q) === 0 && semPontuacao(b) !== q; }).slice(0, 2).forEach(function (b) {
      saida.push({ icone: 'relogio', nome: completar(b, palavras), extra: 'Busca recente', href: '#/busca?q=' + encodeURIComponent(b) });
    });
    return saida.slice(0, limite);
  }

  var contadorDeBuscas = 0;

  // liga um <form class="busca"> (campo + lista de sugestões): op.fixo é a pasta em que a busca
  // fica presa; op.pasta() devolve a pasta que entra como sugestão de escopo
  function ligarBusca(form, op) {
    op = op || {};
    var campo = form.querySelector('input'), lista = form.querySelector('.sugestoes');
    var itens = [], ativa = -1, aberta = false, tempoAviso = 0;
    if (!lista.id) lista.id = 'sugestoes-' + (++contadorDeBuscas);
    campo.setAttribute('role', 'combobox');
    campo.setAttribute('aria-autocomplete', 'list');
    campo.setAttribute('aria-expanded', 'false');
    campo.setAttribute('aria-controls', lista.id);

    function fechar() {
      clearTimeout(tempoAviso);
      if (!aberta) return;
      aberta = false;
      ativa = -1;
      lista.hidden = true;
      trocar(lista);
      campo.setAttribute('aria-expanded', 'false');
      campo.removeAttribute('aria-activedescendant');
    }

    function abrir() {
      itens = !estado ? [] : sugerir(campo.value, op.fixo || (op.pasta ? op.pasta() : null));
      if (!itens.length) { fechar(); return; }
      trocar(lista, itens.map(function (it, k) {
        return el('a', { class: 'sug' + (it.classe ? ' ' + it.classe : ''), id: lista.id + '-' + k, role: 'option', 'aria-selected': 'false', tabindex: '-1', href: it.href },
          icone(it.icone), el('span', { class: 'sug-nome' }, it.nome), it.extra ? el('span', { class: 'sug-extra' }, it.extra) : null,
          it.fim ? el('span', { class: 'sug-fim' }, it.fim) : null);
      }));
      lista.hidden = false;
      aberta = true;
      ativa = -1;
      campo.setAttribute('aria-expanded', 'true');
      campo.removeAttribute('aria-activedescendant');
      clearTimeout(tempoAviso);
      tempoAviso = setTimeout(function () {
        if (aberta) anunciar(plural(itens.length, 'sugestão', 'sugestões') + '. Use as setas para percorrer.');
      }, 600);
    }

    function ativar(k) {
      var opcoes = lista.children;
      if (ativa >= 0 && opcoes[ativa]) { opcoes[ativa].classList.remove('ativa'); opcoes[ativa].setAttribute('aria-selected', 'false'); }
      ativa = k;
      if (k < 0) { campo.removeAttribute('aria-activedescendant'); return; }
      opcoes[k].classList.add('ativa');
      opcoes[k].setAttribute('aria-selected', 'true');
      campo.setAttribute('aria-activedescendant', opcoes[k].id);
      if (opcoes[k].scrollIntoView) opcoes[k].scrollIntoView({ block: 'nearest' });
    }

    campo.addEventListener('input', abrir);
    campo.addEventListener('focus', function () {
      if (!focoSilencioso) abrir();
      var antes = campo.value;
      if (!perguntas.length) obterPerguntas().then(function () {  // chegam depois das primeiras letras, se a rede é lenta
        if (document.activeElement === campo && ativa < 0 && (aberta || campo.value !== antes)) abrir();
      });
    });
    campo.addEventListener('blur', function () { setTimeout(function () { if (document.activeElement !== campo) fechar(); }, 150); });
    campo.addEventListener('keydown', function (ev) {
      if (ev.key === 'ArrowDown' || ev.key === 'ArrowUp') {
        if (!aberta) abrir();
        if (!aberta) return;
        ev.preventDefault();
        if (ev.key === 'ArrowDown') ativar(ativa + 1 >= itens.length ? -1 : ativa + 1);
        else ativar(ativa < 0 ? itens.length - 1 : ativa - 1);
      } else if (ev.key === 'Enter' && aberta && ativa >= 0) {
        ev.preventDefault();
        lista.children[ativa].click();  // o mesmo caminho de quem toca nela
      } else if (ev.key === 'Escape') {
        if (aberta) { ev.preventDefault(); fechar(); }
        else if (op.aoSair) op.aoSair();
      }
    });
    lista.addEventListener('mousedown', function (ev) { ev.preventDefault(); });  // o foco fica no campo
    lista.addEventListener('click', function (ev) {
      var opcao = ev.target.closest('.sug'), escolhida = opcao ? itens[Array.prototype.indexOf.call(lista.children, opcao)] : null;
      if (escolhida && escolhida.busca) registrarBusca(escolhida.busca);
      fechar();
      campo.blur();
      if (op.aoSair) op.aoSair();
    });
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      fechar();
      if (!campo.value.trim()) return;
      if (op.aoSair) op.aoSair();
      irParaBusca(campo.value, op.fixo ? op.fixo.caminho : '', op.filtro);
    });
    return { fechar: fechar, campo: campo };
  }

  // formulário de busca montado na página (o do topo já vem no index.html)
  function criarBusca(op) {
    var id = 'q-' + (++contadorDeBuscas);
    var form = el('form', { class: 'busca busca-grande', role: 'search', 'aria-label': op.rotulo },
      el('label', { class: 'visualmente-oculto', for: id }, op.rotulo),
      el('div', { class: 'busca-caixa' }, icone('lupa'),
        el('input', { id: id, type: 'search', name: 'q', value: op.valor || '', placeholder: op.dica || 'Lei 8.078/1990, licitação, ICMS…',
          autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false', enterkeyhint: 'search' }),
        el('button', { class: 'botao primario', type: 'submit' }, 'Buscar')),
      el('div', { class: 'sugestoes', role: 'listbox', 'aria-label': 'Sugestões', hidden: true }));
    limpezas.push(ligarBusca(form, { fixo: op.fixo, filtro: op.filtro }).fechar);
    vigiarBusca(form);
    return form;
  }

  // com este campo à vista, o do topo some; quando ele sai da tela, o do topo volta
  function vigiarBusca(form) {
    document.body.classList.add('busca-na-pagina');
    if (window.IntersectionObserver) {
      var olheiro = new IntersectionObserver(function (entradas) {
        document.body.classList.toggle('rolou', !entradas[entradas.length - 1].isIntersecting);
      }, { rootMargin: '-64px 0px 0px 0px' });
      olheiro.observe(form);
      limpezas.push(function () { olheiro.disconnect(); });
    } else {
      document.body.classList.add('rolou');
    }
  }

  function registrarBusca(consulta) {
    var chave = semPontuacao(consulta);
    var lista = buscasGuardadas().filter(function (b) { return semPontuacao(b) !== chave; });
    lista.unshift(consulta);
    gravar('buscas', lista.slice(0, MAX_RECENTES));
  }

  function irParaBusca(consulta, escopo, filtro) {
    consulta = (consulta || '').trim();
    if (!consulta) return;
    registrarBusca(consulta);
    location.hash = '#/busca?q=' + encodeURIComponent(consulta) + (escopo ? '&em=' + encodeURIComponent(escopo) : '') + textoDoFiltro(filtro);
  }

  // ---------------------------------------------------------------- início

  // A capa vem pronta no index.html, com os números e as listas que scripts/paginas_site.py pôs nela: quem não roda JavaScript, como
  // boa parte dos robôs, a lê inteira. Aqui ela ganha a busca com sugestões, o histórico e o gráfico que responde ao toque.
  var modeloDaCapa = document.getElementById('capa').cloneNode(true);

  var memoDecadas = null;

  // normas por década, pela pasta do ano; o que não está em pasta de ano fica de fora
  function decadas() {
    if (memoDecadas) return memoDecadas;
    var soma = new Map(), comAno = 0, primeiro = 9999, ultimo = 0, teto = new Date().getFullYear() + 1;
    (function visitar(no) {
      (no.s || []).forEach(function (f) {
        if (!ehAno(f)) { visitar(f); return; }
        var ano = Number(f.n);
        if (ano < 1800 || ano > teto) return;  // ano de pasta impossível: erro de data na origem
        var d = Math.floor(ano / 10) * 10;
        soma.set(d, (soma.get(d) || 0) + f.t);
        comAno += f.t;
        if (ano < primeiro) primeiro = ano;
        if (ano > ultimo) ultimo = ano;
      });
    })(arvore);
    var lista = [];
    if (comAno) for (var d = Math.floor(primeiro / 10) * 10; d <= ultimo; d += 10) lista.push([d, soma.get(d) || 0]);
    memoDecadas = { lista: lista, comAno: comAno, primeiro: primeiro, ultimo: ultimo };
    return memoDecadas;
  }

  // Colunas por década. O gráfico é um só controle (role=slider): o mouse, o toque ou as setas
  // escolhem a década, e o valor dela sai na linha de leitura; a tabela traz os mesmos números.
  function graficoDecadas(d) {
    var maximo = 0, atual = -1, n = d.lista.length;
    d.lista.forEach(function (x) { if (x[1] > maximo) maximo = x[1]; });
    var leitura = el('p', { class: 'grafico-leitura' });
    var colunas = d.lista.map(function (x) {
      var barra = el('i');
      barra.style.height = (x[1] ? Math.max(1.5, 100 * x[1] / maximo) : 0) + '%';
      return el('span', { class: 'coluna' }, barra);
    });
    var area = el('div', { class: 'colunas', role: 'slider', tabindex: '0', 'aria-orientation': 'horizontal',
      'aria-label': 'Década em destaque no gráfico de normas por década',
      'aria-valuemin': String(d.lista[0][0]), 'aria-valuemax': String(d.lista[n - 1][0]) }, colunas);
    function apontar(k) {
      k = Math.max(0, Math.min(n - 1, k));
      if (k === atual) return;
      if (atual >= 0) colunas[atual].classList.remove('ativa');
      atual = k;
      colunas[k].classList.add('ativa');
      area.setAttribute('aria-valuenow', String(d.lista[k][0]));
      area.setAttribute('aria-valuetext', 'Década de ' + d.lista[k][0] + ': ' + plural(d.lista[k][1], 'norma', 'normas'));
      trocar(leitura, el('strong', null, 'Década de ' + d.lista[k][0]), ' · ' + plural(d.lista[k][1], 'norma', 'normas'));
    }
    var peloPonteiro = function (ev) {
      var r = area.getBoundingClientRect();
      if (r.width) apontar(Math.floor((ev.clientX - r.left) / r.width * n));
    };
    area.addEventListener('pointermove', peloPonteiro);
    area.addEventListener('pointerdown', peloPonteiro);
    area.addEventListener('keydown', function (ev) {
      var passo = { ArrowLeft: -1, ArrowDown: -1, ArrowRight: 1, ArrowUp: 1, PageDown: -5, PageUp: 5 }[ev.key];
      if (!passo && ev.key !== 'Home' && ev.key !== 'End') return;
      ev.preventDefault();
      apontar(ev.key === 'Home' ? 0 : ev.key === 'End' ? n - 1 : atual + passo);
    });
    apontar(n - 1);
    var salto = n > 12 ? 5 : n > 6 ? 2 : 1;
    return el('figure', { class: 'grafico' },
      el('figcaption', null, el('span', { class: 'grafico-titulo' }, 'Normas por década'), leitura),
      area,
      el('div', { class: 'colunas-eixo', 'aria-hidden': 'true' }, d.lista.map(function (x, k) { return el('span', null, k % salto === 0 ? String(x[0]) : ''); })),
      el('details', { class: 'tabela-dados' }, el('summary', null, 'Ver os números'),
        el('table', null, el('thead', null, el('tr', null, el('th', { scope: 'col' }, 'Década'), el('th', { scope: 'col' }, 'Normas'))),
          el('tbody', null, d.lista.map(function (x) { return el('tr', null, el('th', { scope: 'row' }, String(x[0])), el('td', null, numeroBR(x[1]))); }))),
        estado.total > d.comAno ? el('p', null, plural(estado.total - d.comAno, 'norma fica', 'normas ficam') + ' fora do gráfico por não estarem em pasta de ano (súmulas, constituições e códigos avulsos).') : null));
  }

  function painelAcervo() {
    var d = decadas(), partes = [];
    var est = porCaminho.get('estaduais'), mun = porCaminho.get('municipais'), reg = porCaminho.get('reguladores');
    if (est && est.s) partes.push(plural(est.s.length, 'unidade da federação', 'unidades da federação'));
    if (mun && mun.s) {
      var municipios = 0;
      mun.s.forEach(function (uf) { municipios += (uf.s || []).length; });
      if (municipios) partes.push(plural(municipios, 'município', 'municípios'));
    }
    if (reg && reg.s) partes.push(plural(reg.s.length, 'órgão regulador', 'órgãos reguladores'));
    return el('aside', { class: 'painel', 'aria-label': 'O acervo em números' },
      el('p', { class: 'painel-rotulo' }, 'Normas no acervo'),
      el('p', { class: 'painel-numero' }, numeroBR(estado.total)),
      el('p', { class: 'painel-nota' }, (d.comAno ? 'De ' + d.primeiro + ' a ' + d.ultimo + (partes.length ? ' · ' : '') : '') + partes.join(' · ')),
      d.lista.length > 1 ? graficoDecadas(d) : null);
  }

  function blocoRecentes() {
    var docs = recentesGuardados(), buscas = buscasGuardadas();
    if (!docs.length && !buscas.length) return null;
    var secao = el('section', { class: 'bloco antes', 'aria-labelledby': 't-recentes' },
      el('div', { class: 'bloco-cabeca' }, el('h2', { id: 't-recentes' }, 'Continue de onde parou'),
        el('button', { class: 'botao fantasma', type: 'button', onclick: function () {
          gravar('recentes', null);
          gravar('buscas', null);
          segurarFoco();  // o botão sai da página junto com o bloco
          secao.remove();
          anunciar('Histórico apagado deste navegador.');
        } }, 'Limpar histórico')),
      docs.length ? el('ul', { class: 'recentes' }, docs.slice(0, 6).map(function (r) {
        return el('li', null, el('a', { class: 'recente', href: linkDeLeitura(r.c, r.p && TEM_PAGINA) }, el('strong', null, r.t), r.e ? el('span', null, r.e) : null));
      })) : null,
      buscas.length ? el('p', { class: 'fichas' }, el('span', null, 'Buscas recentes:'), buscas.slice(0, 6).map(function (b) {
        return el('a', { class: 'ficha-link', href: '#/busca?q=' + encodeURIComponent(b) }, b);
      })) : null,
      el('p', { class: 'nota-local' }, 'Este histórico fica só neste navegador.'));
    return secao;
  }

  // em tela larga os doze primeiros códigos, em tela estreita os seis: quem esconde os outros é o CSS
  function ligarCodigos(grade, botao) {
    var rotuloDoBotao = 'Mostrar todos (' + grade.children.length + ')';
    botao.hidden = grade.children.length <= 12;
    botao.textContent = rotuloDoBotao;
    botao.addEventListener('click', function () {
      var abrir = grade.classList.toggle('todos');
      botao.setAttribute('aria-expanded', String(abrir));
      botao.textContent = abrir ? 'Mostrar menos' : rotuloDoBotao;
    });
  }

  // na abertura do site a capa já está na tela, e isto roda antes de os dados do acervo chegarem
  function telaInicio(minha) {
    var capa = document.getElementById('capa');
    if (!capa) { capa = modeloDaCapa.cloneNode(true); trocar(app, capa); }
    var form = capa.querySelector('.busca-grande');
    if (!capa.classList.contains('ligada')) {
      capa.classList.add('ligada');
      ligarBusca(form);
      ligarCodigos(capa.querySelector('.codigos'), capa.querySelector('#todos-os-codigos'));
      capa.insertBefore(blocoRecentes() || document.createTextNode(''), capa.children[1]);
    }
    if (estado) completarCapa(capa);
    vigiarBusca(form);
    definirTitulo('');
    telaPronta(minha);
  }

  function completarCapa(capa) {
    capa.querySelector('.painel').replaceWith(painelAcervo());
    capa.querySelectorAll('.sem-dados').forEach(function (e) { e.remove(); });
  }

  // ---------------------------------------------------------------- cobertura

  var COBERTURA = [
    ['federal', 'Tipo de norma', 'Por tipo de norma, dos atos do Império aos de hoje.'],
    ['estaduais', 'Unidade da federação', 'As assembleias e os governos publicam na internet partes diferentes do que editaram; por isso o começo e o tamanho mudam muito de um estado para outro.'],
    ['municipais', 'Município', null],
    ['reguladores', 'Órgão', 'Portarias, resoluções e instruções de órgãos federais. Quase todas vêm do Diário Oficial da União de 2017 em diante.'],
    ['jurisprudencia', 'Tribunal', 'Súmulas e precedentes que valem para muitos processos, e não todas as decisões. Não estão separados por ano.'],
    ['tratados', 'Assunto', 'Uma seleção de tratados e convenções que o Brasil assinou.']
  ];
  var MUNICIPIO_NA_COBERTURA = 100;  // com menos normas que isso, o município só entra na contagem do estado
  var PRIMEIRA_DECADA = 1890;        // o que vem antes divide a primeira coluna da faixa

  // {ano: normas} de tudo o que está abaixo da pasta; ano impossível é erro de data na origem
  function normasPorAno(no) {
    var soma = new Map(), teto = new Date().getFullYear() + 1;
    (function visitar(n) {
      (n.s || []).forEach(function (f) {
        var ano = anoDe(f);
        if (!ehAno(f)) visitar(f);
        else if (ano >= 1800 && ano <= teto && f.t) soma.set(ano, (soma.get(ano) || 0) + f.t);
      });
    })(no);
    return soma;
  }

  // [[ano, ano], …]: os intervalos sem nenhuma norma entre o primeiro e o último ano
  function anosVazios(anos) {
    var vazios = [];
    for (var k = 1; k < anos.length; k++) if (anos[k] > anos[k - 1] + 1) vazios.push([anos[k - 1] + 1, anos[k] - 1]);
    return vazios;
  }

  function linhaDaCobertura(no, nome, ultimaDecada, comAnos) {
    var porAno = normasPorAno(no), anos = Array.from(porAno.keys()).sort(function (a, b) { return a - b; });
    var porDecada = [], maximo = 0, vazios = anosVazios(anos), quantos = 0;
    for (var d = PRIMEIRA_DECADA - 10; d <= ultimaDecada; d += 10) porDecada.push(0);
    porAno.forEach(function (n, ano) { porDecada[Math.max(0, Math.floor((ano - PRIMEIRA_DECADA) / 10) + 1)] += n; });
    porDecada.forEach(function (n) { if (n > maximo) maximo = n; });
    vazios.forEach(function (v) { quantos += v[1] - v[0] + 1; });
    return el('tr', null,
      el('th', { scope: 'row' }, el('a', { href: '#/p/' + codificar(no.caminho) }, nome)),
      el('td', { class: 'num' }, numeroBR(no.t)),
      !comAnos ? null : [el('td', null, anos.length ? (anos.length > 1 ? anos[0] + ' a ' + anos[anos.length - 1] : String(anos[0])) : '–'),
      el('td', { class: 'faixa-celula' }, anos.length ? el('span', { class: 'faixa', 'aria-hidden': 'true' }, porDecada.map(function (n, k) {
        return el('i', { class: n ? 'calor-' + Math.max(1, Math.ceil(5 * Math.sqrt(n / maximo))) : null,
          title: (k ? 'Década de ' + (PRIMEIRA_DECADA + 10 * (k - 1)) : 'Antes de ' + PRIMEIRA_DECADA) + ': ' + (n ? plural(n, 'norma', 'normas') : 'nenhuma norma') });
      })) : null),
      el('td', { class: 'lacunas' }, !anos.length ? '–' : !quantos ? 'nenhum' : vazios.length <= 2 ?
        vazios.map(function (v) { return v[0] === v[1] ? String(v[0]) : v[0] + ' a ' + v[1]; }).join(', ') :
        el('span', { title: vazios.map(function (v) { return v[0] === v[1] ? v[0] : v[0] + ' a ' + v[1]; }).join(', ') }, plural(quantos, 'ano', 'anos')))]);
  }

  function tabelaDaCobertura(area, coluna, comAnos) {
    var ultimaDecada = Math.floor(new Date().getFullYear() / 10) * 10, municipal = area.n === 'municipais', nos = [], menores = new Map();
    area.s.forEach(function (f) {
      if (!municipal) { nos.push([f, rotulo(f)]); return; }
      (f.s || []).forEach(function (m) {
        if (m.t >= MUNICIPIO_NA_COBERTURA) nos.push([m, rotulo(m) + ' (' + f.n + ')']); else menores.set(f, (menores.get(f) || 0) + 1);
      });
    });
    nos.sort(area.n === 'federal' || area.n === 'jurisprudencia' ? function (a, b) { return ordemDasPastas(a[0], b[0]); } :
      function (a, b) { return municipal ? b[0].t - a[0].t : colacao.compare(a[1], b[1]); });
    var ufs = Array.from(menores.keys()).sort(function (a, b) { return colacao.compare(rotulo(a), rotulo(b)); }), quantos = 0;
    menores.forEach(function (n) { quantos += n; });
    return [
      el('div', { class: 'rolagem', role: 'region', tabindex: '0', 'aria-label': 'Tabela: ' + rotulo(area) },
        el('table', { class: 'cobertura' },
          el('thead', null, el('tr', null, el('th', { scope: 'col' }, coluna), el('th', { scope: 'col', class: 'num' }, 'Normas'),
            comAnos ? ['Período', 'Por década', 'Anos sem norma'].map(function (x) { return el('th', { scope: 'col' }, x); }) : null)),
          el('tbody', null, nos.map(function (x) { return linhaDaCobertura(x[0], x[1], ultimaDecada, comAnos); })))),
      quantos ? el('details', { class: 'tabela-dados' }, el('summary', null, 'Mais ' + plural(quantos, 'município', 'municípios') + ' com poucas normas'),
        el('p', null, 'Têm menos de ' + MUNICIPIO_NA_COBERTURA + ' normas no acervo; de muitos há só a lei orgânica.'),
        el('p', { class: 'fichas' }, ufs.map(function (f) { return el('a', { class: 'ficha-link', href: '#/p/' + codificar(f.caminho) }, rotulo(f) + ' (' + menores.get(f) + ')'); }))) : null];
  }

  function telaCobertura(minha) {
    definirTitulo('O que o acervo cobre');
    var areas = COBERTURA.filter(function (x) { var no = porCaminho.get(x[0]); return no && no.s; });
    trocar(app,
      el('nav', { class: 'trilha', 'aria-label': 'Caminho no acervo' }, el('ol', null, el('li', null, el('a', { href: '#/' }, 'Início')))),
      el('header', { class: 'cabeca' }, el('h1', null, 'O que o acervo cobre'),
        el('p', { class: 'descricao' }, 'O acervo tem ' + plural(estado.total, 'norma', 'normas') + ', mas não tem tudo. Aqui está de que anos são as normas de cada lugar e em que anos não há nenhuma. ' +
          'Se a busca não achar uma norma, ela pode existir e ainda não estar aqui.')),
      areas.map(function (x) {
        var no = porCaminho.get(x[0]), id = 't-cob-' + x[0], municipal = x[0] === 'municipais', comAnos = normasPorAno(no).size > 0;
        return el('section', { class: 'bloco', 'aria-labelledby': id },
          el('div', { class: 'bloco-cabeca' }, el('h2', { id: id }, rotulo(no)), !comAnos ? null : el('p', { class: 'legenda-calor', 'aria-hidden': 'true' }, 'menos',
            [1, 2, 3, 4, 5].map(function (n) { return el('i', { class: 'calor-' + n }); }), 'mais normas na década')),
          el('p', { class: 'cobertura-nota' }, municipal ? 'Os municípios com pelo menos ' + MUNICIPIO_NA_COBERTURA + ' normas, do maior para o menor.' : x[2]),
          tabelaDaCobertura(no, x[1], comAnos));
      }));
    telaPronta(minha);
  }

  // ---------------------------------------------------------------- pastas

  var colacao = new Intl.Collator('pt-BR', { numeric: true, sensitivity: 'base' });

  // Ordem das pastas de tipo: a hierarquia das normas e, na jurisprudência, a dos tribunais. O que
  // não está aqui (UFs, municípios, órgãos e os demais tipos) vai em ordem alfabética, depois.
  var TIPOS = ['constituicao', 'constituicoes-historicas', 'emendas-constitucionais', 'leis-constitucionais', 'atos-institucionais', 'lei-organica', 'emendas-lei-organica',
    'atos-complementares', 'leis-complementares', 'leis-ordinarias', 'leis-delegadas', 'leis-promulgadas', 'medidas-provisorias', 'decretos-lei', 'decretos-lei-complementares',
    'decretos-legislativos', 'decretos', 'decretos-nao-numerados', 'resolucoes', 'resolucoes-senado', 'resolucoes-camara', 'resolucoes-congresso',
    'codigos', 'codigo-tributario', 'plano-diretor', 'stf', 'stj', 'tst', 'outros-tribunais', 'tnu', 'sumulas-vinculantes', 'sumulas',
    'repercussao-geral', 'relevancia', 'repetitivos', 'irdr', 'assuncao-de-competencia', 'controle-concentrado', 'orientacoes-jurisprudenciais',
    'uniformizacao', 'regulamentos', 'regimentos'];
  // na jurisprudência, os tribunais de cada ramo; o que não está em nenhum fica no primeiro grupo
  var RAMOS = [['Tribunais superiores', null], ['Justiça Federal', /^(?:tnu|trf\d+)$/], ['Justiça dos estados e do Distrito Federal', /^tj/], ['Justiça do Trabalho', /^trt\d+$/]];

  function ordemDasPastas(a, b) {
    var x = TIPOS.indexOf(a.n), y = TIPOS.indexOf(b.n);
    if (x !== y && (x >= 0 || y >= 0)) return x < 0 ? 1 : y < 0 ? -1 : x - y;
    return colacao.compare(rotulo(a), rotulo(b));
  }

  function tituloDasSubpastas(no) {
    var p = no.caminho ? no.caminho.split('/') : [];
    if (p[0] === 'estaduais' || p[0] === 'municipais') {
      if (p.length === 1) return 'Unidades da federação';
      return p[0] === 'municipais' && p.length === 2 ? 'Municípios' : 'Tipos de norma';
    }
    if (p[0] === 'federal') return 'Tipos de norma';
    if (p[0] === 'reguladores') return p.length === 1 ? 'Órgãos' : 'Tipos de ato';
    if (p[0] === 'jurisprudencia') return p.length === 1 ? 'Tribunais' : 'Tipos de precedente';
    return 'Pastas';
  }

  function telaPasta(caminho, params, minha) {
    var no = porCaminho.get(caminho);
    if (!no) { naoEncontrado('Esta pasta não existe no acervo publicado.', minha); return; }
    contexto = no === arvore ? null : no;
    definirTitulo(nomeDaPasta(no) || 'Acervo');
    var lista = no.q ? el('div', null, esqueleto('Carregando as normas…')) : null;
    trocar(app,
      trilha(no.pai),
      el('header', { class: 'cabeca' },
        el('h1', null, tituloDaPasta(no)),
        el('p', { class: 'cabeca-sub' }, el('span', { class: 'contador' }, plural(no.t, 'norma', 'normas')),
          no.s && no !== arvore ? el('a', { class: 'ligacao', href: '#/busca?em=' + encodeURIComponent(caminho) }, icone('lupa'), 'Buscar só nesta pasta') : null),
        no.d ? el('p', { class: 'descricao' }, no.d) : null),
      no.s ? blocoSubpastas(no) : null,
      lista ? el('section', { class: 'bloco', 'aria-label': 'Normas desta pasta' },
        no.s ? el('div', { class: 'bloco-cabeca' }, el('h2', null, 'Normas nesta pasta')) : null, lista) : null);
    cabecaPronta(minha);
    if (!lista) { telaPronta(minha); return; }
    obterJSON(arquivoPasta(caminho)).then(function (dados) {
      if (minha !== rota) return;
      montarLista(lista, no, dados, params);
      telaPronta(minha);
    }).catch(function (e) {
      talvezVersaoNova(e);
      if (minha !== rota) return;
      erro(lista, 'Não foi possível carregar as normas desta pasta.', e, refazer(function () { telaPasta(caminho, params, minha); }));
      telaPronta(minha);
    });
  }

  function ramoDoTribunal(no) {
    for (var k = 1; k < RAMOS.length; k++) if (RAMOS[k][1].test(no.n)) return k;
    return 0;
  }

  function blocoSubpastas(no) {
    var anos = [], outras = [], blocos = [], tribunais = no.caminho === 'jurisprudencia';
    no.s.forEach(function (f) { (ehAno(f) ? anos : outras).push(f); });
    if (outras.length) {
      outras.sort(ordemDasPastas);
      var titulo = tituloDasSubpastas(no);
      var itens = outras.map(function (f) {
        var nome = tribunais && nomeDoTribunal(f.n.toUpperCase());
        return el('li', null, el('a', { class: 'subpasta', href: '#/p/' + codificar(f.caminho) },
          el('span', null, rotulo(f), nome ? el('small', null, nome.replace(/^Tribunal Regional .* da /, '') + jurisdicaoDaRegiao(f.n.toUpperCase())) : null),
          el('span', { class: 'num' }, numeroBR(f.t), el('span', { class: 'visualmente-oculto' }, f.t === 1 ? ' norma' : ' normas'))));
      });
      var grupos = (tribunais ? RAMOS : [['']]).map(function (r, k) {
        var ul = el('ul', { class: 'subpastas' + (tribunais ? ' tribunais' : '') }, itens.filter(function (li, i) { return !tribunais || ramoDoTribunal(outras[i]) === k; }));
        return el('div', null, r[0] ? el('h3', { class: 'decada' }, r[0]) : null, ul);
      }).filter(function (g) { return g.lastChild.firstChild; });
      var cabeca = el('div', { class: 'bloco-cabeca' }, el('h2', null, titulo));
      var nenhuma = el('p', { class: 'vazio', hidden: true }, 'Nenhuma pasta com esse nome.');
      if (outras.length > 15) {
        var chaves = outras.map(function (f, k) { return semPontuacao(f.n + ' ' + itens[k].querySelector('span').textContent); });
        var campo = el('input', { id: 'filtro-pastas', type: 'search', placeholder: 'Filtrar por nome', autocomplete: 'off', spellcheck: 'false' });
        var tempo = 0;
        campo.addEventListener('input', function () {
          var palavras = semPontuacao(campo.value).split(' ').filter(Boolean), visiveis = 0;
          itens.forEach(function (li, k) {
            var passa = palavras.every(function (p) { return chaves[k].indexOf(p) >= 0; });
            li.hidden = !passa;
            if (passa) visiveis++;
          });
          grupos.forEach(function (g) { g.hidden = !g.querySelector('li:not([hidden])'); });
          nenhuma.hidden = visiveis > 0;
          clearTimeout(tempo);
          tempo = setTimeout(function () { anunciar(plural(visiveis, 'pasta', 'pastas') + (palavras.length ? ' de ' + outras.length : '')); }, 500);
        });
        limpezas.push(function () { clearTimeout(tempo); });
        cabeca.appendChild(el('div', { class: 'campo' }, icone('lupa'),
          el('label', { class: 'visualmente-oculto', for: 'filtro-pastas' }, 'Filtrar ' + titulo.toLowerCase() + ' por nome'), campo));
      }
      blocos.push(el('section', { class: 'bloco' }, cabeca, grupos, nenhuma));
    }
    if (anos.length) {
      anos.sort(function (a, b) { return Number(b.n) - Number(a.n); });
      var maximo = 0, porDecada = new Map(), grade = [];
      anos.forEach(function (f) {
        if (f.t > maximo) maximo = f.t;
        var d = Math.floor(Number(f.n) / 10) * 10;
        if (!porDecada.has(d)) porDecada.set(d, []);
        porDecada.get(d).push(f);
      });
      // o fundo do ano escurece com o volume (raiz quadrada, para os anos pequenos não sumirem);
      // o número ao lado diz o valor exato
      porDecada.forEach(function (lista, d) {
        if (anos.length > 12) grade.push(el('h3', { class: 'decada' }, 'Década de ' + d));
        grade.push(el('ul', { class: 'anos' }, lista.map(function (f) {
          var calor = anos.length > 1 && f.t ? Math.max(1, Math.ceil(5 * Math.sqrt(f.t / maximo))) : 0;
          return el('li', null, el('a', { class: 'ano' + (calor ? ' calor-' + calor : ''), href: '#/p/' + codificar(f.caminho) },
            el('b', null, f.n), el('small', null, numeroBR(f.t), el('span', { class: 'visualmente-oculto' }, f.t === 1 ? ' norma' : ' normas'))));
        })));
      });
      blocos.push(el('section', { class: 'bloco' },
        el('div', { class: 'bloco-cabeca' }, el('h2', null, 'Por ano'),
          anos.length > 1 ? el('p', { class: 'legenda-calor', 'aria-hidden': 'true' }, 'menos',
            [1, 2, 3, 4, 5].map(function (n) { return el('i', { class: 'calor-' + n }); }), 'mais normas') : null),
        grade));
    }
    return blocos;
  }

  var ORDENS = [
    ['data-desc', 'Mais recentes'], ['data-asc', 'Mais antigas'], ['numero-asc', 'Número crescente'],
    ['numero-desc', 'Número decrescente'], ['titulo', 'Título (A–Z)']
  ];

  function numeroDe(doc) { var m = /\d[\d.]*/.exec(doc[4] || doc[1] || ''); return m ? Number(m[0].replace(/\./g, '')) : Infinity; }

  // A norma anterior e a seguinte da pasta, pelo número: a ordem do catálogo é a do nome do arquivo (1, 10, 100, 2).
  // A norma sem número próprio fica depois das numeradas, na ordem do arquivo, que é a da data. A pasta de um tribunal
  // junta classes diferentes (ADI, ADC, ADPF), cada uma com a sua numeração: a vizinha é a da mesma classe.
  function vizinhasPeloNumero(docs, indice, porClasse) {
    function classe(doc) { return /^\D*/.exec(doc[0])[0]; }
    function numero(doc) {
      var m = /\d[\d.]*/.exec(doc[4] || '');
      return m ? Number(m[0].replace(/\./g, '')) : Infinity;
    }
    var minha = numero(docs[indice]), anterior = -1, seguinte = -1, na = 0, ns = 0;
    docs.forEach(function (doc, k) {
      if (k === indice || (porClasse && classe(doc) !== classe(docs[indice]))) return;
      var n = numero(doc);
      if (n < minha || (n === minha && k < indice)) {
        if (anterior < 0 || n >= na) { anterior = k; na = n; }
      } else if (seguinte < 0 || n < ns) { seguinte = k; ns = n; }
    });
    return [docs[anterior] || null, docs[seguinte] || null];
  }

  function comparador(ordem) {
    if (ordem === 'titulo') return function (a, b) { return colacao.compare(a.doc[1], b.doc[1]); };
    var porNumero = function (a, b) { return a.num - b.num || colacao.compare(a.doc[0], b.doc[0]); };
    if (ordem === 'numero-asc') return porNumero;
    if (ordem === 'numero-desc') return function (a, b) { return -porNumero(a, b); };
    var sinal = ordem === 'data-asc' ? 1 : -1;
    return function (a, b) {
      if (a.doc[3] !== b.doc[3]) {
        if (!a.doc[3]) return 1;
        if (!b.doc[3]) return -1;
        return sinal * (a.doc[3] < b.doc[3] ? -1 : 1);
      }
      return sinal * porNumero(a, b);
    };
  }

  // Lista de uma pasta: filtro instantâneo e ordem, ambos guardados na URL (replaceState, sem criar
  // entrada no histórico), e "Mostrar mais" em passos; o Voltar repõe quantas estavam à mostra.
  function montarLista(alvo, no, dados, params) {
    var itens = dados.docs.map(function (doc, k) {
      return { doc: doc, k: k, num: numeroDe(doc), busca: null };
    });
    var filtro = el('input', { id: 'filtro-lista', type: 'search', placeholder: 'Número ou palavra', autocomplete: 'off', spellcheck: 'false', value: params.get('filtro') || '' });
    var ordem = el('select', { id: 'ordem-lista' }, ORDENS.map(function (o) { return el('option', { value: o[0] }, o[1]); }));
    ordem.value = ORDENS.some(function (o) { return o[0] === params.get('ordem'); }) ? params.get('ordem') : 'data-desc';
    var contador = el('p', { class: 'contador' });
    var ul = el('ul', { class: 'normas' });
    var mais = el('div', { class: 'mais' });
    var visiveis = [], mostrados = 0;
    var guardado = nav.restaurar && nav.restaurar.extra ? nav.restaurar.extra.mostrados || 0 : 0;

    function aplicar() {
      var palavras = normalizar(filtro.value).split(/[^a-z0-9]+/).filter(Boolean);
      visiveis = itens.filter(function (it) {
        if (!palavras.length) return true;
        if (it.busca === null) it.busca = normalizar(it.doc[1] + ' ' + it.doc[2] + ' ' + it.doc[4] + ' ' + it.doc[0]);
        return palavras.every(function (p) { return it.busca.indexOf(p) >= 0; });
      });
      visiveis.sort(comparador(ordem.value));
      contador.textContent = palavras.length ? numeroBR(visiveis.length) + ' de ' + plural(itens.length, 'norma', 'normas') : '';
      trocar(ul);
      mostrados = 0;
      mostrar(Math.max(PASSO_LISTA, guardado));
      guardado = 0;
    }

    function mostrar(quantas) {
      var re = regexFiltro(filtro.value);
      var fim = Math.min(visiveis.length, mostrados + quantas);
      var frag = document.createDocumentFragment(), primeira = null;
      for (var k = mostrados; k < fim; k++) {
        var li = itemNorma(no.caminho, visiveis[k].doc, visiveis[k].k, dados, re, null);
        if (!primeira) primeira = li;
        frag.appendChild(li);
      }
      ul.appendChild(frag);
      mostrados = fim;
      trocar(mais);
      if (mostrados < visiveis.length) {
        var passo = Math.min(PASSO_LISTA, visiveis.length - mostrados);
        mais.append(el('button', { class: 'botao', type: 'button', onclick: function () {
          var nova = mostrar(PASSO_LISTA);  // o botão some: o foco segue para a primeira norma nova
          if (nova) nova.querySelector('a.norma-titulo').focus();
        } }, 'Mostrar mais ' + numeroBR(passo)), el('span', null, numeroBR(mostrados) + ' de ' + numeroBR(visiveis.length)));
      } else if (!visiveis.length) {
        var digitado = filtro.value.trim();
        mais.append(el('div', { class: 'vazio' },
          el('strong', null, 'Nenhuma norma desta pasta tem “' + digitado + '” no título, na ementa ou no número.'),
          el('p', { class: 'acoes-vazio' },
            el('button', { class: 'botao', type: 'button', onclick: function () { filtro.value = ''; aplicar(); sincronizar(); filtro.focus(); } }, 'Limpar o filtro'),
            el('a', { class: 'botao', href: '#/busca?q=' + encodeURIComponent(digitado) }, 'Buscar “' + digitado + '” no acervo inteiro'))));
      }
      return primeira;
    }

    function sincronizar() {
      var p = [];
      if (filtro.value.trim()) p.push('filtro=' + encodeURIComponent(filtro.value.trim()));
      if (ordem.value !== 'data-desc') p.push('ordem=' + ordem.value);
      try { history.replaceState(history.state, '', '#/p/' + codificar(no.caminho) + (p.length ? '?' + p.join('&') : '')); } catch (e) { /* a URL fica como estava */ }
    }

    var atraso = 0;
    filtro.addEventListener('input', function () {
      clearTimeout(atraso);
      atraso = setTimeout(function () { aplicar(); sincronizar(); anunciar(contador.textContent || plural(itens.length, 'norma', 'normas')); }, 160);
    });
    // saindo da tela com o filtro recém-digitado, o atraso pendente reescreveria o endereço da tela seguinte
    limpezas.push(function () { clearTimeout(atraso); });
    ordem.addEventListener('change', function () { aplicar(); sincronizar(); });
    telaAtual = { estado: function () { return { mostrados: mostrados }; } };
    trocar(alvo,
      el('div', { class: 'ferramentas' },
        itens.length >= 8 ? el('div', { class: 'rotulado' }, el('label', { for: 'filtro-lista' }, 'Filtrar esta lista'), el('div', { class: 'campo' }, icone('lupa'), filtro)) : null,
        itens.length >= 2 ? el('div', { class: 'rotulado' }, el('label', { for: 'ordem-lista' }, 'Ordenar por'), ordem) : null,
        contador),
      dados.docs.some(function (d) { return d[6] & (SEM_VIGOR | OCR | PENDENTE); }) ? legendaSelos() : null,
      ul, mais);
    aplicar();
  }

  function regexFiltro(valor) {
    var palavras = normalizar(valor || '').split(/[^a-z0-9]+/).filter(Boolean);
    if (!palavras.length) return null;
    return new RegExp('()(' + palavras.map(function (p) { return /^\d+$/.test(p) ? p.split('').join('\\.?') : p; }).join('|') + ')', 'g');
  }

  // [marca, classe, ícone, o que se lê no selo, explicação]
  var SELOS = [
    [SEM_VIGOR, 'vigor', 'sem-vigor', 'Sem vigor', 'A fonte oficial informa que a norma foi revogada ou não está em vigor.'],
    [OCR, 'ocr', 'ocr', 'OCR', 'Texto lido por OCR de um documento escaneado: pode ter erros de reconhecimento.'],
    [PENDENTE, 'pendente', 'incompleto', 'Pode estar incompleto', 'O texto ainda não foi conferido por inteiro: pode faltar um anexo ou uma imagem.']
  ];

  // o selo já diz o que é; o title só repete a explicação para quem usa mouse (a legenda da lista e
  // os avisos da norma dizem o mesmo para todos)
  function selos(marcas, pendencia) {
    return SELOS.map(function (s) {
      return marcas & s[0] ? el('span', { class: 'selo ' + s[1], title: s[0] === PENDENTE && pendencia ? pendencia : s[4] }, icone(s[2]), s[3]) : null;
    });
  }

  function legendaSelos() {
    return el('details', { class: 'legenda-selos' }, el('summary', null, 'O que os selos querem dizer'),
      el('dl', null, SELOS.map(function (s) {
        return el('div', null, el('dt', null, el('span', { class: 'selo ' + s[1] }, icone(s[2]), s[3])), el('dd', null, s[4]));
      })));
  }

  // item de lista: doc = [arquivo, título, resumo, data, número, índice do tipo, marcas]; k é a
  // posição da norma na pasta
  function itemNorma(pasta, doc, k, dados, re, noDaPasta) {
    var caminho = caminhoDe(pasta, doc[0] + '.md');
    var doTexto = doc[6] & INICIO_DO_TEXTO;
    var tipo = dados.tipos[doc[5]];
    var titulo = semMarcas(doc[1]), resumo = semMarcas(doc[2]);
    return el('li', { class: 'norma' },
      el('span', { class: 'norma-data' }, doc[3] ? dataBR(doc[3]) : ''),
      el('div', { class: 'norma-corpo' },
        noDaPasta && noDaPasta !== arvore ? el('a', { class: 'norma-local', href: '#/p/' + codificar(noDaPasta.caminho) }, nomeDaPasta(noDaPasta)) : null,
        el('a', { class: 'norma-titulo' + (caixaAlta(titulo) ? ' caixa-alta' : ''), href: linkDeLeitura(caminho, doc[6]) }, realce(titulo, re)),
        resumo ? el('p', { class: 'norma-resumo' + (doTexto ? ' do-texto' : '') + (caixaAlta(resumo) ? ' caixa-alta' : '') },
          doTexto ? el('span', { class: 'visualmente-oculto' }, 'Início do texto: ') : null, realce(resumo, re)) : null,
        el('p', { class: 'norma-meta' },
          doc[3] && titulo.indexOf(dataBR(doc[3])) < 0 ? el('span', { class: 'so-celular' }, dataBR(doc[3])) : null,
          tipo && dados.tipos.length > 1 && titulo.toLowerCase().indexOf(tipo.toLowerCase()) !== 0 ? el('span', null, tipo) : null,
          selos(doc[6], dados.pend && dados.pend[k]))));
  }

  // marca no texto os trechos que casam com re, sem diferenciar caixa e acentos
  function realce(texto, re) {
    if (!re || !texto) return texto || '';
    var norm = '', mapa = [];
    for (var i = 0; i < texto.length; i++) {
      var c = semAcento(texto[i].toLowerCase());
      for (var k = 0; k < c.length; k++) { norm += c[k]; mapa.push(i); }
    }
    mapa.push(texto.length);
    var frag = document.createDocumentFragment(), ultimo = 0, m;
    re.lastIndex = 0;
    while ((m = re.exec(norm))) {
      if (!m[0].length) { re.lastIndex++; continue; }
      var ini = mapa[m.index + m[1].length], fim = mapa[m.index + m[0].length];
      if (ini < ultimo) continue;
      if (ini > ultimo) frag.appendChild(document.createTextNode(texto.slice(ultimo, ini)));
      frag.appendChild(el('mark', null, texto.slice(ini, fim)));
      ultimo = fim;
    }
    if (ultimo < texto.length) frag.appendChild(document.createTextNode(texto.slice(ultimo)));
    return frag;
  }

  // ---------------------------------------------------------------- documento

  var CAMPOS = {
    tipo: 'Tipo', tipo_na_fonte: 'Tipo na fonte', numero: 'Número', data: 'Data', situacao: 'Situação',
    revogada: 'Revogada', vigente_fonte: 'Vigente na fonte', publicacao: 'Publicação', data_publicacao: 'Data de publicação',
    edicao: 'Edição', orgao: 'Órgão', tribunal: 'Tribunal', uf: 'UF', municipio: 'Município', codigo_ibge: 'Código IBGE',
    urn: 'URN', versao_texto: 'Versão do texto', texto_conferido_em: 'Conferido com o Planalto em', fonte: 'Fonte oficial', fonte_texto: 'Fonte do texto',
    atualizacao_fonte: 'Atualização na fonte', baixado_em: 'Baixado em', observacao_fonte: 'Observação da fonte',
    anexos_transcritos: 'Anexos transcritos', anexos_nao_transcritos: 'Anexos não transcritos',
    imagens_nao_transcritas: 'Imagens não transcritas', publicacoes_posteriores: 'Publicações posteriores',
    forca_legal_fonte: 'Situação na base do Senado'
  };
  var NAO_MOSTRAR = { titulo: 1, ementa: 1 };
  var MESES_POR_EXTENSO = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'];
  var MESES_ABREVIADOS = ['jan.', 'fev.', 'mar.', 'abr.', 'maio', 'jun.', 'jul.', 'ago.', 'set.', 'out.', 'nov.', 'dez.'];
  var UFS = {
    AC: 'Acre', AL: 'Alagoas', AP: 'Amapá', AM: 'Amazonas', BA: 'Bahia', CE: 'Ceará', DF: 'Distrito Federal', ES: 'Espírito Santo',
    GO: 'Goiás', MA: 'Maranhão', MT: 'Mato Grosso', MS: 'Mato Grosso do Sul', MG: 'Minas Gerais', PA: 'Pará', PB: 'Paraíba', PR: 'Paraná',
    PE: 'Pernambuco', PI: 'Piauí', RJ: 'Rio de Janeiro', RN: 'Rio Grande do Norte', RS: 'Rio Grande do Sul', RO: 'Rondônia', RR: 'Roraima',
    SC: 'Santa Catarina', SP: 'São Paulo', SE: 'Sergipe', TO: 'Tocantins'
  };
  var TRIBUNAIS = {
    STF: 'Supremo Tribunal Federal', STJ: 'Superior Tribunal de Justiça', TST: 'Tribunal Superior do Trabalho', STM: 'Superior Tribunal Militar',
    TNU: 'Turma Nacional de Uniformização', TCU: 'Tribunal de Contas da União', TJDFT: 'Tribunal de Justiça do Distrito Federal e dos Territórios'
  };
  // os estados de cada tribunal regional, na ordem do número dele
  var REGIOES = {
    TRF: ['AC, AM, AP, BA, DF, GO, MA, MT, PA, PI, RO, RR e TO', 'ES e RJ', 'MS e SP', 'PR, RS e SC', 'AL, CE, PB, PE, RN e SE', 'MG'],
    TRT: ['RJ', 'SP, capital e litoral', 'MG', 'RS', 'BA', 'PE', 'CE', 'AP e PA', 'PR', 'DF e TO', 'AM e RR', 'SC', 'PB', 'AC e RO', 'SP, interior', 'MA', 'ES',
      'GO', 'AL', 'SE', 'RN', 'PI', 'MT', 'MS']
  };

  function nomeDoTribunal(sigla) {
    var regiao = /^(TRF|TRT)(\d+)$/.exec(sigla), uf = /^TJ([A-Z]{2})$/.exec(sigla);
    if (regiao) return 'Tribunal Regional ' + (regiao[1] === 'TRF' ? 'Federal' : 'do Trabalho') + ' da ' + regiao[2] + 'ª Região';
    return uf && DO_ESTADO[uf[1]] ? 'Tribunal de Justiça ' + doEstado(uf[1]) : TRIBUNAIS[sigla] || '';
  }

  function jurisdicaoDaRegiao(sigla) {
    var m = /^(TRF|TRT)(\d+)$/.exec(sigla), estados = m && REGIOES[m[1]][m[2] - 1];
    return estados ? ' (' + estados + ')' : '';
  }

  function valorYaml(bruto) {
    var v = bruto.trim();
    if (!v || v === 'null' || v === '~') return null;
    if (v === 'true') return true;
    if (v === 'false') return false;
    if (v[0] === '"') { try { return JSON.parse(v); } catch (e) { return v.replace(/^"|"$/g, ''); } }
    if (v[0] === "'" && v.length > 1 && v[v.length - 1] === "'") return v.slice(1, -1).replace(/''/g, "'");
    return v;
  }

  function lerCabecalho(texto) {
    function lido(campos, ordem, inteiro) {
      var corpo = ocultarCpf(inteiro);
      return { campos: campos, ordem: ordem, corpo: corpo, ocultouCpf: corpo !== inteiro };
    }
    texto = texto.replace(INVISIVEIS, '');
    if (texto.slice(0, 3) !== '---') return lido({}, [], texto);
    var re = /\n---[ \t]*\r?(?:\n|$)/g;
    re.lastIndex = 3;
    var m = re.exec(texto);
    if (!m) return lido({}, [], texto);
    var campos = {}, ordem = [];
    texto.slice(3, m.index).split(/\r?\n/).forEach(function (linha) {
      var c = /^([A-Za-z_][\w-]*):[ \t]?(.*)$/.exec(linha);
      if (c) { campos[c[1]] = valorYaml(/^["']?https?:/.test(c[2]) ? c[2] : ocultarCpf(c[2])); ordem.push(c[1]); }
    });
    return lido(campos, ordem, texto.slice(m.index + m[0].length));
  }

  var textos = [];                // as últimas normas lidas: voltar a uma delas não espera a rede

  function obterTexto(caminho) {
    for (var k = 0; k < textos.length; k++) if (textos[k].caminho === caminho) return Promise.resolve(textos[k].texto);
    return fetch(urlTexto(caminho)).then(function (r) {
      if (!r.ok) { var e = new Error('HTTP ' + r.status + ' ao ler ' + caminho); e.status = r.status; throw e; }
      return r.text();
    }).then(function (texto) {
      var soma = 0;
      textos.unshift({ caminho: caminho, texto: texto });
      textos = textos.filter(function (t, i) { soma += t.texto.length; return i === 0 || (i < 6 && soma < 6e6); });
      return texto;
    });
  }

  function posicaoNaPasta(dados, stem) {
    for (var k = 0; k < dados.docs.length; k++) if (dados.docs[k][0] === stem) return k;
    return -1;
  }

  // a ementa que a fonte traz em maiúsculas, em letras normais: a da lista, ou a de dados.inteiras se a lista a corta
  function ementaLegivel(dados, k) {
    var doc = dados.docs[k];
    if (!(doc[6] & EM_MAIUSCULAS) || doc[6] & INICIO_DO_TEXTO) return '';
    return dados.inteiras && dados.inteiras[k] || (/…$/.test(doc[2]) ? '' : doc[2]);
  }

  // a página própria da norma também registra: ver registrarRecente() em pagina.js
  function registrarRecente(caminho, titulo, ementa, marcas) {
    var lista = recentesGuardados().filter(function (r) { return r.c !== caminho; });
    lista.unshift({ c: caminho, t: titulo, e: ementa ? (ementa.length > 140 ? ementa.slice(0, 139).trim() + '…' : ementa) : '', p: marcas & TEM_PAGINA ? 1 : 0 });
    gravar('recentes', lista.slice(0, MAX_RECENTES));
  }

  // linha acima do título: tipo, data, lugar e selos
  function linhaMeta(alvo, tipo, data, lugar, marcas, pendencia) {
    trocar(alvo, tipo ? el('span', null, tipo) : null, data ? el('span', null, data) : null, lugar ? el('span', null, lugar) : null, selos(marcas, pendencia));
  }

  function telaDocumento(caminho, params, minha) {
    if (!caminhoValido(caminho)) { naoEncontrado('Este endereço não é de uma norma do acervo.', minha); return; }
    var corte = caminho.lastIndexOf('/');
    var pasta = corte >= 0 ? caminho.slice(0, corte) : '';
    var arquivo = caminho.slice(corte + 1), stem = arquivo.replace(/\.md$/, '');
    var no = porCaminho.get(pasta);
    contexto = no && no !== arvore ? no : null;
    var ctx = {
      caminho: caminho, pasta: pasta, stem: stem, no: no, params: params, minha: minha,
      meta: el('p', { class: 'doc-meta' }), titulo: el('h1'), ementa: el('p', { class: 'ementa', hidden: true }),
      cabeca: el('header', { class: 'doc-cabeca' }), corpo: el('div', { class: 'doc-corpo' }, esqueleto('Carregando o texto…', 4))
    };
    // vindo de uma lista, o catálogo da pasta já está na memória: título e ementa saem na hora
    var previa = no && no.q ? prontos.get(arquivoPasta(pasta)) : null;
    var k = previa ? posicaoNaPasta(previa, stem) : -1;
    if (k >= 0) {
      var doc = previa.docs[k];
      ctx.titulo.textContent = semMarcas(doc[1]);
      linhaMeta(ctx.meta, previa.tipos[doc[5]], doc[3] ? dataBR(doc[3]) : '', '', doc[6], previa.pend && previa.pend[k]);
      if (doc[2] && !(doc[6] & INICIO_DO_TEXTO)) { ctx.ementa.textContent = semMarcas(ementaLegivel(previa, k) || doc[2]); ctx.ementa.hidden = false; }
    }
    definirTitulo(ctx.titulo.textContent || stem);
    anexar(ctx.cabeca, [ctx.meta, ctx.titulo, ctx.ementa]);
    trocar(app, el('div', { class: 'doc' }, trilha(no), ctx.cabeca, ctx.corpo));
    docAberto = { caminho: caminho, pronto: false, irPara: null };
    if (k >= 0) cabecaPronta(minha);
    var pPasta = no && no.q ? obterJSON(arquivoPasta(pasta)).catch(function (e) { talvezVersaoNova(e); return null; }) : Promise.resolve(null);
    var pRelacoes = no && no.x ? obterJSON(arquivoRelacoes(pasta)).catch(function (e) { talvezVersaoNova(e); return null; }) : Promise.resolve(null);
    Promise.all([obterTexto(caminho), pPasta, pRelacoes]).then(function (r) {
      if (minha === rota) montarDocumento(ctx, r[0], r[1], lerRelacoes(r[2], stem, pasta.split('/')[0]));
    }).catch(function (e) {
      if (minha !== rota) return;
      var sumiu = e && e.status === 404;
      if (!ctx.titulo.textContent) ctx.titulo.textContent = sumiu ? 'Norma não encontrada' : 'Não foi possível abrir esta norma';
      erro(ctx.corpo, sumiu ? 'Este arquivo não existe na versão publicada do acervo.' : 'O texto desta norma não chegou.', e,
        sumiu ? null : refazer(function () { telaDocumento(caminho, params, minha); }),
        sumiu ? 'O endereço pode estar errado, ou a norma mudou de pasta. Procure-a pela busca ou volte pela trilha acima.' : null);
      telaPronta(minha);
    });
  }

  // referência no modelo da ABNT NBR 6023 (jurisdição, epígrafe, ementa, publicação, endereço e data
  // de acesso); a jurisdição sai da pasta e do cabeçalho, e fica de fora quando não dá para saber
  function referencia(c, caminho, titulo, ementa, endereco) {
    var p = caminho.split('/'), autor = '', hoje = new Date();
    if (caminho === 'constituicao.md') { autor = 'BRASIL. [Constituição (1988)]'; titulo = 'Constituição da República Federativa do Brasil de 1988'; }
    else if (p[0] === 'federal' || p[0] === 'tratados') autor = 'BRASIL';
    else if (p[0] === 'estaduais' && UFS[p[1]]) autor = UFS[p[1]].toUpperCase() + (p[1] === 'SP' || p[1] === 'RJ' ? ' (Estado)' : '');
    else if (p[0] === 'municipais' && c.municipio) autor = String(c.municipio).toUpperCase() + ' (' + (c.uf || p[1]) + ')';
    else if (p[0] === 'reguladores') autor = 'BRASIL' + (c.orgao ? '. ' + String(c.orgao).split('/').map(function (x) { return x.trim(); }).join('. ') : '');
    else if (p[0] === 'jurisprudencia') autor = 'BRASIL' + (c.tribunal ? '. ' + (nomeDoTribunal(String(c.tribunal).toUpperCase()) || c.tribunal) : '');
    var epigrafe = titulo.replace(/,?\s+de\s+(\d{1,2})\/(\d{1,2})\/(\d{4})\s*$/i, function (tudo, d, m, a) {
      var mes = MESES_POR_EXTENSO[Number(m) - 1];
      return mes ? ', de ' + (Number(d) === 1 ? '1º' : Number(d)) + ' de ' + mes + ' de ' + a : tudo;
    });
    var fonte = /^https?:\/\//.test(c.fonte || '') ? c.fonte : endereco;
    return [autor, epigrafe, ementa, c.publicacao, 'Disponível em: ' + fonte,
      'Acesso em: ' + hoje.getDate() + ' ' + MESES_ABREVIADOS[hoje.getMonth()] + ' ' + hoje.getFullYear()]
      .filter(Boolean).map(function (x) { return String(x).replace(/\s+/g, ' ').trim().replace(/[.\s]+$/, ''); }).join('. ') + '.';
  }

  // a mesma regra de sem_vigor() em scripts/catalogo_site.py; `revogada: false` com a base do Senado dizendo "NotInForce" é a
  // revogação que outro ato desfez, conferida à mão
  function semVigorNaBaseDoSenado(c) { return /NotInForce/.test(String(c.forca_legal_fonte || '')); }
  function semVigorNoCabecalho(c) {
    return c.revogada === true || c.vigente_fonte === false || semVigorNaBaseDoSenado(c) && c.revogada !== false;
  }

  function valorFicha(chave, v) {
    if (chave === 'forca_legal_fonte') return /NotInForce/.test(String(v)) ? 'sem vigor' : String(v);
    if (v === true) return 'sim';
    if (v === false) return 'não';
    var s = String(v);
    if (/^https?:\/\/\S/.test(s)) return externo(s, s);  // há fontes com espaço na URL
    if (/^\d{4}-\d{2}-\d{2}$/.test(s) && /data|baixado|_em$/.test(chave)) return dataBR(s);
    return semMarcas(s);
  }

  // "5", "5º", "art. 5º-A", "5a" ou "1.040" -> "5", "5", "5-a", "5-a", "1040"
  function idDoArtigo(valor) {
    var v = String(valor || '').toLowerCase(), ato = /\badct\b/.test(v) ? 'adct-' : '';  // "97 do ADCT", "ADCT 97"
    v = v.replace(/[\s,-]*(?:d[oe]\s+)?\badct\b[\s,-]*/, '').replace(/^\s*art(?:igo)?\.?\s*/, '').trim();
    var m = /^(\d{1,3}(?:\.\d{3})+|\d+)\s*(?:[º°]|o\b)?\.?\s*(?:[-–]?\s*([a-z]))?$/.exec(v);
    return m ? ato + Number(m[1].replace(/\./g, '')) + (m[2] ? '-' + m[2] : '') : null;
  }

  // "adct-107-a" -> "107-A do ADCT"
  function nomeDoArtigo(id) {
    return String(id).replace(/^adct-/i, '').toUpperCase() + (/^adct-/i.test(id) ? ' do ADCT' : '');
  }

  // o nome da norma, e a procura, à mão quando o título sai da tela
  function ligarFaixa(h1, titulo, ementa, procurar) {
    if (!window.IntersectionObserver) return;
    var faixa = el('div', { class: 'norma-atual' }, el('div', { class: 'env' },
      el('p', { 'aria-hidden': 'true' }, titulo, ementa ? el('span', null, ' · ' + (ementa.length > 90 ? ementa.slice(0, 89).trim() + '…' : ementa)) : null),
      procurar ? el('button', { type: 'button', 'aria-label': 'Procurar no texto', onclick: procurar }, 'Procurar') : null));
    var vigia = new IntersectionObserver(function (v) { faixa.classList.toggle('visivel', !v[0].isIntersecting && v[0].boundingClientRect.top < 0); });
    app.prepend(faixa);
    vigia.observe(h1);
    document.documentElement.classList.add('com-barra');
    limpezas.push(function () { vigia.disconnect(); document.documentElement.classList.remove('com-barra'); });
  }

  function montarDocumento(ctx, texto, dados, relacoes) {
    var lido = lerCabecalho(texto);
    var c = lido.campos;
    var corpoMd = lido.corpo.replace(/^\s*#\s+[^\n]*\n/, '');  // o título já vai no h1
    var tituloMd = /^\s*#\s+(.+)$/m.exec(lido.corpo);
    var indice = dados ? posicaoNaPasta(dados, ctx.stem) : -1;
    var titulo = indice >= 0 ? semMarcas(dados.docs[indice][1]) : semMarcas(c.titulo) || (tituloMd ? tituloMd[1].replace(/[*_`]/g, '') : ctx.stem);
    var legivel = indice >= 0 ? ementaLegivel(dados, indice) : '';
    var ementa = semMarcas(legivel || c.ementa);
    definirTitulo(titulo);

    var marcas = indice >= 0 ? dados.docs[indice][6] : 0;
    var pendencia = dados && dados.pend && indice >= 0 ? dados.pend[indice] : null;
    if (semVigorNoCabecalho(c)) marcas |= SEM_VIGOR;
    if (/OCR/.test(String(c.versao_texto || ''))) marcas |= OCR;

    var partes = ctx.caminho.split('/'), lugar = '';
    if (c.municipio) lugar = c.municipio + (c.uf ? ' (' + c.uf + ')' : '');
    else if (partes[0] === 'estaduais' && UFS[partes[1]]) lugar = UFS[partes[1]];
    else if ((partes[0] === 'reguladores' || partes[0] === 'jurisprudencia') && porCaminho.get(partes[0] + '/' + partes[1])) lugar = rotulo(porCaminho.get(partes[0] + '/' + partes[1]));
    if (ctx.titulo.textContent !== titulo) ctx.titulo.textContent = titulo;
    linhaMeta(ctx.meta, c.tipo, c.data ? dataBR(String(c.data)) : '', lugar, marcas, pendencia);
    ctx.ementa.textContent = ementa;
    ctx.ementa.hidden = !ementa;
    ctx.ementa.classList.toggle('caixa-alta', caixaAlta(ementa));

    var avisos = [];
    if (marcas & SEM_VIGOR) {
      var fim = relacoes && quemRevogou(relacoes);
      avisos.push(aviso('perigo', [el('strong', null, 'Sem vigor, segundo a fonte. '),
        fim ? ['Revogada ' + pelaNorma(fim.titulo) + ' ', linkDaNorma(fim), '. '] : revogadaPor(c),
        c.situacao ? 'Situação informada: ' + semMarcas(c.situacao) + '. ' : '', 'Confira a vigência na fonte oficial antes de usar.']));
    } else if (partes[0] === 'estaduais' && relacoes && quemRevogou(relacoes)) {
      var quem = quemRevogou(relacoes);
      avisos.push(aviso('', [el('strong', null, 'Outra norma diz que revogou esta. '), 'A revogação está escrita ' + naNorma(quem.titulo) + ' ', linkDaNorma(quem),
        ', mas a fonte deste texto não a mostra. ', c.situacao ? 'Situação informada: ' + semMarcas(c.situacao) + '. ' : '', 'Confira a vigência na fonte oficial antes de usar.']));
    }
    if (c.revogada === false && semVigorNaBaseDoSenado(c) && c.observacao_fonte) {
      avisos.push(aviso('info', [el('strong', null, 'A revogação foi desfeita. '), semMarcas(c.observacao_fonte)]));
    }
    var virou = relacoes && comAto(relacoes.sofre, 'v')[0];
    if (virou) avisos.push(aviso('info', [el('strong', null, 'Convertida em lei. '), 'Esta medida provisória virou a ', linkDaNorma(virou), ', que passou a valer no lugar dela.']));
    var original = semAsMudancas(c.versao_texto), depois = relacoes ? mudancasDaNorma(relacoes, original ? '' : c.baixado_em) : [];
    var naoMostra = depois.length > 0 && String(c.texto_conferido_em || '') >= depois[0].data;
    if (naoMostra) {
      avisos.push(aviso('info', [el('strong', null, 'Pode ter havido mudança. '), 'A base do Senado diz que esta norma foi mudada ',
        depois.length === 1 ? [pelaNorma(depois[0].titulo) + ' ', linkDaNorma(depois[0])] : 'por ' + numeroBR(depois.length) + ' normas',
        ', sem indicar o dispositivo, mas a página do Planalto, conferida em ' + dataBR(c.texto_conferido_em) + ', não mostra mudança no texto.']));
    } else if (depois.length) {
      avisos.push(aviso('', [el('strong', null, original ? 'Texto original, sem as mudanças posteriores. ' : 'Há mudança mais nova do que este texto. '),
        'Esta norma foi mudada ', original ? 'depois ' : null, depois.length === 1 ? [pelaNorma(depois[0].titulo) + ' ', linkDaNorma(depois[0])] :
          'por ' + numeroBR(depois.length) + ' normas, a última em ' + dataBR(depois[0].data),
        original ? ', e o texto abaixo é o da publicação. ' : ', e o texto abaixo foi copiado da fonte em ' + dataBR(c.baixado_em) + '. ',
        el('a', { href: '#relacoes', onclick: function (ev) { ev.preventDefault(); abrirRelacoes(); } }, 'Ver o que mudou')]));
    }
    if (marcas & OCR) avisos.push(aviso('info', [el('strong', null, 'Texto lido por OCR. '), 'Veio de um documento escaneado e pode ter erros de reconhecimento: confira o original antes de citar.']));
    if (marcas & PENDENTE) avisos.push(aviso('', [el('strong', null, 'Pode estar incompleto. '), pendencia || 'O texto ainda não foi conferido por inteiro: pode faltar um anexo ou uma imagem.']));
    if (lido.ocultouCpf) avisos.push(aviso('info', [el('strong', null, 'CPF com dígitos ocultos. '), 'Esta página esconde parte dos números de CPF que o texto oficial traz.']));

    // a Constituição não tem cabeçalho: a fonte dela é o link da primeira nota
    if (!c.fonte) c.fonte = (/^> Fonte: \[[^\]]*\]\((https?:\/\/[^)\s]+)\)/m.exec(corpoMd) || [])[1];
    var fonte = /^https?:\/\//.test(c.fonte || '') ? c.fonte : null;
    var citacoes = buscaDeCitacoes(c, ctx.pasta);
    var longo = corpoMd.length >= LONGO, procura = null;
    function procurar(ev) {
      var gatilho = ev.currentTarget;
      carregarScript('procurar.js').then(function () {
        if (ctx.minha !== rota) return;
        procura = procura || window.procurarNoTexto({
          texto: textoEl,
          escondidos: function () { return [textoEl.classList.contains('sem-riscos') && '.trocado', textoEl.classList.contains('sem-notas') && '.nota:not(.situacao), .mudanca'].filter(Boolean).join(', '); },
          irAoArtigo: function (id) {
            var destino = '#/d/' + codificar(ctx.caminho) + '?art=' + id;
            if (location.hash === destino) irPara(new URLSearchParams('art=' + id)); else { manterFoco = true; location.hash = destino; }
          }
        });
        procura.abrir(gatilho);
      }).catch(function () { recado('A procura não carregou. Tente de novo.', true); });
    }
    limpezas.push(function () { if (procura) procura.encerrar(); });
    // em tela estreita ficam os quatro mais usados; os outros abrem por "Mais opções"
    var acoes = el('div', { class: 'acoes' },
      fonte ? externo(fonte, 'Fonte oficial', 'botao primario') : null,
      longo ? el('button', { class: 'botao', type: 'button', onclick: procurar }, icone('lupa'), 'Procurar no texto') : null,
      navigator.share ? el('button', { class: 'botao', type: 'button', onclick: function () {
        navigator.share({ title: document.title, url: enderecoDaNorma(ctx.caminho, marcas) }).catch(function () { /* a pessoa desistiu */ });
      } }, icone('compartilhar'), 'Compartilhar') : null,
      el('button', { class: 'botao' + (navigator.share ? ' menos-usado' : ''), type: 'button', onclick: function (ev) { copiarComAviso(enderecoDaNorma(ctx.caminho, marcas), 'Link copiado.', 'Link desta norma', ev.currentTarget); } }, icone('link'), 'Copiar link'),
      el('button', { class: 'botao menos-usado', type: 'button', onclick: function (ev) {
        copiarComAviso(referencia(c, ctx.caminho, titulo, ementa, enderecoDaNorma(ctx.caminho, marcas, true)), 'Referência copiada. Confira os dados antes de usar.', 'Referência (modelo ABNT)', ev.currentTarget);
      } }, icone('citar'), 'Copiar referência'),
      citacoes ? el('a', { class: 'botao menos-usado', href: linkBusca(citacoes.q, porCaminho.get(citacoes.em) || arvore, 'relevancia', 0),
        title: 'Busca o número desta norma no título e na ementa das outras' }, icone('ramo'), 'Buscar quem cita') : null,
      el('button', { class: 'botao menos-usado', type: 'button', onclick: function () { window.print(); } }, icone('imprimir'), 'Imprimir'),
      el('button', { class: 'botao mais-opcoes', type: 'button', onclick: function (ev) {
        ev.currentTarget.lastChild.textContent = acoes.classList.toggle('todas') ? 'Menos opções' : 'Mais opções';
      } }, icone('mais'), 'Mais opções'));

    var principais = [], tecnicos = [];
    lido.ordem.forEach(function (k) {
      if (NAO_MOSTRAR[k]) return;
      var v = c[k];
      if (v === null || v === '' || v === '[]') return;  // "[]" é o que a base do Senado traz quando não informa a situação
      (CAMPOS[k] ? principais : tecnicos).push(el('div', null, el('dt', null, CAMPOS[k] || k), el('dd', null, valorFicha(k, v))));
    });
    if (legivel) {
      principais.push(el('div', null, el('dt', null, 'Ementa'),
        el('dd', null, 'A fonte a publica em maiúsculas. Aqui ela está em letras normais, por conversão automática.')));
    }
    var detalhes = el('details', { class: 'detalhes' }, el('summary', null, 'Detalhes da norma'),
      el('div', { class: 'detalhes-corpo' },
        principais.length ? el('dl', { class: 'ficha' }, principais) : null,
        el('ul', { class: 'links-fonte', 'aria-label': 'Este arquivo no acervo' },
          /^https?:\/\//.test(c.fonte_texto || '') ? el('li', null, externo(c.fonte_texto, 'Texto na fonte')) : null,
          el('li', null, externo(urlGithub(ctx.caminho), 'Arquivo no GitHub')),
          el('li', null, externo(urlGithub(ctx.caminho, 'commits'), 'Histórico de alterações')),
          el('li', null, externo(urlTexto(ctx.caminho), 'Markdown bruto'))),
        tecnicos.length ? el('details', { class: 'tecnico' }, el('summary', null, 'Campos técnicos do cabeçalho (' + tecnicos.length + ')'), el('dl', { class: 'ficha' }, tecnicos)) : null));
    var leitura = el('div', { class: 'doc-leitura' });
    var blocoRelacoes = relacoes ? montarRelacoes(relacoes) : null;
    if (blocoRelacoes) detalhes.classList.add('seguinte');
    anexar(ctx.cabeca, [avisos.length ? el('div', { class: 'doc-avisos' }, avisos) : null, acoes, leitura, blocoRelacoes, detalhes]);

    var textoEl = el('article', { class: 'texto' + (ler('sem-notas', false) ? ' sem-notas' : ''), lang: 'pt-BR' });
    var extenso = null;  // {paragrafos, tamanhos, recuos, largura} do texto extenso com leiaute sob demanda
    var grade = el('div', { class: 'doc-grade sem-lateral' }, textoEl);
    var vizinhas = null;
    if (dados && indice >= 0) {
      var aoLado = vizinhasPeloNumero(dados.docs, indice, /^jurisprudencia\//.test(ctx.pasta)), ant = aoLado[0], prox = aoLado[1];
      if (ant || prox) {
        vizinhas = el('nav', { class: 'vizinhas', 'aria-label': 'Outras normas desta pasta' },
          ant ? el('a', { class: 'vizinha', rel: 'prev', href: linkDeLeitura(caminhoDe(ctx.pasta, ant[0] + '.md'), ant[6]) },
            el('small', null, icone('seta-esq'), 'Anterior na pasta'), el('strong', null, semMarcas(ant[1]))) : null,
          prox ? el('a', { class: 'vizinha proxima', rel: 'next', href: linkDeLeitura(caminhoDe(ctx.pasta, prox[0] + '.md'), prox[6]) },
            el('small', null, 'Próxima na pasta', icone('seta-dir')), el('strong', null, semMarcas(prox[1]))) : null);
      }
    }
    trocar(ctx.corpo, grade, vizinhas,
      el('p', { class: 'so-impressao' }, 'Texto informativo, que não substitui a publicação oficial' + (fonte ? ' (' + fonte + ')' : '') +
        '. Impresso de ' + enderecoDaNorma(ctx.caminho, marcas, true) + ' em ' + dataBR(new Date().toISOString().slice(0, 10)) + '.'));
    registrarRecente(ctx.caminho, titulo, ementa, marcas);
    ligarFaixa(ctx.titulo, titulo, ementa, longo ? procurar : null);
    cabecaPronta(ctx.minha);

    function abrirRelacoes() {
      blocoRelacoes.open = true;
      blocoRelacoes.scrollIntoView({ block: 'start' });
      blocoRelacoes.querySelector('summary').focus({ preventScroll: true });
    }

    function acharArtigo(id) {
      if (!id) return null;
      return textoEl.querySelector('#art-' + CSS.escape(id)) || (id.indexOf('-') > 0 ? textoEl.querySelector('#art-' + CSS.escape(id.split('-')[0])) : null);
    }

    // leva ao artigo (?art=) ou à seção (?sec=) pedidos; sem nenhum dos dois, ao começo
    function irPara(p, focar) {
      var art = p.get('art'), sec = p.get('sec'), alvo = null;
      textoEl.querySelectorAll('.alvo').forEach(function (e) { e.classList.remove('alvo'); });
      if (art) {
        alvo = acharArtigo(idDoArtigo(art) || String(art).toLowerCase().replace(/[^0-9a-z]+/g, '-').replace(/^-+|-+$/g, ''));
        if (!alvo) { recado('Este texto não tem o art. ' + nomeDoArtigo(art) + '.', true); return; }
        alvo.classList.add('alvo');
      } else if (sec) {
        alvo = document.getElementById(sec);
        if (alvo && !textoEl.contains(alvo)) alvo = null;
      }
      if (!alvo) {
        window.scrollTo(0, 0);
        if (focar) focarTitulo();
        return;
      }
      if (!alvo.getClientRects().length) mostrarRiscados(true);  // o artigo pedido só existe na redação antiga
      alvo.scrollIntoView({ block: 'start' });
      var topo = alvo.getBoundingClientRect().top;
      firmar(alvo, function () { return topo; });
      if (focar) { alvo.setAttribute('tabindex', '-1'); alvo.focus({ preventScroll: true }); }
    }

    function mostrarRiscados(sim) {
      var caixa = document.getElementById('com-riscos');
      textoEl.classList.toggle('sem-riscos', !sim);
      if (caixa) caixa.checked = sim;
    }

    // Num texto extenso o navegador só calcula o leiaute dos parágrafos perto da janela, e os
    // vizinhos do bloco a que se acabou de chegar ganham a altura real nos quadros seguintes:
    // confere se o bloco continua onde foi posto.
    function firmar(bloco, desejado) {
      if (!extenso) return;
      var vezes = 3;
      var conferir = function () {
        if (ctx.minha !== rota || !bloco.isConnected) return;
        var desvio = bloco.getBoundingClientRect().top - desejado();
        if (Math.abs(desvio) > 1) window.scrollBy(0, desvio);
        if (--vezes > 0) requestAnimationFrame(conferir);
      };
      requestAnimationFrame(conferir);
    }

    function limiteDoTopo() {
      return Math.max(0, document.querySelector('.topo').getBoundingClientRect().bottom);
    }

    // A posição de leitura é guardada pelo bloco do texto que está no alto da janela (e pela parte
    // dele que já passou), além da rolagem em pixels: a mesma rolagem cai em outro artigo quando o
    // texto é refeito com alturas estimadas ou em outra largura de janela.
    function ancoraDeLeitura() {
      var blocos = textoEl.children, lo = 0, hi = blocos.length - 1, achado = -1, limite = limiteDoTopo();
      while (lo <= hi) {
        var meio = (lo + hi) >> 1, visivel = meio;
        while (visivel <= hi && !blocos[visivel].getClientRects().length) visivel++;  // a redação antiga pode estar escondida
        if (visivel > hi) hi = meio - 1;
        else if (blocos[visivel].getBoundingClientRect().bottom > limite) { achado = visivel; hi = meio - 1; } else lo = visivel + 1;
      }
      if (achado < 0) return null;
      var caixa = blocos[achado].getBoundingClientRect();
      return { bloco: achado, desvio: Math.round(caixa.top), limite: Math.round(limite),
        parte: caixa.top < limite && caixa.height > 0 ? (limite - caixa.top) / caixa.height : 0 };
    }

    function reporLeitura(r) {
      var a = r.extra, bloco = a && typeof a.bloco === 'number' ? textoEl.children[a.bloco] : null;
      if (!bloco) { window.scrollTo(0, r.y); return; }
      var desejado = function () {
        var limite = limiteDoTopo();
        return a.parte > 0 ? limite - a.parte * bloco.getBoundingClientRect().height : limite + a.desvio - (a.limite || 0);
      };
      window.scrollBy(0, bloco.getBoundingClientRect().top - desejado());
      firmar(bloco, desejado);
    }

    function formIrPara(sufixo) {
      var id = 'ir-art-' + sufixo;
      var campo = el('input', { id: id, autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false', placeholder: 'nº', 'aria-describedby': id + '-erro' });
      var falha = el('p', { class: 'irpara-erro', id: id + '-erro', role: 'alert' });
      return el('form', { class: 'irpara', onsubmit: function (ev) {
        ev.preventDefault();
        var pedido = campo.value.trim(), art = idDoArtigo(pedido);
        if (!acharArtigo(art)) {
          falha.textContent = pedido ? 'Este texto não tem o art. ' + pedido + '.' : 'Digite o número do artigo.';
          campo.setAttribute('aria-invalid', 'true');
          return;
        }
        falha.textContent = '';
        campo.removeAttribute('aria-invalid');
        fecharFolhas();
        var destino = '#/d/' + codificar(ctx.caminho) + '?art=' + art;
        if (location.hash === destino) irPara(new URLSearchParams('art=' + art), true); else location.hash = destino;
      } }, el('label', { for: id }, 'Ir para o art.'), el('div', { class: 'campo' }, campo), el('button', { class: 'botao', type: 'submit' }, 'Ir'), falha);
    }

    function aposDesenhar(estrutura) {
      rolagemDasTabelas(textoEl);
      var temSumario = estrutura && estrutura.secoes.length >= 3;
      var temIrPara = estrutura && estrutura.artigos >= MIN_ARTIGOS;
      if (temIrPara && !temSumario) leitura.appendChild(formIrPara('cabeca'));
      if (estrutura && estrutura.notas) {
        var caixa = el('input', { type: 'checkbox', id: 'sem-notas' });
        caixa.checked = textoEl.classList.contains('sem-notas');
        caixa.addEventListener('change', function () {
          textoEl.classList.toggle('sem-notas', caixa.checked);
          gravar('sem-notas', caixa.checked || null);
        });
        leitura.appendChild(el('label', { class: 'opcao', for: 'sem-notas' }, caixa,
          estrutura.notas === 1 ? 'Ocultar a nota de alteração' : 'Ocultar as ' + numeroBR(estrutura.notas) + ' notas de alteração'));
      }
      if (estrutura && estrutura.riscados) {
        var riscos = el('input', { type: 'checkbox', id: 'com-riscos' });
        riscos.checked = !textoEl.classList.contains('sem-riscos');
        riscos.addEventListener('change', function () {
          mostrarRiscados(riscos.checked);
          gravar('com-riscos', riscos.checked || null);
        });
        leitura.appendChild(el('label', { class: 'opcao', for: 'com-riscos' }, riscos,
          estrutura.riscados === 1 ? 'Mostrar a redação antiga, riscada' : 'Mostrar as ' + numeroBR(estrutura.riscados) + ' redações antigas, riscadas'));
      }
      if (temSumario) {
        var sumario = montarSumario(estrutura.secoes, ctx.caminho);
        var lateral = el('aside', { class: 'lateral', 'aria-label': 'Sumário' }, temIrPara ? formIrPara('lateral') : null, sumario.el);
        grade.insertBefore(lateral, textoEl);
        grade.classList.remove('sem-lateral');
        // em tela estreita a lateral some e o sumário abre numa caixa, a partir do botão flutuante
        if (window.HTMLDialogElement) {
          var abrirSumario = el('button', { class: 'botao primario flutuante', type: 'button', onclick: function () {
            abrirFolha('Sumário', [temIrPara ? formIrPara('folha') : null, sumario.el], function () { lateral.appendChild(sumario.el); }, abrirSumario);
            sumario.mostrarAtual();
          } }, icone('sumario'), 'Sumário');
          ctx.corpo.appendChild(abrirSumario);
        }
        sumario.el.addEventListener('click', function (ev) { if (ev.target.closest('a')) fecharFolhas(); });
        var pedido = 0;
        var aoRolar = function () {
          if (pedido) return;
          pedido = requestAnimationFrame(function () { pedido = 0; sumario.acompanhar(); });
        };
        window.addEventListener('scroll', aoRolar, { passive: true });
        limpezas.push(function () { window.removeEventListener('scroll', aoRolar); });
        sumario.acompanhar();
      }
      if (estrutura) {
        // Ao girar o aparelho ou mudar a largura da janela, o navegador mantém a rolagem em pixels e
        // o texto, refeito em outra largura, vai parar em outro artigo. O trecho em leitura fica
        // anotado a cada rolagem e é reposto quando a largura muda.
        var ancora = null, quadro = 0, larguraDaJanela = window.innerWidth;
        var anotar = function () {
          if (quadro) return;
          quadro = requestAnimationFrame(function () { quadro = 0; ancora = ancoraDeLeitura(); });
        };
        var aoRedimensionar = function () {
          if (window.innerWidth === larguraDaJanela) return;  // só a altura mudou (a barra do navegador, no celular)
          larguraDaJanela = window.innerWidth;
          if (extenso) extenso.largura = estimarAlturas(textoEl, extenso);
          if (ancora && ancora.bloco > 0) reporLeitura({ y: window.scrollY, extra: ancora });
        };
        window.addEventListener('scroll', anotar, { passive: true });
        window.addEventListener('resize', aoRedimensionar);
        limpezas.push(function () {
          cancelAnimationFrame(quadro);
          window.removeEventListener('scroll', anotar);
          window.removeEventListener('resize', aoRedimensionar);
        });
        // a lateral pode ter mudado a largura da coluna depois da primeira estimativa
        if (extenso && Math.abs(textoEl.clientWidth - extenso.largura) > 8) extenso.largura = estimarAlturas(textoEl, extenso);
      }
      if (estrutura) {
        setTimeout(function () {
          if (ctx.minha === rota) ligarCitacoes([ctx.ementa, textoEl], quemCita(ctx.caminho, String(c.data || ''), lido.corpo), ctx.minha);
        }, 0);
      }
      docAberto.pronto = true;
      docAberto.irPara = irPara;
      docAberto.repor = reporLeitura;
      if (estrutura) telaAtual = { estado: ancoraDeLeitura };
      // quem chega pelo link de um artigo vai até ele; quem volta pelo histórico, para onde estava
      if (!(nav.restaurar && nav.restaurar.y) && (ctx.params.get('art') || ctx.params.get('sec'))) irPara(ctx.params, !nav.inicial);
      else {
        telaPronta(ctx.minha);
        if (nav.restaurar && estrutura) reporLeitura(nav.restaurar);
      }
    }

    function desenhar(aPedido) {
      var formatar = function () {
        if (ctx.minha !== rota) return;
        var estrutura = null;
        try {
          var frag = renderizar(partes[0] === 'jurisprudencia' ? julgadoLegivel(corpoMd) : corpoMd, ctx.caminho);
          estrutura = estruturar(frag, ctx.caminho, titulo, ementa);
          if (depois.length) estrutura.notas += marcarMudancas(frag, depois);
          var paragrafos = [];
          for (var b = frag.firstElementChild; b; b = b.nextElementSibling) if (b.localName === 'p') paragrafos.push(b);
          // a norma riscada quase inteira foi revogada: esconder o risco esconderia o texto
          if (estrutura.riscados > paragrafos.length * 0.85) estrutura.riscados = 0;
          textoEl.classList.toggle('sem-riscos', !!estrutura.riscados && !ler('com-riscos', false));
          if (paragrafos.length >= MIN_EXTENSO) {
            textoEl.classList.add('extenso');
            if (SOB_DEMANDA) {
              extenso = { paragrafos: paragrafos, tamanhos: paragrafos.map(tamanhoDoParagrafo), recuos: paragrafos.map(recuoDoParagrafo), largura: 0 };
              extenso.largura = estimarAlturas(textoEl, extenso);
              textoEl.classList.add('sob-demanda');
            }
          }
          trocar(textoEl, frag);
        } catch (e) {
          extenso = null;
          textoEl.classList.remove('extenso', 'sob-demanda');
          trocar(textoEl, el('pre', null, corpoMd));
        }
        if (aPedido) nav.restaurar = null;  // a página já foi usada: não há rolagem a repor
        aposDesenhar(estrutura);
      };
      // quem volta pelo histórico recebe o texto no mesmo quadro, já na rolagem em que estava; nos
      // outros casos o marcador de espera aparece antes de um texto longo travar a tela
      if (nav.restaurar && !aPedido) { formatar(); return; }
      trocar(textoEl, esqueleto('Formatando o texto…', 4));
      setTimeout(formatar, 0);
    }

    if (texto.length > TEXTO_GRANDE) {
      trocar(textoEl, aviso('info', [
        el('p', null, 'Este texto é grande (' + (texto.length / 1e6).toLocaleString('pt-BR', { maximumFractionDigits: 1 }) + ' MB): formatar pode levar alguns segundos.'),
        el('div', { class: 'acoes-aviso' },
          el('button', { class: 'botao primario', type: 'button', onclick: function () {
            textoEl.setAttribute('tabindex', '-1');  // o botão sai da página: o foco passa para o texto
            textoEl.focus({ preventScroll: true });
            desenhar(true);
          } }, 'Exibir o texto'),
          externo(urlTexto(ctx.caminho), 'Abrir o Markdown', 'botao'))]));
      telaPronta(ctx.minha);
    } else {
      desenhar(false);
    }
  }

  // ---------------------------------------------------------------- relações

  // O que liga a norma às outras, segundo a base do Senado (federais) ou o texto das próprias normas (estaduais). r/<pasta>.json.gz vem de relacoes_da_pasta(), em scripts/catalogo_site.py:
  // {n: [[caminho, título, data]], r: {arquivo: [o que a norma sofre, o que ela faz, [quantas são]]}}, e cada relação é
  // [posição em n, {letra: dispositivos}], da mais recente para a mais antiga.
  // "" nos dispositivos é a norma inteira; "?" é a revogação que a base dá sem dispositivo a uma norma que ela mesma mantém em vigor
  var FEZ = { a: 'alterou', c: 'acrescentou', r: 'revogou', t: 'retificou', o: 'consolidou', s: 'sucedeu', g: 'regulamentou' };
  var FEITO = { a: 'alterad', c: 'acrescentad', r: 'revogad', t: 'retificad', o: 'consolidad', s: 'sucedid', g: 'regulamentad' };
  var MAX_RELACOES = 8;  // as outras saem por um botão

  var SEGUNDO = {
    federal: 'Segundo a base de normas do Senado (normas.leg.br), que pode não ter todas as relações.',
    estaduais: 'Tiradas por programa do que as próprias normas do estado dizem na ementa, no artigo que altera outra e na cláusula que revoga. Pode faltar alguma.'
  };

  // `area` é a primeira pasta do caminho, que as relações não repetem: uma norma só se liga às da mesma área
  function lerRelacoes(dados, stem, area) {
    var r = dados && dados.r[stem];
    if (!r) return null;
    var ler = function (lado) {
      return lado.map(function (x) { var n = dados.n[x[0]]; return { caminho: area + '/' + n[0], titulo: n[1], data: n[2], atos: x[1] }; });
    };
    return { area: area, sofre: ler(r[0]), faz: ler(r[1]), total: r[2] };
  }

  function comAto(lista, letras) { return lista.filter(function (x) { return Object.keys(x.atos).some(function (l) { return letras.indexOf(l) >= 0; }); }); }

  // as normas que mudaram o texto desta depois do dia `desde` (ou desde sempre). A revogação da norma inteira não muda o texto.
  function mudancasDaNorma(relacoes, desde) {
    return relacoes.sofre.filter(function (x) { return (x.atos.a != null || x.atos.c != null || x.atos.r) && (x.data || '') > (desde || ''); });
  }

  // o texto da fonte é o da publicação; no compilado, a redação nova já está no lugar, com a nota de quem a deu
  function semAsMudancas(versao) { return /^(?:original|publica|republica)/i.test(String(versao || '')); }

  // "Revogado pelo Decreto nº 11.077, de 2022. O Planalto risca..." -> a primeira frase, para quando a base do Senado não diz quem revogou
  function revogadaPor(c) {
    var m = c.revogada === true && /^Revogad[oa] pel[oa] .+?\d{4}(?=\.(?:\s|$))/i.exec(semMarcas(c.observacao_fonte || ''));
    return m ? m[0] + '. ' : null;
  }

  // Quem tirou a norma de vigor: a primeira revogação da norma inteira. Medida provisória só responde por isso se nenhuma outra norma a
  // revogou, e aí conta a última: até 2001, era reeditada todo mês até virar lei.
  function quemRevogou(relacoes) {
    var inteiras = relacoes.sofre.filter(function (x) { return x.atos.r === ''; });
    var definitivas = inteiras.filter(function (x) { return !MEDIDA_PROVISORIA.test(x.titulo); });
    return definitivas[definitivas.length - 1] || inteiras[0] || null;
  }

  var MEDIDA_PROVISORIA = /^\s*medida provis/i;

  function linkDaNorma(x) { return el('a', { href: '#/d/' + codificar(x.caminho) + '.md' }, semMarcas(x.titulo)); }

  // "Lei nº 9.876 …" -> "pela"; "Decreto nº …" -> "pelo"
  function pelaNorma(titulo) { return /^\s*(?:lei|medida|emenda|resolu|constitui|consolida|portaria|instru|delibera)/i.test(titulo) ? 'pela' : 'pelo'; }
  function naNorma(titulo) { return pelaNorma(titulo) === 'pela' ? 'na' : 'no'; }

  // "art. 29, § 5º; art. 29, § 6º; art. 55" -> [{artigo: "29", partes: ["§ 5º", "§ 6º"]}, {artigo: "55", partes: []}]; o que não é artigo
  // (ementa, anexo) vem em `outro`. O artigo citado inteiro dispensa as partes, e a parte citada inteira, o que há dentro dela; no que é
  // novo, citar o caput é citar o todo.
  function agruparDispositivos(texto, novos) {
    var grupos = new Map();
    String(texto || '').replace(/§ /g, '§\u00a0').split('; ').filter(Boolean).forEach(function (d) {
      var m = /^art\. ([\d.]+º?(?:-[A-Z]+)?)(?:, (.+))?$/.exec(d);
      var chave = m ? m[1] : d, g = grupos.get(chave);
      if (!g) grupos.set(chave, g = m ? { artigo: chave, partes: [] } : { outro: d });
      if (!m) return;
      var parte = novos ? (m[2] || '').replace(/(?:^|, )caput$/, '') : m[2];
      if (!parte) g.inteiro = true; else if (g.partes.indexOf(parte) < 0) g.partes.push(parte);
    });
    grupos.forEach(function (g) {
      if (g.partes) g.partes = g.inteiro ? [] : g.partes.filter(function (p) { return !g.partes.some(function (q) { return p.indexOf(q + ', ') === 0; }); });
    });
    return Array.from(grupos.values()).sort(function (a, b) {
      var x = numeroDoArtigo(a), y = numeroDoArtigo(b);
      return x === y ? (a.outro ? 0 : a.artigo < b.artigo ? -1 : 1) : x < y ? -1 : 1;
    });
  }

  function numeroDoArtigo(g) { return g.outro ? Infinity : parseInt(g.artigo.replace(/\./g, ''), 10); }

  function enumerar(lista) { return lista.length < 2 ? lista.join('') : lista.slice(0, -1).join(', ') + ' e ' + lista[lista.length - 1]; }

  // Os dispositivos por extenso: "os arts. 11 (III), 29 (§ 5º; § 6º) e 55 a 58 e o Anexo V".
  function dispositivosPorExtenso(texto, novos) {
    var grupos = agruparDispositivos(texto, novos), arts = grupos.filter(function (g) { return !g.outro; }), nomes = [], max = 12;
    for (var i = 0; i < arts.length; i++) {
      var g = arts[i], fim = i;
      if (g.partes.length) {
        var muitas = g.partes.length > 7;
        nomes.push(g.artigo + ' (' + (muitas ? g.partes.slice(0, 6) : g.partes).join('; ') + (muitas ? ' e outros' : '') + ')');
        continue;
      }
      while (arts[fim + 1] && !arts[fim + 1].partes.length && numeroDoArtigo(arts[fim + 1]) - numeroDoArtigo(arts[fim]) <= 1) fim++;
      if (fim - i < 2) { nomes.push(g.artigo); continue; }
      nomes.push(g.artigo + ' a ' + arts[fim].artigo);
      i = fim;
    }
    var frases = [], sobra = nomes.length - max;
    if (sobra > 1) frases.push('os arts.\u00a0' + nomes.slice(0, max).join(', ') + ' e outros');
    else if (nomes.length) frases.push((arts.length > 1 ? 'os arts.\u00a0' : 'o art.\u00a0') + enumerar(nomes));
    var outros = grupos.filter(function (g) { return g.outro; }).map(function (g) {
      return /^ementa$/i.test(g.outro) ? 'a ementa' : (/^(?:anexo|cap[íi]tulo|t[íi]tulo|livro)/i.test(g.outro) ? 'o ' : /^(?:sub)?se[çc][ãa]o|^parte|^tabela/i.test(g.outro) ? 'a ' : '') + g.outro;
    });
    if (outros.length > 6) outros = outros.slice(0, 5).concat('mais ' + (outros.length - 5) + ' dispositivos');
    return enumerar(frases.concat(outros));
  }

  // O que a outra norma fez com esta ("alterou o art. 5º") ou o que esta fez com a outra ("teve alterado o art. 5º", "foi alterada").
  function descreverAtos(atos, passiva, titulo) {
    var letras = Object.keys(FEZ).filter(function (l) { return atos[l] != null; });
    var partes = letras.filter(function (l) { return atos[l]; });
    if (partes.length) letras = letras.filter(function (l) { return atos[l] || l === 'r'; });  // a alteração sem dispositivo já está nos outros
    var ela = pelaNorma(titulo || '') === 'pela' ? 'a' : 'o';
    var frases = letras.map(function (l) {
      if (atos[l] === '?') return passiva ? 'consta como revogad' + ela + ', mas segue em vigor' : 'consta como revogador' + (ela === 'a' ? 'a' : '') + ', mas esta norma segue em vigor';
      if (!atos[l]) return (passiva ? 'foi ' + FEITO[l] + ela : FEZ[l]) + (l === 'r' ? ' por inteiro' : '');
      var onde = dispositivosPorExtenso(atos[l], l === 'c');
      if (!passiva) return FEZ[l] + ' ' + onde;
      var um = /^([ao]) (?!.* e )/.exec(onde.replace(/ \([^)]*\)/g, ''));
      return 'teve ' + FEITO[l] + (um ? um[1] : 'os') + ' ' + onde;
    });
    return frases.join('; ');
  }

  // As medidas provisórias seguidas com o mesmo efeito (até 2001, uma por mês) ficam numa linha só, com a mais recente à frente.
  function juntarEdicoes(itens) {
    var saida = [];
    itens.forEach(function (x) {
      var antes = saida[saida.length - 1], efeito = JSON.stringify(x.atos);
      if (antes && MEDIDA_PROVISORIA.test(x.titulo) && MEDIDA_PROVISORIA.test(antes.norma.titulo) && antes.efeito === efeito) antes.outras.push(x);
      else saida.push({ norma: x, efeito: efeito, outras: [] });
    });
    return saida;
  }

  function grupoDeRelacoes(titulo, itens, modo, nota) {
    if (!itens.length) return null;
    var linhas = juntarEdicoes(itens);
    var lista = el('ul', { class: 'relacoes' }), resto = linhas.length > MAX_RELACOES + 2 ? linhas.slice(MAX_RELACOES) : [];
    var linha = function (l) {
      var o = modo ? descreverAtos(l.norma.atos, modo === 'passiva', l.norma.titulo) : '', n = l.outras.length;
      return el('li', null, linkDaNorma(l.norma), o ? el('span', null, ' ' + o) : null,
        n ? el('details', { class: 'edicoes' }, el('summary', null, 'e mais ' + (n === 1 ? 'uma medida provisória' : numeroBR(n) + ' medidas provisórias') + ' com o mesmo efeito'),
          el('ul', { class: 'relacoes' }, l.outras.map(function (x) { return el('li', null, linkDaNorma(x)); }))) : null);
    };
    anexar(lista, linhas.slice(0, linhas.length - resto.length).map(linha));
    var botao = resto.length ? el('button', { class: 'botao', type: 'button', onclick: function () {
      var novas = resto.map(linha);
      anexar(lista, novas);
      botao.remove();
      novas[0].querySelector('a').focus({ preventScroll: true });
    } }, 'Mostrar as outras ' + numeroBR(resto.reduce(function (n, l) { return n + 1 + l.outras.length; }, 0))) : null;
    return el('section', { class: 'relacoes-grupo' }, el('h2', null, titulo + ' ', el('span', { class: 'conta' }, numeroBR(itens.length))), lista, botao,
      nota ? el('p', { class: 'nota-local' }, nota) : null);
  }

  function montarRelacoes(relacoes) {
    var mudaram = comAto(relacoes.sofre, 'acrtos'), regulamentam = comAto(relacoes.sofre, 'g');
    var muda = comAto(relacoes.faz, 'acrtos'), regulamenta = comAto(relacoes.faz, 'g');
    var virou = comAto(relacoes.sofre, 'v'), veio = comAto(relacoes.faz, 'v');
    var ja = new Set(comAto(relacoes.sofre.concat(relacoes.faz), 'acrtosgv').map(function (x) { return x.caminho; }));
    var ver = comAto(relacoes.sofre.concat(relacoes.faz), 'm').filter(function (x) { return !ja.has(x.caminho) && ja.add(x.caminho); });
    var cortadas = relacoes.total[1] > relacoes.faz.length ? 'A lista traz as ' + numeroBR(relacoes.faz.length) + ' normas mais recentes de ' + numeroBR(relacoes.total[1]) + '.' : null;
    var resumo = [
      virou.length ? 'convertida em lei' : veio.length ? 'veio de medida provisória' : null,
      mudaram.length ? 'mudada por ' + numeroBR(mudaram.length) : null,
      regulamentam.length ? 'regulamentada por ' + numeroBR(regulamentam.length) : null,
      muda.length ? 'mudou ' + numeroBR(cortadas ? relacoes.total[1] : muda.length) : null,
      regulamenta.length ? 'regulamenta ' + numeroBR(regulamenta.length) : null].filter(Boolean).join(' · ');
    return el('details', { class: 'detalhes', id: 'relacoes' },
      el('summary', null, el('span', null, 'Relações com outras normas ', resumo ? el('small', null, resumo) : null)),
      el('div', { class: 'detalhes-corpo' },
        grupoDeRelacoes('Convertida em lei', virou),
        grupoDeRelacoes('Medida provisória de que esta lei veio', veio),
        grupoDeRelacoes('Mudaram esta norma', mudaram, 'ativa'),
        grupoDeRelacoes('Regulamentam esta norma', regulamentam),
        grupoDeRelacoes('Esta norma mudou', muda, 'passiva', cortadas),
        grupoDeRelacoes('Esta norma regulamenta', regulamenta),
        grupoDeRelacoes('Ver também', ver),
        el('p', { class: 'nota-local' }, SEGUNDO[relacoes.area])));
  }

  // {id do artigo: [{norma, letra, partes}]}, da mudança mais recente para a mais antiga
  function mudancasPorArtigo(mudancas) {
    var porArtigo = new Map();
    mudancas.forEach(function (x) {
      ['a', 'c', 'r'].forEach(function (l) {
        if (!x.atos[l]) return;
        agruparDispositivos(x.atos[l], l === 'c').forEach(function (g) {
          if (g.outro || (l === 'c' && !g.partes.length)) return;  // o artigo novo não está no texto
          var id = g.artigo.replace(/[.º]/g, '').toLowerCase();
          if (!porArtigo.has(id)) porArtigo.set(id, []);
          porArtigo.get(id).push({ norma: x, letra: l, partes: g.partes });
        });
      });
    });
    return porArtigo;
  }

  // cada artigo mudado depois do texto ganha a lista de quem o mudou; devolve quantos ganharam
  function marcarMudancas(raiz, mudancas) {
    var marcados = 0;
    mudancasPorArtigo(mudancas).forEach(function (lista, id) {
      var artigo = raiz.querySelector('#art-' + CSS.escape(id));
      if (!artigo || (artigo.localName !== 'p' && artigo.localName !== 'li')) return;
      var porNorma = new Map();
      lista.forEach(function (m) {
        if (!porNorma.has(m.norma)) porNorma.set(m.norma, []);
        var comVirgula = m.partes.some(function (p) { return p.indexOf(',') >= 0; });
        porNorma.get(m.norma).push(FEZ[m.letra] + (m.partes.length ? ' ' + (comVirgula ? m.partes.join('; ') : enumerar(m.partes)) : ''));
      });
      var normas = Array.from(porNorma.keys()), max = normas.length > 4 ? 3 : 4;
      var linhas = normas.slice(0, max).map(function (n) { return el('span', null, linkDaNorma(n), ' ' + porNorma.get(n).join(' · ')); });
      if (normas.length > max) linhas.push(el('span', null, 'e mais ' + (normas.length - max)));
      var nota = el(artigo.localName === 'li' ? 'div' : 'p', { class: 'mudanca' + (normas.length > 1 ? ' varias' : '') }, el('strong', null, 'Mudou depois: '), linhas);
      if (artigo.localName === 'li') artigo.appendChild(nota); else artigo.parentNode.insertBefore(nota, artigo.nextSibling);
      marcados++;
    });
    return marcados;
  }

  // Texto extenso (a Constituição, os códigos): o navegador só calcula o leiaute dos parágrafos perto
  // da janela (content-visibility: auto, no CSS) e reserva para os outros a altura estimada aqui,
  // pelo número de caracteres. Sem a estimativa a barra de rolagem mudaria de tamanho a cada trecho.
  // 0,505 em por caractere é a média medida no corpo do texto, já com a sobra do fim das linhas; a
  // nota de alteração vem em corpo menor e ocupa uns 70% disso.
  function tamanhoDoParagrafo(e) {
    var n = e.textContent.length;
    e.querySelectorAll('.nota').forEach(function (nota) { n -= nota.textContent.length * 0.3; });
    return e.classList.contains('mudanca') ? n * 0.6 : n;
  }

  // recuo do inciso, da alínea e do item, em em: os mesmos de estilo.css
  function recuoDoParagrafo(e) {
    return e.classList.contains('d-inc') ? 1.5 : e.classList.contains('d-ali') ? 3 : e.classList.contains('d-item') ? 4.5 : 0;
  }

  function estimarAlturas(textoEl, extenso) {
    var largura = textoEl.clientWidth;
    if (!largura) return 0;
    var estilo = getComputedStyle(textoEl), corpo = parseFloat(estilo.fontSize) || 18;
    var linha = parseFloat(estilo.lineHeight) || corpo * 1.7;
    var recuo = corpo * (window.innerWidth < 720 ? 1.1 / 1.5 : 1);  // em tela estreita os recuos encolhem
    for (var k = 0; k < extenso.paragrafos.length; k++) {
      var porLinha = Math.max(12, (largura - extenso.recuos[k] * recuo) / (corpo * 0.505));
      var linhas = Math.max(1, Math.ceil(extenso.tamanhos[k] / porLinha));
      extenso.paragrafos[k].style.setProperty('contain-intrinsic-block-size', 'auto ' + Math.round(linhas * linha) + 'px');
    }
    return largura;
  }

  // tabela mais larga que a coluna rola para o lado: a caixa entra na ordem do Tab para rolar pelo teclado
  function rolagemDasTabelas(textoEl) {
    textoEl.querySelectorAll('.tabela').forEach(function (caixa) {
      if (caixa.scrollWidth <= caixa.clientWidth + 1) return;
      caixa.setAttribute('tabindex', '0');
      caixa.setAttribute('role', 'region');
      caixa.setAttribute('aria-label', 'Tabela larga: role para o lado');
    });
  }

  // ---------------------------------------------------------------- estrutura do texto
  //
  // Depois de limpo, o texto ganha o que ajuda a ler uma norma: âncora e link em cada artigo, recuo
  // de incisos, alíneas e itens (a hierarquia da LC 95/1998), notas de alteração discretas e os
  // títulos numerados para o sumário. Nada disso muda as palavras do texto.

  // "Art. 5º", "Art. 5º-A", "Art. 6ºA.", "Artigo 12" e, nos códigos, o milhar com ponto: "Art. 1.040."
  var ARTIGO = /^\s*(?:art(?:igo)?\.?)\s*(\d{1,3}(?:\.\d{3})+(?!\d)|\d+)\s*(?:[ºo°]|\.)?(?:(?:[-–](?=[a-z]\b)|(?=[a-z](?:\.|\s[-–])))([a-z]))?/i;
  var ROMANO = /^M{0,3}(?:CM|CD|D?C{0,3})(?:XC|XL|L?X{0,3})(?:IX|IV|V?I{0,3})$/;
  var PARENTESES = /\(([^()]{2,300}(?:\([^()]{0,80}\)[^()]{0,200})?)\)/g;
  // "(Revogado)", "(VETADO)": dizem a situação do dispositivo e nunca são ocultadas
  var NOTA_DE_SITUACAO = /^\s*(?:revogad[oa]s?|vetad[oa]s?|suprimid[oa]s?|cancelad[oa]s?)\b|\b(?:revogad[oa]s?|vetad[oa]s?|suprimid[oa]s?) (?:pel[oa]s?|por)\b/i;
  // Nota de alteração é a anotação de quem compilou o texto: "(Redação dada pela Lei nº…)",
  // "(Incluído pela…)", "(Parágrafo acrescido pela…)", "(Vide Lei nº…)", "(Regulamento)", "(NR)".
  // O texto da própria norma usa parênteses parecidos ("nos termos do art. 3º (com a redação dada
  // pela Lei nº…), e…", "(Regulamento Aduaneiro)", "(NR-12)", "(Lei 6.374/89, art. 8º, na redação
  // da Lei…)"), e esses não podem encolher nem sumir com "Ocultar as notas". Para ser nota, o
  // parêntese tem de começar por maiúscula, trazer antes do verbo da alteração no máximo o
  // dispositivo alterado (e não a citação de outra norma) e fechar a linha (fechaALinha).
  var ALTERACAO = new RegExp('\\b(?:reda[çc][ãa]o dada|nova reda[çc][ãa]o|inclu[íi]d[oa]s? (?:pel[oa]s?|por|dada)|acrescid[oa]s? (?:pel[oa]s?|por)|' +
    'acrescentad[oa]s? (?:pel[oa]s?|por)|renumerad[oa]s?|alterad[oa]s? (?:pel[oa]s?|por)|declarad[oa]s? inconstitucional)', 'i');
  // dispositivos que a nota costuma nomear com número: "Item 2 acrescido…", "Primitivo § 3º renumerado…"
  var DISPOSITIVO_ALTERADO = new RegExp('^(?:par[áa]grafo|inciso|al[íi]nea|artigo|caput|item|subitem|n[úu]mero|letra|anexo|quadro|tabela|se[çc][ãa]o|' +
    'subse[çc][ãa]o|cap[íi]tulo|t[íi]tulo|livro|primitiv)', 'i');
  // rótulos soltos do compilador; "Vide" só quando remete a outra norma ou a uma decisão
  var ROTULO_DE_NOTA = new RegExp('^(?:nr\\.?|regulamento|regulamenta[çc][ãa]o|texto compilado|vide|' +
    'vig[êe]ncia(?:\\s*:.*|\\s+(?:encerrada|prorrogada|esgotada)\\b.*)?|promulga[çc][ãa]o(?:\\s+(?:de\\s+)?partes?\\s+vetadas?|\\s+publicada\\b.*)?|' +
    'produ[çc][ãa]o de efeitos?\\b.*|mensagem de veto\\b.*|' +
    'vide\\b.*\\b(?:leis?|lcp|decretos?(?:-lei)?|del|dlg|medidas? provis[óo]rias?|mpv|emendas?|emc|ec|constitui[çc][ãa]o|adct|ad(?:i|in|pf|c|o)s?|' +
    's[úu]mulas?|decis(?:[ãa]o|[õo]es)|ac[óo]rd[ãa]os?|argui[çc][ãa]o|resolu[çc](?:[ãa]o|[õo]es)|portarias?|instru[çc](?:[ãa]o|[õo]es)|atos?|' +
    'regulamento|mensagem|retifica[çc][ãa]o)\\b.*)$', 'i');
  var PARENTESES_SOLTOS = new RegExp(PARENTESES.source, 'g');  // para replace(), que mexe no lastIndex do outro
  var SO_PONTUACAO = /^[\s.…;:,"“”'‘’*_~|–—()[\]-]+|[\s.…;:,"“”'‘’*_~|–—()[\]-]+$/g;
  var BLOCO = /^(?:p|li|td|th|div|blockquote|h[1-6]|dd|dt|article|section|table|tr|ul|ol|pre)$/;

  function estruturar(raiz, caminho, titulo, ementa) {
    raiz.querySelectorAll('table').forEach(function (t) {
      var caixa = el('div', { class: 'tabela' });
      t.parentNode.insertBefore(caixa, t);
      caixa.appendChild(t);
    });
    var riscados = marcarRiscados(raiz), artigos = ancorarArtigos(raiz, caminho);
    if (!/^jurisprudencia\/(?!regimentos\/)/.test(caminho)) classificar(raiz);  // o "I - " de uma ementa não é inciso
    abertura(raiz, titulo, ementa);
    var notas = marcarNotas(raiz);
    recolherDados(raiz);
    if (riscados) notas -= raiz.querySelectorAll('.trocado .nota:not(.situacao)').length;
    return { artigos: artigos, notas: notas, riscados: riscados, secoes: secoes(raiz) };
  }

  // O texto compilado do Planalto traz a redação antiga, riscada, antes da nova. O parágrafo todo riscado ganha a classe "riscado"; o que
  // comprovadamente deu lugar a outro ganha também "trocado", e pode ser escondido. Devolve quantos são.
  function marcarRiscados(raiz) {
    if (!raiz.querySelector('s, del')) return 0;
    var blocos = Array.prototype.filter.call(raiz.querySelectorAll('p, li, h1, h2, h3, h4, h5, h6, .tabela'), function (e) {
      return e.textContent.trim() && !(e.parentNode.closest && e.parentNode.closest('.tabela'));
    });
    var classes = classesDosRiscos(blocos.map(function (e) {
      if (!e.querySelector('s, del')) return [e.textContent, null];
      var fora = e.cloneNode(true);
      fora.querySelectorAll('s, del').forEach(function (x) { x.remove(); });
      return [e.textContent, fora.textContent];
    }));
    blocos.forEach(function (e, i) { if (classes[i]) e.className = (e.className + ' ' + classes[i]).trim(); });
    return classes.filter(function (c) { return c === 'riscado trocado'; }).length;
  }

  var SOBRA_DO_RISCO = /\([^()]*(?:\)|$)|revogad[oa]s? pel[oa] .*$|vig[êe]ncia(?: encerrada)?|produ[çc][ãa]o de efeitos?|regulamento/gi;
  var NOTA_DE_REVOGACAO = /\((?:revogad|suprimid|exclu[íi]d)[oa]s?\s+pel/i;
  // do mais alto para o mais baixo; o parágrafo único vale pelo § 1º, em que costuma ser renumerado
  var ROTULOS = [/^((?:sub)?se[çc][ãa]o|cap[íi]tulo|t[íi]tulo|livro|anexo)\s+([\wÚú]+(?:-[A-Z]+)?)/i, /^art(?:igo)?s?\.?\s*(\d[\d.]*)(?:\s*[ºo°])?((?:(?:-\s?|\s-)[A-Z]{1,2}\b|[A-Z](?=\.|\s[-–]))*)/i,
    /^(?:§\s*(\d+)(?:\s*[ºo°])?((?:(?:-\s?|\s-)[A-Z]{1,2}\b)*)|par[áa]grafo\s+[úu]nico)/i, /^([IVXLCDM]+(?:-[A-Z]{1,2})?)\s*[-–—.]|^(pena)\b/, /^([a-z]{1,2})\)/, /^(\d+(?:\.\d+)*)\s*[.)–-]/];

  function rotuloDoTrecho(texto) {
    var t = texto.replace(/^\s+/, ''), citado = /^["“‘']/.test(t), m;
    t = t.replace(/^["“‘'\s]+/, '');
    for (var n = 0; n < ROTULOS.length; n++) {
      m = ROTULOS[n].exec(n === 3 ? t.replace(/^Pena\b/, 'pena') : t);
      if (m) return { nivel: n, nome: (citado ? '"' : '') + (semAcento(((m[1] || '') + (m[2] || '')).toLowerCase()).replace(/[\s.–—-]/g, '') || '1') };
    }
    return null;
  }

  // Cada bloco é [texto, o que dele ficou fora do risco (null se nada foi riscado)]. O trecho riscado deu lugar ao vigente de mesmo rótulo que
  // vem depois dele no mesmo dispositivo, e leva junto o que tinha dentro. O que não tem substituto foi revogado, e continua à vista.
  function classesDosRiscos(blocos) {
    var rotulos = blocos.map(function (b) { return rotuloDoTrecho(b[0]); });
    var classes = blocos.map(function (b) {
      if (b[1] === null) return '';
      var fora = b[1].trim(), caduca = /encerrada\W*$/i.test(b[0]);
      var resto = fora.replace(SOBRA_DO_RISCO, ' ').replace(/[^a-zà-ú0-9]/gi, '');
      if (resto.length > 3 && !(caduca && fora.indexOf(b[0].trim().slice(0, 6)) !== 0)) return '';  // riscado só em parte
      return caduca ? 'riscado trocado' : 'riscado';  // a mudança feita por medida provisória que caducou não vale mais
    });
    return classes.map(function (classe, i) {
      if (classe !== 'riscado' || NOTA_DE_REVOGACAO.test(blocos[i][0])) return classe;
      var r = rotulos[i], j;
      if (r) {
        for (j = i + 1; j < blocos.length && j < i + 400; j++) {
          if (classes[j] || !rotulos[j]) continue;
          if (rotulos[j].nivel === r.nivel && rotulos[j].nome === r.nome) return (classes[i] = 'riscado trocado');
          if (rotulos[j].nivel < r.nivel || (r.nivel < 2 && rotulos[j].nivel === r.nivel)) break;
        }
      }
      for (j = i - 1; j >= 0 && classes[j]; j--) {  // o que está dentro de um dispositivo trocado sai com ele
        if (!r || (rotulos[j] && rotulos[j].nivel < r.nivel)) return (classes[i] = NOTA_DE_REVOGACAO.test(blocos[j][0]) ? classe : classes[j]);
      }
      return classe;
    });
  }

  // id "art-N" (ou "art-N-a") em cada artigo e, no rótulo "Art. N", o link direto para ele. Os artigos do
  // ato das disposições transitórias de uma constituição recomeçam do 1: o id deles é "art-adct-N".
  var TITULO_DO_ADCT = /^\s*ato das disposi[çc][õo]es (?:constitucionais )?(?:gerais e )?transit[óo]rias\s*$/i;

  function ancorarArtigos(raiz, caminho) {
    var usados = new Set(), ato = '', antigos = [];
    var ancorar = function (e, id) {
      if (usados.has(id)) return;
      usados.add(id);
      e.id = id;
      if (e.localName === 'p' || e.localName === 'li') rotularArtigo(e, '#/d/' + codificar(caminho) + '?art=' + id.slice(4));
    };
    raiz.querySelectorAll('p, li, td, h1, h2, h3, h4, h5, h6').forEach(function (e) {
      var inicio = e.textContent.slice(0, 80), m = ARTIGO.exec(inicio.slice(0, 40));
      if (!m) {
        if (usados.has('art-1') && TITULO_DO_ADCT.test(inicio)) ato = 'adct-';
        return;
      }
      var id = 'art-' + ato + Number(m[1].replace(/\./g, '')) + (m[2] ? '-' + m[2].toLowerCase() : '');
      if (e.classList.contains('riscado')) antigos.push([e, id]); else ancorar(e, id);
    });
    antigos.forEach(function (x) { ancorar(x[0], x[1]); });  // a âncora é a da redação em vigor; sem ela, a da antiga
    return usados.size;
  }

  function rotularArtigo(e, href) {
    var primeiro = e.firstChild;
    while (primeiro && primeiro.nodeType === 3 && !primeiro.nodeValue.trim()) primeiro = primeiro.nextSibling;
    if (!primeiro) return;
    var a = el('a', { class: 'art-rotulo', href: href, title: 'Link direto para este artigo' });
    if (primeiro.nodeType === 1 && (primeiro.localName === 'strong' || primeiro.localName === 'b') && ARTIGO.test(primeiro.textContent)) {
      e.insertBefore(a, primeiro);
      a.appendChild(primeiro);
    } else if (primeiro.nodeType === 3) {
      var m = ARTIGO.exec(primeiro.nodeValue);
      if (!m) return;
      var resto = primeiro.splitText(m[0].replace(/\s+$/, '').length);
      e.insertBefore(a, resto);
      a.appendChild(primeiro);
    }
  }

  // parágrafo, inciso (romano), alínea (letra) e item (número): cada nível ganha a sua classe
  function classificar(raiz) {
    var anterior = '';
    Array.prototype.forEach.call(raiz.children, function (e) {
      var classe = '', m;
      if (e.localName === 'p') {
        var t = e.textContent.slice(0, 28).replace(/^\s+/, '');
        if (e.id.indexOf('art-') === 0) classe = 'd-art';
        else if (/^(?:§\s*\d|par[áa]grafo\s+[úu]nico)/i.test(t)) classe = 'd-par';
        else if ((m = /^([IVXLCDM]+)\s*[-–—]\s/.exec(t)) && ROMANO.test(m[1]) && (m[1].length > 1 || 'IVX'.indexOf(m[1]) >= 0 || anterior === 'd-inc')) classe = 'd-inc';
        else if (/^[a-z]{1,2}\)\s/.test(t)) classe = 'd-ali';
        else if (/^\d{1,2}\s?[-–.)]\s/.test(t) && (anterior === 'd-ali' || anterior === 'd-item')) classe = 'd-item';
        if (classe) e.classList.add(classe);
      }
      anterior = classe;
    });
  }

  function chaveDeTexto(s) { return semAcento(String(s || '').toLowerCase()).replace(/[^a-z0-9]+/g, ''); }

  // O começo do texto costuma repetir o título e a ementa, que já estão no cabeçalho da página: a
  // repetição idêntica sai da tela; a epígrafe em maiúsculas ("LEI Nº 8.078, DE 11 DE…") fica, centrada.
  function abertura(raiz, titulo, ementa) {
    var doTitulo = chaveDeTexto(titulo), daEmenta = chaveDeTexto(ementa), vistos = 0;
    for (var e = raiz.firstElementChild; e && vistos < 6; e = e.nextElementSibling, vistos++) {
      if (/^h[1-6]$/.test(e.localName) || e.id) break;  // chegou a uma seção ou a um artigo
      if (e.localName !== 'p') continue;
      var chave = chaveDeTexto(e.textContent);
      if (chave && (chave === doTitulo || (daEmenta.length > 12 && chave === daEmenta))) e.hidden = true;
      else if (vistos === 0 && e.textContent.length < 200 && /\d/.test(e.textContent) && caixaAlta(e.textContent, 8)) e.classList.add('d-epigrafe');
    }
  }

  function ehNotaDeAlteracao(miolo) {
    var t = miolo.replace(/^[\s"“”'‘’*_]+/, '').replace(/[\s.*_]+$/, ''), c = t.charAt(0);
    if (!c || c === c.toLowerCase()) return false;  // a nota começa por maiúscula; a citação no meio da frase, não
    if (ROTULO_DE_NOTA.test(t)) return true;
    var m = ALTERACAO.exec(t);
    if (!m) return false;
    // antes do verbo vem, no máximo, o que foi alterado ("Parágrafo único", "“Caput” do artigo", "Item 2",
    // "Pena"); a citação de outra norma traz vírgula e número ("Lei nº 6.374/89, art. 8º, na redação…")
    var antes = t.slice(0, m.index);
    return antes.length <= 60 && antes.indexOf(',') < 0 && (DISPOSITIVO_ALTERADO.test(t) || !/\d/.test(antes));
  }

  function classeDaNota(miolo) {
    return NOTA_DE_SITUACAO.test(miolo) ? 'nota situacao' : ehNotaDeAlteracao(miolo) ? 'nota' : null;
  }

  // o texto que vem depois de um nó, até a quebra de linha ou o fim do bloco em que ele está
  function restoDaLinha(no) {
    var saida = '', atual = no;
    while (saida.length < 600) {
      while (!atual.nextSibling) {
        atual = atual.parentNode;
        if (!atual || atual.nodeType !== 1 || BLOCO.test(atual.localName)) return saida;
      }
      atual = atual.nextSibling;
      if (atual.nodeType === 1 && (atual.localName === 'br' || BLOCO.test(atual.localName))) return saida;
      var t = atual.textContent, q = t.indexOf('\n');
      if (q >= 0) return saida + t.slice(0, q);
      saida += t;
    }
    return saida;
  }

  // depois da nota, até o fim da linha, só há outras notas, pontuação e os rótulos que o compilador
  // deixa soltos, sem parênteses ("Vigência", "Regulamento", "Vide art. 96 - ADCT")
  function fechaALinha(resto) {
    if (!resto) return true;
    var sobra = resto.replace(PARENTESES_SOLTOS, function (tudo, miolo) { return classeDaNota(miolo) ? '' : tudo; })
      .replace(/vig[êe]ncia|regulamento|produ[çc][ãa]o de efeitos?/gi, '').replace(SO_PONTUACAO, '');
    return !sobra || ehNotaDeAlteracao(sobra);
  }

  // devolve quantas notas de alteração (as que dá para ocultar) o texto tem
  function marcarNotas(raiz) {
    var quantas = 0;
    raiz.querySelectorAll('em, i').forEach(function (e) {
      var t = e.textContent.trim();
      if (t.length < 4 || t.length > 400 || t[0] !== '(' || t[t.length - 1] !== ')') return;
      var classe = classeDaNota(t.slice(1, -1));
      if (!classe || (classe === 'nota' && !fechaALinha(restoDaLinha(e)))) return;
      e.className = classe;
      if (classe === 'nota') quantas++;
    });
    var andador = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT, null), nos = [], no;
    while ((no = andador.nextNode())) if (no.nodeValue.indexOf('(') >= 0) nos.push(no);
    nos.forEach(function (n) {
      var pai = n.parentNode;
      if (!pai || (pai.nodeType === 1 && pai.closest('pre, code, .nota'))) return;
      var texto = n.nodeValue, ultimo = 0, frag = null, m;
      PARENTESES.lastIndex = 0;
      while ((m = PARENTESES.exec(texto))) {
        var classe = classeDaNota(m[1]);
        if (!classe) continue;
        if (classe === 'nota') {
          var depois = texto.slice(m.index + m[0].length), quebra = depois.indexOf('\n');
          if (!fechaALinha(quebra >= 0 ? depois.slice(0, quebra) : depois + restoDaLinha(n))) continue;
        }
        if (!frag) frag = document.createDocumentFragment();
        if (m.index > ultimo) frag.appendChild(document.createTextNode(texto.slice(ultimo, m.index)));
        frag.appendChild(el('span', { class: classe }, m[0]));
        if (classe === 'nota') quantas++;
        ultimo = m.index + m[0].length;
      }
      if (!frag) return;
      if (ultimo < texto.length) frag.appendChild(document.createTextNode(texto.slice(ultimo)));
      pai.replaceChild(frag, n);
    });
    return quantas;
  }

  // registro bruto em JSON (súmulas e precedentes trazem o do CNJ): fica recolhido
  function recolherDados(raiz) {
    raiz.querySelectorAll('pre').forEach(function (pre) {
      var t = pre.textContent.trim(), linhas = t.split('\n').length;
      if ((linhas < 30 && t.length < 1500) || !/^[{[]/.test(t) || !/[}\]]$/.test(t)) return;
      var caixa = el('details', { class: 'bruto' }, el('summary', null, 'Mostrar o registro em JSON (' + numeroBR(linhas) + ' linhas)'));
      pre.parentNode.insertBefore(caixa, pre);
      caixa.appendChild(pre);
    });
  }

  // O h1 da página é o título da norma: os títulos do texto passam a começar no h2 e a descer um
  // nível por vez (o que conta é quantos títulos contêm o atual, não a marcação do Markdown), para
  // quem navega pelos títulos com leitor de tela.
  function renivelar(h, profundidade) {
    var etiqueta = 'h' + Math.min(profundidade + 2, 6);
    if (h.localName === etiqueta) return h;
    var novo = document.createElement(etiqueta);
    for (var k = 0; k < h.attributes.length; k++) novo.setAttribute(h.attributes[k].name, h.attributes[k].value);
    while (h.firstChild) novo.appendChild(h.firstChild);
    h.parentNode.replaceChild(novo, h);
    return novo;
  }

  // títulos do texto, em ordem, com o nível (0 = o mais alto usado na norma) e um id estável:
  // "sec-titulo-ii-capitulo-i" sai dos rótulos do título e dos que o contêm
  function secoes(raiz) {
    var titulos = raiz.querySelectorAll('h1, h2, h3, h4, h5, h6'), niveis = [], lista = [], usados = new Set(), pilha = [];
    titulos.forEach(function (h) {
      var n = Number(h.localName[1]);
      if (niveis.indexOf(n) < 0) niveis.push(n);
    });
    niveis.sort();
    var abertos = [];  // níveis, no Markdown, dos títulos que contêm o atual
    titulos.forEach(function (velho) {
      if (velho.classList.contains('trocado')) return;
      var marcado = Number(velho.localName[1]), nivel = niveis.indexOf(marcado);
      while (abertos.length && abertos[abertos.length - 1] >= marcado) abertos.pop();
      var h = renivelar(velho, abertos.length);
      abertos.push(marcado);
      var texto = h.textContent.replace(/\s+/g, ' ').trim();
      h.classList.add('nv' + Math.min(nivel, 4));
      if (caixaAlta(texto, 4)) h.classList.add('caixa-alta');
      if (!texto || h.id) return;  // título que é um artigo fica fora do sumário
      while (pilha.length && pilha[pilha.length - 1].nivel >= nivel) pilha.pop();
      var proprio = slug(texto.split(/\s[—–-]\s/)[0]).slice(0, 32) || 'secao';
      var id = ('sec-' + pilha.map(function (p) { return p.slug; }).concat(proprio).join('-')).slice(0, 96), base = id, k = 2;
      while (usados.has(id)) id = base + '-' + k++;
      usados.add(id);
      h.id = id;
      pilha.push({ nivel: nivel, slug: proprio });
      lista.push({ el: h, nivel: nivel, texto: texto, id: id });
    });
    return lista;
  }

  // Sumário em árvore. Normas grandes (o Código Civil tem quase 400 títulos) mostram os níveis de
  // cima e recolhem os de baixo; o ramo da seção em leitura abre sozinho, e os outros, pelo botão.
  function montarSumario(lista, caminho) {
    var porNivel = [], corte = 0, soma = 0;
    lista.forEach(function (s) { porNivel[s.nivel] = (porNivel[s.nivel] || 0) + 1; });
    for (var n = 0; n < porNivel.length; n++) {
      soma += porNivel[n] || 0;
      if (n > 0 && soma > SUMARIO_ABERTO) break;
      corte = n;
    }
    var raiz = el('ol'), pilha = [{ nivel: -1, ol: raiz }], itens = [];
    lista.forEach(function (s) {
      while (pilha[pilha.length - 1].nivel >= s.nivel) pilha.pop();
      var pai = pilha[pilha.length - 1];
      if (!pai.ol) {
        pai.ol = el('ol');
        if (pai.nivel >= corte) {  // sublista recolhida, com o botão que a abre
          pai.ol.hidden = true;
          pai.botao = el('button', { class: 'sum-abrir', type: 'button', 'aria-expanded': 'false', 'aria-label': 'Subdivisões de ' + pai.texto }, icone('chevron'));
          pai.botao.addEventListener('click', function () {
            pai.manual = pai.ol.hidden;
            abrirRamo(pai, pai.ol.hidden);
          });
          pai.li.appendChild(pai.botao);
        }
        pai.li.appendChild(pai.ol);
      }
      var a = el('a', { class: caixaAlta(s.texto, 4) ? 'caixa-alta' : null, href: '#/d/' + codificar(caminho) + '?sec=' + encodeURIComponent(s.id) }, s.texto);
      var item = { nivel: s.nivel, texto: s.texto, el: s.el, a: a, li: el('li', null, a), ol: null, botao: null, pai: pai.li ? pai : null, manual: false, automatico: false };
      pai.ol.appendChild(item.li);
      pilha.push(item);
      itens.push(item);
    });

    function abrirRamo(item, abrir) {
      if (!item.botao) return;
      item.ol.hidden = !abrir;
      item.botao.setAttribute('aria-expanded', String(abrir));
    }

    var navegacao = el('nav', { class: 'sumario', 'aria-label': 'Sumário da norma' }, el('h2', { class: 'lateral-titulo' }, 'Sumário'), raiz);
    var atual = -1;

    // a seção em leitura: o último título que já passou do alto da janela
    function acompanhar() {
      var limite = document.querySelector('.topo').offsetHeight + 48, lo = 0, hi = itens.length - 1, achado = -1;
      while (lo <= hi) {
        var meio = (lo + hi) >> 1;
        if (itens[meio].el.getBoundingClientRect().top <= limite) { achado = meio; lo = meio + 1; } else hi = meio - 1;
      }
      if (achado === atual) return;
      if (atual >= 0) itens[atual].a.removeAttribute('aria-current');
      var abertos = [];
      for (var p = achado >= 0 ? itens[achado].pai : null; p; p = p.pai) abertos.push(p);
      itens.forEach(function (it) {
        if (!it.automatico || abertos.indexOf(it) >= 0) return;
        it.automatico = false;
        if (!it.manual) abrirRamo(it, false);
      });
      abertos.forEach(function (it) {
        if (it.botao && it.ol.hidden) { it.automatico = true; abrirRamo(it, true); }
      });
      atual = achado;
      if (achado >= 0) { itens[achado].a.setAttribute('aria-current', 'location'); mostrarAtual(); }
    }

    // mantém o item atual à vista dentro da lateral (ou da caixa), sem mexer na rolagem da página
    function mostrarAtual() {
      if (atual < 0) return;
      var a = itens[atual].a, caixa = a.closest('.lateral, .folha-corpo');
      if (!caixa) return;
      var ra = a.getBoundingClientRect(), rc = caixa.getBoundingClientRect();
      if (ra.top < rc.top + 12) caixa.scrollTop -= rc.top + 12 - ra.top;
      else if (ra.bottom > rc.bottom - 12) caixa.scrollTop += ra.bottom - rc.bottom + 12;
    }

    return { el: navegacao, acompanhar: acompanhar, mostrarAtual: mostrarAtual };
  }

  // ---------------------------------------------------------------- renderização segura do Markdown

  var PERMITIDAS = new Set(('a abbr b blockquote br caption cite code col colgroup dd del div dl dt em h1 h2 h3 h4 h5 h6 hr i img ins ' +
    'kbd li mark ol p pre q s small span strike strong sub sup table tbody td tfoot th thead tr u ul').split(' '));
  var DESCARTAR = new Set(('applet audio base button canvas embed form frame frameset head iframe input link math meta noscript ' +
    'object option portal script select source style svg template textarea title track video').split(' '));
  var ATRIBUTOS = {
    a: ['href', 'title'], img: ['src', 'alt', 'title', 'width', 'height'], td: ['colspan', 'rowspan', 'align', 'valign'],
    th: ['colspan', 'rowspan', 'align', 'valign', 'scope'], col: ['span'], colgroup: ['span'], ol: ['start', 'type', 'reversed'],
    li: ['value'], abbr: ['title'], p: ['align'], div: ['align']
  };

  function renderizar(corpo, caminho) {
    if (!md) md = window.markdownit({ html: true, linkify: false, typographer: false });
    var modelo = document.createElement('template');
    modelo.innerHTML = md.render(corpo);
    limpar(modelo.content, caminho);
    return modelo.content;
  }

  function limpar(no, caminho) {
    Array.prototype.slice.call(no.childNodes).forEach(function (f) {
      if (f.nodeType === 3) return;
      if (f.nodeType !== 1) { f.remove(); return; }
      var tag = f.localName;
      if (DESCARTAR.has(tag)) { f.remove(); return; }
      limpar(f, caminho);
      if (!PERMITIDAS.has(tag)) {  // html, body, font, center…: fica o conteúdo
        while (f.firstChild) f.parentNode.insertBefore(f.firstChild, f);
        f.remove();
        return;
      }
      var ok = ATRIBUTOS[tag] || [];
      Array.prototype.slice.call(f.attributes).forEach(function (a) { if (ok.indexOf(a.name) < 0) f.removeAttribute(a.name); });
      if (tag === 'a') {
        var href = urlSegura(f.getAttribute('href'), caminho, false);
        if (!href) f.removeAttribute('href');
        else {
          f.setAttribute('href', href);
          // o que sai do site abre em outra aba; o CSS põe o sinal disso depois do link
          if (/^https?:/.test(href)) { f.setAttribute('target', '_blank'); f.setAttribute('rel', 'noopener noreferrer'); }
        }
      } else if (tag === 'img') {
        var src = urlSegura(f.getAttribute('src'), caminho, true);
        if (!src) { f.replaceWith(document.createTextNode(f.getAttribute('alt') || '')); return; }
        f.setAttribute('src', src);
        f.setAttribute('loading', 'lazy');
        f.setAttribute('referrerpolicy', 'no-referrer');
      }
    });
  }

  // http(s) e mailto passam; caminho relativo aponta para o arquivo do acervo no commit publicado.
  // Quem decide o esquema é o parser de URL, o mesmo que o navegador usa ao seguir o link: ele
  // descarta tab e quebra de linha, então "jav&#9;ascript:" é javascript: e não caminho relativo.
  function urlSegura(valor, caminho, imagem) {
    var v = (valor || '').trim(), u, alvo;
    if (!v || v[0] === '#') return null;
    try { u = new URL(v, 'https://acervo.invalid/' + codificar(caminho)); } catch (e) { return null; }
    if (u.origin === 'https://acervo.invalid') {
      try { alvo = decodeURIComponent(u.pathname.slice(1)); } catch (e) { return null; }
      if (!semSaltos(alvo)) return null;  // "..%2F" decodificado sairia do repositório
      if (imagem) return urlTexto(alvo);
      return /\.md$/.test(alvo) ? '#/d/' + codificar(alvo) : urlGithub(alvo);
    }
    if (u.protocol === 'https:' || u.protocol === 'http:') return u.href;
    if (!imagem && u.protocol === 'mailto:') return u.href;
    if (imagem && /^data:image\/(png|jpe?g|gif|webp)[;,]/i.test(u.href)) return u.href;
    return null;
  }

  // ---------------------------------------------------------------- julgados
  //
  // As fontes da jurisprudência publicam registros de banco de dados, e o acervo os guarda como vieram: o
  // CNJ em JSON, o STJ e o TCU com um campo por título ("### questaoSubmetidaAJulgamento"). Aqui o Markdown
  // do registro vira outro, de ler: a ementa em parágrafos, os campos com nome por extenso, a legislação
  // indexada decodificada. O JSON continua no fim da página, recolhido.

  var DECISOES = {
    MERITO: 'Julgamento de mérito', REFERENDO: 'Referendo', MEDIDA_CAUTELAR: 'Medida cautelar', QUESTAO_DE_ORDEM: 'Questão de ordem',
    AGRAVO_REGIMENTAL: 'Agravo regimental', EMBARGOS_DE_DECLARACAO: 'Embargos de declaração', OUTROS: 'Outra decisão'
  };
  var LIMITE_DO_CNJ = 6000;  // caracteres: a API corta aí a ementa e a decisão
  // campos do STJ e do TCU que são texto, com o título que levam, na ordem em que interessam a quem lê
  var TEXTOS_DO_REGISTRO = {
    ENUNCIADO: 'Enunciado', questaoSubmetidaAJulgamento: 'Questão submetida a julgamento', teseFirmada: 'Tese firmada',
    delimitacaoJulgado: 'Delimitação do julgado', entendimentoAnterior: 'Entendimento anterior', informacoesComplementares: 'Informações complementares',
    anotacoesNUGEPNAC: 'Anotações do NUGEPNAC', referenciaLegislativa: 'Referência legislativa', EXCERTO: 'Fundamentos e precedentes'
  };
  // e os que são um dado só, que ficam juntos numa lista
  var DADOS_DO_REGISTRO = {
    situacao: 'Situação', orgaoJulgador: 'Órgão julgador', dataPrimeiraAfetacao: 'Primeira afetação', dataJulgamento: 'Julgamento',
    dataPublicacaoAcordao: 'Publicação do acórdão', dataAudienciaPublica: 'Audiência pública',
    sumulaOriginada: 'Súmula originada', referenciaSumular: 'Súmula relacionada', Assuntos: 'Assuntos',
    AREA: 'Área', TEMA: 'Tema', SUBTEMA: 'Subtema', COLEGIADO: 'Colegiado', DATASESSAOFORMATADA: 'Sessão', NUMAPROVACAO: 'Aprovação',
    AUTORTESE: 'Autor da tese', TIPOPROCESSO: 'Tipo de processo', VIGENTE: 'Vigente', PUBLICACAO: 'Publicação', REFERENCIALEGAL: 'Referência legal', INDEXACAO: 'Indexação'
  };
  // repetem o título, a lista ou o número interno do banco de dados
  var CAMPOS_REPETIDOS = ['sequencialPrecedente', 'tipoPrecedente', 'numeroPrecedente', 'audienciaPublica', 'temasDoSTF', 'KEY', 'NUMERO',
    'APROVACAO', 'ANOAPROVACAO', 'FUNCAOAUTORTESE', 'INDEXADORESCONSOLIDADOS'];
  var ORGAOS_DO_STJ = { CE: 'Corte Especial', S1: 'Primeira Seção', S2: 'Segunda Seção', S3: 'Terceira Seção' };

  function julgadoLegivel(corpo) {
    var secoes = [{ nivel: 0, titulo: '', texto: '' }], cerca = false;
    corpo.split('\n').forEach(function (l) {
      var m = cerca ? null : /^(#{1,6})\s+(.*)$/.exec(l);
      if (/^```/.test(l)) cerca = !cerca;
      if (m) secoes.push({ nivel: m[1].length, titulo: m[2].trim(), texto: '' });
      else secoes[secoes.length - 1].texto += l + '\n';
    });
    secoes.forEach(function (s) {
      var m = /^\s*```json\n([\s\S]*?)\n```\s*$/.exec(s.texto);
      if (m) s.registro = JSON.parse(m[1]);
    });
    if (!secoes[0].texto.trim()) secoes.shift();
    if (secoes.some(function (s) { return s.registro; })) return registroDoCNJ(secoes);
    if (secoes.some(function (s) { return /^Registro\s/.test(s.titulo); })) return registroDeCampos(secoes);
    if (secoes.some(function (s) { return s.titulo === 'Data da decisão' || s.titulo === 'Data de aprovação'; })) return verbeteDoCaderno(secoes);
    return corpo;
  }

  function escreverSecao(s) { return (s.nivel ? '#'.repeat(s.nivel) + ' ' + s.titulo + '\n\n' : '') + s.texto.trim(); }

  function escaparMarkdown(t) {
    return t.replace(/[\\`*_{}\[\]<>#|~&]/g, '\\$&').replace(/^(\s*\d+)([.)])/gm, '$1\\$2').replace(/^(\s*)([-+])(?=\s)/gm, '$1\\$2');
  }

  function romano(n) {
    return [[10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I']].reduce(function (r, p) { while (n >= p[0]) { r += p[1]; n -= p[0]; } return r; }, '');
  }

  // A ementa vem numa linha só: cada item ("1. ", "2. ") e cada parte ("II. Questão em discussão") abre
  // um parágrafo, desde que a numeração siga a ordem. Há ementas em que o primeiro item não tem número
  // ("Ação direta de inconstitucionalidade. 2. Artigos…") e outras que recomeçam do 1 em cada parte.
  var ITEM_DE_EMENTA = new RegExp('(^|[.;:?!)\\]"”…] |[A-ZÀ-Ý]{4,} |(?:caso em exame|quest(?:[ãa]o|[õo]es) em discuss[ãa]o|raz[õo]es de decidir|dispositivo(?: e teses?)?) )' +
    '(\\d{1,2}|[IVX]{1,5})(?:[.)]|\\s?[-–—])\\s?(?=["“‘(\\[]?[A-ZÀ-Ý])', 'gi');
  // "ART. 2. DA LEI", "PAR. 1. DO ART. 4.": aí o número é do dispositivo
  var ANTES_DE_DISPOSITIVO = /(?:^|[^a-zà-ÿ])(?:arts?|artigos?|par|pars|par[áa]grafos?|incs?|incisos?|al|al[íi]neas?|let|letras?|n|ns|nr|nrs|n[úu]meros?|it|itens|item|leis?|fls?|pp?|temas?|s[úu]mulas?|anexos?|se[çc][ãa]o|cap[íi]tulos?|t[íi]tulos?)\.? $/i;

  function emParagrafos(texto) {
    var t = texto.trim(), n = { pontos: [], ultimo: 0, escrever: String }, r = { pontos: [], ultimo: 0, escrever: romano }, m;
    ITEM_DE_EMENTA.lastIndex = 0;
    while ((m = ITEM_DE_EMENTA.exec(t))) {
      var inicio = m.index + m[1].length, s = /\d/.test(m[2]) ? n : r, seguinte = t[m.index + m[0].length].replace(/["“‘(\[]/, '') || t[m.index + m[0].length + 1];
      ITEM_DE_EMENTA.lastIndex = m.index + m[0].length;
      if (m[2] !== m[2].toUpperCase() || seguinte === seguinte.toLowerCase() || ANTES_DE_DISPOSITIVO.test(t.slice(Math.max(0, inicio - 14), inicio))) continue;
      var valor = [1, s.ultimo + 1, s.ultimo + 2].filter(function (v) { return s.escrever(v) === m[2]; })[0];
      if (!valor || (valor === 1 && s.ultimo === 1)) continue;
      s.ultimo = valor;
      s.pontos.push(inicio);
    }
    var pontos = [0].concat(n.pontos.length > 1 || (n.pontos.length && n.ultimo > 1) ? n.pontos : [], r.pontos.length > 1 ? r.pontos : [], t.length)
      .sort(function (a, b) { return a - b; });
    return pontos.slice(1).map(function (fim, k) { return escaparMarkdown(t.slice(pontos[k], fim).trim()); }).filter(Boolean).join('\n\n');
  }

  function registroDoCNJ(secoes) {
    var registros = secoes.filter(function (s) { return s.registro; }), ordem = Object.keys(DECISOES), saida = [];
    secoes.forEach(function (s) { if (!s.registro && !/^\s*n[ãa]o informad[oa]\.?\s*$/i.test(s.texto)) saida.push(escreverSecao(s)); });
    registros.map(function (s) { return s.registro; }).filter(function (r) { return r.textoEmenta || r.textoDecisao; })
      .sort(function (a, b) { return ordem.indexOf(a.decisao) - ordem.indexOf(b.decisao); })
      .forEach(function (r) {
        saida.push('## ' + (DECISOES[r.decisao] || DECISOES.OUTROS));
        [['Ementa', r.textoEmenta], ['Decisão', r.textoDecisao]].forEach(function (p) {
          if (!p[1]) return;
          var t = p[1].replace(/^\s*(?:e ?m ?e ?n ?t ?a\b|decis[ãa]o\s*:)[\s:;.–-]*/i, '');
          // cada sessão do julgamento vem com o seu "Decisão:"
          saida.push('### ' + p[0], p[0] === 'Ementa' ? emParagrafos(t) : escaparMarkdown(t).replace(/([.;:?!)”"])\s+(?=Decis[ãa]o\s*:)/g, '$1\n\n'));
          if (p[1].length >= LIMITE_DO_CNJ - 10) saida.push('> O texto termina aqui na fonte, que o corta em 6.000 caracteres. Leia o inteiro teor.');
        });
        if (/^https:\/\//.test(r.linkDecisao || '')) saida.push('[Inteiro teor no STF](' + r.linkDecisao + ')');
        var leis = legislacaoIndexada(r.textoAtoImpugnado || '');
        if (leis.length) saida.push('### Legislação citada', leis.map(function (l) { return '- ' + escaparMarkdown(l); }).join('\n'));
      });
    var primeiro = registros[0].registro;
    var processos = (primeiro.processosParadigma || []).filter(function (p) { return p.numero; }).map(function (p) {
      var nome = 'Processo nº ' + p.numero;
      return '- ' + (/^https:\/\//.test(p.link || '') ? '[' + nome + '](' + p.link + ')' : nome);
    });
    if (processos.length) saida.push('## ' + (processos.length > 1 ? 'Processos paradigma' : 'Processo paradigma'), processos.join('\n'));
    (primeiro.suspensoes || []).forEach(function (x) {
      if (x.ativa) saida.push('> **' + escaparMarkdown(x.descricao || 'Suspensão') + '** dos processos sobre este tema desde ' + x.dataSuspensao + ', segundo o CNJ.');
    });
    return saida.concat(registros.map(escreverSecao)).join('\n\n') + '\n';
  }

  function registroDeCampos(secoes) {
    var saida = [], registros = [];
    secoes.forEach(function (s) {
      if (/^Registro\s/.test(s.titulo)) registros.push({ titulo: s.titulo, campos: {} });
      else if (registros.length && s.nivel > 2) {
        var campos = registros[registros.length - 1].campos, temas = campos.temasDoSTF = campos.temasDoSTF || [], texto = s.texto.trim();
        // o precedente do STJ ligado a mais de um tema do STF repete o número e a descrição
        if (s.titulo === 'numeroRepercussaoGeralSTF') temas.push([texto, '']);
        else if (s.titulo === 'descricaoRepercussaoGeral' && temas.length) temas[temas.length - 1][1] = texto;
        else campos[s.titulo] = texto;
      } else saida.push(escreverSecao(s));
    });
    registros.forEach(function (r) {
      var c = r.campos, nivel = registros.length > 1 ? '### ' : '## ', dados = [];
      if (registros.length > 1) saida.push('## ' + r.titulo);
      Object.keys(TEXTOS_DO_REGISTRO).forEach(function (k) {
        if (c[k]) saida.push(nivel + TEXTOS_DO_REGISTRO[k], k === 'EXCERTO' ? emLista(c[k]) : k === 'ENUNCIADO' ? c[k].replace(/^S[ÚU]MULA\s+TCU\s+\d+\s*:\s*/i, '') : c[k]);
      });
      Object.keys(DADOS_DO_REGISTRO).forEach(function (k) { if (c[k]) dados.push('- **' + DADOS_DO_REGISTRO[k] + ':** ' + valorDoDado(k, c)); });
      (c.temasDoSTF || []).forEach(function (x) {
        dados.push('- **Repercussão geral no STF:** [Tema ' + x[0] + '](../../stf/repercussao-geral/tema-' + x[0] + '.md)' + (x[1] ? '. ' + x[1] : ''));
      });
      Object.keys(c).forEach(function (k) {  // campo novo na fonte: aparece com o nome que tem lá
        if (c[k] && !TEXTOS_DO_REGISTRO[k] && !DADOS_DO_REGISTRO[k] && CAMPOS_REPETIDOS.indexOf(k) < 0) dados.push('- **' + escaparMarkdown(k) + ':** ' + c[k]);
      });
      if (dados.length) saida.push(nivel + 'Dados do registro', dados.join('\n'));
    });
    return saida.join('\n\n') + '\n';
  }

  // As súmulas dos cadernos do STF e do STJ: o enunciado e a observação antes, os dados curtos numa lista, e o que o STJ
  // escreve em código ("DJ DATA:04/10/2006 PG:00281") por extenso.
  function verbeteDoCaderno(secoes) {
    var por = {}, dados = [], saida;
    secoes.forEach(function (s) { por[s.titulo] = s; });
    [['Assunto'], ['Órgão julgador'], ['Data da decisão', 'Decisão'], ['Data de aprovação', 'Aprovação'], ['Fonte de publicação', 'Publicação'], ['Fonte', 'Publicação']].forEach(function (d) {
      var s = por[d[0]], linhas = s ? s.texto.trim().split(/\s*\n\s*/) : [];
      if (s) dados.push('- **' + (d[1] || d[0]) + ':** ' + linhas.map(publicacaoDoSTJ).join('; ').replace(/\.;/g, ';'));
    });
    saida = [por.Enunciado, por['Observação']].filter(Boolean).map(escreverSecao);
    if (dados.length) saida.push('## Dados do verbete', dados.join('\n'));
    ['Referência legislativa', 'Referências legislativas', 'Excerto dos precedentes originários', 'Precedentes'].forEach(function (nome) {
      var s = por[nome];
      if (!s) return;
      if (nome === 'Referências legislativas') saida.push('## ' + nome, legislacaoDoSTJ(s.texto).map(function (l) { return '- ' + escaparMarkdown(l); }).join('\n'));
      else if (nome === 'Precedentes' && por['Data da decisão']) saida.push('## ' + nome, s.texto.trim().split(/\n\s*\n/).map(function (b) { return '- ' + precedenteDoSTJ(b); }).join('\n'));
      else saida.push(escreverSecao(s));
    });
    return saida.join('\n\n') + '\n';
  }

  // "DJ DATA:04/10/2006 PG:00281" -> "DJ de 04/10/2006, p. 281"; "RSSTJ VOL.:00008 PG:00059" -> "RSSTJ, vol. 8, p. 59"
  function publicacaoDoSTJ(linha) {
    var m = /^([A-Za-z0-9]+) (?:DATA:(\d\d\/\d\d\/\d{4})|VOL\.:0*(\d[\d/]*)(?: ([A-ZÇ]+\/\d{4}))?)(?: PG:0*(\d+))?$/.exec(linha.trim());
    if (!m) return linha.trim();
    return m[1] + (m[2] ? ' de ' + m[2] : ', vol. ' + m[3] + (m[4] ? ', ' + m[4].toLowerCase() : '')) + (m[5] ? ', p. ' + m[5] : '');
  }

  // "REsp 676678 RS 2004/0086677-0 Decisão:18/11/2004", e nas linhas seguintes onde o acórdão saiu
  function precedenteDoSTJ(bloco) {
    var linhas = bloco.trim().split(/\s*\n\s*/), k = linhas.findIndex(function (l) { return / (?:DATA|VOL\.):/.test(l); });
    if (k < 0) k = linhas.length;
    var caso = linhas.slice(0, k).join(' ').replace(/ (\d{4}\/\d{7}-\d)(?= |$)/, ' ($1)').replace(/ Decisão:(\d\d\/\d\d\/\d{4})$/, ', julgado em $1');
    return caso + (k < linhas.length ? (k ? ': ' : '') + linhas.slice(k).map(publicacaoDoSTJ).join('; ') : '');
  }

  // "Fundamento legal- Lei nº 1.711, art. 184.- Súmula do STF nº 347.Precedentes- Proc. nº…"
  function emLista(t) {
    if (!/^\s*Fundamentos?\s+lega(?:l|is)\s*-/i.test(t)) return t;
    return t.replace(/(^|\.)\s*(Fundamentos?\s+lega(?:l|is)|Precedentes?|Dados?\s+d[ae]\s+[^-]{3,40})\s*-\s*/gi, '$1\n\n**$2**\n\n- ').replace(/\.\s*-\s+/g, '.\n- ');
  }

  function valorDoDado(campo, c) {
    var v = c[campo], data = /^(\d{4})-(\d\d)-(\d\d)$/.exec(v);
    if (data) return data[3] + '/' + data[2] + '/' + data[1];
    if (campo === 'orgaoJulgador') return ORGAOS_DO_STJ[v] || v;
    if (campo === 'VIGENTE') return v === 'true' ? 'sim' : v === 'false' ? 'não' : v;
    if (campo === 'NUMAPROVACAO') return ((c.APROVACAO || '') + ' nº ' + v + (c.ANOAPROVACAO ? ', de ' + c.ANOAPROVACAO : '')).trim();
    if (campo === 'sumulaOriginada' || campo === 'referenciaSumular') return '[Súmula nº ' + v + '](../sumulas/sumula-' + v + '.md)';
    return v.replace(/^\[([\s\S]*)\]$/, '$1');  // as listas do TCU vêm entre colchetes
  }

  var DO_ESTADO = { AC: 'o', AL: 'e', AM: 'o', AP: 'o', BA: 'a', CE: 'o', ES: 'o', GO: 'e', MA: 'o', MG: 'e', MS: 'e', MT: 'e', PA: 'o', PB: 'a', PE: 'e',
    PI: 'o', PR: 'o', RJ: 'o', RN: 'o', RO: 'e', RR: 'e', RS: 'o', SC: 'e', SE: 'e', SP: 'e', TO: 'o' };

  function doEstado(uf) { return uf === 'DF' ? 'do Distrito Federal' : 'do Estado d' + DO_ESTADO[uf] + ' ' + UFS[uf]; }

  // ---- a legislação que o STF indexa em código: "LEG-FED LEI-008112 ANO-1990 ART-00005 PAR-00002 LEI ORDINÁRIA"

  var NORMAS_INDEXADAS = {
    LEI: 'Lei', LCP: 'Lei Complementar', LDL: 'Lei Delegada', DEC: 'Decreto', DEL: 'Decreto-Lei', MPR: 'Medida Provisória', DLG: 'Decreto Legislativo',
    EMC: 'Emenda Constitucional', EMCR: 'Emenda Constitucional de Revisão', RES: 'Resolução', PRT: 'Portaria', INT: 'Instrução Normativa', PRV: 'Provimento',
    PJL: 'Projeto de Lei', PJLCP: 'Projeto de Lei Complementar', PEC: 'Proposta de Emenda à Constituição', SUMSTF: 'Súmula', SUMSTJ: 'Súmula', SUMTST: 'Súmula',
    SUMTSE: 'Súmula', SUV: 'Súmula Vinculante', CVC: 'Convenção', CNV: 'Convênio', PCT: 'Pacto', ATO: 'Ato', EDT: 'Edital', CIR: 'Circular',
    DLB: 'Deliberação', RSN: 'Resolução Normativa'
  };
  var DISPOSITIVO_INDEXADO = /^(?:(ART|PAR|INC|LET|ITEM)-(\S+)|("?CAPUT"?))$/;

  function legislacaoIndexada(texto) {
    var partes = texto.split(/\bLEG-(FED|EST|MUN|DIS|INT|IMP)\s+/), saida = [];
    for (var k = 1; k < partes.length; k += 2) {
      var nome = normaIndexada(partes[k], partes[k + 1].trim());
      if (nome && saida.indexOf(nome) < 0) saida.push(nome);
    }
    return saida;
  }

  // O caderno do STJ usa o mesmo código com outra pontuação, e põe entre a norma e os artigos o apelido dela:
  // "LEG:FED LEI:005869 ANO:1973", "***** CPC-73 CÓDIGO DE PROCESSO CIVIL DE 1973", "ART:00100 INC:00002".
  function legislacaoDoSTJ(texto) {
    return texto.split(/\bLEG:/).slice(1).map(function (bloco) {
      var linhas = bloco.trim().split(/\s*\n\s*/), codigo = [], fora = [];
      linhas.forEach(function (l, k) {
        if (!k || /^(?:ART|PAR|INC|LET|ITEM|NUM|SUM):/.test(l)) codigo.push(l);
        else fora.push(l.replace(/^\*{5} /, ''));
      });
      var apelido = fora.join(' '), t = codigo.join(' ').replace(/\b(CFD|CFB):\S+/, /^ADCT-/.test(apelido) ? 'ADCT' : 'CF').replace(/:(?:\*+|0+)(?=\s|$)/g, '')
        .replace(/ EDIÇÃO:(\d+)/, '').replace(/\b([A-Z]+):/g, '$1-');
      var tribunal = /\b(STJ|STF|TFR|SUPREMO TRIBUNAL FEDERAL)\b/.exec(apelido), sumulas = t.match(/\bSUM-\d+/g);
      if (sumulas && tribunal) {
        return 'Súmula' + (sumulas.length > 1 ? 's' : '') + ' nº ' + sumulas.map(function (s) { return Number(s.slice(4)); }).join(', ') + ' do ' + (tribunal[1].length > 3 ? 'STF' : tribunal[1]);
      }
      var m = /^([A-Z]+) (.*)$/.exec(t), nome = m && normaIndexada(m[1], m[2]);
      if (!nome) return bloco.replace(/\*{5,}/g, '').trim().replace(/\s+/g, ' ');
      return nome + (apelido && !/^(?:CF|ADCT|RISTJ)-/.test(apelido) ? ' ' + apelido.replace(/^[^(].*$/, '($&)') : '');
    });
  }

  function normaIndexada(esfera, t) {
    var m = /^([A-Z]+)(?:-0*(\d+[A-Z]?(?:-\d+)?))?(?=[\s,.;(]|$)/.exec(t);
    if (!m) return null;
    var ano = /\bANO-(\d{4})\b/.exec(t), artigos = [], fora = [], nome, dono = '';
    t.slice(m[0].length).split(/\s+/).forEach(function (p) {
      var d = DISPOSITIVO_INDEXADO.exec(p.replace(/[,.;]+$/, ''));
      if (!d) { if (p && !/^ANO-\d{4}$/.test(p)) fora.push(p); return; }
      if (d[1] === 'ART') artigos.push([artigoIndexado(d[2])]);
      else if (artigos.length) artigos[artigos.length - 1].push(d[3] ? 'caput' : dispositivoIndexado(d[1], d[2]));
    });
    var resto = fora.join(' '), numero = m[2] ? (/^\d+$/.test(m[2]) ? numeroBR(Number(m[2])) : m[2]) + (ano ? '/' + ano[1] : '') : '';
    var uf = esfera === 'EST' || esfera === 'MUN' ? (/\(([A-Z]{2})\)/.exec(resto) || /(?:^|[\s,(-])([A-Z]{2})[).]*$/.exec(resto) || /^([A-Z]{2})\b/.exec(resto) || [])[1] : null;
    if (!UFS[uf]) uf = null;
    if (esfera === 'EST') dono = uf ? ' ' + doEstado(uf) : ' (estadual)';
    else if (esfera === 'DIS') dono = ' do Distrito Federal';
    else if (esfera === 'MUN') dono = ' (municipal' + (uf ? ', ' + uf : '') + ')';
    if (m[1] === 'CF') nome = 'Constituição Federal' + (ano ? ' de ' + ano[1] : '');
    else if (m[1] === 'ADCT') nome = 'Ato das Disposições Constitucionais Transitórias' + (esfera === 'FED' ? '' : ' da Constituição' + dono);
    else if (m[1] === 'CES') nome = 'Constituição' + (uf ? dono : ' Estadual');
    else if (m[1] === 'RGI') nome = 'Regimento Interno' + (ano ? ' de ' + ano[1] : '');
    else if (NORMAS_INDEXADAS[m[1]] && numero) {
      nome = NORMAS_INDEXADAS[m[1]] + (esfera === 'FED' && /^(?:LEI|LCP|DEC|EMC)$/.test(m[1]) ? ' federal' : '') + ' nº ' + numero + (/^SUM/.test(m[1]) ? ' do ' + m[1].slice(3) : '') + dono;
    } else return null;
    // o que o tribunal diz da norma além do tipo dela: "RJU-1990 REGIME JURÍDICO DOS SERVIDORES…"
    var apelido = resto.replace(/\([^)]*\)/g, ' ').replace(/\b[A-Z]{2,8}-\d{4}\b/g, ' ').replace(/\s+/g, ' ').trim();
    if (/^(?:RGI|CVC|CNV|PCT|RES|PRT|INT|PRV)$/.test(m[1]) && apelido.length > 12) nome += ' (' + apelido.replace(/[\s,.;-]+$/, '') + ')';
    return nome + (artigos.length ? (artigos.length > 1 ? ', arts. ' : ', art. ') + artigos.map(function (a) { return a.join(', '); }).join('; ') : '');
  }

  // "00103" -> "103"; "0016A" -> "16-A"; "00005" -> "5º"
  function artigoIndexado(v) {
    var m = /^0*(\d+)-?([A-Z]*)$/.exec(v);
    return m ? (m[1].length === 1 ? m[1] + 'º' : numeroBR(Number(m[1]))) + (m[2] ? '-' + m[2] : '') : v;
  }

  function dispositivoIndexado(tipo, v) {
    var m = /^0*(\d+)([A-Z]*)$/.exec(v), sufixo = m && m[2] ? '-' + m[2] : '';
    if (tipo === 'PAR') return /[ÚU]NICO/.test(v) ? 'parágrafo único' : m ? '§ ' + m[1] + (m[1].length === 1 ? 'º' : '') + sufixo : '§ ' + v;
    if (tipo === 'INC') return m ? romanoGrande(Number(m[1])) + sufixo : v;
    if (tipo === 'LET') return '"' + v.toLowerCase() + '"';
    return 'item ' + (m ? m[1] + sufixo : v);
  }

  function romanoGrande(n) { return 'C'.repeat(Math.floor(n / 100)) + ['', 'X', 'XX', 'XXX', 'XL', 'L', 'LX', 'LXX', 'LXXX', 'XC'][Math.floor(n % 100 / 10)] + romano(n % 10); }

  // ---------------------------------------------------------------- citações
  //
  // A norma citada com número e data ("Lei nº 8.078, de 11 de setembro de 1990", "LC 101/2000") vira
  // link, se está no acervo. Aqui fica o que não depende da página: achar as citações num texto, dizer
  // em que pastas a norma pode estar e escolhê-la entre as que há lá. Link errado é pior que link
  // nenhum: na dúvida, a citação fica como texto.

  var TRACO = '[-\\u2010-\\u2015]';
  // [como se escreve, pasta do tipo]: "lei complementar" vem antes de "lei"; a sigla só vale em maiúsculas
  var TIPOS_CITADOS = [
    ['leis?\\s+complementar(?:es)?|LC', 'leis-complementares'],
    ['leis?\\s+delegadas?', 'leis-delegadas'],
    ['leis?\\s+constituciona(?:l|is)', 'leis-constitucionais'],
    ['atos?\\s+instituciona(?:l|is)', 'atos-institucionais'],
    ['atos?\\s+complementar(?:es)?', 'atos-complementares'],
    ['decretos?\\s*' + TRACO + '?\\s*leis?|DL', 'decretos-lei'],
    ['decretos?\\s+legislativos?', 'decretos-legislativos'],
    ['decretos?', 'decretos'],
    ['medidas?\\s+provis[óo]rias?|MP', 'medidas-provisorias'],
    ['emendas?\\s+constituciona(?:l|is)|EC', 'emendas-constitucionais'],
    ['leis?(?:\\s+ordin[áa]rias?)?', 'leis-ordinarias']
  ];
  // a lei que instituiu um código municipal segue a série das leis, mas está na pasta dos códigos
  var LEIS_EM_CODIGOS = ['codigos', 'codigo-tributario', 'plano-diretor'];
  // o decreto que aprovou um regulamento federal está também na pasta dos regulamentos, com o texto compilado
  var REGULAMENTOS = 'federal/regulamentos';
  // onde mais procurar a norma com o mesmo número e a mesma data: o "Decreto nº 662, de 1899" é do Legislativo
  var TIPOS_VIZINHOS = {
    'leis-ordinarias': ['leis-complementares', 'leis-promulgadas', 'leis-constitucionais', 'decretos-legislativos', 'decretos-lei'],
    'leis-complementares': ['leis-delegadas'],
    decretos: ['decretos-legislativos', 'decretos-lei'],
    'decretos-lei': ['decretos']
  };
  var ESTADOS_COM_MP = ['AC', 'MA', 'PB', 'PI', 'SC', 'TO'];
  var ESFERA_CITADA = '(?:\\s+(federa(?:l|is)|estadua(?:l|is)|municipa(?:l|is)|distrita(?:l|is)))?(?:\\s+do(?:\\s+poder)?\\s+executivo)?';
  var ABRE_NUMERO = '(?:n(?:[úu]mero|\\.?\\s?[º°oª®])?s?\\.?\\s*)?';
  var NUMERO_CITADO = '(\\d{1,3}(?:\\.\\d{3})+|\\d{1,6})(?!\\d)(?:' + TRACO + '([a-z]|\\d{1,3})(?![\\wÀ-ÿ]))?';
  var MESES_CITADOS = ['janeiro', 'fevereiro', 'mar[çc]o', 'abril', 'maio', 'junho', 'julho', 'ag[ôo]sto', 'setembro', 'outubro', 'novembro', 'dezembro'];
  var CITACAO = new RegExp('(^|[^\\wÀ-ÿ])(?:' + TIPOS_CITADOS.map(function (t) { return '(' + t[0] + ')'; }).join('|') + ')' +
    ESFERA_CITADA + '\\s*,?\\s*' + ABRE_NUMERO + NUMERO_CITADO, 'gi');
  var PROJETO = /\b(?:(?:ante)?projetos?|propostas?|proposi[çc](?:[ãa]o|[õo]es)|aut[óo]grafos?|minutas?)\s+d[ea]\s+$/i;  // ainda não é norma
  var SEGUINTE = new RegExp('\\s*(?:[,;]\\s*e|[,;]|e)\\s+(?:(?:[ao]s?|d[ao]s?|n[ao]s?|pel[ao]s?)\\s+)?' + ABRE_NUMERO + NUMERO_CITADO, 'iy');
  var ANO_COM_BARRA = /\s?\/\s?(\d{4}|\d{2})(?![\d\/])/y;
  var DATA_COM_MES = new RegExp('\\s*(?:,|\\(|' + TRACO + ')?\\s*(?:datad[oa]s?\\s+)?(?:de\\s+|em\\s+)?(\\d{1,2})\\s*(?:\\.?\\s?[º°ª]|o(?![\\wÀ-ÿ]))?\\s*(?:de\\s+)?(?:' +
    MESES_CITADOS.map(function (m) { return '(' + m + ')'; }).join('|') + ')\\s*,?\\s*(?:de\\s+|do\\s+ano\\s+de\\s+)?(\\d\\.?\\d{3})(?!\\d)', 'iy');
  var DATA_COM_NUMEROS = new RegExp('\\s*(?:,|\\(|' + TRACO + ')?\\s*(?:de|em)\\s+(\\d{1,2})\\s?[\\/.-]\\s?(\\d{1,2})\\s?[\\/.-]\\s?(\\d{4}|\\d{2})(?!\\d)', 'iy');
  var SO_O_ANO = /\s*,?\s*de\s+(\d\.\d{3}|\d{4})(?!\d|[\/.-]\d)/iy;
  var DE_TODAS = /\s*,?\s*(?:amb[oa]s|tod[oa]s)\s*(?=,?\s*(?:de|datad)\b)/iy;
  // de quem é a norma, dito depois dela: "Lei nº 10.385/2016 do Estado do Pará", "ambas do Distrito Federal"
  var NOMES_DOS_ESTADOS = Object.keys(UFS).map(function (uf) { return UFS[uf]; }).sort(function (a, b) { return b.length - a.length; });
  var NOME_DE_ESTADO = '(' + NOMES_DOS_ESTADOS.map(function (n) {
    return n.replace(/[áãâ]/g, '[áãâa]').replace(/ô/g, '[ôo]').replace(/í/g, '[íi]').replace(/ /g, '\\s+');
  }).join('|') + ')';
  var DONO = new RegExp('^(?:\\s*\\([^()]{0,80}\\))?[\\s,"”]*(?:(?:amb[oa]s|tod[oa]s)\\s*,?\\s*)?d[oa]s?\\s+(?:(?:governo\\s+do\\s+)?estados?\\s+d[eoa]s?\\s+' +
    NOME_DE_ESTADO + '|(distrito\\s+federal)|(estado|munic[íi]pio|prefeitura|c[âa]mara\\s+municipal))(?![\\wÀ-ÿ])', 'i');
  var ESFERA_DEPOIS = /^\s*\((federal|estadual|municipal|distrital)(?![\wÀ-ÿ])/i;  // "Lei nº 13.707/2004 (municipal, SP)"
  // o que pode vir entre o artigo e a norma: "art. 5º, § 1º, inciso II, alínea "a", da Lei nº…"
  var DENTRO_DO_ARTIGO = /^(?:e|ou|a|o|as|os|caput|incisos?|incs?\.?|al[íi]neas?|par[áa]grafos?|§{1,2}|(?:§)?\d+(?:\.\d+)?[º°o]?(?:-[a-z])?|[úu]nico|[ivxlcdm]+(?:-[a-z])?|[a-z]\)?|itens|item|d[ao]s?|c\/c|combinado|com)$/i;

  function lerNo(re, texto, pos) { re.lastIndex = pos; return re.exec(texto); }

  function doisDigitos(n) { return (n < 10 ? '0' : '') + Number(n); }

  // "93" -> ["1993"]; "16" -> ["1916", "2016"]
  function anosPossiveis(ano) {
    ano = ano.replace('.', '');
    if (ano.length === 4) return [ano];
    return ['19' + ano, '20' + ano].filter(function (a) { return Number(a) <= new Date().getFullYear(); });
  }

  // a data escrita logo depois do número: {quando: ["1990-09-11"] ou, se só há o ano, ["1990"], fim}
  function dataDaCitacao(texto, pos) {
    var barra = lerNo(ANO_COM_BARRA, texto, pos), fim = barra ? ANO_COM_BARRA.lastIndex : pos, m, mes, dia, ano, ate;
    if ((m = lerNo(DATA_COM_MES, texto, fim))) {
      dia = m[1]; mes = 1 + m.slice(2, 14).findIndex(Boolean); ano = m[14]; ate = DATA_COM_MES.lastIndex;
    } else if ((m = lerNo(DATA_COM_NUMEROS, texto, fim))) {
      dia = m[1]; mes = Number(m[2]); ano = m[3]; ate = DATA_COM_NUMEROS.lastIndex;
    }
    if (m && mes >= 1 && mes <= 12 && dia >= 1 && dia <= 31) {
      return { quando: anosPossiveis(ano).map(function (a) { return a + '-' + doisDigitos(mes) + '-' + doisDigitos(dia); }), fim: ate };
    }
    if (barra) return { quando: anosPossiveis(barra[1]), fim: fim };
    if ((m = lerNo(SO_O_ANO, texto, pos))) return { quando: anosPossiveis(m[1]), fim: SO_O_ANO.lastIndex };
    return null;
  }

  // "8.078" -> "8078"; "2.158-35" -> "2158-35"; "0045" -> "45"
  function numeroLimpo(numero, sufixo) {
    return String(numero).replace(/[.\s]/g, '').replace(/[\u2010-\u2015]/g, '-').replace(/^0+(?=\d)/, '').toUpperCase() + (sufixo ? '-' + sufixo.toUpperCase() : '');
  }

  // o artigo citado antes da norma: "nos termos do art. 5º, § 1º, da " -> "5"
  function artigoCitado(antes) {
    var re = /\bart(?:igo|igos|s)?\.?\s*(\d{1,3}(?:\.\d{3})+|\d+)\s*(?:[º°ª]|o(?![\wÀ-ÿ]))?(?:[-\u2010-\u2015]([a-z])(?![\wÀ-ÿ]))?/gi, m, ultimo = null, resto;
    if (!/\sd[ao]s?\s+$/i.test(antes)) return null;
    while ((m = re.exec(antes))) { ultimo = m; resto = antes.slice(re.lastIndex); }
    if (!ultimo || !resto.split(/[\s,“”"'‘’]+/).filter(Boolean).every(function (p) { return DENTRO_DO_ARTIGO.test(p); })) return null;
    return numeroLimpo(ultimo[1]) + (ultimo[2] ? '-' + ultimo[2].toLowerCase() : '');
  }

  // o artigo citado depois da norma: "CF, art. 37, XI", "Lei 8.112/1990, art. 5º"; em "Lei 8.112/1990,
  // art. 5º da Constituição", o artigo é de outra
  var ARTIGO_DEPOIS = /\s*,\s*art(?:igos?|s)?\.?\s*(\d{1,3}(?:\.\d{3})+|\d+)\s*(?:[º°ª]|o(?![\wÀ-ÿ]))?(?:[-\u2010-\u2015]([a-z])(?![\wÀ-ÿ]))?/iy;

  function artigoDepois(texto, pos) {
    var m = lerNo(ARTIGO_DEPOIS, texto, pos), k = 0;
    if (!m) return null;
    var resto = texto.slice(ARTIGO_DEPOIS.lastIndex, ARTIGO_DEPOIS.lastIndex + 300).split(/[\s,“”"'‘’]+/).filter(Boolean);
    while (k < resto.length && DENTRO_DO_ARTIGO.test(resto[k])) k++;
    return k && /^d[ao]s?$/i.test(resto[k - 1]) ? null : numeroLimpo(m[1]) + (m[2] ? '-' + m[2].toLowerCase() : '');
  }

  function ufDoNome(nome) {
    var n = semAcento(nome.toLowerCase()).replace(/\s+/g, ' ');
    return Object.keys(UFS).filter(function (uf) { return semAcento(UFS[uf].toLowerCase()) === n; })[0];
  }

  // As citações de um trecho: [{ini, fim, tipo, esfera, uf, numero, quando, artigo}]. Sem data, quando é
  // null. Em "Leis nºs 4.380, de 21 de agosto de 1964, e 8.036, de 11 de maio de 1990", saem as duas.
  function lerCitacoes(texto) {
    var saida = [], m;
    CITACAO.lastIndex = 0;
    while ((m = CITACAO.exec(texto))) {
      var k = 2;
      while (m[k] === undefined) k++;
      var n = 2 + TIPOS_CITADOS.length, ini = m.index + m[1].length, fim = CITACAO.lastIndex, antes = texto.slice(Math.max(0, ini - 160), ini);
      if (PROJETO.test(antes) || (/^[a-z]{2}$/i.test(m[k]) && m[k] !== m[k].toUpperCase())) continue;
      var item = { ini: ini, numero: numeroLimpo(m[n + 1], m[n + 2]), artigo: artigoCitado(antes) }, semData = [], lista = [];
      for (;;) {
        var todas = lerNo(DE_TODAS, texto, fim), data = dataDaCitacao(texto, todas ? DE_TODAS.lastIndex : fim);
        item.fim = data ? data.fim : fim;
        item.quando = data ? data.quando : null;
        if (!data) semData.push(item);
        else {
          if (todas) semData.forEach(function (i) { i.quando = data.quando; });
          semData = [];
        }
        lista.push(item);
        fim = item.fim;
        var prox = lerNo(SEGUINTE, texto, fim);
        if (!prox) break;
        var depois = SEGUINTE.lastIndex, digito = prox[0].search(/\d/);
        // sem data, o número seguinte só é de outra norma se o "nº" se repete ou se a data de todas vem depois
        if (!dataDaCitacao(texto, depois) && !lerNo(DE_TODAS, texto, depois) && !/n\S{0,2}\s*$/i.test(prox[0].slice(0, digito))) break;
        item = { ini: depois - prox[0].length + digito, numero: numeroLimpo(prox[1], prox[2]), artigo: null };
        fim = depois;
      }
      var dono = DONO.exec(texto.slice(fim, fim + 160)), esfera = m[n] || (ESFERA_DEPOIS.exec(texto.slice(fim, fim + 20)) || [])[1];
      if (!item.artigo) item.artigo = artigoDepois(texto, fim);
      lista.forEach(function (i) {
        i.tipo = TIPOS_CITADOS[k - 2][1];
        i.esfera = esfera ? esfera.slice(0, 3).toLowerCase() : dono ? (dono[2] ? 'dis' : dono[1] || /^e/i.test(dono[3]) ? 'est' : 'mun') : '';
        i.uf = dono && dono[1] ? ufDoNome(dono[1]) : null;
        saida.push(i);
      });
      CITACAO.lastIndex = fim;
    }
    return saida;
  }

  // Numa norma, a mesma lei costuma vir com a data só na primeira vez: as outras citações ficam com ela
  function completarDatas(citacoes) {
    var porNorma = new Map();
    citacoes.forEach(function (c) {
      if (!c.quando) return;
      var chave = c.tipo + ' ' + c.numero, ja = porNorma.get(chave);
      if (!ja) { porNorma.set(chave, { de: c, varias: false }); return; }
      var a = ja.de.quando.join(), b = c.quando.join();
      if (a.indexOf(b) === 0) return;
      if (b.indexOf(a) === 0) ja.de = c;
      else ja.varias = true;  // duas normas com o mesmo número: não dá para saber de qual se fala
    });
    citacoes.forEach(function (c) {
      var ja = c.quando ? null : porNorma.get(c.tipo + ' ' + c.numero);
      if (!ja || ja.varias || (c.esfera && ja.de.esfera && c.esfera !== ja.de.esfera)) return;
      c.quando = ja.de.quando;
      if (!c.esfera) { c.esfera = ja.de.esfera; c.uf = ja.de.uf; }
    });
    return citacoes;
  }

  // O que se sabe de quem cita, e que decide de que norma se fala
  function quemCita(caminho, data, texto) {
    var p = caminho.split('/'), julgado = p[0] === 'jurisprudencia';
    return {
      caminho: caminho, partes: p, julgado: julgado,
      // sem data vêm a Constituição e os julgados de ações que ela criou: valem hoje
      data: data || (julgado || caminho === 'constituicao.md' ? '9999-12-31' : ''),
      estados: julgado ? estadosMencionados(texto) : p[0] === 'estaduais' || p[0] === 'municipais' ? [p[1]] : [],
      // para as convenções da OIT, "a Constituição" é a da própria organização
      outraConstituicao: p[0] === 'tratados' || /constitui[çc][ãa]o\s+da\s+organiza[çc][ãa]o/i.test(texto)
    };
  }

  // a "Lei nº 9.164/95" de uma ação sobre lei paulista pode ser a paulista ou a federal
  function estadosMencionados(texto) {
    var ufs = [], re = /\bestado\s+d[eoa]s?\s+([a-zà-ÿ]+(?:\s+[a-zà-ÿ]+){0,4})/gi, m;
    while ((m = re.exec(texto))) {
      var resto = semAcento(m[1].toLowerCase()).replace(/\s+/g, ' ') + ' ';
      // o nome mais longo primeiro: "Mato Grosso do Sul" não é "Mato Grosso"
      var nome = NOMES_DOS_ESTADOS.filter(function (n) { return resto.indexOf(semAcento(n.toLowerCase()) + ' ') === 0; })[0], uf = nome && ufDoNome(nome);
      if (uf && ufs.indexOf(uf) < 0) ufs.push(uf);
    }
    return ufs;
  }

  // De quem pode ser a norma citada, da mais provável à menos: sem dizer "federal" ou "estadual", quem
  // legisla para o município ou para o estado cita as próprias normas e também as da União
  function basesDaCitacao(c, quem) {
    var p = quem.partes, daUniao = ['federal'];
    var municipio = p[0] === 'municipais' ? [p.slice(0, 3).join('/')] : [];
    var estado = quem.estados.map(function (uf) { return 'estaduais/' + uf; });
    if (c.uf) return ['estaduais/' + c.uf];
    if (c.esfera === 'fed') return daUniao;
    if (c.esfera === 'dis') return ['estaduais/DF'];
    if (c.esfera === 'est') return estado;
    if (c.esfera === 'mun') return municipio;
    if (/^atos-/.test(c.tipo)) return daUniao;  // os institucionais e os complementares, do regime militar
    if (c.tipo === 'emendas-constitucionais' || c.tipo === 'leis-constitucionais') municipio = [];
    if (c.tipo === 'decretos-lei' && c.quando.every(function (q) { return q > '1971'; })) return daUniao;
    if (c.tipo === 'medidas-provisorias' && ESTADOS_COM_MP.indexOf(p[1]) < 0) return daUniao;
    return municipio.concat(estado, daUniao);
  }

  // [{base, ano, pasta, serie}]: onde a norma citada pode estar, na ordem das bases. serie diz se a pasta
  // é a do tipo citado; com vizinhos, vão as dos tipos parecidos.
  function pastasDaCitacao(c, quem, vizinhos) {
    var pastas = [];
    basesDaCitacao(c, quem).forEach(function (base) {
      var tipos = vizinhos ? TIPOS_VIZINHOS[c.tipo] || []
        : [c.tipo].concat(base.indexOf('municipais/') === 0 && /^leis-(?:ord|com)/.test(c.tipo) ? LEIS_EM_CODIGOS : []);
      c.quando.forEach(function (q) {
        var ano = q.slice(0, 4);
        tipos.forEach(function (tipo) { pastas.push({ base: base, ano: ano, pasta: base + '/' + tipo + '/' + ano, serie: tipo === c.tipo }); });
        if (base === 'federal' && c.tipo === 'decretos' && !vizinhos) pastas.push({ base: base, ano: ano, pasta: REGULAMENTOS + '/' + ano, serie: false });
      });
    });
    return pastas;
  }

  // Um erro só, no dia ou no mês, é comum em quem cita ("Lei nº 605, de 9-1-49", que é de 5 de janeiro).
  // A data do cadastro também falha: 1º de janeiro no lugar da que falta, ou o ano de outra publicação.
  function dataParecida(quando, data, ano) {
    return quando.length === 4 || !data || data.slice(0, 4) !== ano || data.slice(5) === '01-01' ||
      data.slice(5, 7) === quando.slice(5, 7) || data.slice(8) === quando.slice(8);
  }

  // A norma citada entre as das pastas possíveis (p.docs, vazio quando a pasta não existe): {pasta, doc} ou
  // null. Com número e data iguais, é ela. Só com o ano, ou com um erro na data, a citação pode ser de uma
  // norma da própria jurisdição que o acervo não tem: "Lei nº 8.666/93", numa lei municipal, só é a
  // federal se o número não cabe na série que o município e o estado tinham naquele ano.
  function escolherCitada(c, quem, pastas, vizinhos) {
    var achada = null, bases = [];
    if (c.numero === '0') return null;  // é como São Paulo cadastra as normas sem número
    pastas.forEach(function (p) {
      if (bases.indexOf(p.base) < 0) bases.push(p.base);
      var quando = c.quando.filter(function (q) { return q.slice(0, 4) === p.ano; })[0];
      p.iguais = comEsteNumero(c, quando, p.docs).map(function (d) {
        return { pasta: p.pasta, doc: d, exata: d[3] === quando, parecida: dataParecida(quando, d[3], p.ano) };
      });
    });
    function daBase(base, qual) {
      return pastas.reduce(function (l, p) { return p.base === base ? l.concat(p.iguais.filter(function (a) { return a[qual]; })) : l; }, []);
    }
    for (var k = 0; k < bases.length; k++) {
      var exatas = daBase(bases[k], 'exata');
      if (exatas.length) return mesmaNorma(exatas);
    }
    if (vizinhos) return null;
    for (k = 0; k < bases.length; k++) {
      var parecidas = daBase(bases[k], 'parecida');
      if (parecidas.length) {
        achada = achada ? null : mesmaNorma(parecidas);
        if (!achada) return null;  // cabe em duas jurisdições, ou são duas normas com o mesmo número
      } else if (!achada && podeFaltar(c, quem, pastas.filter(function (p) { return p.base === bases[k]; }))) return null;
    }
    return achada;
  }

  // "MP nº 2.158/2001" é a última edição, a 2.158-35, que a Emenda Constitucional nº 32 deixou em vigor
  function comEsteNumero(c, quando, docs) {
    var iguais = docs.filter(function (d) { return numeroLimpo(d[4]) === c.numero; });
    if (iguais.length || c.tipo !== 'medidas-provisorias' || quando !== '2001') return iguais;
    return docs.filter(function (d) { return numeroLimpo(d[4]).indexOf(c.numero + '-') === 0; })
      .sort(function (a, b) { return a[3] < b[3] ? 1 : -1; }).slice(0, 1);
  }

  // A norma pode ser desta jurisdição e faltar no acervo: o número cabe na série daquele ano, ou não se
  // conhece a série. Julgado e lei municipal citam emenda à Constituição Federal, e raramente a do estado:
  // aí a série desconhecida não basta para duvidar.
  function podeFaltar(c, quem, pastas) {
    var series = pastas.filter(function (p) { return p.serie && p.docs.length; });
    if (!series.length) return !quem.julgado && c.tipo !== 'emendas-constitucionais';
    return !series.every(function (p) { return foraDaSerie(c.numero, p.docs); });
  }

  // duas fichas com a mesma ementa são a mesma norma, repetida na fonte; do decreto que tem o texto
  // compilado entre os regulamentos, vale esse
  function mesmaNorma(achadas) {
    var compilada = achadas.filter(function (a) { return a.pasta.indexOf(REGULAMENTOS) === 0; })[0];
    if (compilada) return compilada;
    var ementa = normalizar(achadas[0].doc[2]);
    return achadas.every(function (a) { return normalizar(a.doc[2]) === ementa; }) ? achadas[0] : null;
  }

  function foraDaSerie(numero, docs) {
    var numeros = docs.map(function (d) { return parseInt(numeroLimpo(d[4]), 10); }).filter(function (n) { return n > 0; }).sort(function (a, b) { return a - b; });
    if (!numeros.length) return false;
    var menor = numeros[0], maior = numeros[numeros.length - 1], folga = Math.max(10, (maior - menor) / 5), n = parseInt(numero, 10);
    return n < menor - folga || n > maior + folga;
  }

  // ---- a Constituição e a lei orgânica, que se citam pelo nome: só com o artigo, que é aonde o link leva

  // [ano, em vigor desde, até, arquivo]; entre uma e outra, o governo provisório legislou sem constituição
  var CONSTITUICOES = [
    ['1824', '1824-03-25', '1889-11-14', 'federal/constituicoes-historicas/1824/constituicao-1824.md'],
    ['1891', '1891-02-24', '1930-11-10', 'federal/constituicoes-historicas/1891/constituicao-1891.md'],
    ['1934', '1934-07-16', '1937-11-09', 'federal/constituicoes-historicas/1934/constituicao-1934.md'],
    ['1937', '1937-11-10', '1946-09-17', 'federal/constituicoes-historicas/1937/constituicao-1937.md'],
    ['1946', '1946-09-18', '1967-03-14', 'federal/constituicoes-historicas/1946/constituicao-1946.md'],
    ['1967', '1967-03-15', '1969-10-29', 'federal/constituicoes-historicas/1967/constituicao-1967.md'],
    ['1969', '1969-10-30', '1988-10-04', 'federal/constituicoes-historicas/1969/constituicao-1967-emenda-1-1969.md'],
    ['1988', '1988-10-05', '9999-12-31', 'constituicao.md']
  ];
  var CONSTITUICAO = new RegExp('(^|[^\\wÀ-ÿ])(?:(constitui[çc][ãa]o(?:\\s+pol[íi]tica)?|carta\\s+magna|CRFB|CF)' +
    '(?:(\\s+federal|\\s+d[ao]\\s+(?:brasil|imp[ée]rio|rep[úu]blica)(?:\\s+(?:federativa|dos\\s+estados\\s+unidos)\\s+do\\s+bra[sz]il)?)|' +
    '(\\s+estadual|\\s+do\\s+estado)?(?:\\s+d[eoa]\\s+' + NOME_DE_ESTADO + ')?)' +
    '|(lei\\s+org[âa]nica)(\\s+municipal|\\s+d(?:o|este)\\s+munic[íi]pio|\\s+do\\s+(?:distrito\\s+federal|DF))?)(?![\\wÀ-ÿ])', 'gi');
  var ANO_DA_CONSTITUICAO = /(?:\s*\/\s*((?:1[89])?\d\d)|,?\s+(?:de\s+(?:\d{1,2}\S?\s+de\s+[a-zç]+\s+de\s+)?)?(1[89]\d\d))(\s*\/\s*(?:19)?69)?(?!\d|[.\/]\d)/iy;
  // depois do nome sem mais nada: em "a Constituição da OIT" e "a Lei Orgânica da Saúde", fala-se de outra coisa
  var ACABOU_O_NOME = /^(?:\s*(?:$|[^\wÀ-ÿ\s])|\s+(?:e|ou|que|para|em|com|n[ao]s?|aos?|às?|a|combinad[oa]|passam?|fica|ser[áã]o?|não|quando|considerando)(?![\wÀ-ÿ]))/i;

  // [{ini, fim, tipo, de, uf, ano, artigo}], com de "uniao", "estado", "distrito", "municipio" ou "" (não diz)
  function lerConstituicoes(texto) {
    var saida = [], m;
    CONSTITUICAO.lastIndex = 0;
    while ((m = CONSTITUICAO.exec(texto))) {
      var ini = m.index + m[1].length, fim = CONSTITUICAO.lastIndex, sigla = /^c(?:rfb|f)$/i.test(m[2]), antes = texto.slice(Math.max(0, ini - 160), ini);
      if (sigla && m[2] !== m[2].toUpperCase()) continue;
      var quando = m[2] ? lerNo(ANO_DA_CONSTITUICAO, texto, fim) : null, ano = quando ? quando[1] || quando[2] : null;
      if (quando) fim = ANO_DA_CONSTITUICAO.lastIndex;
      else if (/^(?:\s*\/|,?\s+de)\s*\d/i.test(texto.slice(fim, fim + 8))) continue;  // uma data que não se entendeu
      if (ano && ano.length === 2) ano = '19' + ano;
      // a de 1967 foi toda reescrita, com outros números de artigo, pela Emenda Constitucional nº 1, de 1969
      if (ano === '1967' && (quando[3] || /^.{0,60}?(?:\bemenda|\bEC)\b/i.test(texto.slice(fim, fim + 80)))) ano = '1969';
      var de = m[6] ? (/\sd(?:istrito|f)/i.test(m[7] || '') ? 'distrito' : m[7] ? 'municipio' : '') : m[4] || m[5] ? 'estado' : m[3] || sigla || /^carta/i.test(m[2]) ? 'uniao' : '';
      if (!de && !ano && !ACABOU_O_NOME.test(texto.slice(fim, fim + 20))) continue;
      var artigo = artigoCitado(sigla ? antes.replace(/,\s*$/, ' da ') : antes), ato = ADCT_ANTES.exec(antes);
      if (ato && (artigo = artigoDoADCT(antes.slice(0, antes.length - ato[1].length)))) { artigo = 'adct-' + artigo; ini -= ato[1].length; }
      if (!artigo && !ato) artigo = artigoDepois(texto, fim);
      // sem artigo, só quando o trecho é o nome e nada mais: um item de lista
      if (artigo || texto.trim() === texto.slice(ini, fim)) saida.push({ ini: ini, fim: fim, artigo: artigo, tipo: m[2] ? 'constituicao' : 'lei-organica', de: de, uf: m[5] ? ufDoNome(m[5]) : null, ano: ano });
    }
    return saida;
  }

  // O "art. 97 do ADCT" é da constituição federal que valia na data de quem cita, se ela tem esse ato: a de 1946 e a de
  // 1988. Nas normas do estado e do município, que também têm o deles, só com o ano, ou com "da Constituição Federal"
  // (lerConstituicoes).
  var NOME_DO_ADCT = '(?:ADCT|atos?\\s+das\\s+disposi[çc][õo]es\\s+(?:constitucionais\\s+)?transit[óo]rias(?:\\s*[-–(,]\\s*ADCT\\)?)?)';
  var ADCT = new RegExp('(^|[^\\wÀ-ÿ])' + NOME_DO_ADCT + '(?![\\wÀ-ÿ])', 'gi');
  var ADCT_ANTES = new RegExp('(?:^|[^\\wÀ-ÿ])(' + NOME_DO_ADCT + '\\s*,?\\s+(?:d[ao]|[àa])\\s+)$', 'i');

  function lerADCT(texto, quem) {
    var saida = [], m, local = /^(?:estaduais|municipais)$/.test(quem.partes[0]);
    var vigente = CONSTITUICOES.filter(function (x) { return quem.data >= x[1] && quem.data <= x[2]; })[0];
    ADCT.lastIndex = 0;
    while ((m = ADCT.exec(texto))) {
      var ini = m.index + m[1].length, fim = ADCT.lastIndex, quando = lerNo(ANO_DA_CONSTITUICAO, texto, fim), ano = null;
      if (quando) { fim = ANO_DA_CONSTITUICAO.lastIndex; ano = (quando[1] || quando[2]).replace(/^\d\d$/, '19$&'); }
      else if (/^\s*(?:\/\s*\d|,?\s+(?:d[ao]|[àa])\s+(?:constitui|CR?F|carta|lei|emenda))/i.test(texto.slice(fim, fim + 30))) continue;
      else if (!local && vigente) ano = vigente[0];
      var artigo = artigoDoADCT(texto.slice(Math.max(0, ini - 200), ini)) || artigoDepois(texto, fim);
      if (artigo && (ano === '1946' || ano === '1988')) saida.push({ ini: ini, fim: fim, artigo: 'adct-' + artigo, tipo: 'constituicao', de: 'uniao', uf: null, ano: ano });
    }
    return saida;
  }

  // o último artigo da lista: em "arts. 5º, XXIV, e 216, § 1º, da Constituição, e 68 do ADCT", só o 68 é do ADCT
  function artigoDoADCT(antes) {
    // a preposição pode faltar: "Vide art. 96 - ADCT"
    var p = antes.replace(/(\bart(?:igos?|s)?\.?)(?=\d)/gi, '$1 ').replace(/[\s,(–-]+(?:d(?:o|este)\s+)?$/i, '').split(/[\s,“”"'‘’]+/).filter(Boolean), k = p.length;
    while (--k > 0 && DENTRO_DO_ARTIGO.test(p[k])) {
      var m = /^(\d+)(?:[º°ª]|o)?(?:[-\u2010-\u2015]([a-z]))?$/i.exec(p[k]), j = k - 1;
      if (!m) continue;
      while (j > 0 && /^(?:e|ou|a|\d+[º°ªo]?)$/i.test(p[j])) j--;
      if (/^(?:§{1,2}|par[áa]grafos?|itens|item)$/i.test(p[j])) continue;  // "§§ 1º e 2º"
      return (/^art/i.test(p[k - 1]) || DENTRO_DO_ARTIGO.test(p[k - 1])) && /(?:^|[\s(])art/i.test(antes) ? m[1] + (m[2] ? '-' + m[2].toLowerCase() : '') : null;
    }
    return null;
  }

  // De que constituição se fala: {pasta, stem}, sem stem quando ela está sozinha na pasta. Sem dizer o
  // ano, é a que valia na data de quem cita. anosDe dá as subpastas de ano de uma pasta.
  function constituicaoCitada(c, quem, anosDe) {
    var p = quem.partes, local = p[0] === 'estaduais' || p[0] === 'municipais', uf = c.uf || (quem.estados.length === 1 ? quem.estados[0] : null), anos;
    function unica(pasta) {
      anos = anosDe(pasta);
      return anos.length === 1 ? { pasta: pasta + '/' + anos[0] } : null;
    }
    if (c.tipo === 'lei-organica') {
      if (c.de === 'distrito' || (p[0] === 'estaduais' && p[1] === 'DF')) return unica('estaduais/DF/lei-organica');
      return p[0] === 'municipais' ? unica(p.slice(0, 3).join('/') + '/lei-organica') : null;
    }
    var daUniao = CONSTITUICOES.filter(function (x) { return c.ano ? x[0] === c.ano : quem.data >= x[1] && quem.data <= x[2]; })[0];
    if (c.de !== 'estado') {
      // sem "federal", o estado e o município podem falar da estadual, que também houve em 1891 e em 1967
      if (!c.de && (c.ano ? local && /^(?:1891|1967)$/.test(c.ano) : local || quem.outraConstituicao)) return null;
      return daUniao ? { pasta: daUniao[3].split('/').slice(0, -1).join('/'), stem: daUniao[3].split('/').pop().slice(0, -3) } : null;
    }
    if (!uf) return null;
    if (c.ano ? c.ano === '1989' : quem.data >= '1988-10-05') return unica('estaduais/' + uf + '/constituicao');
    // cada constituição federal fez os estados refazerem a sua
    var antigas = 'estaduais/' + uf + '/constituicoes-historicas';
    anos = anosDe(antigas).filter(function (a) { return c.ano ? a === c.ano : daUniao && a >= daUniao[0] && a <= quem.data.slice(0, 4); });
    return anos.length ? { pasta: antigas + '/' + anos[anos.length - 1] } : null;
  }

  // ---- súmulas, temas, incidentes e ações dos tribunais
  //
  // O tribunal tem de estar dito ("Súmula 7/STJ", "Tema 69 da repercussão geral"), menos onde não há dúvida: a súmula
  // vinculante e, nas normas e nos julgados da União, a ação direta são do STF; e os livros do TST e do STF citam as
  // próprias súmulas sem dizer de quem são.

  var TRIBUNAIS_CITADOS = [  // [como se escreve, pasta]; o número da região ou a sigla do estado completa a pasta
    ['STF|S\\.\\s?T\\.\\s?F\\.|supremo(?:\\s+tribunal\\s+federal)?|suprema\\s+corte', 'stf'],
    ['STJ|S\\.\\s?T\\.\\s?J\\.|superior\\s+tribunal\\s+de\\s+justi[çc]a', 'stj'],
    ['TST|tribunal\\s+superior\\s+do\\s+trabalho', 'tst'],
    ['TCU|tribunal\\s+de\\s+contas\\s+da\\s+uni[ãa]o', 'outros-tribunais/tcu'],
    ['STM|superior\\s+tribunal\\s+militar', 'outros-tribunais/stm'],
    ['TNU|turma\\s+nacional\\s+de\\s+uniformiza[çc][ãa]o', 'tnu'],
    ['(?:TRF|tribunal\\s+regional\\s+federal)(?:\\s*-?\\s*|\\s+da\\s+)\\d(?:ª\\s+regi[ãa]o)?', 'trf'],
    ['(?:TRT|tribunal\\s+regional\\s+do\\s+trabalho)(?:\\s*-?\\s*|\\s+da\\s+)\\d{1,2}(?:ª\\s+regi[ãa]o)?', 'trt'],
    ['TJ(?:DFT|[A-Z]{2})', 'tj']
  ].map(function (x) { return { escrita: x[0], inteira: new RegExp('^(?:' + x[0] + ')$', 'i'), pasta: x[1] }; });

  function pastaDoTribunal(nome) {
    var t = TRIBUNAIS_CITADOS.filter(function (x) { return x.inteira.test(nome); })[0];
    var parte = t.pasta === 'tj' ? nome.slice(2).toLowerCase() : /^tr[ft]$/.test(t.pasta) ? /\d+/.exec(nome)[0] : '';
    return parte === 'df' ? 'tjdft' : t.pasta + parte;
  }

  var ESPECIES_CITADAS = [  // [como se escreve, espécie], e a mais longa antes da que ela contém
    ['s[úu]mulas?|SV|enunciados?(?:\\s+sumular(?:es)?)?|verbetes?', 'sumula'], ['temas?', 'tema'], ['IRDR', 'irdr'], ['IAC', 'iac'],
    ['O[Jj]s?|orienta[çc](?:[ãa]o|[õo]es)\\s+jurisprudencia(?:l|is)', 'oj'],
    ['ADOs?|a[çc](?:[ãa]o|[õo]es)\\s+diretas?\\s+de\\s+inconstitucionalidade\\s+por\\s+omiss[ãa]o', 'ado'],
    ['ADPFs?|arg[uü]i[çc](?:[ãa]o|[õo]es)\\s+de\\s+descumprimento\\s+de\\s+preceito\\s+fundamental', 'adpf'],
    ['ADCs?|ADECON|a[çc](?:[ãa]o|[õo]es)\\s+declarat[óo]rias?\\s+de\\s+constitucionalidade', 'adc'],
    ['ADI[Nn]?s?|a[çc](?:[ãa]o|[õo]es)\\s+diretas?\\s+de\\s+inconstitucionalidade', 'adi']
  ].map(function (x) { return { escrita: x[0], inteira: new RegExp('^(?:' + x[0] + ')$', 'i'), especie: x[1] }; });

  function escritas(lista) { return lista.map(function (x) { return x.escrita; }).join('|'); }

  var TRIBUNAL_CITADO = '(' + escritas(TRIBUNAIS_CITADOS) + ')(?![\\wÀ-ÿ])';
  var NUMERO_CITADO = ABRE_NUMERO + '(\\d{1,3}(?:\\.\\d{3})+|\\d{1,4})';
  // "Súmula Vinculante nº 10", "Tema RG 69", "ação direta de inconstitucionalidade (ADI) nº 4.357", "Súmula TCU 222"
  var PRECEDENTE = new RegExp('(^|[^\\wÀ-ÿ])(' + escritas(ESPECIES_CITADAS) + ')(?:\\s+(vinculantes?|repetitivos?|d[ae]\\s+repercuss[ãa]o\\s+geral|RG|transit[óo]rias?))?' +
    '(?:\\s*\\((?:ADI[Nn]?|ADPF|ADC|ADO)\\))?(?:\\s+' + TRIBUNAL_CITADO + ')?\\s+' + NUMERO_CITADO + '(?![\\dA-Za-zÀ-ÿ]|\\.\\d|\\s\\d)', 'gi');
  var OUTRO_NUMERO = new RegExp('(?:\\s*,\\s*(?:e\\s+)?|\\s+e\\s+)' + NUMERO_CITADO + '(?![\\dA-Za-zÀ-ÿºª°]|\\.\\d|\\/\\d|\\s+de\\s)', 'iy');
  // o que vem colado no número: numa ação, o dígito verificador, o estado ou o ano; nos outros, o tribunal
  var RESTO_DA_ACAO = /(?:-\d)?\s?[\/-]\s?(?:(?:[A-Z]{2}|STF)(?![A-Za-z])|\d{4}(?!\d)|\d\d(?!\d))|-\d(?!\d)/y;
  var TRIBUNAL_COLADO = new RegExp('\\s?[\\/-]\\s?' + TRIBUNAL_CITADO, 'iy');
  // e o que vem depois: "Súmula 331, IV, do TST", "Enunciado 282 da Súmula da Jurisprudência Predominante do STF"
  var ITEM_DO_VERBETE = /\s*,\s*(?:(?:item|itens|inciso|incisos|al[íi]nea)\s+)?(?:[IVX]+|["“']?[a-z]["”']?)(?:\s*(?:,|e)\s*[IVX]+)*(?=\s*,?\s*d[ao]\s)/iy;
  var DA_SUMULA = '(?:d[ao]\\s+s[úu]mula\\s+(?:(?:(?:d[ae]\\s+)?(?:sua\\s+)?jurisprud[êe]ncia|(?:pre)?dominante)\\s+)*|da\\s+jurisprud[êe]ncia\\s+(?:(?:pre)?dominante\\s+)?)?';
  var TRATAMENTO = '(?:(?:col|egr|exc|eg|superior|c|e)[a-zé]*\\.?\\s+)?';
  var DO_TRIBUNAL = new RegExp('\\s*,?\\s*(?:\\(\\s*|' + DA_SUMULA + '(?:d[aeo]|dest[ae]|pel[ao])\\s+' + TRATAMENTO + ')' + TRIBUNAL_CITADO, 'iy');
  var DESTA_CORTE = new RegExp('\\s*,?\\s*' + DA_SUMULA + 'dest[ae]\\s+' + TRATAMENTO + '(?:corte|tribunal|turma\\s+nacional)(?![\\wÀ-ÿ])', 'iy');
  var DA_SECAO = /\s*(?:,?\s*d[ao]s?\s+|\/)(?:(?:SBDI|SDI|SBD)\s*-?\s*(1|I|2|II)(?![\wÀ-ÿ])(\s*-?\s*transit[óo]ria)?|(SDC)(?![\wÀ-ÿ]))/iy;
  // "Tema 1.046 da Tabela de Temas de Repercussão Geral", "Tema 905 dos recursos especiais repetitivos"
  var DA_REPERCUSSAO_GERAL = /\s*(?:[\/-]\s?RG(?![A-Za-z])|,?\s*\(?\s*(?:d[aeo]s?\s+(?:[a-zà-ÿ]+\s+){0,4}?)?repercuss[ãa]o\s+geral(?:\s*[-–,(]?\s*(?:d[ao]\s+)?(?:STF|supremo\s+tribunal\s+federal)\)?)?)/iy;
  var DOS_REPETITIVOS = /\s*,?\s*\(?\s*d[aeo]s?\s+(?:[a-zà-ÿ]+\s+){0,3}?repetitivos?/iy;
  // "RE 574.706/PR (Tema 69)", "Tema 905 (REsp 1.495.146)": o recurso diz de que tribunal é o tema
  var RECURSO_ANTES = new RegExp('(?:(repercuss[ãa]o\\s+geral)|(?:^|[^\\wÀ-ÿ])(?:REsp|EREsp|AREsp|recursos?\\s+especia(?:l|is)(?:\\s+repetitivos?)?|(ARE|RE|AI|recursos?\\s+extraordin[áa]rios?(?:\\s+com\\s+agravo)?))' +
    '(?:\\s*-?\\s*(?:RG|\\((?:RE|ARE|REsp)\\)))?\\s*(?:n\\S{0,3}\\s*)?\\d[\\d.]+(?:\\s?[\\/-]?\\s?(?:RG|[A-Z]{2})(?![A-Za-z]))*)\\s*[,(–-]?\\s*$', 'i');
  var RECURSO_DEPOIS = /\s*[,(–-]\s*(?:(REsp|EREsp|AREsp)|ARE|RE|AI)\s*(?:n\S{0,3}\s*)?\d/y;

  // [{ini, fim, tipo: "precedente", pasta, stem}]
  function lerPrecedentes(texto, quem) {
    var saida = [], m;
    PRECEDENTE.lastIndex = 0;
    while ((m = PRECEDENTE.exec(texto))) {
      var ini = m.index + m[1].length, nome = m[2], prox, colado;
      var especie = ESPECIES_CITADAS.filter(function (x) { return x.inteira.test(nome); })[0].especie, acao = /^ad/.test(especie);
      if (/^\w{2,7}$/.test(nome) && nome === nome.toLowerCase() && !/^(?:s[úu]m|tem|ver)/.test(nome)) continue;  // sigla é em maiúsculas
      var itens = [{ ini: ini, numero: m[5], tribunal: '' }], fim = PRECEDENTE.lastIndex, daFrente = m[4] ? pastaDoTribunal(m[4]) : '';
      for (;;) {
        var ultimo = itens[itens.length - 1];
        if (acao && lerNo(RESTO_DA_ACAO, texto, fim)) fim = RESTO_DA_ACAO.lastIndex;
        if (!acao && (colado = lerNo(TRIBUNAL_COLADO, texto, fim))) { fim = TRIBUNAL_COLADO.lastIndex; ultimo.tribunal = pastaDoTribunal(colado[1]); }
        ultimo.fim = fim;
        if (!(prox = lerNo(OUTRO_NUMERO, texto, fim))) break;
        fim = OUTRO_NUMERO.lastIndex;
        itens.push({ ini: fim - prox[1].length, numero: prox[1], tribunal: '' });
      }
      PRECEDENTE.lastIndex = fim;
      var c = { especie: especie, nome: nome, qual: (nome === 'SV' ? 'vinculante' : m[3] || '').toLowerCase(), ini: ini, fim: fim,
        antes: texto.slice(Math.max(0, ini - 90), ini), tribunal: '', secao: null };
      // o tribunal, em geral, vem depois do último: "Súmulas 346 e 473 do STF", "Súmulas 282 e 356-STF e 98-STJ"
      var dito = !!(daFrente || ultimo.tribunal) || lerTribunal(c, texto, quem);
      if (!ultimo.tribunal) { ultimo.tribunal = daFrente || c.tribunal; ultimo.fim = c.fim; }
      // em "Súmula 7, 3 de maio", o segundo número não é de súmula: sem o tribunal depois de todos, só com "súmulas"
      if (!dito && !/s(?:\s|$)|^SV$/i.test(nome)) itens = itens.filter(function (i, k) { return !k || (acao && numeroLimpo(i.numero) > 31); });
      for (var k = itens.length - 1; k >= 0; k--) {
        itens[k].tribunal = itens[k].tribunal || (k + 1 < itens.length ? itens[k + 1].tribunal : c.tribunal);
        var onde = itens[k].tribunal ? pastaDoPrecedente(c, itens[k].tribunal, Number(numeroLimpo(itens[k].numero))) : null;
        if (onde) saida.push({ ini: itens[k].ini, fim: itens[k].fim, tipo: 'precedente', pasta: 'jurisprudencia/' + onde[0], stem: onde[1] });
      }
    }
    return saida.sort(function (a, b) { return a.ini - b.ini; });
  }

  // Preenche o tribunal de uma citação ('' se não se sabe) e estica o fim dela até o nome dele. Devolve
  // true quando o texto diz o tribunal depois do número.
  function lerTribunal(c, texto, quem) {
    var p = quem.partes, doTST = p[1] === 'tst', segue = texto.slice(c.fim, c.fim + 40), m;
    function ate(re, tribunal) { c.fim = re.lastIndex; c.tribunal = tribunal; return true; }
    if (/^ad/.test(c.especie)) {
      // nas normas do estado e do município e nos julgados de lá, a ação direta pode ser a do Tribunal de Justiça
      var soDoSTF = p[2] === 'constituicao' || (!/^(?:estaduais|municipais)$/.test(p[0]) && !/^t(?:j|rf|rt)/.test(p[1] || ''));
      if ((soDoSTF && !/^\s*[,(]?\s*(?:d[eo]\s+)?(?:TJ|tribunal\s+de\s+justi)/i.test(segue)) || /\bSTF\b|\bsupremo\b/i.test(texto)) c.tribunal = 'stf';
      if (c.especie === 'adc' && !quem.julgado && !/[nº\/]/i.test(texto.slice(c.ini + 3, c.fim))) c.tribunal = '';  // "ADC 12 bits", o conversor
      return false;
    }
    var pos = lerNo(ITEM_DO_VERBETE, texto, c.fim) ? ITEM_DO_VERBETE.lastIndex : c.fim;
    if (c.especie === 'oj') return (c.secao = lerNo(DA_SECAO, texto, pos)) ? ate(DA_SECAO, 'tst') : false;
    if (c.especie === 'tema') {
      if (lerNo(DA_REPERCUSSAO_GERAL, texto, c.fim)) return ate(DA_REPERCUSSAO_GERAL, 'stf');
      if (lerNo(DOS_REPETITIVOS, texto, pos)) { ate(DOS_REPETITIVOS, doTST ? 'tst' : 'stj'); pos = c.fim; }
    }
    if ((m = lerNo(DO_TRIBUNAL, texto, pos))) return ate(DO_TRIBUNAL, pastaDoTribunal(m[1]));
    if (quem.julgado && lerNo(DESTA_CORTE, texto, pos)) return ate(DESTA_CORTE, p.slice(1, p[1] === 'outros-tribunais' ? 3 : 2).join('/'));
    if (c.tribunal) return false;
    if (/^(?:vinculante|d|rg)/.test(c.qual)) { c.tribunal = 'stf'; return false; }
    if (c.especie === 'tema' && !c.qual) {
      if ((m = RECURSO_ANTES.exec(c.antes))) { c.tribunal = m[1] || m[2] ? 'stf' : 'stj'; return false; }
      if ((m = lerNo(RECURSO_DEPOIS, texto, c.fim))) { c.tribunal = m[1] ? 'stj' : 'stf'; return false; }
    }
    // "Súmula 7 da Turma", "Tema 3 (TJSP)": é de outro, que não se entendeu; no livro do TST, "(Res. 129/2005)" não é
    if (/^\s*,?\s*(?:d[aeo]s?\s|[\/–-]\s*[A-Z]|\()/.test(segue) && !(doTST && /^\s*[(–-]\s*(?:Res|DJ|DEJT|RA)\b/.test(segue))) return false;
    if (/^repetitivo/.test(c.qual)) c.tribunal = doTST ? 'tst' : 'stj';
    else if (c.especie === 'sumula') c.tribunal = doTST ? 'tst' : p[1] === 'stf' && p[2] === 'sumulas' && /^s/i.test(c.nome) ? 'stf' : '';
    else if (c.especie === 'tema' && p[1] === 'tnu') c.tribunal = /\bvide\s+$/i.test(c.antes) ? 'tnu' : '';
    else if (c.especie === 'tema' && p[1] === 'stf') c.tribunal = /REsp|STJ/.test(c.antes.slice(-60) + segue) ? '' : 'stf';
    return false;
  }

  function pastaDoPrecedente(c, tribunal, n) {
    // o tema de um tribunal regional ou estadual é o de um incidente: "IRDR 0023203-35.2016.8.26.0000 (Tema 4/TJSP)"
    var regional = /^t(?:j|rf|rt)/.test(tribunal), incidente = c.especie === 'tema' && regional && /^[\s\S]*\b(IRDR|IAC)\b[^();]*\(?\s*$/.exec(c.antes);
    var especie = incidente ? incidente[1].toLowerCase() : c.especie;
    if (/^ad/.test(c.especie)) return ['stf/controle-concentrado', c.especie + '-' + n];
    if (c.especie === 'sumula') {
      if (/^vinculante/.test(c.qual)) return tribunal === 'stf' ? ['stf/sumulas-vinculantes', 'sumula-vinculante-' + n] : null;
      if (/^enunciado/i.test(c.nome) && tribunal === 'stj' && n < 8) return null;  // o STJ tem sete "enunciados administrativos"
      return [tribunal + (/^outros/.test(tribunal) ? '' : '/sumulas'), 'sumula-' + n];
    }
    if (c.especie === 'oj') {
      var secao = c.secao[3] ? 'sdc' : (/^(?:1|I)$/i.test(c.secao[1]) ? 'sdi1' : 'sdi2') + (c.secao[2] || /^transit/.test(c.qual) ? 't' : '');
      return ['tst/orientacoes-jurisprudenciais', 'oj-' + secao + '-' + n];
    }
    if (especie === 'irdr') return [tribunal + '/irdr', 'irdr-' + n];
    if (especie === 'iac') return [tribunal + '/assuncao-de-competencia', 'iac-' + n];
    // daqui em diante, temas
    if (tribunal === 'stf') return ['stf/repercussao-geral', 'tema-' + n];
    if (tribunal === 'stj') return [n >= 1475 ? 'stj/relevancia' : 'stj/repetitivos', 'tema-' + n];  // o regime novo seguiu a numeração
    return tribunal === 'tst' ? ['tst/repetitivos', 'tema-' + n] : tribunal === 'tnu' ? ['tnu/uniformizacao', 'puil-' + n] : null;
  }

  // ---- na página

  // Liga as citações à medida que a leitura chega perto delas: cada uma pede o catálogo da pasta em que a
  // norma citada está, e só a Constituição cita normas de 86 pastas.
  function ligarCitacoes(raizes, quem, minha) {
    if (!window.IntersectionObserver) return;
    var trechos = new Map(), comNumero = [];
    raizes.forEach(function (raiz) {
      trechosDeTexto(raiz).forEach(function (t) {
        t.citacoes = lerCitacoes(t.texto);
        t.citacoes.forEach(function (c) { comNumero.push(c); });
        t.citacoes = t.citacoes.concat(lerConstituicoes(t.texto), lerADCT(t.texto, quem), lerPrecedentes(t.texto, quem)).sort(function (a, b) { return a.ini - b.ini; });
        if (t.citacoes.length) trechos.set(t.bloco, t);
      });
    });
    completarDatas(comNumero);
    var olheiro = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (e) {
        if (!e.isIntersecting) return;
        olheiro.unobserve(e.target);
        ligarTrecho(trechos.get(e.target), quem, minha);
      });
    }, { rootMargin: '50% 0px' });
    trechos.forEach(function (t) { olheiro.observe(t.bloco); });
    limpezas.push(function () { olheiro.disconnect(); });
  }

  // o texto corrido de cada bloco, com os nós de que ele vem: [{bloco, nos: [{no, ini, tam}], texto}]
  function trechosDeTexto(raiz) {
    var porBloco = new Map(), andador = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT, null), no;
    while ((no = andador.nextNode())) {
      var quebra = no.localName === 'br';
      if (no.nodeType !== 3 && !quebra) continue;
      var bloco = no.parentNode, fora = false;
      while (bloco !== raiz && !BLOCO.test(bloco.localName)) {
        if (bloco.localName === 'a' || bloco.localName === 'code') fora = true;  // já é link, ou não é texto da norma
        bloco = bloco.parentNode;
      }
      if (fora || bloco.localName === 'pre') continue;
      var t = porBloco.get(bloco);
      if (!t) porBloco.set(bloco, t = { bloco: bloco, nos: [], texto: '' });
      if (!quebra) t.nos.push({ no: no, ini: t.texto.length, tam: no.nodeValue.length });
      t.texto += quebra ? '\n' : no.nodeValue;
    }
    return Array.from(porBloco.values());
  }

  function ligarTrecho(t, quem, minha) {
    Promise.all(t.citacoes.map(function (c) {
      // sem o catálogo de uma das pastas não dá para saber qual é: fica como texto
      return acharCitada(c, quem).catch(function () { return null; });
    })).then(function (achadas) {
      if (minha !== rota) return;
      // da última para a primeira: partir um nó de texto não muda a posição do que vem antes
      for (var k = achadas.length - 1; k >= 0; k--) if (achadas[k]) porLink(t, t.citacoes[k], achadas[k], quem.caminho);
    });
  }

  function docsDaPasta(pasta) {
    var no = porCaminho.get(pasta);
    return no && no.q ? obterJSON(arquivoPasta(pasta)).then(function (d) { return d.docs; }) : Promise.resolve([]);
  }

  function anosDaPasta(pasta) {
    var no = porCaminho.get(pasta);
    return no ? (no.s || []).filter(ehAno).map(function (f) { return f.n; }) : [];
  }

  // Promise de {caminho, titulo, resumo, marcas} da norma citada, ou de null
  function acharCitada(c, quem) {
    function achada(pasta, doc) {
      // o começo do texto não apresenta uma norma, mas num julgado é o enunciado ou a tese
      var resumo = doc[6] & INICIO_DO_TEXTO && c.tipo !== 'precedente' ? '' : semMarcas(doc[2]);
      return { caminho: caminhoDe(pasta, doc[0] + '.md'), titulo: semMarcas(doc[1]), resumo: resumo, marcas: doc[6] };
    }
    if (c.tipo === 'precedente') {
      return docsDaPasta(c.pasta).then(function (docs) {
        var doc = docs.filter(function (d) { return d[0] === c.stem; })[0];
        return doc ? achada(c.pasta, doc) : null;
      });
    }
    if (c.tipo === 'constituicao' || c.tipo === 'lei-organica') {
      var onde = constituicaoCitada(c, quem, anosDaPasta);
      return onde ? docsDaPasta(onde.pasta).then(function (docs) {
        if (onde.stem) docs = docs.filter(function (d) { return d[0] === onde.stem; });
        return docs.length === 1 && (c.ano || docs[0][3] <= quem.data) ? achada(onde.pasta, docs[0]) : null;
      }) : Promise.resolve(null);
    }
    if (!c.quando) return Promise.resolve(null);
    function procurar(vizinhos) {
      var pastas = pastasDaCitacao(c, quem, vizinhos);
      return Promise.all(pastas.map(function (p) { return docsDaPasta(p.pasta); })).then(function (docs) {
        pastas.forEach(function (p, k) { p.docs = docs[k]; });
        var r = escolherCitada(c, quem, pastas, vizinhos);
        if (r) return achada(r.pasta, r.doc);
        return vizinhos || c.quando[0].length === 4 || pastas.some(function (p) { return p.iguais && p.iguais.length; }) ? null : procurar(true);
      });
    }
    return procurar(false);
  }

  function porLink(t, c, achada, caminho) {
    if (achada.caminho === caminho && !c.artigo) return;  // a norma cita a si mesma
    function ponto(pos, final) {
      var n = t.nos.filter(function (x) { return pos < x.ini + x.tam || (final && pos === x.ini + x.tam); })[0];
      return { no: n.no, pos: pos - n.ini };
    }
    var ini = ponto(c.ini), fim = ponto(c.fim, true), faixa = document.createRange();
    faixa.setStart(ini.no, ini.pos);
    faixa.setEnd(fim.no, fim.pos);
    if (faixa.cloneContents().querySelector('a')) return;  // link dentro de link não existe em HTML
    var link = el('a', { class: 'citada', href: linkDeLeitura(achada.caminho, achada.marcas, c.artigo),
      title: (c.artigo ? 'Art. ' + nomeDoArtigo(c.artigo) + ' · ' : '') + achada.titulo + (achada.resumo ? '. ' + achada.resumo : '') +
        (achada.marcas & SEM_VIGOR ? ' (sem vigor, segundo a fonte)' : '') });
    link.appendChild(faixa.extractContents());
    faixa.insertNode(link);
  }

  // ---------------------------------------------------------------- busca

  // sem nenhuma palavra com o prefixo, o balde não existe (404) e a busca segue vazia; se o 404 veio
  // de uma publicação nova, talvezVersaoNova recarrega a página
  function balde(prefixo) {
    return obterJSON(base + 'b/' + encodeURIComponent(prefixo) + '.json.gz').catch(function (e) {
      if (e.status !== 404) throw e;
      talvezVersaoNova(e);
      return {};
    });
  }

  function somarDeltas(d) {
    var r = new Int32Array(d.length), s = 0;
    for (var i = 0; i < d.length; i++) { s += d[i]; r[i] = s; }
    return r;
  }

  function idsDoTermo(termo, dadosBalde) {
    var v = dadosBalde[termo];
    if (v == null) return Promise.resolve(new Int32Array(0));
    if (typeof v === 'number') return obterJSON(base + 't/' + encodeURIComponent(termo) + '.json.gz').then(somarDeltas);
    return Promise.resolve(somarDeltas(v));
  }

  // Cada valor das listas do índice é id*2 + 1, se o termo está num campo que identifica a norma
  // (título, número, tipo, ano, município, órgão), ou id*2, se só aparece no resumo.

  // junta as listas das variantes de um termo; num id repetido fica a marca de identificação
  function uniao(listas) {
    if (!listas.length) return new Int32Array(0);
    if (listas.length === 1) return listas[0];
    var total = 0, k = 0;
    listas.forEach(function (l) { total += l.length; });
    var r = new Int32Array(total);
    listas.forEach(function (l) { r.set(l, k); k += l.length; });
    r.sort();
    var w = 0;
    for (var i = 0; i < r.length; i++) {
      if (w && (r[w - 1] >> 1) === (r[i] >> 1)) r[w - 1] = r[i];  // ordenado: id*2+1 vem depois de id*2
      else r[w++] = r[i];
    }
    return r.subarray(0, w);
  }

  function limiteInferior(a, x, de) {
    var lo = de || 0, hi = a.length;
    while (lo < hi) { var m = (lo + hi) >> 1; if (a[m] < x) lo = m + 1; else hi = m; }
    return lo;
  }

  // primeira posição j >= de de uma lista do índice com id >= alvo: galope, depois busca binária
  function posicaoDoId(l, alvo, de) {
    var passo = 1, hi = de;
    while (hi < l.length && (l[hi] >> 1) < alvo) { de = hi + 1; hi += passo; passo *= 2; }
    if (hi > l.length) hi = l.length;
    while (de < hi) { var m = (de + hi) >> 1; if ((l[m] >> 1) < alvo) de = m + 1; else hi = m; }
    return de;
  }

  // ids presentes em todas as listas e, para cada um, em quantas o termo identifica a norma
  function cruzar(listas) {
    listas = listas.slice().sort(function (x, y) { return x.length - y.length; });
    var menor = listas[0], ids = new Int32Array(menor.length), pontos = new Uint8Array(menor.length);
    var pos = listas.map(function () { return 0; }), n = 0;
    for (var i = 0; i < menor.length; i++) {
      var id = menor[i] >> 1, p = menor[i] & 1, k;
      for (k = 1; k < listas.length; k++) {
        var l = listas[k], j = posicaoDoId(l, id, pos[k]);
        pos[k] = j;
        if (j >= l.length || (l[j] >> 1) !== id) break;
        p += l[j] & 1;
      }
      if (k === listas.length) { ids[n] = id; pontos[n] = Math.min(p, 15); n++; }
    }
    return { ids: ids.subarray(0, n), pontos: pontos.subarray(0, n) };
  }

  function buscarIds(itens) {
    var tam = estado.busca.prefixo;
    return Promise.all(itens.map(function (it) {
      return balde(it.termo.slice(0, tam)).then(function (b) {
        var alvos;
        if (it.prefixo) {
          alvos = Object.keys(b).filter(function (t) { return t.indexOf(it.termo) === 0; });
          var df = function (t) { return typeof b[t] === 'number' ? b[t] : b[t].length; };
          alvos.sort(function (x, y) { return df(y) - df(x); });
          it.truncado = alvos.length > MAX_EXPANSAO;
          alvos = alvos.slice(0, MAX_EXPANSAO);
        } else {
          alvos = variantes(it.termo).filter(function (t) { return tem(b, t); });
        }
        it.encontrados = alvos;
        return Promise.all(alvos.map(function (t) { return idsDoTermo(t, b); })).then(uniao);
      });
    })).then(cruzar);
  }

  // o trecho de {ids, pontos} (ordenado por id) que cai dentro da pasta
  function recorte(r, no) {
    var a = limiteInferior(r.ids, no.i), b = limiteInferior(r.ids, no.i + no.t);
    return { ids: r.ids.subarray(a, b), pontos: r.pontos.subarray(a, b) };
  }

  function contarEm(r, no) { return limiteInferior(r.ids, no.i + no.t) - limiteInferior(r.ids, no.i); }

  // ---------------------------------------------------------------- quem cita

  // A busca que acha, pela ementa, as normas que citam esta: {q, em}, ou null. O ato federal é citado no acervo todo, com o número e o ano.
  // O do estado, do município e do órgão, quase sempre dentro da própria pasta e sem o ano: "altera a Lei nº 5.872". O número baixo sem o
  // ano acharia de tudo, e leva o ano também.
  function buscaDeCitacoes(c, pasta) {
    var p = pasta.split('/'), numero = String(c.numero || '').replace(/\./g, ''), ano = (/^\d{4}/.exec(c.data || '') || [''])[0];
    var niveis = { federal: 0, estaduais: 2, municipais: 3, reguladores: 2 }[p[0]];
    if (niveis === undefined || !/^\d+$/.test(numero) || !Number(numero) || !ano) return null;
    if (p.indexOf('lei-organica') > 0) return null;  // ninguém a cita pelo número
    var ato = String(c.tipo || p[p.length - 2] || '').toLowerCase().split(/[^a-zà-ú]+/)[0].replace(/^(lei|decreto)s$/, '$1');
    numero = numeroBR(Number(numero));
    if (!niveis) return { q: numero + '/' + ano, em: '' };
    return { q: (ato + ' ' + numero).trim() + (numero.length < 4 ? '/' + ano : ''), em: p.slice(0, niveis).join('/') };
  }

  // ---------------------------------------------------------------- filtro da busca

  // Tipos de norma do filtro. O tipo é o da pasta: o nome dela logo abaixo da esfera, da UF ou do município.
  var CLASSES = { constituicao: 'Constituições e emendas', leis: 'Leis, códigos e medidas provisórias', decretos: 'Decretos',
    atos: 'Resoluções, portarias e outros atos', jurisprudencia: 'Jurisprudência', tratados: 'Tratados' };

  function tipoNoCaminho(p) { return p[{ federal: 1, estaduais: 2, municipais: 3 }[p[0]]] || ''; }

  function classeDaPasta(no) {
    var p = no.caminho ? no.caminho.split('/') : [], tipo = tipoNoCaminho(p);
    if (!p.length) return 'constituicao';  // a Constituição Federal, na raiz
    if (p[0] === 'jurisprudencia' || p[0] === 'tratados') return p[0];
    if (/^(?:constituic|emendas-|leis-constitucionais|atos-institucionais|lei-organica)/.test(tipo)) return 'constituicao';
    if (/^(?:leis-|atos-complementares|alvaras-|decretos-lei|medidas-provisorias|codigo|plano-diretor)/.test(tipo)) return 'leis';
    return /^(?:decretos(?!-legislativos)|regulamentos)/.test(tipo) ? 'decretos' : 'atos';
  }

  // {de, ate, vigor, tipo} do endereço: o período, em anos (0 = sem limite), se as normas sem vigor saem da lista e a classe da norma
  function lerFiltro(params) {
    function ano(nome) { var v = params.get(nome) || ''; return /^[12]\d{3}$/.test(v) ? Number(v) : 0; }
    var de = ano('de'), ate = ano('ate'), tipo = params.get('tipo') || '', troca = de && ate && de > ate;
    return { de: troca ? ate : de, ate: troca ? de : ate, vigor: params.get('vigor') === '1', tipo: tem(CLASSES, tipo) ? tipo : '' };
  }

  function textoDoFiltro(f) {
    return f ? (f.de ? '&de=' + f.de : '') + (f.ate ? '&ate=' + f.ate : '') + (f.vigor ? '&vigor=1' : '') + (f.tipo ? '&tipo=' + f.tipo : '') : '';
  }

  // [valor, quantas vezes seguidas, valor, quantas...] do catálogo, para um valor por id
  function expandir(sequencias, saida) {
    for (var i = 0, k = 0; k < sequencias.length; k += 2) { saida.fill(sequencias[k], i, i + sequencias[k + 1]); i += sequencias[k + 1]; }
    return saida;
  }

  // As normas de {ids, pontos} que passam no filtro. Num período, a norma sem data sai, e `semData` diz quantas saíram por isso.
  function filtrar(r, f, datas) {
    var ids = new Int32Array(r.ids.length), pontos = new Uint8Array(r.ids.length), n = 0, semData = 0, p = 0;
    for (var k = 0; k < r.ids.length; k++) {
      var id = r.ids[k], ano = datas.anos[id];
      if (f.tipo) {
        while (p + 1 < folhas.length && folhas[p + 1].i <= id) p++;  // ids crescentes: a pasta só avança
        if (folhas[p].classe !== f.tipo) continue;
      }
      if (f.vigor && datas.semVigor[id]) continue;
      if (f.de || f.ate) {
        if (!ano) { semData++; continue; }
        if ((f.de && ano < f.de) || (f.ate && ano > f.ate)) continue;
      }
      ids[n] = id;
      pontos[n++] = r.pontos[k];
    }
    return { ids: ids.subarray(0, n), pontos: pontos.subarray(0, n), semData: semData };
  }

  // ---------------------------------------------------------------- resultados

  var memoDatas = null;

  function obterDatas() {
    if (memoDatas && memoDatas.base === base) return Promise.resolve(memoDatas);
    return obterJSON(base + 'datas.json').then(function (d) {
      memoDatas = { base: base, anos: expandir(d.anos, new Uint16Array(estado.total)), semVigor: expandir(d.sem_vigor, new Uint8Array(estado.total)) };
      return memoDatas;
    });
  }

  // a busca vista pelo filtro: a mesma consulta, com as contagens e a ordem só das normas que passam nele
  function vistaDoFiltro(b, filtro) {
    var chave = textoDoFiltro(filtro);
    if (!chave) return b;
    if (!b.vista || b.vista.chave !== chave) {
      b.vista = { chave: chave, consulta: b.consulta, itens: b.itens, datas: b.datas, inteira: b.geral, geral: filtrar(b.geral, filtro, b.datas), ordens: new Map() };
    }
    return b.vista;
  }

  // Peso da pasta na ordem por relevância: hierarquia do tipo de norma e, no empate, a esfera.
  var TIPO_ALTO = /^(constituicao$|lei-organica|leis-|emendas-|atos-(?:inst|comp)|decretos-lei|medidas-provisorias|plano-diretor|codigo)/;
  var TIPO_MEDIO = /^(decretos$|decretos-legislativos|resolucoes|sumulas|regulamentos)/;
  var ESFERA = { federal: 3, estaduais: 2, municipais: 1 };

  function pesoDaPasta(no) {
    var p = no.caminho ? no.caminho.split('/') : [];
    if (!p.length) return 15;  // a Constituição Federal, na raiz
    if (p[0] === 'jurisprudencia' || p[0] === 'tratados') return 2 * 4 + 3;
    if (!ESFERA[p[0]]) return 1 * 4 + 3;  // reguladores
    var tipo = tipoNoCaminho(p);
    return (TIPO_ALTO.test(tipo) ? 3 : TIPO_MEDIO.test(tipo) ? 2 : 1) * 4 + ESFERA[p[0]];
  }

  // ordem: "relevancia" (pontos, peso da pasta, ano), "recentes" ou "antigas" (ano) ou "acervo" (id); no
  // empate, o id maior (a norma mais nova da pasta) vem antes, menos em "antigas". A sem ano fica no fim.
  function ordenar(r, ordem, anos) {
    if (ordem === 'acervo') return r.ids;
    var ids = r.ids, D = 8388608;  // 2^23, acima do maior id
    var chaves = new Float64Array(ids.length), f = 0;
    for (var k = 0; k < ids.length; k++) {
      while (f + 1 < folhas.length && folhas[f + 1].i <= ids[k]) f++;  // ids crescentes: a pasta só avança
      var chave = anos[ids[k]] || folhas[f].ano;
      if (ordem === 'relevancia') chave += (r.pontos[k] * 16 + folhas[f].peso) * 4096;
      chaves[k] = ordem === 'antigas' ? (chave || 9999) * D + ids[k] : -(chave * D + ids[k]);
    }
    chaves.sort();
    var saida = new Int32Array(ids.length);
    for (k = 0; k < ids.length; k++) saida[k] = Math.abs(chaves[k]) % D;
    return saida;
  }

  function regexDestaque(itens) {
    var partes = [];
    itens.forEach(function (it) {
      (it.encontrados || []).forEach(function (t) {
        partes.push(/^\d+$/.test(t) ? t.split('').join('\\.?') : t);
      });
    });
    if (!partes.length) return null;
    partes = partes.filter(function (p, k) { return partes.indexOf(p) === k; }).sort(function (a, b) { return b.length - a.length; });
    return new RegExp('(^|[^a-z0-9])(' + partes.join('|') + ')(?![a-z0-9])', 'g');
  }

  var ORDENS_BUSCA = { relevancia: 'Mais relevantes', recentes: 'Mais recentes', antigas: 'Mais antigas', acervo: 'Pasta do acervo' };

  function linkBusca(consulta, escopo, ordem, pagina, filtro) {
    return '#/busca?q=' + encodeURIComponent(consulta) + (escopo && escopo !== arvore ? '&em=' + encodeURIComponent(escopo.caminho) : '') +
      (ordem && ordem !== 'relevancia' ? '&ordem=' + ordem : '') + textoDoFiltro(filtro) + (pagina ? '&pag=' + pagina : '');
  }

  function telaBusca(params, minha) {
    var consulta = (params.get('q') || '').trim();
    var ordem = tem(ORDENS_BUSCA, params.get('ordem')) ? params.get('ordem') : 'relevancia';
    var pagina = Math.max(0, parseInt(params.get('pag') || '0', 10) || 0);
    var escopo = porCaminho.get(params.get('em') || '') || arvore, filtro = lerFiltro(params);
    var noEscopo = escopo !== arvore;
    var ondeBusca = noEscopo ? 'Buscar em ' + tituloDaPasta(escopo) : 'Buscar no acervo';
    contexto = noEscopo ? escopo : null;
    campoTopo.value = consulta;
    definirTitulo(consulta ? 'Busca: ' + consulta : ondeBusca);

    var corpo = el('div', { class: 'busca-corpo' });
    trocar(app,
      trilha(noEscopo ? escopo : null, 'Busca'),
      el('header', { class: 'cabeca' + (consulta ? ' da-busca' : '') },
        el('h1', null, consulta ? 'Resultados para “' + consulta + '”' : ondeBusca),
        criarBusca({ rotulo: ondeBusca + ' por número, ano ou palavras da ementa', valor: consulta, fixo: noEscopo ? escopo : null, filtro: filtro, dica: noEscopo ? ondeBusca : null }),
        noEscopo ? el('p', { class: 'escopo-linha' }, icone('pasta'), el('span', null, 'Só em ', el('strong', null, nomeDaPasta(escopo))),
          el('a', { href: consulta ? linkBusca(consulta, arvore, ordem, 0, filtro) : '#/busca' }, 'Buscar no acervo inteiro')) : null),
      corpo);

    var itens = analisarConsulta(consulta);
    var melhor = consulta ? apelidos.get(semPontuacao(consulta)) : null;
    var cartao = melhor ? el('a', { class: 'melhor', href: linkDeLeitura(melhor.caminho, TEM_PAGINA) },
      el('span', { class: 'melhor-rotulo' }, 'Talvez você procure'), el('strong', null, melhor.nome), el('span', { class: 'melhor-ref' }, melhor.ref), icone('seta-dir')) : null;
    var respostas = consulta && !pagina && !textoDoFiltro(filtro) ? obterPerguntas().then(function () { return responder(consulta, escopo).map(cartaoDaPergunta); }) : null;
    if (!itens.length) {
      if (!consulta && !nav.inicial && !nav.restaurar) proximoFoco = '.busca-grande input';
      trocar(corpo, cartao,
        consulta ? aviso('', 'A consulta só tem palavras comuns demais para buscar (de, a, o, que…). Acrescente um termo mais específico.') : null, dicas());
      telaPronta(minha);
      return;
    }
    if (estado.busca.versao_termos !== VERSAO_TERMOS) {
      trocar(corpo, aviso('perigo', 'O índice publicado é de outra versão desta página. Recarregue a página (Ctrl+Shift+R).'));
      telaPronta(minha);
      return;
    }
    trocar(corpo, esqueleto('Buscando…', 4));
    cabecaPronta(minha);
    var pronto = ultimaBusca && ultimaBusca.consulta === consulta ? Promise.resolve(ultimaBusca) :
      Promise.all([buscarIds(itens), obterDatas()]).then(function (r) {
        ultimaBusca = { consulta: consulta, itens: itens, geral: r[0], datas: r[1], ordens: new Map() };
        return ultimaBusca;
      });
    Promise.all([pronto, respostas]).then(function (r) {
      if (minha === rota) mostrarResultados(corpo, vistaDoFiltro(r[0], filtro), consulta, escopo, ordem, filtro, pagina, minha, [cartao, r[1]]);
    }).catch(function (e) {
      talvezVersaoNova(e);
      if (minha !== rota) return;
      erro(corpo, 'A busca falhou.', e, refazer(function () { telaBusca(params, minha); }));
      telaPronta(minha);
    });
  }

  // Em tela estreita os filtros abrem por um botão. A tela é refeita a cada escolha: enquanto a consulta
  // for a mesma, eles (e a lista de pastas) seguem abertos.
  var abertos = { consulta: null, pastas: false };

  // "Onde": do acervo inteiro até a pasta da busca e, abaixo dela, as subpastas que têm resultado.
  // Um clique estreita ou alarga a busca; em tela estreita a lista abre pelo botão.
  function refinar(b, escopo, consulta, ordem, filtro) {
    var cadeia = [], linhas = [], filhos = [], escondidos = [];
    for (var n = escopo; n; n = n.pai) cadeia.unshift(n);
    function linha(nome, quantas, no, nivel) {
      return el('li', { class: 'nivel-' + Math.min(nivel, 5) }, el('a', { href: linkBusca(consulta, no, ordem, 0, filtro), 'aria-current': no === escopo ? 'true' : null },
        el('span', null, nome), el('span', { class: 'num' }, numeroBR(quantas), el('span', { class: 'visualmente-oculto' }, quantas === 1 ? ' norma' : ' normas'))));
    }
    cadeia.forEach(function (no, nivel) {
      linhas.push(linha(no === arvore ? 'Todo o acervo' : rotulo(no), no === arvore ? b.geral.ids.length : contarEm(b.geral, no), no, nivel));
    });
    (escopo.s || []).forEach(function (f) {
      var quantas = contarEm(b.geral, f);
      if (quantas) filhos.push([f, quantas]);
    });
    var soAnos = filhos.length > 0 && filhos.every(function (x) { return ehAno(x[0]); });
    filhos.sort(soAnos ? function (x, y) { return Number(y[0].n) - Number(x[0].n); } :
      function (x, y) { return y[1] - x[1] || colacao.compare(rotulo(x[0]), rotulo(y[0])); });
    filhos.forEach(function (x, k) {
      var li = linha(rotulo(x[0]), x[1], x[0], cadeia.length);
      if (k >= 10) { li.hidden = true; escondidos.push(li); }
      linhas.push(li);
    });
    var mais = escondidos.length ? el('button', { class: 'botao fantasma', type: 'button', onclick: function () {
      escondidos.forEach(function (li) { li.hidden = false; });
      mais.remove();
      escondidos[0].querySelector('a').focus();
    } }, 'Mostrar mais ' + numeroBR(escondidos.length)) : null;
    var alternar = el('button', { class: 'botao refinar-alternar', type: 'button', 'aria-expanded': String(abertos.pastas), onclick: function () {
      abertos.pastas = !abertos.pastas;
      alternar.setAttribute('aria-expanded', String(abertos.pastas));
      caixa.classList.toggle('aberta', abertos.pastas);
    } }, icone('pasta'), 'Filtrar por pasta', icone('chevron'));
    var caixa = el('nav', { class: 'refinar' + (abertos.pastas ? ' aberta' : ''), 'aria-label': 'Filtrar os resultados por pasta' },
      el('h2', { class: 'lateral-titulo' }, 'Onde'), alternar, el('div', { class: 'refinar-corpo' }, el('ul', null, linhas), mais));
    return caixa;
  }

  function paginacao(pagina, paginas, href) {
    if (paginas < 2) return null;
    var mostrar = [0, paginas - 1, pagina - 1, pagina, pagina + 1];
    if (pagina < 2) mostrar.push(2, 3);
    if (pagina > paginas - 3) mostrar.push(paginas - 3, paginas - 4);
    mostrar = mostrar.filter(function (p, k) { return p >= 0 && p < paginas && mostrar.indexOf(p) === k; }).sort(function (a, b) { return a - b; });
    var numeros = [];
    mostrar.forEach(function (p, k) {
      if (k && p > mostrar[k - 1] + 1) numeros.push(el('li', { class: 'lacuna', 'aria-hidden': 'true' }, '…'));
      numeros.push(el('li', null, el('a', { href: href(p), 'aria-label': 'Página ' + (p + 1), 'aria-current': p === pagina ? 'page' : null }, numeroBR(p + 1))));
    });
    return el('nav', { class: 'paginas', 'aria-label': 'Páginas de resultados' },
      pagina > 0 ? el('a', { class: 'botao', rel: 'prev', href: href(pagina - 1) }, icone('seta-esq'), 'Anterior') : null,
      el('ol', null, numeros),
      el('span', { class: 'paginas-texto' }, 'Página ' + numeroBR(pagina + 1) + ' de ' + numeroBR(paginas)),
      pagina + 1 < paginas ? el('a', { class: 'botao', rel: 'next', href: href(pagina + 1) }, 'Próxima', icone('seta-dir')) : null);
  }

  // sem resultado: diz o que faltou e oferece saídas (alargar a busca, tirar ou encurtar um termo)
  function semResultados(b, consulta, escopo, ordem, filtro) {
    var noAcervo = b.geral.ids.length, acoes = [];
    var semFiltro = b.inteira ? (escopo === arvore ? b.inteira : recorte(b.inteira, escopo)).ids.length : 0;
    if (semFiltro) acoes.push(el('a', { class: 'botao primario', href: linkBusca(consulta, escopo, ordem, 0) }, 'Tirar os filtros (' + plural(semFiltro, 'norma', 'normas') + ')'));
    var faltam = b.itens.filter(function (it) { return !it.encontrados || !it.encontrados.length; });
    var palavras = consulta.split(/\s+/);
    var tem = function (palavra, it) { return analisarConsulta(palavra).some(function (x) { return x.termo === it.termo; }); };
    if (escopo !== arvore && noAcervo) {
      acoes.push(el('a', { class: 'botao primario', href: linkBusca(consulta, arvore, ordem, 0, filtro) }, 'Buscar no acervo inteiro (' + plural(noAcervo, 'norma', 'normas') + ')'));
    }
    faltam.slice(0, 2).forEach(function (it) {
      var resto = palavras.filter(function (p) { return !tem(p, it); }).join(' ');
      if (resto !== consulta && analisarConsulta(resto).length) {
        acoes.push(el('a', { class: 'botao', href: linkBusca(resto, escopo, ordem, 0, filtro) }, 'Buscar sem “' + it.termo + '”'));
      }
      if (!it.prefixo && /^[a-z]{6,}$/.test(it.termo)) {
        var comeco = it.termo.slice(0, it.termo.length - 2);
        var nova = palavras.map(function (p) { return tem(p, it) ? comeco + '*' : p; }).join(' ');
        acoes.push(el('a', { class: 'botao', href: linkBusca(nova, escopo, ordem, 0, filtro) }, 'Buscar palavras que começam com “' + comeco + '”'));
      }
    });
    var explicacao = semFiltro ? 'As normas com ' + (b.itens.length > 1 ? 'esses termos' : 'esse termo') + ' ficaram todas fora dos filtros.' : faltam.length ?
      'Nenhuma norma tem ' + (faltam.length > 1 ? 'os termos ' : 'o termo ') +
        faltam.map(function (it) { return '“' + it.termo + (it.prefixo ? '*' : '') + '”'; }).join(', ') + ' no título ou na ementa.' :
      escopo !== arvore ? 'Nenhuma norma de ' + nomeDaPasta(escopo) + ' tem todos esses termos no título ou na ementa.' :
        'Nenhuma norma tem todos esses termos juntos no título ou na ementa.';
    return el('div', { class: 'vazio grande' }, el('h2', null, 'Nenhuma norma encontrada'), el('p', null, explicacao),
      acoes.length ? el('p', { class: 'acoes-vazio' }, acoes) : null,
      el('p', null, 'A norma pode existir e ainda não estar aqui: veja ', el('a', { href: '#/cobertura' }, 'o que o acervo cobre'), '.'));
  }

  // Período, tipo e vigência. O botão ou o Enter aplicam o período; o tipo e a caixa valem na hora.
  function formularioDoFiltro(consulta, escopo, ordem, filtro) {
    function ano(id, valor) {
      return el('input', { id: id, type: 'text', inputmode: 'numeric', pattern: '[12][0-9]{3}', maxlength: '4', placeholder: 'ano', title: 'Ano com quatro algarismos',
        autocomplete: 'off', value: valor || '' });
    }
    var de = ano('filtro-de', filtro.de), ate = ano('filtro-ate', filtro.ate);
    var vigor = el('input', { id: 'filtro-vigor', type: 'checkbox', onchange: function () { aplicar('#filtro-vigor'); } });
    vigor.checked = filtro.vigor;
    var tipo = el('select', { id: 'filtro-tipo', onchange: function () { aplicar('#filtro-tipo'); } }, el('option', { value: '' }, 'Todos os tipos'),
      Object.keys(CLASSES).map(function (k) { return el('option', { value: k }, CLASSES[k]); }));
    tipo.value = filtro.tipo;
    function aplicar(foco) {
      var valores = { de: de.value.trim(), ate: ate.value.trim(), vigor: vigor.checked ? '1' : '', tipo: tipo.value };
      var novo = linkBusca(consulta, escopo, ordem, 0, lerFiltro({ get: function (nome) { return valores[nome]; } }));
      if (novo === location.hash) return;
      proximoFoco = foco;  // a tela é refeita: o foco volta para cá
      location.hash = novo;
    }
    return el('form', { class: 'filtro-busca', 'aria-label': 'Filtrar os resultados por tipo, período e vigência', onsubmit: function (ev) { ev.preventDefault(); aplicar('#filtro-aplicar'); } },
      el('div', { class: 'filtro-tipo' }, el('label', { for: 'filtro-tipo' }, 'Tipo'), tipo),
      el('div', { class: 'filtro-periodo', role: 'group', 'aria-label': 'Período' },
        el('label', { for: 'filtro-de' }, 'De'), de, el('label', { for: 'filtro-ate' }, 'até'), ate,
        el('button', { id: 'filtro-aplicar', class: 'botao', type: 'submit' }, 'Aplicar')),
      el('label', { class: 'filtro-vigor', title: 'Tira as que a fonte dá como revogadas ou sem vigor. Muitas fontes não informam a vigência.' }, vigor, 'Ocultar as marcadas “Sem vigor”'),
      textoDoFiltro(filtro) ? el('a', { class: 'filtro-limpar', href: linkBusca(consulta, escopo, ordem, 0) }, 'Limpar os filtros') : null);
  }

  function mostrarResultados(alvo, b, consulta, escopo, ordem, filtro, pagina, minha, cartao) {
    var noEscopo = escopo !== arvore;
    var r = noEscopo ? recorte(b.geral, escopo) : b.geral;
    var total = r.ids.length, avisos = [];
    b.itens.forEach(function (it) {
      if (it.truncado) {
        avisos.push(aviso('info', '“' + it.termo + '*” casa com muitas palavras: a busca usou as ' + MAX_EXPANSAO +
          ' mais frequentes. Um começo de palavra mais longo dá um resultado mais exato.'));
      }
    });
    if (!total) {
      trocar(alvo, cartao, b.inteira && b.inteira.ids.length ? formularioDoFiltro(consulta, escopo, ordem, filtro) : null,
        semResultados(b, consulta, escopo, ordem, filtro), avisos, dicas());
      anunciar('Nenhuma norma encontrada.');
      telaPronta(minha);
      return;
    }
    if (b.geral.semData && !noEscopo) {
      avisos.push(aviso('info', plural(b.geral.semData, 'norma sem data no acervo ficou', 'normas sem data no acervo ficaram') + ' fora do período.'));
    }
    var paginas = Math.ceil(total / POR_PAGINA);
    if (pagina >= paginas) pagina = paginas - 1;
    if (pagina) definirTitulo('Busca: ' + consulta + ' (página ' + numeroBR(pagina + 1) + ' de ' + numeroBR(paginas) + ')');
    var chave = escopo.caminho + '\u0000' + ordem, ordenados = b.ordens.get(chave);
    if (!ordenados) {
      ordenados = ordenar(r, ordem, b.datas.anos);
      if (b.ordens.size >= 4) b.ordens.delete(b.ordens.keys().next().value);
      b.ordens.set(chave, ordenados);
    }
    var seletor = el('select', { id: 'ordem-busca', onchange: function () {
      proximoFoco = '#ordem-busca';  // a tela é refeita: o foco volta para cá
      location.hash = linkBusca(consulta, escopo, seletor.value, 0, filtro);
    } }, Object.keys(ORDENS_BUSCA).map(function (k) { return el('option', { value: k }, ORDENS_BUSCA[k]); }));
    seletor.value = ordem;
    var lista = el('div', null, esqueleto('Carregando os resultados…', 4));
    var re = regexDestaque(b.itens);
    if (abertos.consulta !== consulta) abertos = { consulta: null, pastas: false };
    function abrirFiltros(sim) {
      abertos.consulta = sim ? consulta : null;
      grade.classList.toggle('aberta', sim);
      alternar.setAttribute('aria-expanded', String(sim));
    }
    var escolhidos = (filtro.tipo ? 1 : 0) + (filtro.de || filtro.ate ? 1 : 0) + (filtro.vigor ? 1 : 0) + (noEscopo ? 1 : 0);
    var alternar = el('button', { class: 'botao filtros-alternar', type: 'button', 'aria-expanded': String(!!abertos.consulta), 'aria-controls': 'filtros',
      onclick: function () { abrirFiltros(!abertos.consulta); } }, icone('filtros'), 'Filtrar e ordenar',
      escolhidos ? el('span', { class: 'conta' }, escolhidos, el('span', { class: 'visualmente-oculto' }, escolhidos === 1 ? ' filtro ligado' : ' filtros ligados')) : null);
    var grade = el('div', { class: 'busca-grade' + (abertos.consulta ? ' aberta' : '') },
      el('div', { class: 'contagem' },
        el('p', { class: 'contador' }, el('strong', null, numeroBR(total)), total === 1 ? ' norma' : ' normas',
          noEscopo ? el('span', { class: 'onde' }, ' em ' + nomeDaPasta(escopo)) : null), alternar),
      el('div', { class: 'filtros', id: 'filtros' },
        total > 1 ? el('div', { class: 'rotulado em-linha ordem' }, el('label', { for: 'ordem-busca' }, 'Ordenar por'), seletor) : null,
        formularioDoFiltro(consulta, escopo, ordem, filtro), refinar(b, escopo, consulta, ordem, filtro),
        el('button', { class: 'botao primario filtros-ver', type: 'button', onclick: function () {
          abrirFiltros(false);
          alternar.focus({ preventScroll: true });
          grade.scrollIntoView({ block: 'start' });
        } }, total === 1 ? 'Ver a norma' : 'Ver as ' + numeroBR(total) + ' normas')),
      el('section', { class: 'resultados', 'aria-label': 'Resultados' }, avisos, lista));
    trocar(alvo, cartao, grade);

    var ids = Array.prototype.slice.call(ordenados.subarray(pagina * POR_PAGINA, (pagina + 1) * POR_PAGINA));
    var pastas = new Map();
    ids.forEach(function (id) { var f = folhaDe(id); if (f && !pastas.has(f.caminho)) pastas.set(f.caminho, f); });
    Promise.all(Array.from(pastas.values()).map(function (f) {
      return obterJSON(arquivoPasta(f.caminho)).then(function (d) { return [f.caminho, d]; });
    })).then(function (pares) {
      if (minha !== rota) return;
      var dados = new Map(pares), ul = el('ul', { class: 'normas' }), comSelo = false;
      ids.forEach(function (id) {
        var f = folhaDe(id), d = f && dados.get(f.caminho), doc = d && d.docs[id - f.i];
        if (!doc) return;
        if (doc[6] & (SEM_VIGOR | OCR | PENDENTE)) comSelo = true;
        ul.appendChild(itemNorma(f.caminho, doc, id - f.i, d, re, f));
      });
      trocar(lista, ul, comSelo ? legendaSelos() : null,
        paginacao(pagina, paginas, function (p) { return linkBusca(consulta, escopo, ordem, p, filtro); }));
      anunciar(plural(total, 'norma encontrada', 'normas encontradas') + (paginas > 1 ? '. Página ' + (pagina + 1) + ' de ' + numeroBR(paginas) + '.' : '.'));
      telaPronta(minha);
    }).catch(function (e) {
      talvezVersaoNova(e);
      if (minha !== rota) return;
      erro(lista, 'Não foi possível carregar os resultados.', e, function () { mostrarResultados(alvo, b, consulta, escopo, ordem, filtro, pagina, minha, cartao); });
      telaPronta(minha);
    });
  }

  function dicas() {
    var exemplo = function (consulta) { return el('a', { href: '#/busca?q=' + encodeURIComponent(consulta) }, el('code', null, consulta)); };
    return el('div', { class: 'dicas' },
      el('h2', null, 'Como a busca funciona'),
      el('ul', null,
        el('li', null, 'Procura no título e na ementa de cada norma (sem ementa, no começo do texto).'),
        el('li', null, 'Todas as palavras precisam aparecer. Acentos e maiúsculas não contam, e o plural mais comum também casa.'),
        el('li', null, 'Tipo, número e ano juntos acham uma norma: ', exemplo('Lei 8.078/1990'), ' ou ', exemplo('decreto 4599 1975'), '.'),
        el('li', null, 'O asterisco busca o começo da palavra: ', exemplo('licit*'), ' acha licitação, licitações e licitatório.')));
  }

  // ---------------------------------------------------------------- rotas

  function naoEncontrado(mensagem, minha) {
    definirTitulo('Página não encontrada');
    trocar(app, trilha(null, 'Não encontrada'),
      el('div', { class: 'vazio grande' }, el('h1', null, 'Página não encontrada'),
        el('p', null, mensagem || 'Este endereço não corresponde a nada no acervo.'),
        el('p', { class: 'acoes-vazio' }, el('a', { class: 'botao primario', href: '#/' }, 'Ir para o início'), el('a', { class: 'botao', href: '#/busca' }, 'Buscar no acervo'))));
    telaPronta(minha);
  }

  // Um defeito ao montar a tela não pode deixar a página no marcador de espera nem passar por falha
  // de rede: a tela diz o que houve, e o erro segue para o console
  function rotear() {
    try { abrirRota(); } catch (e) {
      erro(app, 'Não foi possível montar esta tela.', e, function () { location.reload(); },
        'A falha é desta página, não da sua conexão. Tente de novo ou volte ao início pelo nome do site, no alto.');
      setTimeout(function () { throw e; }, 0);
    }
  }

  function abrirRota() {
    var h = location.hash.replace(/^#/, '') || '/';
    if (h[0] !== '/') {  // âncora comum (#conteudo), não uma rota: a tela fica como está
      if (rota) return;
      h = '/';
    }
    var q = '', i = h.indexOf('?');
    if (i >= 0) { q = h.slice(i + 1); h = h.slice(0, i); }
    var params = new URLSearchParams(q);
    var focar = !manterFoco;
    manterFoco = false;
    // outro artigo ou outra seção da norma que já está na tela: só rola até lá
    if (h.indexOf('/d/') === 0 && docAberto && docAberto.pronto && docAberto.caminho === decodificar(h.slice(3))) {
      fecharFolhas();  // o sumário aberto em tela estreita ficaria por cima do trecho
      if (nav.restaurar) docAberto.repor(nav.restaurar); else docAberto.irPara(params, focar);
      return;
    }
    var minha = ++rota;
    limpezas.splice(0).forEach(function (desfazer) { desfazer(); });
    telaAtual = null;
    contexto = null;
    docAberto = null;
    fecharFolhas();
    document.body.classList.remove('busca-na-pagina', 'rolou', 'busca-aberta');
    document.documentElement.classList.remove('rota-interna');  // era para a capa não passar na abertura do site
    if (h !== '/busca') campoTopo.value = '';
    if (h === '/') telaInicio(minha);
    else if (!estado) trocar(app, esqueleto('Carregando o acervo…', 3));  // a rota se abre quando os dados chegarem
    else if (h.indexOf('/p/') === 0) telaPasta(decodificar(h.slice(3)).replace(/\/+$/, ''), params, minha);
    else if (h.indexOf('/d/') === 0) telaDocumento(decodificar(h.slice(3)), params, minha);
    else if (h === '/busca') telaBusca(params, minha);
    else if (h === '/cobertura') telaCobertura(minha);
    else naoEncontrado(null, minha);
    if (!nav.restaurar && !(h.indexOf('/d/') === 0 && (params.get('art') || params.get('sec')))) window.scrollTo(0, 0);
  }

  function rodape() {
    trocar(document.getElementById('rodape-acervo'),
      'Acervo de ' + dataBR(estado.data_commit.slice(0, 10)) + ', com ' + plural(estado.total, 'norma', 'normas') + ' (commit ',
      el('a', { href: 'https://github.com/' + estado.repo + '/commit/' + estado.commit }, estado.commit.slice(0, 7)),
      '). O catálogo é refeito a cada atualização do repositório. Código e dados: ',
      el('a', { href: 'https://github.com/' + estado.repo }, 'github.com/' + estado.repo), '.');
  }

  // ---------------------------------------------------------------- topo: busca, tema e atalho

  var botaoBusca = document.getElementById('abrir-busca');
  var botaoTema = document.getElementById('alternar-tema');
  var botaoAtalho = document.getElementById('alternar-atalho');
  var sistemaEscuro = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;

  // leva ao campo de busca que está à vista: o da página ou o do topo (que, em tela estreita,
  // abre por cima do cabeçalho)
  function abrirBuscaDoTopo() {
    var naPagina = document.querySelector('.busca-grande input');
    if (naPagina && !document.body.classList.contains('rolou')) { naPagina.focus(); return; }
    if (botaoBusca.offsetParent) document.body.classList.add('busca-aberta');
    campoTopo.focus();
  }

  function fecharBuscaDoTopo() {
    if (!document.body.classList.contains('busca-aberta')) return;
    document.body.classList.remove('busca-aberta');
    botaoBusca.focus();
  }

  function temaDoSistema() { return sistemaEscuro && sistemaEscuro.matches ? 'escuro' : 'claro'; }

  function temaGuardado() { var t = ler('tema', null); return t === 'claro' || t === 'escuro' ? t : null; }

  // o index.html já aplicou o tema antes de desenhar a página; aqui ficam o botão e as cores do navegador
  function aplicarTema(tema) {
    document.documentElement.setAttribute('data-tema', tema);
    var cor = document.querySelector('meta[name="theme-color"]'), esquema = document.querySelector('meta[name="color-scheme"]');
    if (cor) cor.setAttribute('content', tema === 'escuro' ? '#0b1512' : '#0b5d45');
    if (esquema) esquema.setAttribute('content', tema === 'escuro' ? 'dark' : 'light');
    botaoTema.setAttribute('aria-label', tema === 'escuro' ? 'Mudar para o tema claro' : 'Mudar para o tema escuro');
    botaoTema.setAttribute('title', tema === 'escuro' ? 'Tema claro' : 'Tema escuro');
  }

  function atalhoLigado() { return ler('atalho', true) !== false; }

  function mostrarAtalho() {
    var ligado = atalhoLigado();
    document.body.classList.toggle('sem-atalho', !ligado);
    botaoAtalho.textContent = ligado ? 'Desligar o atalho' : 'Ligar o atalho';
  }

  function ligarTopo() {
    var formTopo = document.getElementById('busca-topo');
    ligarBusca(formTopo, { pasta: function () { return contexto; }, aoSair: fecharBuscaDoTopo });
    // em tela estreita a busca aberta cobre o cabeçalho: quando o foco vai para fora dela (Tab), ela
    // fecha, para o botão que recebeu o foco não ficar escondido atrás dela
    document.addEventListener('focusin', function (ev) {
      if (!formTopo.contains(ev.target)) document.body.classList.remove('busca-aberta');
    });
    botaoBusca.addEventListener('click', abrirBuscaDoTopo);
    document.querySelector('.busca-fechar').addEventListener('click', fecharBuscaDoTopo);

    botaoTema.addEventListener('click', function () {
      var novo = document.documentElement.getAttribute('data-tema') === 'escuro' ? 'claro' : 'escuro';
      gravar('tema', novo === temaDoSistema() ? null : novo);  // igual ao do sistema: volta a segui-lo
      aplicarTema(novo);
      anunciar(novo === 'escuro' ? 'Tema escuro ligado.' : 'Tema claro ligado.');
    });
    var aoMudarSistema = function () { if (!temaGuardado()) aplicarTema(temaDoSistema()); };
    if (sistemaEscuro && sistemaEscuro.addEventListener) sistemaEscuro.addEventListener('change', aoMudarSistema);
    else if (sistemaEscuro && sistemaEscuro.addListener) sistemaEscuro.addListener(aoMudarSistema);
    aplicarTema(temaGuardado() || temaDoSistema());

    botaoAtalho.addEventListener('click', function () {
      gravar('atalho', atalhoLigado() ? false : null);
      mostrarAtalho();
      anunciar(atalhoLigado() ? 'Atalho ligado: a tecla barra leva à busca.' : 'Atalho desligado.');
    });
    mostrarAtalho();
    document.addEventListener('keydown', function (ev) {
      if (ev.key !== '/' || ev.ctrlKey || ev.metaKey || ev.altKey || ev.defaultPrevented) return;
      var t = ev.target;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      if (document.querySelector('dialog[open]') || !atalhoLigado()) return;
      ev.preventDefault();
      abrirBuscaDoTopo();
    });

    // "Pular para o conteúdo" leva o foco ao <main> sem mexer no hash, que aqui é a rota
    document.querySelector('.pular').addEventListener('click', function (ev) {
      var conteudo = document.getElementById('conteudo');
      ev.preventDefault();
      conteudo.focus();
      conteudo.scrollIntoView();
    });
    // a marca leva ao início; já no início, volta ao alto da página
    document.querySelector('.marca').addEventListener('click', function () {
      if ((location.hash.replace(/^#/, '') || '/') === '/') window.scrollTo(0, 0);
    });
  }

  var ligado = false;

  function iniciar() {
    if (location.protocol === 'file:') {
      trocar(app, aviso('', [
        el('p', null, el('strong', null, 'Abra esta página por um servidor HTTP.'), ' Aberta direto do disco (file://), o navegador bloqueia a leitura do catálogo.'),
        el('p', null, 'Na pasta do site: ', el('code', null, 'python3 -m http.server 8000'), ' e abra ', el('code', null, 'http://localhost:8000/'), '.')]));
      return;
    }
    if (!ligado) {
      ligado = true;
      prepararHistorico();
      window.addEventListener('hashchange', aoMudarHash);
    }
    rotear();
    obterJSON('dados/atual.json', true).then(function (atual) {
      base = 'dados/' + atual.versao + '/';
      return Promise.all([obterJSON(base + 'estado.json'), obterJSON(base + 'arvore.json')]);
    }).then(function (r) {
      estado = r[0];
      arvore = r[1];
      stop = new Set(estado.busca.stop);
      folhas = [];
      porCaminho.clear();
      indexarArvore();
      prepararCodigos();
      rodape();
      var capa = document.getElementById('capa');
      if (capa) completarCapa(capa); else rotear();
    }).catch(function (e) {
      var capa = document.getElementById('capa'), alvo = app;
      if (capa) {  // a capa continua servindo de índice; o que falta é a busca
        alvo = capa.querySelector('.sem-dados') || el('div', { class: 'sem-dados' });
        capa.querySelector('.busca-grande').after(alvo);
      }
      erro(alvo, 'Não foi possível carregar o catálogo do acervo.', e, iniciar);
    });
  }

  ligarTopo();
  iniciar();
})();
