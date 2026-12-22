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

  // o endereço para passar adiante: o canônico, com o artigo que está marcado
  function endereco() {
    var canonico = document.querySelector('link[rel="canonical"]');
    return (canonico ? canonico.href : location.href.split('#')[0]) + (/^#(?:art|sec)-/.test(location.hash) ? location.hash : '');
  }

  function abrirRelacoes() {
    var bloco = location.hash === '#relacoes' && document.getElementById('relacoes');
    if (bloco) { bloco.open = true; bloco.scrollIntoView(); }
  }

  document.addEventListener('DOMContentLoaded', function () {
    var erro = document.getElementById('erro-404');
    if (erro) abrirNoLeitor(erro.getAttribute('data-raiz'));

    ligarTema(document.getElementById('alternar-tema'));

    var indice = document.querySelector('.indice');
    if (indice && matchMedia('(min-width: 1024px)').matches) indice.open = true;  // em tela larga, o sumário fica ao lado do texto

    document.querySelectorAll('[data-copiar]').forEach(function (botao) {
      var rotulo = botao.lastChild, antes = rotulo.textContent, volta = 0;
      botao.setAttribute('aria-live', 'polite');
      botao.hidden = false;
      botao.addEventListener('click', function () {
        copiar(endereco()).then(function () { return 'Link copiado'; }, function () { return 'Não deu para copiar'; }).then(function (aviso) {
          rotulo.textContent = aviso;
          clearTimeout(volta);
          volta = setTimeout(function () { rotulo.textContent = antes; }, 2500);
        });
      });
    });
    if (navigator.share) {
      document.querySelectorAll('[data-compartilhar]').forEach(function (botao) {
        botao.hidden = false;
        botao.addEventListener('click', function () {
          navigator.share({ title: document.title, url: endereco() }).catch(function () { /* a pessoa desistiu */ });
        });
      });
    }

    // a tabela larga rola dentro da própria caixa: o teclado precisa chegar a ela
    document.querySelectorAll('.tabela').forEach(function (caixa, k) {
      if (caixa.scrollWidth <= caixa.clientWidth) return;
      caixa.setAttribute('tabindex', '0');
      caixa.setAttribute('role', 'region');
      caixa.setAttribute('aria-label', 'Tabela ' + (k + 1) + ', com rolagem lateral');
    });

    // o nome da norma aparece no alto quando o título sai da tela
    var barra = document.querySelector('.norma-atual'), titulo = document.querySelector('h1');
    if (barra && titulo && window.IntersectionObserver) {
      new IntersectionObserver(function (v) { barra.classList.toggle('visivel', !v[0].isIntersecting && v[0].boundingClientRect.top < 0); }).observe(titulo);
    }

    abrirRelacoes();
    window.addEventListener('hashchange', abrirRelacoes);
  });
})();
