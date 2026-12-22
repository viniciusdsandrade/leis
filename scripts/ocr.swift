// OCR de PDF e imagens com o framework Vision do macOS (sem dependências externas).
// Uso: ocr [--linhas] arquivo.pdf ou imagem -> texto em UTF-8 no stdout, páginas separadas por \f
//      ocr --dupla arquivo                 -> uma linha de JSON por página, com as duas leituras e a posição de cada linha
//      ocr [--linhas | --dupla] --servidor -> lê um caminho por linha da entrada padrão e responde a cada um com
//                                             "ok <bytes>\n" ou "erro <bytes>\n" e, em seguida, o texto ou o motivo
//
// --servidor: cada processo que usa o Vision se liga ao WindowServer e deixa uma porta Mach presa nele até o logout; com
// um processo por página, uma coleta de escaneados gasta dezenas de milhares, e no limite (305.834) a sessão cai. O
// servidor lê muitas imagens no mesmo processo.
//
// Ordem de leitura: o Vision devolve as linhas soltas, com a caixa de cada uma. Ordenar tudo de
// cima para baixo funciona em página de uma coluna e destrói uma de duas: as linhas das duas
// colunas estão na mesma altura, então saem intercaladas, uma de cada, e o texto vira um
// amálgama ilegível. Era o defeito que o acervo listava como "sem correção automática".
//
// A correção é geométrica, não estatística: procura-se uma calha vertical — uma faixa de x que
// quase nenhuma linha atravessa — e, achando-a, emite-se a coluna da esquerda inteira e depois a
// da direita. Quando não há calha, nada muda em relação ao comportamento antigo.
import AppKit
import Foundation
import PDFKit
import Vision
import ImageIO

// --diagnostico: em vez do texto, relata por página se uma calha foi encontrada e onde. Serve
// para medir quantas páginas do acervo são de duas colunas antes de reprocessar qualquer coisa.
//
// --linhas: os pedaços que o Vision devolve separados na mesma altura saem um depois do outro, da
// esquerda para a direita, cada um na sua linha. Num formulário ("LEI N.º ___ DE ___ DE 1998", com
// o número e o dia datilografados nas lacunas), cada pedaço vem numa observação, e a ordem só pela
// altura os embaralha: "DEZEMBRO / LEI N.° / _DE / DE 1998. / 8.747_, DE 30". Os pedaços não são
// emendados numa linha só: a linha de tabela emendada se repetiria igual na borda das páginas, e o
// texto_pdf_para_md a tiraria como cabeçalho. É opção porque só foi conferida nos PDFs de João
// Pessoa; sem ela, a ordem é a de sempre.
// --dupla: o VNRecognizeTextRequest às vezes não vê um pedaço da página limpa e não avisa (na Lei 2.069/2026 de João Pessoa,
// "Art. 4º Será" está impresso e não foi lido). Aqui a página passa também pelo RecognizeDocumentsRequest, do macOS 26, e a tinta
// que nenhum dos dois leu é procurada na imagem e relida em recorte. As posições são frações da página, com a origem no alto, à
// esquerda. Quem junta as leituras é o leitura_dupla.py. {"t": linhas do primeiro leitor, "d": do segundo (null sem macOS 26),
// "s": manchas sem leitura [x, y, largura, altura], "r": releitura delas}; linha = [x, y, largura, altura, quanto a ponta
// direita desce, altura da letra, texto].
let opcoes: Set<String> = ["--diagnostico", "--linhas", "--dupla", "--servidor"]
let argumentos = CommandLine.arguments.filter { !opcoes.contains($0) }
let diagnostico = CommandLine.arguments.contains("--diagnostico")
let porLinha = CommandLine.arguments.contains("--linhas")
let dupla = CommandLine.arguments.contains("--dupla")
let servidor = CommandLine.arguments.contains("--servidor")
guard argumentos.count > 1 || servidor else {
    FileHandle.standardError.write("uso: ocr [--diagnostico | --linhas | --dupla] arquivo.pdf ou imagem\n     ocr [--linhas | --dupla] --servidor\n".data(using: .utf8)!)
    exit(2)
}

/// Procura a calha entre duas colunas e devolve sua posição em x (0 a 1), ou nil se a página for
/// de uma coluna só.
///
/// Uma calha é uma faixa estreita de x que quase nenhuma linha atravessa, tendo de cada lado uma
/// fatia substancial do texto. As três condições juntas evitam falso positivo: uma página de uma
/// coluna com um parágrafo curto no meio não tem lados equilibrados, e uma com tabela de duas
/// colunas estreitas não deixa os dois lados cheios.
func calha(_ caixas: [CGRect]) -> CGFloat? {
    guard caixas.count >= 12 else { return nil }  // página curta demais para afirmar qualquer coisa
    let largura = caixas.reduce(0.0) { $0 + $1.width }
    var melhor: (x: CGFloat, cruzam: Int)? = nil
    // só o miolo da página é candidato: calha em 0,2 ou 0,8 não separa duas colunas de texto
    for passo in 40...60 {
        let x = CGFloat(passo) / 100.0
        let cruzam = caixas.filter { $0.minX < x - 0.01 && $0.maxX > x + 0.01 }.count
        let esquerda = caixas.filter { $0.maxX <= x }
        let direita = caixas.filter { $0.minX >= x }
        // cada lado precisa ter pelo menos um quarto das linhas e um quinto da largura somada
        let ladosCheios = esquerda.count >= caixas.count / 4 && direita.count >= caixas.count / 4
            && esquerda.reduce(0.0) { $0 + $1.width } >= largura / 5
            && direita.reduce(0.0) { $0 + $1.width } >= largura / 5
        guard ladosCheios, cruzam <= max(1, caixas.count / 20) else { continue }
        // Coluna de prosa e coluna de tabela têm a mesma geometria de calha e ordens de leitura
        // opostas: prosa se lê coluna a coluna, tabela se lê linha a linha. O que as separa é a
        // largura das linhas — prosa quebra perto da margem da coluna, célula de tabela não.
        // Exige-se que a maioria das linhas de cada lado ocupe mais de 60% da coluna.
        func prosa(_ lado: [CGRect], _ span: CGFloat) -> Bool {
            guard span > 0, !lado.isEmpty else { return false }
            let cheias = lado.filter { $0.width >= span * 0.6 }.count
            return cheias * 2 > lado.count
        }
        let spanE = (esquerda.map { $0.maxX }.max() ?? 0) - (esquerda.map { $0.minX }.min() ?? 0)
        let spanD = (direita.map { $0.maxX }.max() ?? 0) - (direita.map { $0.minX }.min() ?? 0)
        guard prosa(esquerda, spanE), prosa(direita, spanD) else { continue }
        if melhor == nil || cruzam < melhor!.cruzam { melhor = (x, cruzam) }
    }
    return melhor?.x
}

/// Duas observações estão na mesma linha quando se sobrepõem na vertical em pelo menos metade da
/// altura da menor e têm altura parecida (a maior com até o dobro da menor). A altura deixa de fora
/// o texto vertical da margem, como o carimbo de assinatura, cuja caixa é muito mais alta que a de
/// uma linha.
func alinhadas(_ a: CGRect, _ b: CGRect) -> Bool {
    let menor = min(a.height, b.height), maior = max(a.height, b.height)
    guard menor > 0, maior <= menor * 2 else { return false }
    return min(a.maxY, b.maxY) - max(a.minY, b.minY) >= menor * 0.5
}

/// Duas observações colidem quando se sobrepõem na horizontal em mais de um quarto da largura da
/// menor: não podem estar na mesma linha. A folga aceita o traço da lacuna que encosta no número
/// ("PESSOA, EM _" e "30").
func colidem(_ a: CGRect, _ b: CGRect) -> Bool {
    min(a.maxX, b.maxX) - max(a.minX, b.minX) > min(a.width, b.width) * 0.25
}

let escala: CGFloat = 2.5  // ~180 dpi: bom equilíbrio entre precisão e tempo

/// O texto do documento, com as páginas separadas por \f, ou nil quando não é PDF nem imagem.
func ler(_ caminho: String) -> String? {
    let entrada = URL(fileURLWithPath: caminho)
    let ehPDF = (try? Data(contentsOf: entrada, options: .mappedIfSafe).starts(with: Data("%PDF".utf8))) ?? false
    let doc = ehPDF ? PDFDocument(url: entrada) : nil
    let fonteImagem = ehPDF ? nil : CGImageSourceCreateWithURL(entrada as CFURL, nil)
    guard doc != nil || fonteImagem != nil else { return nil }
    var saida = ""

    let paginas = doc?.pageCount ?? fonteImagem.map { CGImageSourceGetCount($0) } ?? 0
    for i in 0..<paginas {
        let imagem: CGImage
        if let fonte = fonteImagem {
            guard let original = CGImageSourceCreateImageAtIndex(fonte, i, nil) else { continue }
            imagem = original
        } else {
        guard let pagina = doc?.page(at: i) else { continue }
        let caixa = pagina.bounds(for: .mediaBox)
        let largura = Int(caixa.width * escala), altura = Int(caixa.height * escala)
        guard let ctx = CGContext(data: nil, width: largura, height: altura, bitsPerComponent: 8, bytesPerRow: 0,
                                  space: CGColorSpaceCreateDeviceRGB(),
                                  bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) else { continue }
        ctx.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
        ctx.fill(CGRect(x: 0, y: 0, width: largura, height: altura))
        ctx.scaleBy(x: escala, y: escala)
        pagina.draw(with: .mediaBox, to: ctx)
        guard let renderizada = ctx.makeImage() else { continue }
        imagem = renderizada
        }

        let pedido = VNRecognizeTextRequest()
        pedido.recognitionLevel = .accurate
        pedido.recognitionLanguages = ["pt-BR"]
        pedido.usesLanguageCorrection = true
        do {
            try VNImageRequestHandler(cgImage: imagem, options: [:]).perform([pedido])
        } catch {
            FileHandle.standardError.write("OCR página \(i + 1): \(error)\n".data(using: .utf8)!)
            continue
        }

        let observacoes = pedido.results ?? []
        // o Vision usa origem no canto inferior esquerdo: maior maxY é mais alto na página
        func deCimaParaBaixo(_ obs: [VNRecognizedTextObservation]) -> [String] {
            let ordenadas = obs.sorted { $0.boundingBox.maxY > $1.boundingBox.maxY }
            guard porLinha else { return ordenadas.compactMap { $0.topCandidates(1).first?.string } }
            // --linhas: a observação entra na mais recente das três últimas linhas com que se alinha
            // sem colidir com nenhuma caixa dela; senão, abre uma linha nova
            var linhas: [[VNRecognizedTextObservation]] = []
            for o in ordenadas {
                let b = o.boundingBox
                let destino = linhas.indices.suffix(3).reversed().first { k in
                    linhas[k].allSatisfy { !colidem($0.boundingBox, b) } &&
                        linhas[k].contains { alinhadas($0.boundingBox, b) }
                }
                if let k = destino { linhas[k].append(o) } else { linhas.append([o]) }
            }
            return linhas.flatMap { linha in
                linha.sorted { $0.boundingBox.minX < $1.boundingBox.minX }
                     .compactMap { $0.topCandidates(1).first?.string }
            }
        }

        if diagnostico {
            let x = calha(observacoes.map { $0.boundingBox })
            saida += "pagina \(i + 1): linhas=\(observacoes.count) calha=" +
                     (x.map { String(format: "%.2f", $0) } ?? "nenhuma") + "\n"
            continue
        }

        var linhas: [String]
        if let x = calha(observacoes.map { $0.boundingBox }) {
            // o que atravessa a calha é cabeçalho, rodapé ou título de página inteira: vai na frente
            let cruzam = observacoes.filter { $0.boundingBox.minX < x - 0.01 && $0.boundingBox.maxX > x + 0.01 }
            let esquerda = observacoes.filter { $0.boundingBox.maxX <= x }
            let direita = observacoes.filter { $0.boundingBox.minX >= x }
            linhas = deCimaParaBaixo(cruzam) + deCimaParaBaixo(esquerda) + deCimaParaBaixo(direita)
        } else {
            linhas = deCimaParaBaixo(observacoes)
        }
        saida += linhas.joined(separator: "\n") + "\n\u{0C}"
    }
    return saida
}

// ---- --dupla ----

func arred(_ v: CGFloat) -> NSDecimalNumber { NSDecimalNumber(string: String(format: "%.4f", v)) }

/// As linhas do leitor de documentos do macOS 26, ou nil nos anteriores.
func linhasDoc(_ cg: CGImage) -> [[Any]]? {
    guard #available(macOS 26.0, *) else { return nil }
    let sem = DispatchSemaphore(value: 0)
    nonisolated(unsafe) var saida: [[Any]] = []
    Task.detached {
        defer { sem.signal() }
        var r = RecognizeDocumentsRequest()
        r.textRecognitionOptions.recognitionLanguages = [Locale.Language(identifier: "pt-BR")]
        r.textRecognitionOptions.useLanguageCorrection = true
        r.textRecognitionOptions.automaticallyDetectLanguage = false
        guard let obs = try? await r.perform(on: cg) else { return }
        for o in obs {
            for ln in o.document.text.lines {
                let e = ln.topLeft, d = ln.topRight, b = ln.bottomLeft, bb = ln.boundingBox
                saida.append([arred(bb.origin.x), arred(1 - bb.origin.y - bb.height), arred(bb.width), arred(bb.height),
                              arred(e.y - d.y), arred(e.y - b.y), ln.transcript])
            }
        }
    }
    sem.wait()
    return saida
}

/// Tinta com jeito de linha de texto fora das caixas lidas: [(caixa em frações, com y de cima)].
func semLeitura(_ cg: CGImage, _ lidas: [CGRect]) -> [CGRect] {
    let w = cg.width / 3, h = cg.height / 3
    guard w > 50, h > 50 else { return [] }
    var px = [UInt8](repeating: 255, count: w * h)
    px.withUnsafeMutableBytes { b in
        if let c = CGContext(data: b.baseAddress, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w, space: CGColorSpaceCreateDeviceGray(), bitmapInfo: CGImageAlphaInfo.none.rawValue) {
            c.interpolationQuality = .high
            c.draw(cg, in: CGRect(x: 0, y: 0, width: w, height: h))
        }
    }
    let alturas = lidas.filter { $0.width > $0.height }.map { $0.height * CGFloat(h) }.sorted()
    let letra = alturas.isEmpty ? CGFloat(h) * 0.0145 : alturas[alturas.count / 2]
    // o papel é o tom mais comum; a tinta, o tom escuro que há dentro das caixas lidas
    var hist = [Int](repeating: 0, count: 256), dentro = [Int](repeating: 0, count: 256), lido = [Bool](repeating: false, count: w * h)
    for v in px { hist[Int(v)] += 1 }
    let papel = (100...255).max { hist[$0] < hist[$1] }!
    for c in lidas {
        let x0 = max(0, Int(c.minX * CGFloat(w) - letra * 0.5)), x1 = min(w - 1, Int(c.maxX * CGFloat(w) + letra * 0.5))
        let y0 = max(0, Int(c.minY * CGFloat(h) - letra * 0.3)), y1 = min(h - 1, Int(c.maxY * CGFloat(h) + letra * 0.3))
        guard x0 <= x1, y0 <= y1 else { continue }
        for y in y0...y1 { for x in x0...x1 where !lido[y * w + x] { lido[y * w + x] = true; dentro[Int(px[y * w + x])] += 1 } }
    }
    let total = dentro.reduce(0, +)
    var soma = 0, escuro = 60
    if total > 0 { for v in 0...255 { soma += dentro[v]; if soma >= total / 20 { escuro = v; break } } }
    let limiar = papel - max(30, (papel - escuro) / 2)
    // malha de 3 px, com a tinta esticada na horizontal por uma letra: a palavra vira um bloco só
    let cw = w / 3, ch = h / 3, estica = max(1, Int(letra / 3))
    var malha = [Bool](repeating: false, count: cw * ch), tinta = [Int](repeating: 0, count: cw * ch)
    for y in 0..<ch * 3 { for x in 0..<cw * 3 where !lido[y * w + x] && Int(px[y * w + x]) < limiar { tinta[y / 3 * cw + x / 3] += 1 } }
    for y in 0..<ch { for x in 0..<cw where tinta[y * cw + x] > 0 { for k in 0...estica where x + k < cw { malha[y * cw + x + k] = true } } }
    var visto = [Bool](repeating: false, count: cw * ch), achados: [CGRect] = []
    for inicio in 0..<cw * ch where malha[inicio] && !visto[inicio] {
        var pilha = [inicio], x0 = cw, x1 = 0, y0 = ch, y1 = 0, n = 0
        visto[inicio] = true
        while let i = pilha.popLast() {
            let x = i % cw, y = i / cw
            if tinta[i] > 0 { x0 = min(x0, x); x1 = max(x1, x); y0 = min(y0, y); y1 = max(y1, y); n += tinta[i] }
            for (a, b) in [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)] where a >= 0 && a < cw && b >= 0 && b < ch && malha[b * cw + a] && !visto[b * cw + a] {
                visto[b * cw + a] = true; pilha.append(b * cw + a)
            }
        }
        let larg = CGFloat(x1 - x0 + 1) * 3, alt = CGFloat(y1 - y0 + 1) * 3, densidade = CGFloat(n) / (larg * alt)
        if alt >= letra * 0.45, alt <= letra * 2.2, larg >= letra * 0.9, larg <= CGFloat(w) * 0.95, densidade > 0.08, densidade < 0.75 {
            achados.append(CGRect(x: CGFloat(x0 * 3) / CGFloat(w), y: CGFloat(y0 * 3) / CGFloat(h), width: larg / CGFloat(w), height: alt / CGFloat(h)))
        }
    }
    return achados
}

/// Relê um recorte da página: o Vision acha na faixa sozinha o começo de linha que perdeu na página inteira.
func reler(_ cg: CGImage, _ alvo: CGRect, _ letra: CGFloat) -> [[Any]] {
    let W = CGFloat(cg.width), H = CGFloat(cg.height)
    let r = CGRect(x: alvo.minX * W - letra * H * 2, y: alvo.minY * H - letra * H * 0.8, width: alvo.width * W + letra * H * 4, height: alvo.height * H + letra * H * 1.6)
        .intersection(CGRect(x: 0, y: 0, width: W, height: H)).integral
    guard r.width > 8, r.height > 8, let corte = cg.cropping(to: r) else { return [] }
    return linhasTexto(corte).map { c in
        let v = c.map { ($0 as? NSDecimalNumber).map { CGFloat(truncating: $0) } ?? 0 }
        return [arred((r.minX + v[0] * r.width) / W), arred((r.minY + v[1] * r.height) / H), arred(v[2] * r.width / W), arred(v[3] * r.height / H),
                arred(v[4] * r.height / H), arred(v[5] * r.height / H), c[6]]
    }
}

func retangulo(_ c: [Any]) -> CGRect {
    let v = c.prefix(4).map { CGFloat(truncating: $0 as! NSDecimalNumber) }
    return CGRect(x: v[0], y: v[1], width: v[2], height: v[3])
}

func linhasTexto(_ cg: CGImage) -> [[Any]] {
    let p = VNRecognizeTextRequest()
    p.recognitionLevel = .accurate
    p.recognitionLanguages = ["pt-BR"]
    p.usesLanguageCorrection = true
    try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([p])
    return (p.results ?? []).compactMap { o in
        guard let lido = o.topCandidates(1).first else { return nil }
        let b = o.boundingBox
        return [arred(b.minX), arred(1 - b.maxY), arred(b.width), arred(b.height), arred(o.topLeft.y - o.topRight.y), arred(o.topLeft.y - o.bottomLeft.y), lido.string]
    }
}

func lerDupla(_ caminho: String) -> String? {
    let url = URL(fileURLWithPath: caminho)
    let ehPDF = (try? Data(contentsOf: url, options: .mappedIfSafe).starts(with: Data("%PDF".utf8))) ?? false
    let doc = ehPDF ? PDFDocument(url: url) : nil
    let fonte = ehPDF ? nil : CGImageSourceCreateWithURL(url as CFURL, nil)
    guard doc != nil || fonte != nil else { return nil }
    var saida = ""
    let escala: CGFloat = 300.0 / 72.0
    for i in 0..<(doc?.pageCount ?? CGImageSourceGetCount(fonte!)) {
        autoreleasepool {
            var imagem: CGImage?
            if let fonte { imagem = CGImageSourceCreateImageAtIndex(fonte, i, nil) }
            else if let pagina = doc?.page(at: i) {
                let caixa = pagina.bounds(for: .mediaBox)
                let w = Int(caixa.width * escala), h = Int(caixa.height * escala)
                if let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) {
                    ctx.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1)); ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
                    ctx.scaleBy(x: escala, y: escala); pagina.draw(with: .mediaBox, to: ctx)
                    imagem = ctx.makeImage()
                }
            }
            guard let imagem else { saida += "{}\n"; return }
            let t = linhasTexto(imagem), d = linhasDoc(imagem)
            let lidas = (t + (d ?? [])).map(retangulo)
            let faltam = semLeitura(imagem, lidas)
            let alturas = lidas.filter { $0.width > $0.height }.map(\.height).sorted()
            let letra = alturas.isEmpty ? 0.0145 : alturas[alturas.count / 2]
            let relidas = faltam.prefix(60).flatMap { reler(imagem, $0, letra) }
            let pagina: [String: Any] = ["t": t, "d": d ?? NSNull(), "s": faltam.map { [arred($0.minX), arred($0.minY), arred($0.width), arred($0.height)] }, "r": relidas]
            saida += String(data: try! JSONSerialization.data(withJSONObject: pagina, options: [.withoutEscapingSlashes]), encoding: .utf8)! + "\n"
        }
    }
    return saida
}

let leitor = dupla ? lerDupla : ler
if servidor {
    while let caminho = readLine(strippingNewline: true) {
        autoreleasepool {
            let texto = leitor(caminho)
            let corpo = (texto ?? "documento não reconhecido").data(using: .utf8)!
            FileHandle.standardOutput.write("\(texto == nil ? "erro" : "ok") \(corpo.count)\n".data(using: .utf8)! + corpo)
        }
    }
    exit(0)
}
guard let texto = leitor(argumentos[1]) else {
    FileHandle.standardError.write("documento não reconhecido\n".data(using: .utf8)!)
    exit(2)
}
FileHandle.standardOutput.write(texto.data(using: .utf8)!)
