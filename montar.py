#!/usr/bin/env python3
"""Monta as páginas do site da Legacy a partir de fonte/.

Cabeçalho, chamada final com o pré-cadastro e rodapé são iguais em todas as páginas e moram
aqui, uma vez só. Cada arquivo em fonte/ traz só o miolo da página e uma linha de metadados.

Marcadores aceitos no miolo:
  {{WA:mensagem}}   link do WhatsApp com a mensagem já escrita
  {{ICONE:nome}}    ícone em SVG (ver ICONES)
  {{CHAMADA}}       chamada final + formulário (já entra sozinha antes do rodapé)

Uso:  python3 montar.py      (gera index.html, legado.html, planos.html, corpo-clinico.html, avaliacao.html)
"""
import re
import urllib.parse
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
WHATS = "5561991736126"
WHATS_EXIBICAO = "(61) 99173-6126"
MSG_PADRAO = "Olá! Quero agendar minha avaliação na Legacy."
SITE = "https://legacypilatesclassico.com/"  # endereço oficial (canonical e imagem de compartilhamento)

PAGINAS = [
    ("index", "Início"),
    ("legado", "Nosso legado"),
    ("planos", "Planos"),
    ("corpo-clinico", "Corpo clínico"),
    ("avaliacao", "Avaliação"),
]

ICONES = {
    "whats": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M20 11.6a8 8 0 0 1-11.8 7L4 20l1.5-4A8 8 0 1 1 20 11.6Z"/><path d="M9 8.5c.3-.5.6-.5.9-.5.2 0 .4 0 .6.5l.8 1.8c.1.3.1.5-.1.7l-.6.7c.5 1 1.3 1.8 2.4 2.3l.7-.7c.2-.2.5-.3.8-.1l1.7.8c.3.1.4.3.4.6-.1.8-.5 1.4-1.1 1.7-.5.3-1.2.4-2 .2-1.1-.3-2.4-1-3.6-2.2-1.2-1.2-1.9-2.5-2.2-3.6-.2-.8-.1-1.5.2-2Z" fill="currentColor" stroke="none"/></svg>',
    "mapa": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M12 21s-7-6.1-7-11.5A7 7 0 0 1 19 9.5C19 14.9 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    "insta": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".8" fill="currentColor"/></svg>',
    "estetoscopio": '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true"><path d="M10 5v9a7 7 0 0 0 14 0V5"/><path d="M17 21v5a8 8 0 0 0 16 0v-3"/><circle cx="33" cy="20" r="3"/><path d="M8 5h4M22 5h4"/></svg>',
    "reformer": '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true"><path d="M4 24h32M6 20h28M8 24v8M32 24v8M6 32h28"/><path d="M10 20v-8h5v8M28 15h5v5"/><circle cx="12.5" cy="10" r="1.2"/></svg>',
    "ajuste": '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true"><path d="M6 12h18M30 12h4M6 28h4M16 28h18"/><circle cx="27" cy="12" r="3"/><circle cx="13" cy="28" r="3"/></svg>',
    "pessoas": '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true"><circle cx="14" cy="13" r="4.5"/><circle cx="27" cy="15" r="3.5"/><path d="M5 32c1-6 4.5-9 9-9s8 3 9 9M23 26c1-3 2.5-4.5 4.5-4.5 3 0 5.5 2.5 6.5 7.5"/></svg>',
}


def link_whats(msg=MSG_PADRAO):
    return "https://wa.me/%s?text=%s" % (WHATS, urllib.parse.quote(msg))


def cabecalho(atual):
    itens = []
    for slug, nome in PAGINAS:
        href = "index.html" if slug == "index" else slug + ".html"
        cur = ' aria-current="page"' if slug == atual else ""
        itens.append('<li><a href="%s"%s>%s</a></li>' % (href, cur, nome))
    return """<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<div class="grao" aria-hidden="true"></div>
<header class="topo">
  <a class="topo__marca" href="index.html" aria-label="Legacy Pilates Clássico, página inicial">
    <img src="assets/marca-reformer.svg" alt="" width="54" height="24"><span>LEGACY</span>
  </a>
  <nav class="navegacao" id="navegacao" aria-label="Principal">
    <ul class="menu">
      %s
    </ul>
    <a class="botao" href="%s" target="_blank" rel="noopener">%s Agendar avaliação</a>
  </nav>
  <a class="botao topo__acao" href="%s" target="_blank" rel="noopener">%s Agendar avaliação</a>
  <button class="abre-menu" type="button" aria-controls="navegacao" aria-expanded="false" aria-label="Abrir menu"><i></i><i></i><i></i></button>
</header>
<a class="whats-flutuante" href="%s" target="_blank" rel="noopener" aria-label="Falar com a Legacy no WhatsApp">%s<span>Fale com a gente</span></a>
""" % ("\n      ".join(itens), link_whats(), ICONES["whats"], link_whats(), ICONES["whats"], link_whats(), ICONES["whats"])


CONVENIOS = [
    "FASCAL", "PF Saúde (Polícia Federal)", "Plan Assiste (MPU)", "PLAS/JMU (STM)",
    "Pró-Saúde (Câmara dos Deputados)", "Pró-Saúde (TJDFT)", "Pró-Social (TRF)", "Saúde Caixa",
    "SIS Senado", "STF-Med (STF)", "TRE Saúde", "TRT Saúde",
]


def chamada():
    planos = "\n".join('              <option>%s</option>' % c for c in CONVENIOS)
    return """<section class="secao chamada" id="agendar" aria-labelledby="agendar-titulo">
  <img class="chamada__fundo" src="assets/studio-reformer.jpg" alt="" loading="lazy">
  <div class="miolo">
    <div class="rv">
      <span class="olho">O primeiro passo</span>
      <h2 class="titulo-l" id="agendar-titulo">Leve a vida mais leve.<br><span class="metal">Comece pela avaliação.</span></h2>
      <p class="lead" style="margin-top:22px">O primeiro passo para mudar de vida é conhecer a Legacy e carregar esse legado com a gente. Chame no WhatsApp ou deixe seu pré-cadastro: a equipe entra em contato para marcar sua avaliação.</p>
      <div class="botoes"><a class="botao" href="%(wa)s" target="_blank" rel="noopener">%(icone)s Agendar pelo WhatsApp</a></div>
      <ul class="contatos-rapidos">
        <li>%(icone)s<a href="%(wa)s" target="_blank" rel="noopener">%(fone)s</a></li>
        <li>%(mapa)s<span><b style="font-weight:400;color:var(--ivory)">Águas Claras</b> · Atlantis Trade Center, Rua 9 Norte, Sala 1009</span></li>
        <li>%(mapa)s<span><b style="font-weight:400;color:var(--ivory)">Park Way</b> · CrossFit Selva, SMPW Quadra 5</span></li>
      </ul>
    </div>
    <div class="form rv rv-2">
      <div class="form__conteudo">
        <h3>Pré-cadastro</h3>
        <p>Leva menos de um minuto. A gente te chama para marcar a avaliação.</p>
        <form novalidate data-destino="https://formsubmit.co/ajax/levevidarecepcao@gmail.com" data-copia="legacypilatesmkt@gmail.com">
          <div class="campos">
            <div class="campo campo--inteiro">
              <label for="f-nome">Nome</label>
              <input id="f-nome" name="nome" type="text" autocomplete="name" required>
              <span class="erro" data-erro="nome" aria-live="polite"></span>
            </div>
            <div class="campo">
              <label for="f-whats">WhatsApp</label>
              <input id="f-whats" name="whatsapp" type="tel" inputmode="tel" autocomplete="tel" placeholder="(61) 90000-0000" required>
              <span class="erro" data-erro="whatsapp" aria-live="polite"></span>
            </div>
            <div class="campo">
              <label for="f-unidade">Unidade</label>
              <select id="f-unidade" name="unidade" required>
                <option value="">Escolha</option>
                <option>Águas Claras</option>
                <option>Park Way (CrossFit Selva)</option>
                <option>Tanto faz</option>
              </select>
              <span class="erro" data-erro="unidade" aria-live="polite"></span>
            </div>
            <fieldset class="campo campo--inteiro">
              <legend>Como prefere fazer</legend>
              <div class="opcoes">
                <label><input type="radio" name="pagamento" value="Particular"><span>Particular</span></label>
                <label><input type="radio" name="pagamento" value="Plano de saúde"><span>Plano de saúde</span></label>
                <label><input type="radio" name="pagamento" value="Wellhub"><span>Wellhub</span></label>
                <label><input type="radio" name="pagamento" value="TotalPass"><span>TotalPass</span></label>
              </div>
              <small style="font-size:.76rem;color:var(--muted-ink);margin-top:6px">Wellhub e TotalPass: só na unidade Park Way, nas aulas de Mat Pilates.</small>
            </fieldset>
            <div class="campo campo--inteiro" data-plano hidden>
              <label for="f-plano">Qual plano?</label>
              <select id="f-plano" name="plano">
                <option value="">Escolha o seu plano</option>
%(planos)s
                <option>Outro</option>
              </select>
            </div>
            <div class="campo">
              <label for="f-periodo">Melhor período</label>
              <select id="f-periodo" name="periodo">
                <option value="">Qualquer um</option>
                <option>Manhã</option>
                <option>Tarde</option>
                <option>Noite</option>
              </select>
            </div>
            <div class="campo campo--inteiro">
              <label for="f-objetivo">O que te traz à Legacy? <span style="text-transform:none;letter-spacing:0">(opcional)</span></label>
              <textarea id="f-objetivo" name="objetivo" rows="3" placeholder="Uma dor, uma indicação médica, um objetivo..."></textarea>
            </div>
            <div class="campo campo--inteiro">
              <label class="consentimento"><input type="checkbox" name="consentimento" required> Autorizo a Legacy a entrar em contato comigo pelo WhatsApp para agendar a avaliação. Meus dados não serão compartilhados.</label>
              <span class="erro" data-erro="consentimento" aria-live="polite"></span>
            </div>
            <div class="campo campo--inteiro">
              <button class="botao" type="submit">Quero minha avaliação</button>
            </div>
          </div>
        </form>
      </div>
      <div class="form__ok" role="status">
        <img class="marca-ornamento" src="assets/marca-reformer.svg" alt="">
        <h3>Recebemos, <span data-nome></span>.</h3>
        <p>Nossa equipe vai te chamar no WhatsApp para marcar a avaliação. Se preferir adiantar, é só enviar seus dados agora mesmo.</p>
        <a class="botao" data-seguir-whats href="%(wa)s" target="_blank" rel="noopener">%(icone)s Enviar pelo WhatsApp</a>
      </div>
    </div>
  </div>
</section>
""" % {"wa": link_whats(), "icone": ICONES["whats"], "mapa": ICONES["mapa"], "fone": WHATS_EXIBICAO, "planos": planos}


def rodape():
    nav = "\n".join(
        '        <li><a href="%s">%s</a></li>' % ("index.html" if s == "index" else s + ".html", n) for s, n in PAGINAS
    )
    return """<footer class="rodape">
  <div class="rodape__grade">
    <div>
      <img class="rodape__logo" src="assets/logo-marfim.svg" alt="Legacy Pilates Clássico">
      <p>Pilates clássico conduzido por fisioterapeutas.<br>Há 10 anos levando a vida mais leve.</p>
      <p class="assinatura" style="margin-top:18px">leve · vida</p>
    </div>
    <div>
      <h4>Unidades</h4>
      <p><b style="font-weight:400;color:var(--ivory)">Águas Claras</b><br>Atlantis Trade Center<br>Rua 9 Norte, Sala 1009</p>
      <p style="margin-top:14px"><b style="font-weight:400;color:var(--ivory)">Park Way</b><br>CrossFit Selva<br>SMPW Quadra 5</p>
    </div>
    <div>
      <h4>Contato</h4>
      <ul>
        <li><a href="%s" target="_blank" rel="noopener">WhatsApp %s</a></li>
        <li><a href="https://www.instagram.com/legacy_pilatesclassico/" target="_blank" rel="noopener">@legacy_pilatesclassico</a></li>
      </ul>
    </div>
    <div>
      <h4>Navegue</h4>
      <ul>
%s
      </ul>
    </div>
  </div>
  <div class="rodape__base">
    <span>Movimento que transforma. Pilates que cuida. Legado que inspira.</span>
    <span>© 2026 Legacy Pilates Clássico</span>
  </div>
</footer>
""" % (link_whats(), WHATS_EXIBICAO, nav)


MODELO = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%(titulo)s</title>
<meta name="description" content="%(descricao)s">
<meta name="theme-color" content="#050403">
<meta name="format-detection" content="telephone=no">
<meta property="og:title" content="%(titulo)s">
<meta property="og:description" content="%(descricao)s">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:url" content="%(url)s">
<meta property="og:image" content="%(site)sassets/poster.jpg">
<meta property="og:image:width" content="1920">
<meta property="og:image:height" content="1080">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="%(url)s">
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
<link rel="apple-touch-icon" sizes="180x180" href="assets/apple-touch-icon.png">
<link rel="preload" href="assets/brother1816.otf" as="font" type="font/otf" crossorigin>
<link rel="stylesheet" href="estilo.css?v=%(versao)s">
</head>
<body data-pagina="%(slug)s">
<!-- Gerado por montar.py a partir de fonte/%(slug)s.html. Edite a fonte e rode de novo. -->
%(cabecalho)s
<main id="conteudo">
%(miolo)s
%(chamada)s
</main>
%(rodape)s
<script src="site.js?v=%(versao)s" defer></script>
</body>
</html>
"""


def montar():
    versao = "%d" % max((RAIZ / f).stat().st_mtime for f in ("estilo.css", "site.js"))
    for slug, _ in PAGINAS:
        fonte = (RAIZ / "fonte" / (slug + ".html")).read_text(encoding="utf-8")
        meta = re.match(r"\s*<!--\s*titulo:(.*?)\|\s*descricao:(.*?)-->", fonte, re.S)
        if not meta:
            raise SystemExit("fonte/%s.html sem a linha de metadados" % slug)
        miolo = fonte[meta.end():].strip()
        miolo = re.sub(r"\{\{WA:(.*?)\}\}", lambda m: link_whats(m.group(1).strip()), miolo)
        miolo = re.sub(r"\{\{WA\}\}", link_whats(), miolo)
        miolo = re.sub(r"\{\{ICONE:(\w+)\}\}", lambda m: ICONES[m.group(1)], miolo)
        html = MODELO % {
            "titulo": meta.group(1).strip(),
            "descricao": meta.group(2).strip(),
            "slug": slug,
            "cabecalho": cabecalho(slug),
            "miolo": miolo,
            "chamada": chamada(),
            "rodape": rodape(),
            "versao": versao,
            "site": SITE,
            "url": SITE if slug == "index" else SITE + slug + ".html",
        }
        (RAIZ / (slug + ".html")).write_text(html, encoding="utf-8")
        print("ok", slug + ".html")


if __name__ == "__main__":
    montar()
