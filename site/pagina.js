/* O pouco de JavaScript das páginas estáticas (scripts/paginas_site.py). Sem ele, a página continua inteira: texto, links, sumário e busca. */
(function () {
  'use strict';

  // O tema entra antes de a página ser desenhada: o que a pessoa escolheu (localStorage, a mesma chave do app.js) ou o do sistema.
  function temaDoSistema() { return window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches ? 'escuro' : 'claro'; }

  function aplicarTema(tema) {
    var cor = document.querySelector('meta[name="theme-color"]');
    document.documentElement.setAttribute('data-tema', tema);
    if (cor) cor.setAttribute('content', tema === 'escuro' ? '#0b1512' : '#0b5d45');
    return tema;
  }

  function ligarTema(botao) {
    function rotular(tema) { botao.setAttribute('aria-label', tema === 'escuro' ? 'Mudar para o tema claro' : 'Mudar para o tema escuro'); }
    rotular(document.documentElement.getAttribute('data-tema'));
    botao.hidden = false;
    botao.addEventListener('click', function () {
      var novo = document.documentElement.getAttribute('data-tema') === 'escuro' ? 'claro' : 'escuro';
      try {
        if (novo === temaDoSistema()) localStorage.removeItem('leis:tema');  // igual ao do sistema: volta a segui-lo
        else localStorage.setItem('leis:tema', JSON.stringify(novo));
      } catch (e) { /* sem armazenamento: vale só nesta página */ }
      rotular(aplicarTema(novo));
    });
  }

  var guardado = null;
  try { guardado = JSON.parse(localStorage.getItem('leis:tema')); } catch (e) { /* sem armazenamento */ }
  aplicarTema(guardado === 'claro' || guardado === 'escuro' ? guardado : temaDoSistema());

  // Endereço sem página: o caminho de uma norma, ou de uma pasta, do acervo abre no leitor.
  function abrirNoLeitor(base) {
    var caminho = location.pathname;
    if (caminho.indexOf(base) !== 0) return;
    caminho = caminho.slice(base.length).replace(/(?:\.html|\.md|\/)+$/, '');
    if (!/^(?:federal|estaduais|municipais|reguladores|jurisprudencia|tratados)(?:\/[\w.%-]+)*$/.test(caminho)) return;
    var ehPasta = /\/$/.test(location.pathname) || caminho.split('/').length < 4 || /\/\d{4}$/.test(caminho);
    var artigo = /^#art-(.+)$/.exec(location.hash);
    location.replace(base + '#/' + (ehPasta ? 'p/' + caminho : 'd/' + caminho + '.md' + (artigo ? '?art=' + artigo[1] : '')));
  }

  function copiar(texto) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(texto);
    return new Promise(function (sim, nao) {  // página fora de HTTPS, navegador antigo
      var campo = document.createElement('textarea');
      campo.value = texto;
      campo.style.cssText = 'position:fixed;opacity:0';
      document.body.appendChild(campo);
      campo.select();
      var deu = document.execCommand('copy');
      campo.remove();
      if (deu) sim(); else nao();
    });
  }

  // Chama `fazer` quando o elemento já chegou inteiro e a página ainda não foi desenhada: num texto longo, esperar o fim do HTML
  // empurraria para baixo o que a pessoa já está lendo.
  function aoChegar(seletor, fazer) {
    var feito = false;
    function fechado(e) { while (e && !e.nextSibling) e = e.parentNode; return !!e; }  // já veio algo depois dele
    function ver() {
      var e = !feito && document.querySelector(seletor);
      if (!e || (document.readyState === 'loading' && !fechado(e))) return;
      feito = true;
      vigia.disconnect();
      fazer(e);
    }
    var vigia = new MutationObserver(ver);
    vigia.observe(document.documentElement, { childList: true, subtree: true });
    document.addEventListener('DOMContentLoaded', function () { ver(); vigia.disconnect(); });
  }

  // ---- a página de uma norma

  var MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'];
  var MESES_ABREVIADOS = ['jan.', 'fev.', 'mar.', 'abr.', 'maio', 'jun.', 'jul.', 'ago.', 'set.', 'out.', 'nov.', 'dez.'];

  function texto(seletor) { var e = document.querySelector(seletor); return e ? e.textContent.trim() : ''; }

  function raiz() { return document.querySelector('.marca').href; }

  // o endereço para passar adiante: o canônico, com o artigo que está marcado
  function endereco(semArtigo) {
    var canonico = document.querySelector('link[rel="canonical"]');
    return (canonico ? canonico.href : location.href.split('#')[0]) + (!semArtigo && /^#(?:art|sec)-/.test(location.hash) ? location.hash : '');
  }

  function caminhoNoAcervo() {
    var md = document.querySelector('link[rel="alternate"][type="text/markdown"]');
    return md ? decodeURIComponent(md.href.split('/main/')[1] || '') : '';
  }

  function dadosDaLei() {
    try { return JSON.parse(document.querySelector('script[type="application/ld+json"]').textContent)['@graph'][0]; } catch (e) { return {}; }
  }

  // o título do acervo; num código, que tem o apelido no alto, ele vem na linha de baixo
  function tituloDaNorma() { return texto('h1 small') || texto('h1'); }

  function daFicha(campo) {
    var dt = Array.prototype.find.call(document.querySelectorAll('.ficha dt'), function (e) { return e.textContent === campo; });
    return dt ? dt.nextElementSibling.textContent.trim() : '';
  }

  // a referência no modelo da ABNT NBR 6023: a mesma de referencia(), em app.js
  function referencia() {
    var caminho = caminhoNoAcervo(), area = caminho.split('/')[0], lugar = (dadosDaLei().legislationJurisdiction || {}).name || '', hoje = new Date();
    var autor = 'BRASIL', titulo = tituloDaNorma(), fonte = document.querySelector('.acoes > a.primario');
    if (caminho === 'constituicao.md') { autor = 'BRASIL. [Constituição (1988)]'; titulo = 'Constituição da República Federativa do Brasil de 1988'; }
    else if (area === 'estaduais') autor = lugar.toUpperCase() + (/^(?:São Paulo|Rio de Janeiro)$/.test(lugar) ? ' (Estado)' : '');
    else if (area === 'municipais') autor = lugar.toUpperCase();
    titulo = titulo.replace(/,?\s+de\s+(\d{1,2})\/(\d{1,2})\/(\d{4})\s*$/i, function (tudo, d, m, a) {
      var mes = MESES[Number(m) - 1];
      return mes ? ', de ' + (Number(d) === 1 ? '1º' : Number(d)) + ' de ' + mes + ' de ' + a : tudo;
    });
    return [autor, titulo, texto('.ementa'), daFicha('Publicação'), 'Disponível em: ' + (fonte ? fonte.href : endereco(true)),
      'Acesso em: ' + hoje.getDate() + ' ' + MESES_ABREVIADOS[hoje.getMonth()] + ' ' + hoje.getFullYear()]
      .filter(Boolean).map(function (x) { return x.replace(/[.\s]+$/, ''); }).join('. ') + '.';
  }

  // a busca das normas que citam esta: a mesma de buscaDeCitacoes(), em app.js
  function buscaDeCitacoes() {
    var p = caminhoNoAcervo().split('/'), nivel = { federal: 0, estaduais: 2, municipais: 3 }[p[0]], lei = dadosDaLei();
    var m = / nº ([\d.]+)\/(\d{4})/.exec(lei.name || '');
    if (nivel === undefined || !m) return null;
    if (!nivel) return '#/busca?q=' + encodeURIComponent(m[1] + '/' + m[2]);
    var ato = (lei.legislationType || '').toLowerCase().split(/[^a-zà-ú]/)[0];
    return '#/busca?q=' + encodeURIComponent(ato + ' ' + m[1] + (m[1].length < 4 ? '/' + m[2] : '')) + '&em=' + encodeURIComponent(p.slice(0, nivel).join('/'));
  }

  // copia e diz, no próprio botão, que copiou
  function copiarPeloBotao(b, texto, feito) {
    var rotulo = b.lastChild.textContent;
    if (b.volta) return;  // ainda diz o que fez da última vez
    copiar(texto).then(function () { return feito; }, function () { return 'Não deu para copiar'; }).then(function (aviso) {
      b.lastChild.textContent = aviso;
      b.volta = setTimeout(function () { b.lastChild.textContent = rotulo; b.volta = 0; }, 2500);
    });
  }

  var procura = null;

  // o que procura no texto só é carregado quando alguém procura
  function procurar(gatilho) {
    if (procura) { procura.abrir(gatilho); return; }
    var script = document.createElement('script');
    script.src = raiz() + 'procurar.js';
    script.onload = function () {
      procura = procura || window.procurarNoTexto({ texto: document.querySelector('.texto'), irAoArtigo: function (id) {
        if (location.hash === '#art-' + id) document.getElementById('art-' + id).scrollIntoView(); else location.hash = 'art-' + id;
      } });
      procura.abrir(gatilho);
    };
    document.head.appendChild(script);
  }

  function rotular(elemento, desenho, rotulo) {
    var icones = document.querySelector('.marca-icone use').getAttribute('href').split('#')[0];
    elemento.innerHTML = '<svg class="icone" aria-hidden="true" focusable="false"><use href="' + icones + '#' + desenho + '"/></svg>';
    elemento.append(rotulo);
    return elemento;
  }

  // Os botões da norma. Em tela estreita ficam os quatro mais usados, e os outros abrem por "Mais opções".
  function montarAcoes(bloco) {
    function botao(desenho, rotulo, fazer, menosUsado) {
      var b = rotular(document.createElement('button'), desenho, rotulo);
      b.type = 'button';
      b.className = 'botao' + (menosUsado ? ' menos-usado' : '');
      b.addEventListener('click', function () { fazer(b); });
      bloco.append(b);
      return b;
    }
    function deCopiar(desenho, rotulo, feito, oQue, menosUsado) {
      botao(desenho, rotulo, function (b) { copiarPeloBotao(b, oQue(), feito); }, menosUsado).setAttribute('aria-live', 'polite');
    }
    if (bloco.hasAttribute('data-longo')) botao('lupa', 'Procurar no texto', procurar);
    if (navigator.share) {
      botao('compartilhar', 'Compartilhar', function () {
        navigator.share({ title: document.title, url: endereco() }).catch(function () { /* a pessoa desistiu */ });
      });
    }
    deCopiar('link', 'Copiar link', 'Link copiado', endereco, !!navigator.share);
    deCopiar('citar', 'Copiar referência', 'Referência copiada', referencia, true);
    var citam = buscaDeCitacoes();
    if (citam) {
      var a = rotular(document.createElement('a'), 'ramo', 'Buscar quem cita');
      a.className = 'botao menos-usado';
      a.href = raiz() + citam;
      bloco.append(a);
    }
    botao('imprimir', 'Imprimir', function () { window.print(); }, true);
    botao('mais', 'Mais opções', function (b) { b.lastChild.textContent = bloco.classList.toggle('todas') ? 'Menos opções' : 'Mais opções'; }).classList.add('mais-opcoes');
  }

  // o nome da norma, e a procura, à mão quando o título sai da tela
  function ligarFaixa(faixa, titulo) {
    if (document.querySelector('.acoes[data-longo]')) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = 'Procurar';
      b.setAttribute('aria-label', 'Procurar no texto');
      b.addEventListener('click', function () { procurar(b); });
      faixa.firstElementChild.append(b);
    }
    new IntersectionObserver(function (v) { faixa.classList.toggle('visivel', !v[0].isIntersecting && v[0].boundingClientRect.top < 0); }).observe(titulo);
  }

  // As normas vistas há pouco, que a capa mostra e que não saem deste navegador: a mesma lista de registrarRecente(), em app.js.
  function registrarRecente(caminho) {
    var ementa = texto('.ementa'), titulo = document.querySelector('h1').firstChild.textContent.trim();
    try {
      var lista = JSON.parse(localStorage.getItem('leis:recentes'));
      lista = (Array.isArray(lista) ? lista : []).filter(function (r) { return r && r.c !== caminho; });
      lista.unshift({ c: caminho, t: titulo, e: ementa.length > 140 ? ementa.slice(0, 139).trim() + '…' : ementa, p: 1 });
      localStorage.setItem('leis:recentes', JSON.stringify(lista.slice(0, 8)));
    } catch (e) { /* sem armazenamento: segue sem lembrar */ }
  }

  function abrirRelacoes() {
    var bloco = location.hash === '#relacoes' && document.getElementById('relacoes');
    if (bloco) { bloco.open = true; bloco.scrollIntoView(); }
  }

  // compartilha pelo sistema ou, onde não há isso, copia o link; nasci.js também usa. oQue = {titulo, texto, url}
  function botaoDePassar(oQue) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'botao';
    rotular(b, navigator.share ? 'compartilhar' : 'link', navigator.share ? 'Compartilhar' : 'Copiar link');
    if (!navigator.share) b.setAttribute('aria-live', 'polite');
    b.addEventListener('click', function () {
      if (navigator.share) navigator.share({ title: oQue.titulo, text: oQue.texto, url: oQue.url }).catch(function () { /* a pessoa desistiu */ });
      else copiarPeloBotao(b, oQue.url, 'Link copiado');
    });
    return b;
  }
  window.botaoDePassar = botaoDePassar;

  // Em /direitos, cada pergunta se passa adiante pelo endereço curto dela, que tem prévia própria (Site.encaminhar, em paginas_site.py).
  function ligarPergunta(pergunta) {
    var texto = pergunta.querySelector('h3').textContent, b = botaoDePassar({ titulo: texto, texto: texto, url: raiz() + pergunta.id });
    b.classList.add('fantasma');
    if (navigator.share) b.setAttribute('aria-label', 'Compartilhar: ' + texto);
    pergunta.querySelector('.direito-fonte').append(b);
  }

  aoChegar('#alternar-tema', ligarTema);
  aoChegar('.doc-cabeca > .acoes', montarAcoes);

  window.addEventListener('beforeprint', function () {
    var doc = document.querySelector('.doc'), fonte = document.querySelector('.acoes > a.primario'), linha = document.querySelector('.so-impressao'), hoje = new Date();
    if (!doc) return;
    if (!linha) { linha = document.createElement('p'); linha.className = 'so-impressao'; doc.append(linha); }
    linha.textContent = 'Texto informativo, que não substitui a publicação oficial' + (fonte ? ' (' + fonte.href + ')' : '') + '. Impresso de ' + endereco(true) +
      ' em ' + hoje.toLocaleDateString('pt-BR', { day: '2-digit', month: '2-digit', year: 'numeric' }) + '.';
  });

  document.addEventListener('DOMContentLoaded', function () {
    var erro = document.getElementById('erro-404');
    if (erro) abrirNoLeitor(erro.getAttribute('data-raiz'));

    var indice = document.querySelector('.indice');
    if (indice && matchMedia('(min-width: 1024px)').matches) indice.open = true;  // em tela larga, o sumário fica ao lado do texto

    // a tabela larga rola dentro da própria caixa: o teclado precisa chegar a ela
    document.querySelectorAll('.tabela').forEach(function (caixa, k) {
      if (caixa.scrollWidth <= caixa.clientWidth) return;
      caixa.setAttribute('tabindex', '0');
      caixa.setAttribute('role', 'region');
      caixa.setAttribute('aria-label', 'Tabela ' + (k + 1) + ', com rolagem lateral');
    });

    var faixa = document.querySelector('.norma-atual');
    if (faixa) {
      ligarFaixa(faixa, document.querySelector('h1'));
      registrarRecente(caminhoNoAcervo());
    }

    document.querySelectorAll('.direito').forEach(ligarPergunta);

    abrirRelacoes();
    window.addEventListener('hashchange', abrirRelacoes);
  });
})();
