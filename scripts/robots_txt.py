"""O robots.txt (RFC 9309) nos coletores: o que ele veda e o Crawl-delay que pede.

Vale o grupo que nomeia o produto do User-Agent dos coletores (`constituicao-md`, em comum.UA); sem ele, o grupo `*`.
Vários grupos para o mesmo agente somam as regras. Dentro do grupo, decide a regra que casa com o trecho mais longo do
caminho, e Allow vence Disallow no empate. Na regra, `*` casa qualquer trecho, e `$` no fim exige o fim do caminho.
O Crawl-delay não está na RFC, mas os coletores o seguem: ele vira o ritmo do host quando é mais lento que o pedido.

Os SAPL pedem 60 s entre pedidos a todo robô (`User-agent: *`, `Crawl-delay: 60`): o mesmo arquivo nas oito
Assembleias e nas Câmaras de Campinas e Jarinu, conferido em 6/12/2026. Até então os coletores do SAPL iam a 3 req/s nas
Assembleias e a 1 req/s nas Câmaras.
"""
import re
import threading
from urllib.parse import urlsplit

from comum import Rede

PRODUTO = "constituicao-md"


def _grupos(robots):
    """[(nomes, regras, atrasos)] na ordem do arquivo; regra é (permite, caminho)."""
    grupos, nomes, regras, atrasos, em_regras = [], [], [], [], False
    for linha in robots.splitlines():
        linha = linha.split("#", 1)[0].strip()
        if ":" not in linha:
            continue
        campo, valor = (x.strip() for x in linha.split(":", 1))
        campo = campo.lower()
        if campo == "user-agent":
            if em_regras:
                grupos.append((nomes, regras, atrasos))
                nomes, regras, atrasos, em_regras = [], [], [], False
            nomes.append(valor.lower())
        elif campo in ("allow", "disallow"):
            em_regras = True
            if valor:
                regras.append((campo == "allow", valor))
        elif campo == "crawl-delay":  # fora da RFC: vale para o grupo, mas não encerra a sequência de User-agent
            try:
                atrasos.append(float(valor.replace(",", ".")))
            except ValueError:
                pass
    if nomes:
        grupos.append((nomes, regras, atrasos))
    return grupos


def regras_e_atraso(robots, agente=PRODUTO):
    """(regras, Crawl-delay em segundos ou None) que o `robots.txt` dá ao `agente`."""
    grupos = _grupos(robots)
    escolhidos = [g for g in grupos if agente.lower() in g[0]] or [g for g in grupos if "*" in g[0]]
    atrasos = [a for g in escolhidos for a in g[2] if a > 0]
    return [r for g in escolhidos for r in g[1]], (max(atrasos) if atrasos else None)


def _casa(padrao, caminho):
    fim = padrao.endswith("$")
    corpo = padrao[:-1] if fim else padrao
    return re.match(".*".join(map(re.escape, corpo.split("*"))) + ("$" if fim else ""), caminho) is not None


def vedado(regras, caminho):
    """Se as `regras` vedam o `caminho` (com a query, se houver)."""
    casadas = [(len(padrao), permite) for permite, padrao in regras if _casa(padrao, caminho)]
    return bool(casadas) and not max(casadas)[1]


def vedados_pelo_robots(robots, caminhos, agente="*"):
    """Os `caminhos` que o `robots.txt` veda ao `agente`."""
    regras, _ = regras_e_atraso(robots, agente)
    return [c for c in caminhos if vedado(regras, c)]


def ler_robots(host, esquema="https"):
    """O texto do robots.txt do `host`; vazio se ele não existe (4xx). Se não pode ser lido (5xx ou falha de rede),
    Rede.get levanta RuntimeError, e nada se pede ao host, como a RFC 9309 manda."""
    st, corpo, _ = Rede(rps=1).get(f"{esquema}://{host}/robots.txt", tentativas=2)
    return corpo.decode("utf-8", "replace") if st == 200 else ""


class RedeConformeRobots:
    """Pedidos HTTP que seguem o robots.txt de cada host, lido antes do primeiro pedido a ele. O caminho vedado não é
    pedido, e o Crawl-delay, quando é mais lento que `rps`, vira o ritmo do host. O coletor que monta o próprio pedido
    usa `limite` e `headers`, que são do `host`, e chama `conferir(url)` antes de cada pedido. Os `headers` dados aqui,
    como o Referer que uma fonte exige, vão em todo pedido aos hosts, somados aos da Rede; o do robots.txt vai sem eles."""

    def __init__(self, rps, host=None, agente=PRODUTO, headers=None):
        self.rps, self.host, self.agente, self._extras = rps, host, agente, headers
        self.headers = Rede(rps=rps, headers=headers).headers
        self._hosts, self._trava = {}, threading.Lock()

    def _do_host(self, host, esquema="https"):
        with self._trava:
            if host not in self._hosts:
                try:
                    regras, atraso = regras_e_atraso(ler_robots(host, esquema), self.agente)
                except RuntimeError as e:
                    self._hosts[host] = RuntimeError(f"robots.txt de {host} ilegível; nada se pede ao host: {e}")
                else:
                    ritmo = min(self.rps, 1 / atraso) if atraso else self.rps
                    rede = Rede(rps=ritmo, headers=self._extras)
                    rede.limite.esperar()  # o pedido do robots.txt conta no ritmo do host
                    if ritmo < self.rps:
                        print(f"[{host}] o robots.txt pede {atraso:g} s entre pedidos: {ritmo:.3g} req/s", flush=True)
                    self._hosts[host] = (regras, rede)
            estado = self._hosts[host]
        if isinstance(estado, RuntimeError):
            raise estado
        return estado

    @property
    def limite(self):
        return self._do_host(self.host)[1].limite

    def conferir(self, url):
        """A Rede do host do `url`, se o robots.txt dele permite o pedido; senão, RuntimeError."""
        partes = urlsplit(url)
        regras, rede = self._do_host(partes.hostname, partes.scheme or "https")
        caminho = (partes.path or "/") + (f"?{partes.query}" if partes.query else "")
        if vedado(regras, caminho):
            raise RuntimeError(f"o robots.txt de {partes.hostname} veda {caminho}")
        return rede

    def get(self, url, *args, **kwargs):
        return self.conferir(url).get(url, *args, **kwargs)
