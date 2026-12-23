/* "Que lei nasceu com você?" (/nasci, montada por Site.pagina_de_nascimento em scripts/paginas_site.py). A data digitada não sai do aparelho: o
   site só pede o arquivo do ano, dados/dias/<ano>.json. */
(function () {
  'use strict';

  var MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'];
  var SEMANA = ['Domingo', 'Segunda-feira', 'Terça-feira', 'Quarta-feira', 'Quinta-feira', 'Sexta-feira', 'Sábado'];
  var UM_DIA = 864e5;

  // os dias são contados em UTC: no horário de verão, um dia local pode ter 23 horas
  function emUTC(iso) { return Date.UTC(+iso.slice(0, 4), iso.slice(5, 7) - 1, +iso.slice(8)); }
  function dois(n) { return (n < 10 ? '0' : '') + n; }
  function plural(n, um, varios) { return n === 1 ? um : n + ' ' + varios; }

  function hoje() { var h = new Date(); return h.getFullYear() + '-' + dois(h.getMonth() + 1) + '-' + dois(h.getDate()); }

  // "12/04/1990", "12-4-90", "12041990" ou "1990-04-12" (o que o navegador preenche sozinho) → "1990-04-12"; "" se não é uma data
  function lerData(texto, hoje) {
    var t = texto.trim(), m = /^(\d{4})-(\d\d?)-(\d\d?)$/.exec(t), ano, mes, dia;
    if (m) { ano = m[1]; mes = m[2]; dia = m[3]; } else {
      m = /^(\d\d?)\s*[\/.\-\s]\s*(\d\d?)\s*[\/.\-\s]\s*(\d{4}|\d\d)$/.exec(t) || /^(\d\d)(\d\d)(\d{4}|\d\d)$/.exec(t);
      if (!m) return '';
      ano = m[3]; mes = m[2]; dia = m[1];
    }
    if (ano.length === 2) ano = (ano > hoje.slice(2, 4) ? '19' : '20') + ano;
    var d = new Date(Date.UTC(+ano, mes - 1, +dia));
    return d.getUTCMonth() === mes - 1 && d.getUTCDate() === +dia ? ano + '-' + dois(+mes) + '-' + dois(+dia) : '';
  }

  // o tempo de um dia ao outro: "7 anos", "3 meses", "menos de 1 mês"
  function tempoEntre(antes, depois) {
    var meses = (depois.slice(0, 4) - antes.slice(0, 4)) * 12 + (depois.slice(5, 7) - antes.slice(5, 7)) - (depois.slice(8) < antes.slice(8) ? 1 : 0);
    if (meses >= 12) return plural(Math.floor(meses / 12), '1 ano', 'anos');
    return meses ? plural(meses, '1 mês', 'meses') : 'menos de 1 mês';
  }

  function porExtenso(iso) {
    var dia = +iso.slice(8);
    return SEMANA[new Date(emUTC(iso)).getUTCDay()] + ', ' + (dia === 1 ? '1º' : dia) + ' de ' + MESES[iso.slice(5, 7) - 1] + ' de ' + iso.slice(0, 4);
  }

  function distancia(nasceu, dia) {
    var n = Math.round((emUTC(dia) - emUTC(nasceu)) / UM_DIA);
    if (!n) return 'No dia em que você nasceu';
    return plural(Math.abs(n), 'Um dia', 'dias') + (n < 0 ? ' antes de você nascer' : ' depois de você nascer');
  }

  function idade(nasceu, dia) {
    if (dia === nasceu) return 'no dia em que você nasceu';
    return dia > nasceu ? 'você tinha ' + tempoEntre(nasceu, dia) : tempoEntre(dia, nasceu) + ' antes de você';
  }

  function el(nome, classe, texto) {
    var e = document.createElement(nome);
    if (classe) e.className = classe;
    if (texto) e.textContent = texto;
    return e;
  }

  function link(norma, classe, texto) {
    var a = el('a', classe, texto || norma[4] || norma[0]);
    a.href = norma[2];
    return a;
  }

  // cada norma é [título, ementa, link, dia, apelido]; as que não são do dia levam a distância
  function lista(titulo, normas, nasceu) {
    var ul = el('ul', 'recentes curiosas');
    normas.forEach(function (n) {
      var li = el('li'), a = link(n, 'recente'), pe = [n[4] && n[0], n[3] !== nasceu && distancia(nasceu, n[3]).toLowerCase()].filter(Boolean).join(' · ');
      a.textContent = '';
      a.append(el('strong', '', n[4] || n[0]), el('span', '', n[1]));
      if (pe) a.append(el('span', 'de-onde', pe));
      li.append(a);
      ul.append(li);
    });
    return [el('h3', '', titulo), ul];
  }

  function mostrar(caixa, dados, nasceu) {
    var norma = function (k) { return dados.n[k]; }, doDia = dados.d[nasceu.slice(5, 7) + nasceu.slice(8)], primeira = norma(doDia[0]);
    var doMes = dados.m[nasceu.slice(5, 7) - 1].filter(function (k) { return doDia.indexOf(k) < 0; }).slice(0, 3);
    var cartao = el('div', 'nasci-cartao' + (primeira[4] ? '' : ' sem-apelido')), titulo = el('h2', '', primeira[4] || primeira[0]), acoes = el('div', 'nasci-acoes');
    titulo.id = 'nasci-titulo';
    titulo.tabIndex = -1;
    cartao.append(el('p', 'nasci-data', porExtenso(nasceu)), el('p', 'nasci-quando', distancia(nasceu, primeira[3])), titulo);
    if (primeira[4]) cartao.append(el('p', 'nasci-ref', primeira[0]));
    cartao.append(el('p', 'nasci-ementa', primeira[1]), el('p', 'nasci-endereco', document.querySelector('link[rel="canonical"]').href.replace(/^https?:\/\//, '')));
    acoes.append(link(primeira, 'botao primario', 'Ler a norma'), window.botaoDePassar({
      titulo: document.title, texto: 'Descobri que lei nasceu no mesmo dia que eu. E com você?', url: document.querySelector('link[rel="canonical"]').href
    }));
    caixa.textContent = '';
    caixa.append(cartao, acoes);
    if (primeira[3] !== nasceu) caixa.append(el('p', 'nasci-nota', 'No dia exato, o acervo só tem normas de rotina, ou nenhuma. Esta saiu perto.'));
    caixa.append(el('p', 'nasci-nota', 'Vai postar o print? Ele mostra a data do seu nascimento. O link da página, não.'));
    if (doDia.length > 1) caixa.append.apply(caixa, lista('Também nesse dia', doDia.slice(1).map(norma), nasceu));
    if (doMes.length) caixa.append.apply(caixa, lista('No mesmo mês', doMes.map(norma), nasceu));
    caixa.hidden = false;
    titulo.focus({ preventScroll: true });
    cartao.scrollIntoView({ block: 'start' });
  }

  // a linha do tempo: quantos anos a pessoa tinha em cada lei, e onde ela entra
  function marcar(nasceu) {
    var ol = document.querySelector('.marcos'), voce = document.getElementById('nasci-voce') || el('li', 'voce');
    if (!ol) return;
    voce.id = 'nasci-voce';
    voce.textContent = '';
    voce.append(el('span', 'marco-ano', nasceu.slice(0, 4)), el('div', '', 'Você nasceu'));
    voce.remove();
    var depois = null;
    ol.querySelectorAll('li').forEach(function (li) {
      var dia = li.getAttribute('data-dia'), nota = li.querySelector('.marco-idade') || li.lastElementChild.appendChild(el('p', 'marco-idade'));
      nota.textContent = idade(nasceu, dia);
      if (!depois && dia >= nasceu) depois = li;
    });
    ol.insertBefore(voce, depois);
  }

  document.addEventListener('DOMContentLoaded', function () {
    var form = document.getElementById('nasci'), campo = document.getElementById('nasci-dia'), erro = document.getElementById('nasci-erro'), caixa = document.getElementById('nasci-resultado');
    var anos = form.getAttribute('data-anos').split('-'), tamanho = 0, pedido = 0;
    form.hidden = false;

    function falhar(texto) {
      erro.textContent = texto;
      campo.setAttribute('aria-invalid', 'true');
      campo.focus();
    }

    // o teclado numérico do celular não tem barra: ela entra sozinha, sem atrapalhar quem apaga ou corrige no meio
    campo.addEventListener('input', function () {
      var v = campo.value, cresceu = v.length > tamanho;
      if (cresceu && campo.selectionStart === v.length && /^[\d\/]+$/.test(v) && !/\/\//.test(v)) {
        var m = /^(\d{1,2})\/(\d{1,2})\/?(\d*)$/.exec(v), n = v.replace(/\//g, '');
        if (/^\d+$/.test(v)) v = n.slice(0, 2) + (n.length > 1 ? '/' : '') + n.slice(2, 4) + (n.length > 3 ? '/' : '') + n.slice(4, 8);
        else if (m && m[2].length === 2 && v.length < 6) v = m[1] + '/' + m[2] + '/';
        campo.value = v;
      }
      tamanho = campo.value.length;
    });

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var agora = hoje(), nasceu = lerData(campo.value, agora), ano = nasceu.slice(0, 4), meu = ++pedido;
      if (!campo.value.trim()) return falhar('Digite o dia, o mês e o ano.');
      if (!nasceu) return falhar('Essa data não existe. Use dia, mês e ano, como 12/04/1990.');
      if (nasceu > agora) return falhar('Essa data ainda não chegou.');
      if (+ano < +anos[0]) return falhar('A lista começa em ' + anos[0] + '.');
      erro.textContent = '';
      campo.removeAttribute('aria-invalid');
      form.setAttribute('aria-busy', 'true');
      fetch('dados/dias/' + ano + '.json').then(function (r) {
        if (!r.ok) throw r.status;
        return r.json();
      }).then(function (dados) {
        if (meu !== pedido) return;
        if (!dados.d[nasceu.slice(5, 7) + nasceu.slice(8)]) return falhar('O acervo ainda não tem normas perto dessa data.');
        marcar(nasceu);
        mostrar(caixa, dados, nasceu);
      }).catch(function (e) {
        if (meu === pedido) falhar(e === 404 ? 'O acervo ainda não tem normas de ' + ano + '.' : 'Não deu para baixar a lista de ' + ano + '. Confira a conexão e tente de novo.');
      }).then(function () { if (meu === pedido) form.removeAttribute('aria-busy'); });
    });
  });
})();
