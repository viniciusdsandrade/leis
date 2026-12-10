/* Consulta ao acervo de legislação: navegação, busca e leitura, sem servidor.
 *
 * Os dados vêm de scripts/catalogo_site.py: dados/atual.json aponta a versão publicada e
 * dados/<versão>/ traz estado.json, arvore.json, p/<pasta>.json (normas de cada pasta) e o índice
 * de busca, b/<prefixo>.json e t/<termo>.json. O texto de cada norma é lido do
 * raw.githubusercontent.com, no commit do catálogo, e renderizado com o markdown-it (vendor/).
 *
 * Rotas, no hash: #/ · #/p/<pasta> · #/d/<arquivo.md>[?art=N] · #/busca?q=…&em=<pasta>&ordem=…&pag=…
 */
(function () {
  'use strict';

  var SEM_VIGOR = 1, INICIO_DO_TEXTO = 2, OCR = 4, PENDENTE = 8;
  var VERSAO_TERMOS = 2;          // a de scripts/catalogo_site.py
  var POR_PAGINA = 30;            // resultados de busca por página
  var PASSO_LISTA = 200;          // normas exibidas por vez numa pasta
  var TEXTO_GRANDE = 1500000;     // acima disso o texto só é renderizado a pedido
  var MAX_EXPANSAO = 200;         // termos de um prefixo (termo*)

  var app = document.getElementById('app');
  var estado = null, arvore = null, base = '';
  var folhas = [], inicios = [];  // pastas com normas próprias, em ordem de id
  var porCaminho = new Map();     // caminho da pasta -> nó da árvore
  var memoria = new Map();        // url -> Promise do JSON
  var stop = new Set();
  var md = null;
  var rota = 0;                   // cada navegação ganha um número; respostas antigas são descartadas
  var ultimaBusca = null;         // ids ordenados da última busca, para paginar sem refazer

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

  function obterJSON(url, semCache) {
    if (!semCache && memoria.has(url)) return memoria.get(url);
    var p = fetch(url, semCache ? { cache: 'no-store' } : undefined).then(function (r) {
      if (!r.ok) { var e = new Error('HTTP ' + r.status + ' em ' + url); e.status = r.status; throw e; }
      return r.json();
    });
    if (!semCache) {
      memoria.set(url, p);
      p.catch(function () { memoria.delete(url); });
    }
    return p;
  }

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

  function urlTexto(caminho) {
    return 'https://raw.githubusercontent.com/' + estado.repo + '/' + estado.commit + '/' + codificar(caminho);
  }

  function urlGithub(caminho) {
    return 'https://github.com/' + estado.repo + '/blob/' + estado.commit + '/' + codificar(caminho);
  }

  function arquivoPasta(pasta) { return base + 'p/' + (pasta ? codificar(pasta) : '_raiz') + '.json'; }

  function rotulo(no) { return no.r || no.n || 'Acervo'; }

  function caminhoDe(pasta, arquivo) { return pasta ? pasta + '/' + arquivo : arquivo; }

  function definirTitulo(t) { document.title = (t ? t + ' · ' : '') + 'Legislação brasileira'; }

  function erro(alvo, mensagem, e, tentarDeNovo) {
    trocar(alvo, el('div', { class: 'aviso perigo', role: 'alert' },
      el('p', null, el('strong', null, mensagem)),
      e ? el('p', { class: 'suave' }, String(e.message || e)) : null,
      tentarDeNovo ? el('p', null, el('button', { class: 'botao', type: 'button', onclick: tentarDeNovo }, 'Tentar de novo')) : null));
  }

  function carregando(texto) { return el('p', { class: 'carregando' }, texto); }

  // 404 nos dados: se houve publicação com a página aberta, a versão em uso saiu do ar e a
  // página recarrega (uma vez por versão nova) para usar a atual
  function talvezVersaoNova(e) {
    if (!e || e.status !== 404 || !estado) return;
    obterJSON('dados/atual.json', true).then(function (atual) {
      if (atual.versao === estado.versao) return;
      try {
        if (sessionStorage.getItem('versao-recarregada') === atual.versao) return;
        sessionStorage.setItem('versao-recarregada', atual.versao);
      } catch (x) { /* sem sessionStorage: recarrega mesmo assim */ }
      location.reload();
    }).catch(function () {});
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
    folhas.forEach(function (f) { f.ano = anoDe(f); f.peso = pesoDaPasta(f); });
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

  function anoDe(no) { return /^\d{4}$/.test(no.n) ? Number(no.n) : 0; }

  function trilha(no, final) {
    var nos = [];
    for (var n = no; n; n = n.pai) nos.unshift(n);
    var itens = [el('a', { href: '#/' }, 'Início')];
    nos.slice(1).forEach(function (n) {
      itens.push(el('span', { class: 'sep', 'aria-hidden': 'true' }, '›'));
      itens.push(el('a', { href: '#/p/' + codificar(n.caminho) }, rotulo(n)));
    });
    if (final) {
      itens.push(el('span', { class: 'sep', 'aria-hidden': 'true' }, '›'));
      itens.push(el('span', { 'aria-current': 'page' }, final));
    }
    return el('nav', { class: 'trilha', 'aria-label': 'Caminho' }, itens);
  }

  function nomeDaPasta(no) {
    var nomes = [];
    for (var n = no; n && n.pai; n = n.pai) nomes.unshift(rotulo(n));
    return nomes.join(' › ');
  }

  // ---------------------------------------------------------------- início

  var DESCRICAO = {
    federal: 'Leis, decretos, decretos-leis, medidas provisórias e emendas, de 1822 a hoje.',
    estaduais: 'Constituições e legislação das 27 unidades da federação.',
    municipais: 'Leis orgânicas, leis, decretos e resoluções municipais.',
    reguladores: 'Atos de agências, conselhos e ministérios: CONTRAN, ANVISA, Receita, Banco Central…',
    jurisprudencia: 'Súmulas, repercussão geral, recursos repetitivos e controle concentrado.',
    tratados: 'Tratados internacionais internalizados.'
  };
  var EXEMPLOS = ['Lei 8.078/1990', 'licitações e contratos', 'imposto de renda', 'proteção de dados pessoais', 'ICMS', 'plano diretor'];

  function formBusca(classe, valor, escopo, rotuloCampo, dica) {
    var input = el('input', { type: 'search', name: 'q', value: valor || '', placeholder: dica || 'Número, ano ou palavras da ementa',
      autocomplete: 'off', enterkeyhint: 'search', 'aria-label': rotuloCampo || 'Buscar normas' });
    return el('form', { class: classe, role: 'search', onsubmit: function (ev) {
      ev.preventDefault();
      irParaBusca(input.value, escopo);
    } }, input, el('button', { type: 'submit', 'aria-label': 'Buscar' }, iconeLupa()));
  }

  function iconeLupa() {
    var svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('viewBox', '0 0 24 24');
    svg.setAttribute('aria-hidden', 'true');
    svg.innerHTML = '<circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/>' +
      '<path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>';
    return svg;
  }

  function irParaBusca(consulta, escopo) {
    consulta = (consulta || '').trim();
    if (!consulta) return;
    location.hash = '#/busca?q=' + encodeURIComponent(consulta) + (escopo ? '&em=' + encodeURIComponent(escopo) : '');
  }

  function telaInicio() {
    definirTitulo('');
    var filhos = arvore.s || [];
    var municipios = 0;
    var mun = porCaminho.get('municipais');
    if (mun) (mun.s || []).forEach(function (uf) { municipios += (uf.s || []).length; });
    var cartoes = [];
    if (porCaminho.get('') && arvore.q) {
      cartoes.push(el('a', { class: 'cartao destaque', href: '#/d/constituicao.md' },
        el('strong', null, 'Constituição Federal'),
        el('p', null, 'Texto compilado da Constituição de 1988, com o ADCT.')));
    }
    filhos.forEach(function (no) {
      var descricao = DESCRICAO[no.n] || '';
      if (no.n === 'municipais' && municipios) descricao = plural(municipios, 'município', 'municípios') + ': ' + descricao.charAt(0).toLowerCase() + descricao.slice(1);
      cartoes.push(el('a', { class: 'cartao', href: '#/p/' + codificar(no.caminho) },
        el('strong', null, rotulo(no)), el('span', { class: 'num' }, numeroBR(no.t)), el('p', null, descricao)));
    });
    trocar(app, 
      el('section', { class: 'heroi' },
        el('h1', null, 'Legislação brasileira, num lugar só'),
        el('p', null, numeroBR(estado.total) + ' normas em texto, cada uma com o link para a fonte oficial: a Constituição, ' +
          'leis federais, estaduais e municipais, atos de órgãos reguladores e jurisprudência.'),
        formBusca('busca-grande', '', '', 'Buscar normas por número, ano ou palavras da ementa'),
        el('div', { class: 'exemplos' }, el('span', null, 'Exemplos:'), EXEMPLOS.map(function (x) {
          return el('a', { href: '#/busca?q=' + encodeURIComponent(x) }, x);
        }))),
      el('h2', null, 'Navegar pelo acervo'),
      el('div', { class: 'cartoes' }, cartoes));
  }

  // ---------------------------------------------------------------- pastas

  var colacao = new Intl.Collator('pt-BR', { numeric: true, sensitivity: 'base' });

  function telaPasta(caminho, params, minha) {
    var no = porCaminho.get(caminho);
    if (!no) return naoEncontrado('Esta pasta não existe no acervo publicado.');
    definirTitulo(nomeDaPasta(no));
    var titulo = /^\d{4}$/.test(no.n) && no.pai && no.pai.pai ? rotulo(no.pai) + ' de ' + no.n : rotulo(no);  // Leis ordinárias de 1990
    var partes = [
      trilha(no.pai, rotulo(no)),
      el('div', { class: 'cabeca-pasta' }, el('h1', null, titulo), el('span', { class: 'contador' }, plural(no.t, 'norma', 'normas'))),
      formBusca('busca-topo busca-pasta', '', caminho, 'Buscar em ' + titulo, 'Buscar em ' + titulo)
    ];
    if (no.s) partes.push(blocoSubpastas(no));
    var lista = null;
    if (no.q) {
      lista = el('section', { 'aria-label': 'Normas desta pasta' }, carregando('Carregando as normas…'));
      if (no.s) partes.push(el('h2', null, 'Normas nesta pasta'));
      partes.push(lista);
    }
    trocar(app, partes);
    if (!no.q) return;
    obterJSON(arquivoPasta(caminho)).then(function (dados) {
      if (minha === rota) montarLista(lista, no, dados, params);
    }).catch(function (e) {
      talvezVersaoNova(e);
      if (minha === rota) erro(lista, 'Não foi possível carregar as normas desta pasta.', e, function () { telaPasta(caminho, params, minha); });
    });
  }

  function blocoSubpastas(no) {
    var anos = [], outras = [];
    no.s.forEach(function (f) { (/^\d{4}$/.test(f.n) ? anos : outras).push(f); });
    var blocos = [];
    if (outras.length) {
      outras.sort(function (a, b) { return colacao.compare(rotulo(a), rotulo(b)); });
      blocos.push(el('div', { class: 'subpastas' }, outras.map(function (f) {
        return el('a', { class: 'subpasta', href: '#/p/' + codificar(f.caminho) }, el('span', null, rotulo(f)), el('span', null, numeroBR(f.t)));
      })));
    }
    if (anos.length) {
      anos.sort(function (a, b) { return Number(b.n) - Number(a.n); });
      var porDecada = new Map();
      anos.forEach(function (f) {
        var d = Math.floor(Number(f.n) / 10) * 10;
        if (!porDecada.has(d)) porDecada.set(d, []);
        porDecada.get(d).push(f);
      });
      var grade = [];
      porDecada.forEach(function (lista, d) {
        if (anos.length > 12) grade.push(el('div', { class: 'decada' }, 'Década de ' + d));
        grade.push(el('div', { class: 'anos' }, lista.map(function (f) {
          return el('a', { class: 'ano', href: '#/p/' + codificar(f.caminho), 'aria-label': f.n + ': ' + plural(f.t, 'norma', 'normas') },
            el('b', null, f.n), el('small', null, numeroBR(f.t)));
        })));
      });
      blocos.push(el('div', null, grade));
    }
    return blocos;
  }

  var ORDENS = [
    ['data-desc', 'Mais recentes'], ['data-asc', 'Mais antigas'], ['numero-asc', 'Número crescente'],
    ['numero-desc', 'Número decrescente'], ['titulo', 'Título (A–Z)']
  ];

  function numeroDe(doc) { var m = /\d[\d.]*/.exec(doc[4] || doc[1] || ''); return m ? Number(m[0].replace(/\./g, '')) : Infinity; }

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

  function montarLista(alvo, no, dados, params) {
    var itens = dados.docs.map(function (doc, k) {
      return { doc: doc, k: k, num: numeroDe(doc), busca: null };
    });
    var filtro = el('input', { type: 'search', placeholder: 'Filtrar por número ou palavra', 'aria-label': 'Filtrar a lista', value: params.get('filtro') || '' });
    var ordem = el('select', { 'aria-label': 'Ordem' }, ORDENS.map(function (o) { return el('option', { value: o[0] }, o[1]); }));
    ordem.value = params.get('ordem') || 'data-desc';
    var contador = el('span', { class: 'contador' });
    var ul = el('ul', { class: 'normas' });
    var mais = el('div', { class: 'mais' });
    var visiveis = [], mostrados = 0;

    function aplicar() {
      var palavras = normalizar(filtro.value).split(/[^a-z0-9]+/).filter(Boolean);
      visiveis = itens.filter(function (it) {
        if (!palavras.length) return true;
        if (it.busca === null) it.busca = normalizar(it.doc[1] + ' ' + it.doc[2] + ' ' + it.doc[4] + ' ' + it.doc[0]);
        return palavras.every(function (p) { return it.busca.indexOf(p) >= 0; });
      });
      visiveis.sort(comparador(ordem.value));
      contador.textContent = palavras.length ? numeroBR(visiveis.length) + ' de ' + plural(itens.length, 'norma', 'normas') : plural(itens.length, 'norma', 'normas');
      trocar(ul);
      mostrados = 0;
      mostrar();
    }

    function mostrar() {
      var re = regexFiltro(filtro.value);
      var fim = Math.min(visiveis.length, mostrados + PASSO_LISTA);
      var frag = document.createDocumentFragment();
      for (var k = mostrados; k < fim; k++) frag.appendChild(itemNorma(no.caminho, visiveis[k].doc, dados, re, null));
      ul.appendChild(frag);
      mostrados = fim;
      trocar(mais);
      if (mostrados < visiveis.length) {
        mais.append(el('button', { class: 'botao', type: 'button', onclick: mostrar }, 'Mostrar mais ' + numeroBR(Math.min(PASSO_LISTA, visiveis.length - mostrados))),
          el('span', null, numeroBR(visiveis.length - mostrados) + ' restantes'));
      } else if (!visiveis.length) {
        mais.append(el('span', null, 'Nenhuma norma desta pasta casa com o filtro.'));
      }
    }

    var atraso = 0;
    filtro.addEventListener('input', function () { clearTimeout(atraso); atraso = setTimeout(aplicar, 120); });
    ordem.addEventListener('change', aplicar);
    trocar(alvo, el('div', { class: 'ferramentas' }, el('div', { class: 'filtro' }, filtro), ordem, contador), ul, mais);
    aplicar();
  }

  function regexFiltro(valor) {
    var palavras = normalizar(valor || '').split(/[^a-z0-9]+/).filter(Boolean);
    if (!palavras.length) return null;
    return new RegExp('()(' + palavras.map(function (p) { return /^\d+$/.test(p) ? p.split('').join('\\.?') : p; }).join('|') + ')', 'g');
  }

  function selos(marcas, pendencia) {
    return [
      marcas & SEM_VIGOR ? el('span', { class: 'selo vigor', title: 'A fonte oficial informa que a norma foi revogada ou não está em vigor.' }, 'sem vigor') : null,
      marcas & OCR ? el('span', { class: 'selo ocr', title: 'Texto obtido por OCR de documento escaneado; pode conter erros de reconhecimento.' }, 'OCR') : null,
      marcas & PENDENTE ? el('span', { class: 'selo pendente', title: pendencia || 'Integralidade do texto ainda não validada: pode faltar anexo ou imagem.' }, 'texto incompleto?') : null
    ];
  }

  // item de lista: doc = [arquivo, título, resumo, data, número, índice do tipo, marcas]
  function itemNorma(pasta, doc, dados, re, noDaPasta) {
    var caminho = caminhoDe(pasta, doc[0] + '.md');
    var inicio = doc[6] & INICIO_DO_TEXTO;
    var tipo = dados.tipos[doc[5]];
    return el('li', { class: 'norma' },
      el('a', { class: 'titulo', href: '#/d/' + codificar(caminho) }, realce(doc[1], re)),
      doc[2] ? el('p', { class: 'resumo' + (inicio ? ' inicio' : ''), title: inicio ? 'Sem ementa no cabeçalho: início do texto' : null }, realce(doc[2], re)) : null,
      el('div', { class: 'meta' },
        doc[3] ? el('span', null, dataBR(doc[3])) : null,
        tipo && !doc[1].toLowerCase().startsWith(tipo.toLowerCase()) ? el('span', null, tipo) : null,
        selos(doc[6], dados.pend && dados.pend[dados.docs.indexOf(doc)]),
        noDaPasta ? el('a', { href: '#/p/' + codificar(noDaPasta.caminho) }, nomeDaPasta(noDaPasta)) : null));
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
    urn: 'URN', versao_texto: 'Versão do texto', fonte: 'Fonte oficial', fonte_texto: 'Fonte do texto',
    atualizacao_fonte: 'Atualização na fonte', baixado_em: 'Baixado em', observacao_fonte: 'Observação da fonte',
    anexos_transcritos: 'Anexos transcritos', anexos_nao_transcritos: 'Anexos não transcritos'
  };
  var NAO_MOSTRAR = { titulo: 1, ementa: 1 };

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
    var vazio = { campos: {}, ordem: [], corpo: texto };
    if (texto.slice(0, 3) !== '---') return vazio;
    var re = /\n---[ \t]*\r?(?:\n|$)/g;
    re.lastIndex = 3;
    var m = re.exec(texto);
    if (!m) return vazio;
    var campos = {}, ordem = [];
    texto.slice(3, m.index).split(/\r?\n/).forEach(function (linha) {
      var c = /^([A-Za-z_][\w-]*):[ \t]?(.*)$/.exec(linha);
      if (c) { campos[c[1]] = valorYaml(c[2]); ordem.push(c[1]); }
    });
    return { campos: campos, ordem: ordem, corpo: texto.slice(m.index + m[0].length) };
  }

  function telaDocumento(caminho, params, minha) {
    var corte = caminho.lastIndexOf('/');
    var pasta = corte >= 0 ? caminho.slice(0, corte) : '';
    var arquivo = caminho.slice(corte + 1);
    var no = porCaminho.get(pasta);
    definirTitulo(arquivo.replace(/\.md$/, ''));
    trocar(app, trilha(no, arquivo.replace(/\.md$/, '')), carregando('Carregando o texto…'));
    var pTexto = fetch(urlTexto(caminho)).then(function (r) {
      if (!r.ok) { var e = new Error(r.status === 404 ? 'O arquivo não existe no commit publicado.' : 'HTTP ' + r.status + ' ao ler o texto.'); throw e; }
      return r.text();
    });
    var pPasta = no && no.q ? obterJSON(arquivoPasta(pasta)).catch(function (e) { talvezVersaoNova(e); return null; }) : Promise.resolve(null);
    Promise.all([pTexto, pPasta]).then(function (r) {
      if (minha === rota) montarDocumento(caminho, pasta, arquivo, no, r[0], r[1], params);
    }).catch(function (e) {
      if (minha !== rota) return;
      trocar(app, trilha(no, arquivo.replace(/\.md$/, '')));
      var caixa = el('div');
      app.appendChild(caixa);
      erro(caixa, 'Não foi possível abrir esta norma.', e, function () { telaDocumento(caminho, params, rota); });
    });
  }

  function montarDocumento(caminho, pasta, arquivo, no, texto, dados, params) {
    var lido = lerCabecalho(texto);
    var c = lido.campos;
    var corpo = lido.corpo.replace(/^\s*#\s+[^\n]*\n/, '');  // o título já vai no h1
    var tituloMd = /^\s*#\s+(.+)$/m.exec(lido.corpo);
    var titulo = c.titulo || (tituloMd ? tituloMd[1].replace(/[*_`]/g, '') : arquivo.replace(/\.md$/, ''));
    definirTitulo(titulo);

    var stem = arquivo.replace(/\.md$/, ''), indice = -1, doc = null;
    if (dados) {
      for (var k = 0; k < dados.docs.length; k++) if (dados.docs[k][0] === stem) { indice = k; doc = dados.docs[k]; break; }
    }
    var marcas = doc ? doc[6] : 0;
    var pendencia = dados && dados.pend && indice >= 0 ? dados.pend[indice] : null;
    var revogada = c.revogada === true || c.vigente_fonte === false || (marcas & SEM_VIGOR);
    var ocr = (marcas & OCR) || /OCR/.test(String(c.versao_texto || ''));

    var avisos = [];
    if (revogada) avisos.push(el('div', { class: 'aviso perigo' }, el('strong', null, 'Sem vigor, segundo a fonte. '),
      c.situacao ? 'Situação informada: ' + c.situacao + '. ' : '', 'Confira a vigência na fonte oficial.'));
    if (ocr) avisos.push(el('div', { class: 'aviso info' }, el('strong', null, 'Texto obtido por OCR. '), 'Pode conter erros de reconhecimento: confira o original antes de citar.'));
    if (marcas & PENDENTE) avisos.push(el('div', { class: 'aviso' }, el('strong', null, 'Integralidade pendente. '), pendencia || 'O texto ainda não foi validado como completo: pode faltar um anexo ou uma imagem.'));

    var acoes = el('div', { class: 'acoes' },
      /^https?:\/\//.test(c.fonte || '') ? el('a', { class: 'botao primario', href: c.fonte, target: '_blank', rel: 'noopener noreferrer' }, 'Fonte oficial ↗') : null,
      /^https?:\/\//.test(c.fonte_texto || '') ? el('a', { class: 'botao', href: c.fonte_texto, target: '_blank', rel: 'noopener noreferrer' }, 'Texto na fonte ↗') : null,
      el('a', { class: 'botao', href: urlGithub(caminho), target: '_blank', rel: 'noopener noreferrer' }, 'Ver no GitHub ↗'),
      el('a', { class: 'botao', href: urlTexto(caminho), target: '_blank', rel: 'noopener noreferrer' }, 'Markdown'),
      botaoCopiar());

    var principais = [], tecnicos = [];
    lido.ordem.forEach(function (k) {
      if (NAO_MOSTRAR[k]) return;
      var v = c[k];
      if (v === null || v === '') return;
      var dd = el('dd', null, valorFicha(k, v));
      (CAMPOS[k] ? principais : tecnicos).push(el('dt', null, CAMPOS[k] || k), dd);
    });

    var seloTipo = c.tipo ? el('span', { class: 'selo' }, c.tipo) : null;
    var cabeca = el('header', { class: 'doc-cabeca' },
      el('h1', null, titulo),
      el('div', { class: 'selos' }, seloTipo, c.data ? el('span', { class: 'selo' }, dataBR(String(c.data))) : null, selos(marcas, pendencia)),
      c.ementa ? el('p', { class: 'ementa' }, c.ementa) : null,
      avisos, acoes,
      principais.length ? el('dl', { class: 'ficha' }, principais) : null,
      tecnicos.length ? el('details', { class: 'tecnico' }, el('summary', null, 'Detalhes técnicos do cabeçalho (' + tecnicos.length / 2 + ')'), el('dl', { class: 'ficha' }, tecnicos)) : null);

    var textoEl = el('article', { class: 'texto', lang: 'pt-BR' });
    var irpara = el('form', { class: 'irpara', onsubmit: function (ev) {
      ev.preventDefault();
      var n = irParaArtigo(textoEl, campoArt.value);
      // replaceState não dispara hashchange: a URL passa a levar ao artigo (e o "Copiar link" também) sem refazer a tela
      if (n) history.replaceState(history.state, '', '#/d/' + codificar(caminho) + '?art=' + n);
    } }, el('label', { for: 'ir-art' }, 'Ir para o art.'), null);
    var campoArt = el('input', { id: 'ir-art', inputmode: 'numeric', placeholder: 'ex.: 5', autocomplete: 'off' });
    irpara.appendChild(campoArt);
    irpara.appendChild(el('button', { class: 'botao', type: 'submit' }, 'Ir'));

    var navegacao = null;
    if (dados && indice >= 0) {
      var ant = dados.docs[indice - 1], prox = dados.docs[indice + 1];
      navegacao = el('nav', { class: 'navegacao-doc', 'aria-label': 'Normas vizinhas na pasta' },
        ant ? el('a', { href: '#/d/' + codificar(caminhoDe(pasta, ant[0] + '.md')) }, '← ' + ant[1]) : el('span'),
        prox ? el('a', { href: '#/d/' + codificar(caminhoDe(pasta, prox[0] + '.md')), style: 'text-align:right' }, prox[1] + ' →') : el('span'));
    }

    trocar(app, trilha(no, titulo), cabeca, el('h2', { class: 'visualmente-oculto' }, 'Texto'), textoEl, navegacao);

    function desenhar() {
      trocar(textoEl, carregando('Formatando o texto…'));
      setTimeout(function () {
        try {
          trocar(textoEl, renderizar(corpo, caminho));
        } catch (e) {
          trocar(textoEl, el('pre', null, corpo));
        }
        if (textoEl.querySelector('[id^="art-"]')) textoEl.parentNode.insertBefore(irpara, textoEl);
        if (params.get('art')) irParaArtigo(textoEl, params.get('art'));
      }, 0);
    }
    if (texto.length > TEXTO_GRANDE) {
      trocar(textoEl, el('div', { class: 'aviso info grande' },
        el('span', null, 'Texto grande (' + (texto.length / 1e6).toLocaleString('pt-BR', { maximumFractionDigits: 1 }) + ' MB): formatar pode levar alguns segundos.'),
        el('button', { class: 'botao', type: 'button', onclick: desenhar }, 'Exibir o texto'),
        el('a', { class: 'botao', href: urlTexto(caminho), target: '_blank', rel: 'noopener noreferrer' }, 'Abrir o Markdown')));
    } else {
      desenhar();
    }
  }

  function valorFicha(chave, v) {
    if (v === true) return 'sim';
    if (v === false) return 'não';
    var s = String(v);
    if (/^https?:\/\/\S/.test(s)) return el('a', { href: s, target: '_blank', rel: 'noopener noreferrer' }, s);  // há fontes com espaço na URL
    if (/^\d{4}-\d{2}-\d{2}$/.test(s) && /data|baixado|_em$/.test(chave)) return dataBR(s);
    return s;
  }

  function botaoCopiar() {
    var b = el('button', { class: 'botao', type: 'button' }, 'Copiar link');
    b.addEventListener('click', function () {
      var feito = function () { b.textContent = 'Link copiado'; setTimeout(function () { b.textContent = 'Copiar link'; }, 1800); };
      if (navigator.clipboard) navigator.clipboard.writeText(location.href).then(feito, function () { prompt('Copie o link:', location.href); });
      else prompt('Copie o link:', location.href);
    });
    return b;
  }

  /** Rola até o art. pedido e o destaca; devolve o número normalizado, ou null se não o achou. */
  function irParaArtigo(textoEl, valor) {
    var n = String(valor || '').toLowerCase().replace(/[^0-9a-z]+/g, '-').replace(/^-+|-+$/g, '');
    if (!n) return null;
    var alvo = textoEl.querySelector('#art-' + CSS.escape(n));
    if (!alvo) { alert('Não achei o art. ' + valor + ' neste texto.'); return null; }  // o destaque e a URL ficam no anterior
    textoEl.querySelectorAll('.alvo').forEach(function (e) { e.classList.remove('alvo'); });
    alvo.classList.add('alvo');
    alvo.scrollIntoView({ block: 'start' });
    return n;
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
    modelo.content.querySelectorAll('table').forEach(function (t) {
      var caixa = el('div', { class: 'tabela' });
      t.parentNode.insertBefore(caixa, t);
      caixa.appendChild(t);
    });
    ancorarArtigos(modelo.content);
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
      if (imagem) return urlTexto(alvo);
      return /\.md$/.test(alvo) ? '#/d/' + codificar(alvo) : urlGithub(alvo);
    }
    if (u.protocol === 'https:' || u.protocol === 'http:') return u.href;
    if (!imagem && u.protocol === 'mailto:') return u.href;
    if (imagem && /^data:image\/(png|jpe?g|gif|webp)[;,]/i.test(u.href)) return u.href;
    return null;
  }

  var ARTIGO = /^\s*(?:art(?:igo)?\.?)\s*(\d+)\s*(?:[ºo°]|\.)?\s*(?:[-–]\s*([a-z])\b)?/i;

  function ancorarArtigos(raiz) {
    var usados = new Set();
    raiz.querySelectorAll('p, li, td, h1, h2, h3, h4, h5, h6').forEach(function (e) {
      var m = ARTIGO.exec(e.textContent.slice(0, 40));
      if (!m) return;
      var id = 'art-' + m[1] + (m[2] ? '-' + m[2].toLowerCase() : '');
      if (usados.has(id)) return;
      usados.add(id);
      e.id = id;
    });
  }

  // ---------------------------------------------------------------- busca

  function balde(prefixo) {
    return obterJSON(base + 'b/' + encodeURIComponent(prefixo) + '.json').catch(function (e) {
      if (e.status === 404) return {};
      throw e;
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
    if (typeof v === 'number') return obterJSON(base + 't/' + encodeURIComponent(termo) + '.json').then(somarDeltas);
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
          alvos = variantes(it.termo).filter(function (t) { return t in b; });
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

  // Peso da pasta na ordem por relevância: hierarquia do tipo de norma e, no empate, a esfera.
  var TIPO_ALTO = /^(constituicao$|lei-organica|leis-|emendas-|decretos-lei|medidas-provisorias|plano-diretor|codigo)/;
  var TIPO_MEDIO = /^(decretos$|decretos-legislativos|resolucoes|sumulas|regulamentos)/;
  var ESFERA = { federal: 3, estaduais: 2, municipais: 1 };

  function pesoDaPasta(no) {
    var p = no.caminho ? no.caminho.split('/') : [];
    if (!p.length) return 15;  // a Constituição Federal, na raiz
    if (p[0] === 'jurisprudencia' || p[0] === 'tratados') return 2 * 4 + 3;
    if (!ESFERA[p[0]]) return 1 * 4 + 3;  // reguladores
    var tipo = p[{ federal: 1, estaduais: 2, municipais: 3 }[p[0]]] || '';
    return (TIPO_ALTO.test(tipo) ? 3 : TIPO_MEDIO.test(tipo) ? 2 : 1) * 4 + ESFERA[p[0]];
  }

  // ordem: "relevancia" (pontos, peso da pasta, ano), "recentes" (ano) ou "acervo" (id); no empate,
  // o id maior (a norma mais nova da pasta) vem antes
  function ordenar(r, ordem) {
    if (ordem === 'acervo') return r.ids;
    var ids = r.ids, D = 8388608;  // 2^23, acima do maior id
    var chaves = new Float64Array(ids.length), f = 0;
    for (var k = 0; k < ids.length; k++) {
      while (f + 1 < folhas.length && folhas[f + 1].i <= ids[k]) f++;  // ids crescentes: a pasta só avança
      var chave = folhas[f].ano;
      if (ordem === 'relevancia') chave += (r.pontos[k] * 16 + folhas[f].peso) * 4096;
      chaves[k] = -(chave * D + ids[k]);
    }
    chaves.sort();
    var saida = new Int32Array(ids.length);
    for (k = 0; k < ids.length; k++) saida[k] = (-chaves[k]) % D;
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

  var ATALHOS = {
    cf: ['Constituição Federal', '#/d/constituicao.md'], constituicao: ['Constituição Federal', '#/d/constituicao.md'],
    cdc: ['Código de Defesa do Consumidor (Lei 8.078/1990)', 'lei 8.078/1990'],
    clt: ['Consolidação das Leis do Trabalho (Decreto-Lei 5.452/1943)', 'decreto-lei 5.452/1943'],
    ctn: ['Código Tributário Nacional (Lei 5.172/1966)', 'lei 5.172/1966'],
    cc: ['Código Civil (Lei 10.406/2002)', 'lei 10.406/2002'], cpc: ['Código de Processo Civil (Lei 13.105/2015)', 'lei 13.105/2015'],
    cp: ['Código Penal (Decreto-Lei 2.848/1940)', 'decreto-lei 2.848/1940'],
    cpp: ['Código de Processo Penal (Decreto-Lei 3.689/1941)', 'decreto-lei 3.689/1941'],
    eca: ['Estatuto da Criança e do Adolescente (Lei 8.069/1990)', 'lei 8.069/1990'],
    lgpd: ['Lei Geral de Proteção de Dados (Lei 13.709/2018)', 'lei 13.709/2018'],
    lai: ['Lei de Acesso à Informação (Lei 12.527/2011)', 'lei 12.527/2011'],
    lrf: ['Lei de Responsabilidade Fiscal (LC 101/2000)', 'lei complementar 101/2000'],
    ctb: ['Código de Trânsito Brasileiro (Lei 9.503/1997)', 'lei 9.503/1997']
  };

  var ORDENS_BUSCA = { relevancia: 'Mais relevantes', recentes: 'Mais recentes', acervo: 'Ordem do acervo' };

  function telaBusca(params, minha) {
    var consulta = params.get('q') || '';
    var escopoCaminho = params.get('em') || '';
    var ordem = ORDENS_BUSCA[params.get('ordem')] ? params.get('ordem') : 'relevancia';
    var pagina = Math.max(0, parseInt(params.get('pag') || '0', 10) || 0);
    var escopo = porCaminho.get(escopoCaminho) || arvore;
    document.getElementById('q-topo').value = consulta;
    definirTitulo('Busca: ' + consulta);

    var cabeca = [trilha(null, 'Busca'), el('h1', null, consulta ? 'Resultados para “' + consulta + '”' : 'Busca')];
    var corpo = el('section', { 'aria-label': 'Resultados' }, carregando('Buscando…'));
    trocar(app, cabeca.concat([formBusca('busca-grande', consulta, escopo === arvore ? '' : escopo.caminho, 'Refinar a busca'), corpo]));

    var itens = analisarConsulta(consulta);
    var chaveAtalho = normalizar(consulta).replace(/[^a-z]/g, '');
    var atalho = ATALHOS[chaveAtalho];
    var caixaAtalho = atalho ? el('div', { class: 'aviso info' }, 'Procurando a norma? ',
      el('a', { href: atalho[1][0] === '#' ? atalho[1] : '#/busca?q=' + encodeURIComponent(atalho[1]) }, atalho[0])) : null;
    if (!itens.length) {
      trocar(corpo, caixaAtalho || '', el('div', { class: 'aviso' }, consulta ? 'A consulta só tem palavras comuns demais para buscar (de, a, o, que…). Acrescente um termo mais específico.' : 'Digite um número, um ano ou palavras da ementa.'), dicas());
      return;
    }
    if (estado.busca.versao_termos !== VERSAO_TERMOS) {
      trocar(corpo, el('div', { class: 'aviso perigo' }, 'O índice publicado é de outra versão desta página. Recarregue a página (Ctrl+Shift+R).'));
      return;
    }
    var chave = consulta + '\u0000' + escopo.caminho + '\u0000' + ordem;
    var pronto = ultimaBusca && ultimaBusca.chave === chave ? Promise.resolve(ultimaBusca) :
      buscarIds(itens).then(function (r) {
        var noEscopo = escopo === arvore ? r : recorte(r, escopo);
        ultimaBusca = { chave: chave, itens: itens, total: noEscopo, ordenados: ordenar(noEscopo, ordem) };
        return ultimaBusca;
      });
    pronto.then(function (b) {
      if (minha !== rota) return;
      mostrarResultados(corpo, b, consulta, escopo, ordem, pagina, minha, caixaAtalho);
    }).catch(function (e) {
      talvezVersaoNova(e);
      if (minha === rota) erro(corpo, 'A busca falhou.', e, function () { telaBusca(params, rota); });
    });
  }

  function linkBusca(consulta, escopo, ordem, pagina) {
    return '#/busca?q=' + encodeURIComponent(consulta) + (escopo && escopo !== arvore ? '&em=' + encodeURIComponent(escopo.caminho) : '') +
      (ordem && ordem !== 'relevancia' ? '&ordem=' + ordem : '') + (pagina ? '&pag=' + pagina : '');
  }

  function facetas(b, escopo, consulta, ordem) {
    var lista = [];
    if (escopo.q) {
      var proprios = limiteInferior(b.total.ids, escopo.i + escopo.q) - limiteInferior(b.total.ids, escopo.i);
      if (proprios && escopo !== arvore) lista.push([escopo, proprios, 'nesta pasta']);
      if (proprios && escopo === arvore) lista.push([null, proprios, 'Constituição Federal']);
    }
    (escopo.s || []).forEach(function (f) {
      var n = limiteInferior(b.total.ids, f.i + f.t) - limiteInferior(b.total.ids, f.i);
      if (n) lista.push([f, n, rotulo(f)]);
    });
    if (lista.length < 2) return null;
    var anos = lista.every(function (x) { return x[0] && /^\d{4}$/.test(x[0].n); });
    lista.sort(anos ? function (x, y) { return Number(y[0].n) - Number(x[0].n); } : function (x, y) { return y[1] - x[1]; });
    var visiveis = lista.slice(0, 24);
    return el('div', { class: 'facetas', 'aria-label': 'Refinar por pasta' }, visiveis.map(function (x) {
      var href = x[0] === null ? '#/d/constituicao.md' : linkBusca(consulta, x[0], ordem, 0);
      return el('a', { class: 'faceta', href: href }, x[2], el('span', null, numeroBR(x[1])));
    }), lista.length > visiveis.length ? el('span', { class: 'suave' }, '+' + (lista.length - visiveis.length) + ' pastas') : null);
  }

  function mostrarResultados(alvo, b, consulta, escopo, ordem, pagina, minha, caixaAtalho) {
    var total = b.ordenados.length;
    var semTermo = b.itens.filter(function (it) { return !it.encontrados || !it.encontrados.length; });
    var re = regexDestaque(b.itens);
    var seletor = el('select', { 'aria-label': 'Ordem dos resultados', onchange: function () { location.hash = linkBusca(consulta, escopo, seletor.value, 0); } },
      Object.keys(ORDENS_BUSCA).map(function (k) { return el('option', { value: k }, ORDENS_BUSCA[k]); }));
    seletor.value = ordem;
    var resumo = el('div', { class: 'resumo-busca' },
      el('strong', null, total ? plural(total, 'norma', 'normas') : 'Nenhuma norma'),
      escopo !== arvore ? el('span', { class: 'escopo' }, 'em ' + nomeDaPasta(escopo),
        el('a', { href: linkBusca(consulta, arvore, ordem, 0), title: 'Buscar no acervo inteiro', 'aria-label': 'Buscar no acervo inteiro' }, '×')) : null,
      total > 1 ? seletor : null);
    var partes = [caixaAtalho, resumo];
    if (semTermo.length) {
      partes.push(el('div', { class: 'aviso' }, 'Nenhuma norma tem ' + (semTermo.length > 1 ? 'os termos ' : 'o termo ') +
        semTermo.map(function (it) { return '“' + it.termo + (it.prefixo ? '*' : '') + '”'; }).join(', ') +
        ' no título ou na ementa.'));
    }
    b.itens.forEach(function (it) {
      if (it.truncado) partes.push(el('div', { class: 'aviso info' }, '“' + it.termo + '*” casa com muitas palavras: a busca usou as ' + MAX_EXPANSAO + ' mais frequentes. Use um prefixo mais longo.'));
    });
    if (!total) {
      partes.push(dicas());
      trocar(alvo, partes.filter(Boolean));
      return;
    }
    partes.push(facetas(b, escopo, consulta, ordem));
    var ul = el('ul', { class: 'normas' }, carregando('Carregando os resultados…'));
    var nav = el('div', { class: 'mais' });
    partes.push(ul, nav);
    trocar(alvo, partes.filter(Boolean));

    var ini = Math.min(pagina * POR_PAGINA, Math.max(0, total - 1));
    var ids = Array.prototype.slice.call(b.ordenados.subarray(ini, ini + POR_PAGINA));
    var pastas = new Map();
    ids.forEach(function (id) { var f = folhaDe(id); if (f && !pastas.has(f.caminho)) pastas.set(f.caminho, f); });
    var pedidos = Array.from(pastas.values()).map(function (f) {
      return obterJSON(arquivoPasta(f.caminho)).then(function (d) { return [f.caminho, d]; });
    });
    Promise.all(pedidos).then(function (r) {
      if (minha !== rota) return;
      var dados = new Map(r);
      trocar(ul);
      ids.forEach(function (id) {
        var f = folhaDe(id), d = f && dados.get(f.caminho);
        var doc = d && d.docs[id - f.i];
        if (doc) ul.appendChild(itemNorma(f.caminho, doc, d, re, f));
      });
      var paginas = Math.ceil(total / POR_PAGINA);
      trocar(nav, 
        pagina > 0 ? el('a', { class: 'botao', href: linkBusca(consulta, escopo, ordem, pagina - 1) }, '← Anteriores') : null,
        el('span', null, 'Página ' + numeroBR(pagina + 1) + ' de ' + numeroBR(paginas)),
        pagina + 1 < paginas ? el('a', { class: 'botao', href: linkBusca(consulta, escopo, ordem, pagina + 1) }, 'Próximos →') : null);
    }).catch(function (e) {
      talvezVersaoNova(e);
      if (minha === rota) erro(ul, 'Não foi possível carregar os resultados.', e);
    });
  }

  function dicas() {
    return el('div', { class: 'dicas' },
      el('p', null, 'A busca procura no título e na ementa (ou, sem ementa, no começo do texto). Todas as palavras precisam aparecer; acentos e maiúsculas não contam, e o plural mais comum também casa.'),
      el('p', null, 'Exemplos: ', el('code', null, 'Lei 8.078/1990'), ', ', el('code', null, 'decreto 4599 1975'), ', ',
        el('code', null, 'licit*'), ' (começo de palavra), ', el('code', null, 'ICMS substituição tributária'), '.'));
  }

  // ---------------------------------------------------------------- rotas

  function naoEncontrado(mensagem) {
    definirTitulo('Não encontrado');
    trocar(app, trilha(null, 'Não encontrado'), el('h1', null, 'Não encontrado'),
      el('p', null, mensagem || 'Este endereço não corresponde a nada no acervo.'), el('p', null, el('a', { href: '#/' }, 'Voltar ao início')));
  }

  function rotear() {
    var h = location.hash.replace(/^#/, '') || '/';
    var q = '', i = h.indexOf('?');
    if (i >= 0) { q = h.slice(i + 1); h = h.slice(0, i); }
    var params = new URLSearchParams(q);
    var minha = ++rota;
    document.body.classList.toggle('inicio', h === '/' || h === '');
    if (h !== '/busca') document.getElementById('q-topo').value = '';
    if (h === '/' || h === '') telaInicio();
    else if (h.indexOf('/p/') === 0) telaPasta(decodificar(h.slice(3)).replace(/\/+$/, ''), params, minha);
    else if (h.indexOf('/d/') === 0) telaDocumento(decodificar(h.slice(3)), params, minha);
    else if (h === '/busca') telaBusca(params, minha);
    else naoEncontrado();
    if (!params.get('art')) window.scrollTo(0, 0);
  }

  function rodape() {
    var p = document.getElementById('rodape-acervo');
    var commit = estado.commit.slice(0, 7);
    trocar(p, 'Acervo de ' + dataBR(estado.data_commit.slice(0, 10)) + ' (commit ',
      el('a', { href: 'https://github.com/' + estado.repo + '/commit/' + estado.commit }, commit),
      '), ' + plural(estado.total, 'norma', 'normas') + '. O catálogo é refeito a cada atualização do repositório. Código e dados: ',
      el('a', { href: 'https://github.com/' + estado.repo }, 'github.com/' + estado.repo), '.');
  }

  function iniciar() {
    if (location.protocol === 'file:') {
      trocar(app, el('div', { class: 'aviso' },
        el('p', null, el('strong', null, 'Abra esta página por um servidor HTTP.'), ' Aberta direto do disco (file://), o navegador bloqueia a leitura do catálogo.'),
        el('p', null, 'Na pasta do site: ', el('code', null, 'python3 -m http.server 8000'), ' e abra ', el('code', null, 'http://localhost:8000/'), '.')));
      return;
    }
    trocar(app, carregando('Carregando o acervo…'));
    obterJSON('dados/atual.json', true).then(function (atual) {
      base = 'dados/' + atual.versao + '/';
      return Promise.all([obterJSON(base + 'estado.json'), obterJSON(base + 'arvore.json')]);
    }).then(function (r) {
      estado = r[0];
      arvore = r[1];
      stop = new Set(estado.busca.stop);
      indexarArvore();
      rodape();
      window.addEventListener('hashchange', rotear);
      rotear();
    }).catch(function (e) {
      erro(app, 'Não foi possível carregar o catálogo do acervo.', e, iniciar);
    });
  }

  document.getElementById('busca-topo').addEventListener('submit', function (ev) {
    ev.preventDefault();
    irParaBusca(document.getElementById('q-topo').value, '');
  });
  document.addEventListener('keydown', function (ev) {
    if (ev.key !== '/' || ev.ctrlKey || ev.metaKey || ev.altKey) return;
    var t = ev.target;
    if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
    var campo = document.querySelector('.busca-grande input') || document.getElementById('q-topo');
    ev.preventDefault();
    campo.focus();
  });

  iniciar();
})();
