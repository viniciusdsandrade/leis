/*
 * Descompacta gzip nos navegadores sem DecompressionStream (Safari até o 16.3, Firefox até o 112).
 * Só eles carregam este arquivo: ver descompactar() em app.js.
 *
 * RFC 1951 (deflate) e RFC 1952 (gzip). O CRC do fim não é conferido: um JSON estragado já não abre.
 */
(function () {
  'use strict';

  // a base e os bits extras de cada símbolo de comprimento e de distância
  var COMPRIMENTO = [3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15, 17, 19, 23, 27, 31, 35, 43, 51, 59, 67, 83, 99, 115, 131, 163, 195, 227, 258];
  var COMPRIMENTO_EXTRA = [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 0];
  var DISTANCIA = [1, 2, 3, 4, 5, 7, 9, 13, 17, 25, 33, 49, 65, 97, 129, 193, 257, 385, 513, 769, 1025, 1537, 2049, 3073, 4097, 6145, 8193, 12289, 16385, 24577];
  var DISTANCIA_EXTRA = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13];
  var ORDEM = [16, 17, 18, 0, 8, 7, 9, 6, 10, 5, 11, 4, 12, 3, 13, 2, 14, 1, 15];

  // código de Huffman canônico: quantos códigos há de cada tamanho e os símbolos na ordem dos códigos
  function codigo(tamanhos) {
    var contas = new Uint16Array(16), inicio = new Uint16Array(17), simbolos = new Uint16Array(tamanhos.length), i;
    for (i = 0; i < tamanhos.length; i++) contas[tamanhos[i]]++;
    contas[0] = 0;
    for (i = 1; i < 16; i++) inicio[i + 1] = inicio[i] + contas[i];
    for (i = 0; i < tamanhos.length; i++) if (tamanhos[i]) simbolos[inicio[tamanhos[i]]++] = i;
    return { contas: contas, simbolos: simbolos };
  }

  // b: Uint8Array com um arquivo gzip. Devolve o conteúdo em outro Uint8Array.
  window.inflar = function (b) {
    var p = 10, fim = b.length, marcas = b[3];
    if (marcas & 4) p += 2 + b[p] + b[p + 1] * 256;  // campo extra
    if (marcas & 8) while (b[p++]);                  // nome do arquivo
    if (marcas & 16) while (b[p++]);                 // comentário
    if (marcas & 2) p += 2;
    var saida = new Uint8Array((b[fim - 4] | b[fim - 3] << 8 | b[fim - 2] << 16 | b[fim - 1] << 24) >>> 0);
    var escrito = 0, reserva = 0, restam = 0, ultimo, tipo, n, i;

    function bits(quantos) {
      while (restam < quantos) {
        if (p >= fim) throw new Error('gzip cortado');
        reserva |= b[p++] << restam;
        restam += 8;
      }
      var valor = reserva & ((1 << quantos) - 1);
      reserva >>>= quantos;
      restam -= quantos;
      return valor;
    }

    function simbolo(c) {
      var lido = 0, primeiro = 0, indice = 0;
      for (var tamanho = 1; tamanho < 16; tamanho++) {
        lido |= bits(1);
        var quantos = c.contas[tamanho];
        if (lido - quantos < primeiro) return c.simbolos[indice + (lido - primeiro)];
        indice += quantos;
        primeiro = (primeiro + quantos) << 1;
        lido <<= 1;
      }
      throw new Error('gzip inválido');
    }

    function bloco(literais, distancias) {
      for (;;) {
        var s = simbolo(literais);
        if (s < 256) { saida[escrito++] = s; continue; }
        if (s === 256) return;
        var tamanho = COMPRIMENTO[s - 257] + bits(COMPRIMENTO_EXTRA[s - 257]), d = simbolo(distancias);
        var de = escrito - DISTANCIA[d] - bits(DISTANCIA_EXTRA[d]);
        while (tamanho--) saida[escrito++] = saida[de++];
      }
    }

    do {
      ultimo = bits(1);
      tipo = bits(2);
      if (tipo === 0) {  // sem compressão, a partir do byte seguinte
        reserva = restam = 0;
        n = b[p] | b[p + 1] << 8;
        p += 4;
        saida.set(b.subarray(p, p + n), escrito);
        p += n;
        escrito += n;
      } else if (tipo === 1) {  // códigos fixos
        n = new Uint8Array(288);
        for (i = 0; i < 288; i++) n[i] = i < 144 ? 8 : i < 256 ? 9 : i < 280 ? 7 : 8;
        bloco(codigo(n), codigo(new Uint8Array(30).fill(5)));
      } else if (tipo === 2) {  // os códigos vêm no próprio bloco
        var nl = bits(5) + 257, nd = bits(5) + 1, nc = bits(4) + 4, tamanhos = new Uint8Array(19), todos = new Uint8Array(nl + nd);
        for (i = 0; i < nc; i++) tamanhos[ORDEM[i]] = bits(3);
        var c = codigo(tamanhos);
        for (i = 0; i < nl + nd;) {
          var s = simbolo(c);
          if (s < 16) { todos[i++] = s; continue; }
          var repetido = s === 16 ? todos[i - 1] : 0;
          n = s === 16 ? 3 + bits(2) : s === 17 ? 3 + bits(3) : 11 + bits(7);
          while (n--) todos[i++] = repetido;
        }
        bloco(codigo(todos.subarray(0, nl)), codigo(todos.subarray(nl)));
      } else throw new Error('gzip inválido');
    } while (!ultimo);
    return saida;
  };
})();
