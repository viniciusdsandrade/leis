/* Procurar uma palavra, ou um artigo, dentro da norma aberta. A página da norma (pagina.js) e o leitor (app.js) carregam este arquivo quando
   alguém usa a procura pela primeira vez. */
(function () {
  'use strict';

  var BLOCO = 'p, li, td, th, h1, h2, h3, h4, h5, h6, pre, dt, dd, caption, blockquote, div, article';
  var COMUNS = /^(?:a|ao|aos|as|com|da|das|de|do|dos|e|em|na|nas|no|nos|o|os|ou|para|pel[ao]s?|por|que|se|sem|uma?)$/;  // só atrapalham as outras
  var MAX_MARCAS = 3000;  // trechos realçados de uma vez
  var ICONES = { anterior: 'm6 15 6-6 6 6', proximo: 'm6 9 6 6 6-6', fechar: 'M6 6l12 12M18 6 6 18' };

  function normal(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }

  // As formas em que a palavra vale. No singular ela é um começo: "troca" acha "trocado". No plural, só ela e o singular. A de até três
  // letras precisa estar inteira, e o número também, com ou sem o ponto de milhar.
  function formas(p) {
    var fim = '(?![a-z0-9])', m;
    if (/^\d+$/.test(p)) return p.split('').join('\\.?') + '(?![0-9])';
    if ((m = /^(..+)[ao]es$/.exec(p))) return m[1] + '(?:aos?|[ao]es)' + fim;
    if (p.length > 4 && (m = /^(.+[aeou])is$/.exec(p))) return m[1] + '(?:l|is)' + fim;
    if ((m = /^(..+[rsz])es$/.exec(p))) return m[1] + '(?:es?)?' + fim;
    if (p.length > 3 && (m = /^(.+[aeiou])s$/.exec(p))) return m[1] + 's?' + fim;
    if ((m = /^(..+)ao$/.exec(p))) return m[1] + '(?:ao[a-z0-9]*|[ao]es' + fim + ')';
    if ((m = /^(..+[aeou])l$/.exec(p))) return m[1] + '(?:l[a-z0-9]*|is' + fim + ')';
    return p + (p.length < 4 ? '(?:es|s)?' + fim : '[a-z0-9]*');
  }

  function regexes(consulta) {
    var palavras = normal(consulta).replace(/(\d)\.(?=\d{3})/g, '$1').split(/[^a-z0-9]+/).filter(Boolean);
    var uteis = palavras.filter(function (p) { return !COMUNS.test(p) && (p.length > 1 || /\d/.test(p)); });
    return (uteis.length ? uteis : palavras).map(function (p) { return new RegExp('(^|[^a-z0-9])(' + formas(p) + ')', 'g'); });
  }

  // "49", "art. 5º-A", "1.040", "97 do ADCT" -> o id do artigo no texto. A mesma regra de idDoArtigo(), em app.js.
  function idDoArtigo(valor) {
    var v = valor.toLowerCase(), ato = /\badct\b/.test(v) ? 'adct-' : '';
    v = v.replace(/[\s,-]*(?:d[oe]\s+)?\badct\b[\s,-]*/, '').replace(/^\s*art(?:igo)?\.?\s*/, '').trim();
    var m = /^(\d{1,3}(?:\.\d{3})+|\d+)\s*(?:[º°]|o\b)?\.?\s*(?:[-–]?\s*([a-z]))?$/.exec(v);
    return m ? ato + Number(m[1].replace(/\./g, '')) + (m[2] ? '-' + m[2] : '') : null;
  }

  function botao(desenho, rotulo, fazer) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'icone-botao';
    b.setAttribute('aria-label', rotulo);
    b.innerHTML = '<svg class="icone" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="' + ICONES[desenho] + '"/></svg>';
    b.addEventListener('click', fazer);
    return b;
  }

  // op.texto é o elemento com o texto da norma; op.irAoArtigo(id) põe o artigo no endereço da página; op.escondidos() devolve o seletor do
  // que está no texto e não aparece. Devolve {abrir(quemAbriu), encerrar()}.
  window.procurarNoTexto = function (op) {
    var blocos = null, achados = [], atual = -1, origem = 0, feita = null, tempo = 0, quemAbriu = null, marcado = null;
    var temRealce = !!(window.CSS && CSS.highlights && window.Highlight);

    var campo = document.createElement('input');
    campo.type = 'search';
    campo.placeholder = 'Palavra ou nº do artigo';
    campo.setAttribute('aria-label', 'Palavra ou número do artigo');
    campo.setAttribute('enterkeyhint', 'search');
    campo.autocomplete = 'off';
    campo.spellcheck = false;
    var conta = document.createElement('span');
    conta.className = 'procurar-conta';
    conta.setAttribute('role', 'status');
    var barra = document.createElement('form'), linha = document.createElement('div');
    barra.className = 'procurar';
    barra.setAttribute('role', 'search');
    barra.setAttribute('aria-label', 'Procurar no texto desta norma');
    barra.hidden = true;
    linha.className = 'env';
    linha.append(campo, conta, botao('anterior', 'Trecho anterior', function () { andar(-1); }), botao('proximo', 'Próximo trecho', function () { andar(1); }),
      botao('fechar', 'Fechar a procura', fechar));
    barra.append(linha);
    document.body.append(barra);

    // O texto em blocos, cada um com os seus pedaços: o parágrafo, o item, a célula. null é uma quebra de linha.
    function lerBlocos() {
      var porElemento = new Map(), fora = op.escondidos ? op.escondidos() : '', no;
      var passo = document.createTreeWalker(op.texto, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
      while ((no = passo.nextNode())) {
        if (no.nodeType === 1 && no.localName !== 'br') continue;
        var pai = no.parentElement, el = pai.closest(BLOCO);
        if (fora && pai.closest(fora)) continue;
        if (!porElemento.has(el)) porElemento.set(el, []);
        porElemento.get(el).push(no.nodeType === 3 ? no : null);
      }
      blocos = [];
      porElemento.forEach(function (pedacos, el) {
        blocos.push({ el: el, pedacos: pedacos, k: blocos.length, texto: normal(pedacos.map(function (p) { return p ? p.data : ' '; }).join('')) });
      });
    }

    // os trechos do bloco que casam, como faixas do documento
    function faixas(bloco, regs) {
      var texto = '', onde = [], saida = [];
      bloco.pedacos.forEach(function (no) {
        if (!no) { texto += ' '; onde.push(null); return; }
        for (var i = 0; i < no.data.length; i++) {
          var c = no.data[i];
          c = c < '\u0080' ? c.toLowerCase() : normal(c);
          for (var k = 0; k < c.length; k++) { texto += c[k]; onde.push([no, i]); }
        }
      });
      regs.forEach(function (re) {
        var m;
        re.lastIndex = 0;
        while ((m = re.exec(texto))) {
          var de = onde[m.index + m[1].length], ate = onde[m.index + m[0].length - 1], f = document.createRange();
          if (!de || !ate) continue;
          f.setStart(de[0], de[1]);
          f.setEnd(ate[0], ate[1] + 1);
          saida.push(f);
        }
      });
      return saida.sort(function (a, b) { return a.compareBoundaryPoints(Range.START_TO_START, b); });
    }

    function limpar() {
      if (temRealce) { CSS.highlights.delete('achado'); CSS.highlights.delete('achado-atual'); }
      if (marcado) marcado.classList.remove('alvo');
      marcado = null;
    }

    function base() { return barra.getBoundingClientRect().bottom; }

    // O trecho fica no terço de cima da janela, que o teclado do celular não cobre. Num texto longo os parágrafos fora da tela só têm a
    // altura estimada, e a real chega nos quadros seguintes: confere até assentar. No Safari, a palavra dentro de um deles mede zero
    // enquanto ele não é desenhado, e aí vale o próprio parágrafo.
    function levar(trecho, bloco) {
      var vezes = 8;
      (function ajustar() {
        if (barra.hidden) return;
        var caixa = trecho.getBoundingClientRect();
        if (!caixa.height) caixa = bloco.getBoundingClientRect();
        var desvio = caixa.top - Math.max(base() + 16, Math.min(window.innerHeight * 0.3, 260));
        if (Math.abs(desvio) > 1) window.scrollBy(0, desvio);
        if (--vezes > 0) requestAnimationFrame(ajustar);
      })();
    }

    function mostrar() {
      var a = achados[atual];
      if (marcado) marcado.classList.remove('alvo');
      marcado = null;
      if (!a.faixas) a.faixas = faixas(a.bloco, feita.regs);
      if (temRealce && a.faixas.length) CSS.highlights.set('achado-atual', new Highlight(...a.faixas));
      else { marcado = a.bloco.el; marcado.classList.add('alvo'); }
      conta.textContent = (atual + 1).toLocaleString('pt-BR') + ' de ' + achados.length.toLocaleString('pt-BR');
      levar(a.faixas[0] || a.bloco.el, a.bloco.el);
    }

    // digitando, a consulta curta que ainda não achou nada não é um "Nada"
    function procurar(digitando) {
      var consulta = campo.value.trim();
      clearTimeout(tempo);
      if (feita && feita.consulta === consulta && !(feita.muda && !digitando)) return false;
      if (!blocos) lerBlocos();
      limpar();
      achados = [];
      atual = -1;
      feita = { consulta: consulta, regs: [], muda: false, artigo: null };
      conta.textContent = '';
      if (!consulta) return true;
      var id = idDoArtigo(consulta), artigo = id && op.texto.querySelector('#art-' + CSS.escape(id));
      if (artigo) {
        feita.artigo = id;
        conta.textContent = 'Art. ' + id.replace(/^adct-/, '').toUpperCase();
        marcado = artigo;
        artigo.classList.add('alvo');
        levar(artigo, artigo);
        return true;
      }
      feita.regs = regexes(consulta);
      if (feita.regs.length) {
        achados = blocos.filter(function (b) { return feita.regs.every(function (re) { re.lastIndex = 0; return re.test(b.texto); }); })
          .map(function (b) { return { bloco: b, faixas: null }; });
      }
      if (!achados.length) {
        feita.muda = digitando && consulta.length < 4;
        conta.textContent = feita.muda ? '' : 'Nada';
        return true;
      }
      if (temRealce) {
        var todas = [];
        for (var k = 0; k < achados.length && todas.length < MAX_MARCAS; k++) Array.prototype.push.apply(todas, achados[k].faixas = faixas(achados[k].bloco, feita.regs));
        CSS.highlights.set('achado', new Highlight(...todas));
      }
      atual = Math.max(0, achados.findIndex(function (a) { return a.bloco.k >= origem; }));
      mostrar();
      return true;
    }

    function andar(passo) {
      if (procurar(false) && !feita.artigo) return;  // consulta nova: a primeira ocorrência já está na tela
      if (feita.artigo) { irAoArtigo(true); return; }
      if (!achados.length) return;
      atual = (atual + passo + achados.length) % achados.length;
      origem = achados[atual].bloco.k;
      mostrar();
    }

    // o salto para a âncora tira o foco do campo: quem está no teclado segue nele
    function irAoArtigo(comFoco) {
      op.irAoArtigo(feita.artigo);
      if (comFoco) campo.focus({ preventScroll: true });
    }

    // o bloco que está no alto da janela: a procura começa dele
    function ondeEstou() {
      var lo = 0, hi = blocos.length - 1, limite = base();
      while (lo < hi) {
        var meio = (lo + hi) >> 1;
        if (blocos[meio].el.getBoundingClientRect().bottom <= limite) lo = meio + 1; else hi = meio;
      }
      return lo;
    }

    function abrir(gatilho) {
      quemAbriu = gatilho || null;
      barra.hidden = false;
      document.documentElement.classList.add('procurando');
      campo.focus({ preventScroll: true });
      campo.select();
      blocos = null;  // o que está escondido pode ter mudado
      lerBlocos();
      origem = blocos.length ? ondeEstou() : 0;
      feita = null;
      if (campo.value.trim()) conta.textContent = '';
    }

    function fechar() {
      var volta = achados[atual] ? achados[atual].bloco.el : feita && feita.artigo ? marcado : null;
      clearTimeout(tempo);
      limpar();
      achados = [];
      atual = -1;
      feita = null;
      barra.hidden = true;
      document.documentElement.classList.remove('procurando');
      if (volta) { volta.setAttribute('tabindex', '-1'); volta.focus({ preventScroll: true }); }  // a leitura segue do trecho achado
      else if (quemAbriu && quemAbriu.isConnected) quemAbriu.focus({ preventScroll: true });
    }

    campo.addEventListener('input', function () {
      clearTimeout(tempo);
      tempo = setTimeout(function () { procurar(true); }, 180);
    });
    barra.addEventListener('submit', function (ev) {
      ev.preventDefault();
      if (!window.matchMedia('(pointer: coarse)').matches) { andar(1); return; }
      procurar(false);  // no celular, a tecla "buscar" fica no trecho que já está na tela e recolhe o teclado
      if (feita && feita.artigo) irAoArtigo(false);
      campo.blur();
    });
    barra.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape') { ev.preventDefault(); fechar(); }
      else if (ev.key === 'Enter' && ev.shiftKey && ev.target === campo) { ev.preventDefault(); andar(-1); }
    });

    return {
      abrir: abrir,
      encerrar: function () {
        clearTimeout(tempo);
        limpar();
        document.documentElement.classList.remove('procurando');
        barra.remove();
      }
    };
  };
})();
