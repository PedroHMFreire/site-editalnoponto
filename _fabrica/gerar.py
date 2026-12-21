#!/usr/bin/env python3
"""Gerador do site Edital no Ponto.

Uso (na raiz do repositório):  python3 _fabrica/gerar.py

Lê _fabrica/catalogo.json e gera:
  - index.html            (home-vitrine com busca e filtros)
  - metodo/index.html     (como fazemos + "achou um erro?")
  - <slug>/index.html     (só para produtos com "pagina": "gerada")
  - modelo-produto/       (prévia do modelo de página, fora do Google)
  - sitemap.xml

Produtos com "pagina": "propria" (pm-pe, pm-sp, seduc-sp) têm página feita
à mão: entram no catálogo, mas o gerador NÃO mexe na pasta deles.
"""
import json, os, html, datetime

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAB = os.path.join(RAIZ, "_fabrica")
DOM = "https://editalnoponto.com.br"
FB = "https://www.facebook.com/editalnoponto"
PIXEL = "1149174274539994"

AREAS = {
    "policia": "Polícia e segurança", "educacao": "Educação", "saude": "Saúde",
    "tribunais": "Tribunais e Justiça", "fiscal": "Fiscal e controle",
    "administrativo": "Administrativo", "bancos": "Bancos", "municipal": "Prefeituras e câmaras",
    "militar": "Forças Armadas", "legislativo": "Legislativo",
}
NIVEIS = {"fundamental": "Fundamental", "medio": "Médio", "tecnico": "Técnico", "superior": "Superior"}
UFS = {"AC": "Acre", "AL": "Alagoas", "AP": "Amapá", "AM": "Amazonas", "BA": "Bahia", "CE": "Ceará",
       "DF": "Distrito Federal", "ES": "Espírito Santo", "GO": "Goiás", "MA": "Maranhão", "MT": "Mato Grosso",
       "MS": "Mato Grosso do Sul", "MG": "Minas Gerais", "PA": "Pará", "PB": "Paraíba", "PR": "Paraná",
       "PE": "Pernambuco", "PI": "Piauí", "RJ": "Rio de Janeiro", "RN": "Rio Grande do Norte",
       "RS": "Rio Grande do Sul", "RO": "Rondônia", "RR": "Roraima", "SC": "Santa Catarina",
       "SP": "São Paulo", "SE": "Sergipe", "TO": "Tocantins", "BR": "Nacional"}

e = html.escape


def preco(v):
    return ("R$ %.2f" % v).replace(".", ",").replace(",00", "")


def data_br(iso):
    if not iso:
        return ""
    a, m, d = iso.split("-")
    return f"{d}/{m}/{a}"


LOGO = ('<svg aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#14365d"/>'
        '<path d="M18 12h20l10 10v28a2 2 0 0 1-2 2H18a2 2 0 0 1-2-2V14a2 2 0 0 1 2-2z" fill="#fff"/><path d="M38 12v8a2 2 0 0 0 2 2h8z" fill="#c6cdd6"/>'
        '<rect x="21" y="27" width="22" height="4" rx="2" fill="#14365d"/><rect x="21" y="35" width="22" height="4" rx="2" fill="#14365d"/>'
        '<rect x="21" y="43" width="11" height="4" rx="2" fill="#14365d"/><circle cx="40" cy="45" r="5" fill="#f2a33a"/></svg>')
I_CAL = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>'
I_OK = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5 5L20 6.5"/></svg>'
I_LUPA = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>'
I_MENU = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'


def head(titulo, desc, url, noindex=False, view_content=False, extra=""):
    vc = "fbq('track','ViewContent',{content_name:document.title,currency:'BRL'});" if view_content else ""
    rob = '<meta name="robots" content="noindex,nofollow">\n' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
{rob}<link rel="canonical" href="{DOM}{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Edital no Ponto">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{DOM}{url}">
<meta property="og:image" content="{DOM}/compartilhar.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#14365d">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/Outfit.ttf" as="font" type="font/ttf" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/ep.css">
{extra}<!-- Meta Pixel (Edital no Ponto) -->
<script>
!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','{PIXEL}');fbq('track','PageView');{vc}
document.addEventListener('click',function(ev){{var a=ev.target.closest&&ev.target.closest('a[href*="pay.hotmart.com"]');if(a){{fbq('track','InitiateCheckout',{{content_name:(a.getAttribute('data-produto')||a.textContent||'').trim(),currency:'BRL'}});}}var l=ev.target.closest&&ev.target.closest('a[data-lead]');if(l){{fbq('track','Lead',{{content_name:l.getAttribute('data-lead')}});}}}});
</script>
<noscript><img height="1" width="1" style="display:none" src="https://www.facebook.com/tr?id={PIXEL}&ev=PageView&noscript=1" alt=""></noscript>
<!-- fim Meta Pixel -->
</head>
<body>
"""


def topo(ativo=""):
    def a(href, txt, k):
        cur = ' aria-current="page"' if k == ativo else ""
        return f'<a href="{href}"{cur}>{txt}</a>'
    return f"""<header class="hd">
 <div class="w hd-in">
  <a class="logo" href="/" aria-label="Edital no Ponto, página inicial">{LOGO}<span>Edital no Ponto<i>.</i></span></a>
  <nav class="mn" id="mn" aria-label="Menu principal">
   {a('/#concursos', 'Concursos', 'concursos')}
   {a('/metodo/', 'Como fazemos', 'metodo')}
   {a('/conteudos/', 'Conteúdo grátis', 'conteudos')}
   {a('/metodo/#achou-um-erro', 'Achou um erro?', 'erro')}
  </nav>
  <a class="b b-or" href="/#concursos">Encontrar meu concurso</a>
  <button class="mn-t" id="mn-t" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="mn">{I_MENU}</button>
 </div>
</header>
"""


def rodape(produtos):
    areas = sorted({p["area"] for p in produtos}, key=lambda k: AREAS.get(k, k))
    links_area = "".join(f'<li><a href="/?area={k}#concursos">{e(AREAS.get(k, k))}</a></li>' for k in areas)
    links_prod = "".join(f'<li><a href="/{p["slug"]}/">{e(p["sigla"])} · {e(p["cargo"])}</a></li>' for p in ordenar(produtos)[:6])
    return f"""<footer class="fo">
 <div class="w">
  <div class="fo-in">
   <div>
    <a class="logo" href="/">{LOGO}<span>Edital no Ponto<i>.</i></span></a>
    <p>O que cai, do jeito que cai. Apostilas e kits de concurso em PDF, feitos a partir do edital oficial.</p>
    <p><a href="{FB}" rel="noopener">facebook.com/editalnoponto</a></p>
   </div>
   <div><h4>Concursos</h4><ul>{links_prod}</ul></div>
   <div><h4>Por área</h4><ul>{links_area}<li><a href="/#concursos">Ver todos</a></li></ul></div>
   <div><h4>Edital no Ponto</h4><ul>
    <li><a href="/metodo/">Como fazemos cada material</a></li>
    <li><a href="/metodo/#achou-um-erro">Achou um erro?</a></li>
    <li><a href="/conteudos/">Conteúdo grátis</a></li>
    <li><a href="/materiais/mini-simulado-gratis-pm-sp.pdf" data-lead="mini-simulado-pm-sp">Mini-simulado grátis (PDF)</a></li>
   </ul></div>
  </div>
  <div class="legal">Edital no Ponto · material independente de estudo, sem vínculo com os órgãos públicos, as bancas organizadoras ou os autores citados. Confira sempre o edital oficial. Nenhum material garante aprovação. Pagamento processado pela Hotmart.</div>
 </div>
</footer>
"""


def fim(scripts=""):
    return f'{scripts}<script src="/assets/catalogo.js" defer></script>\n</body>\n</html>\n'


def ordenar(produtos):
    return sorted(produtos, key=lambda p: p.get("prova") or "9999")


def menor_preco(p):
    return min(o["preco"] for o in p["ofertas"])


def card(p):
    tags = f'<span class="tg or">{e(p["banca"])}</span><span class="tg">{e(p["uf"])}</span><span class="tg">{e(AREAS.get(p["area"], p["area"]))}</span>'
    dt = (f'<p class="dt">{I_CAL}Prova: {data_br(p["prova"])} <em></em></p>' if p.get("prova") else
          '<p class="dt">Data da prova a definir</p>')
    a_partir = "a partir de" if len(p["ofertas"]) > 1 else "por"
    alt = f'Capa: {p["titulo"]}, {p["sigla"]} {p["ano"]}'
    txt = " ".join([p["sigla"], p["orgao"], p["cargo"], p["banca"], UFS.get(p["uf"], ""), " ".join(p.get("materias", [])), p.get("busca", "")])
    return f"""<article class="card" data-area="{p['area']}" data-banca="{p['banca_id']}" data-uf="{p['uf']}" data-nivel="{p['nivel']}" data-prova="{p.get('prova','')}" data-preco="{menor_preco(p)}" data-nome="{e(p['sigla'])}" data-add="{p.get('adicionado','')}" data-txt="{e(txt)}">
 <div class="cv"><img src="{p['capa']}" width="{p['capa_w']}" height="{p['capa_h']}" alt="{e(alt)}" loading="lazy"></div>
 <div class="bd">
  <div class="tags">{tags}</div>
  <h3><a href="/{p['slug']}/">{e(p['sigla'])} {p['ano']} · {e(p['cargo'])}</a></h3>
  <p class="cg">{e(p['titulo'])}</p>
  {dt}
  <div class="ft"><div class="pr"><small>{a_partir}</small><b>{preco(menor_preco(p))}</b></div><span class="go">Ver material →</span></div>
 </div>
</article>"""


def filtro(nome, legenda, itens, rotulos):
    cont = {}
    for v in itens:
        cont[v] = cont.get(v, 0) + 1
    ops = "".join(
        f'<label class="ck"><input type="checkbox" name="{nome}" value="{e(k)}"> {e(rotulos.get(k, k))} <small>{n}</small></label>'
        for k, n in sorted(cont.items(), key=lambda kv: rotulos.get(kv[0], kv[0])))
    return f'<fieldset><legend>{legenda}</legend>{ops}</fieldset>'


METODO = [
    ("Edital primeiro", "Sem o edital oficial em mãos, o material não começa. Cada capítulo é ligado a um item do conteúdo programático ou da bibliografia."),
    ("Só fontes oficiais", "Leis no texto oficial (planalto.gov.br), normas do próprio órgão e os livros que o edital indica. Nada copiado de cursinho."),
    ("Toda afirmação tem fonte", "Cada regra, prazo ou número tem a sua fonte registrada. O que não tem fonte sai do material."),
    ("Revisão independente", "Um segundo revisor confere cada trecho contra a fonte e resolve as questões sem ver o gabarito."),
    ("Testado com provas da banca", "Comparamos o material com provas anteriores da mesma banca para achar e cobrir lacunas."),
    ("Achou um erro? 48 horas", "Canal direto para avisar. Corrigimos em até 48 horas e quem comprou recebe a nova versão sem custo."),
]

FAQ_GERAL = [
    ("O material é oficial?", "Não. É um material independente de estudo, feito a partir do edital oficial, sem vínculo com os órgãos públicos nem com as bancas. Confira sempre o edital."),
    ("Como recebo depois de pagar?", "O pagamento é feito pela Hotmart, por Pix ou cartão. Assim que ele é confirmado, você recebe o acesso aos PDFs por e-mail."),
    ("Tem garantia?", "Sim. Todos os materiais têm garantia de 7 dias pela Hotmart: se não gostar, pede o reembolso por lá."),
    ("O material cobre a prova inteira?", "Depende do concurso, e a página de cada material diz exatamente quais matérias e quantas questões ele cobre. Preferimos ir a fundo no que mais pesa na prova a fazer um calhamaço raso."),
    ("E se o edital mudar?", "Se houver retificação que afete o conteúdo, atualizamos o material e enviamos a nova versão sem custo para quem comprou."),
    ("Achei um erro. O que faço?", "Mande uma mensagem para a nossa página no Facebook. Corrigimos em até 48 horas e você recebe a versão corrigida."),
]


def home(produtos, posts):
    ps = ordenar(produtos)
    n = len(ps)
    bancas = len({p["banca_id"] for p in ps})
    ufs = len({p["uf"] for p in ps})
    questoes = sum(p.get("questoes", 0) for p in ps)
    fan = "".join(f'<a href="/{p["slug"]}/" tabindex="-1" aria-hidden="true"><img src="{p["capa"]}" width="{p["capa_w"]}" height="{p["capa_h"]}" alt=""></a>' for p in ps[:3][::-1])
    atalhos = "".join(f'<a href="/?area={k}#concursos" data-atalho="area={k}">{e(AREAS[k])}</a>' for k in sorted({p["area"] for p in ps}, key=lambda k: AREAS[k]))
    atalhos += "".join(f'<a href="/?banca={b}#concursos" data-atalho="banca={b}">{e(nm)}</a>' for b, nm in sorted({(p["banca_id"], p["banca"]) for p in ps}))
    filtros = (filtro("area", "Área", [p["area"] for p in ps], AREAS)
               + filtro("banca", "Banca", [p["banca_id"] for p in ps], {p["banca_id"]: p["banca"] for p in ps})
               + filtro("uf", "Estado", [p["uf"] for p in ps], UFS)
               + filtro("nivel", "Escolaridade", [p["nivel"] for p in ps], NIVEIS))
    cards = "\n".join(card(p) for p in ps)
    metodo = "".join(f'<div><span class="n">{i+1}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(METODO))
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in FAQ_GERAL)
    posts_html = "".join(f'<a class="pc" href="{u}"><span class="kick">{e(k)}</span><h3>{e(t)}</h3><p>{e(d)}</p><span class="lk">Ler agora →</span></a>' for u, k, t, d in posts)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "name": "Edital no Ponto", "url": DOM + "/", "logo": DOM + "/apple-touch-icon.png", "sameAs": [FB]},
        {"@type": "WebSite", "name": "Edital no Ponto", "url": DOM + "/",
         "potentialAction": {"@type": "SearchAction", "target": DOM + "/?q={q}#concursos", "query-input": "required name=q"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in FAQ_GERAL]}]}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    s = head("Edital no Ponto · apostilas e kits de concurso feitos a partir do edital",
             "Apostilas e kits de concurso em PDF, feitos a partir do edital oficial: linguagem simples, questões comentadas no estilo da banca e foco no que mais pesa na prova.",
             "/", extra=extra)
    s += topo("concursos")
    s += f"""<section class="hero">
 <div class="w hero-in">
  <div>
   <span class="kick">Apostilas e kits de concurso em PDF</span>
   <h1>O que cai, <em>do jeito que cai.</em></h1>
   <p class="lead">Material feito a partir do edital oficial do seu concurso, em linguagem simples, com questões comentadas no estilo da banca e foco no que mais pesa na prova.</p>
   <form class="sbox" id="hero-busca" role="search" action="/#concursos">
    {I_LUPA}<label class="sr" for="q1">Buscar concurso</label>
    <input id="q1" name="q" type="search" data-busca placeholder="Ex.: PM, professor, Vunesp, SP" autocomplete="off">
    <button class="b b-nv" type="submit">Buscar</button>
   </form>
   <div class="qk"><span>Atalhos:</span>{atalhos}</div>
  </div>
  <div class="fan">{fan}</div>
 </div>
</section>
<section class="stats" aria-label="O catálogo em números">
 <div class="w"><div class="stats-in">
  <div class="stat"><b>{n}</b><span>{'concurso' if n == 1 else 'concursos'} no catálogo</span></div>
  <div class="stat"><b>{bancas}</b><span>{'banca' if bancas == 1 else 'bancas'} · {ufs} {'estado' if ufs == 1 else 'estados'}</span></div>
  <div class="stat"><b>{questoes}</b><span>questões comentadas</span></div>
  <div class="stat"><b>48 h</b><span>para corrigir um erro avisado</span></div>
 </div></div>
</section>

<main>
<section class="sec" id="concursos">
 <div class="w">
  <div class="sh"><div><span class="kick">Catálogo</span><h2>Encontre o material do seu concurso</h2><p>Cada material é feito para um edital específico: as matérias, o cargo e o jeito de cobrar daquela banca.</p></div></div>
  <div class="cat">
   <aside class="flt" id="flt" aria-label="Filtros">
    {filtros}
    <button type="button" class="clr" id="limpar">Limpar filtros</button>
   </aside>
   <div>
    <div class="bar">
     <div class="in"><label class="sr" for="q2">Filtrar a lista</label><input id="q2" type="search" data-busca placeholder="Filtrar: PM, professor, Vunesp..."><button type="button" class="b b-ln flt-t" id="flt-t" aria-expanded="false" aria-controls="flt">Filtros</button></div>
     <span class="cnt" id="cnt" aria-live="polite"><b>{n}</b> materiais</span>
     <label class="sr" for="ordem">Ordenar</label>
     <select id="ordem"><option value="prova">Prova mais próxima</option><option value="novos">Mais novos</option><option value="preco">Menor preço</option><option value="az">A a Z</option></select>
    </div>
    <div class="grid" id="grid">
{cards}
    </div>
    <div class="empty" id="vazio" hidden><h3>Ainda não temos material para essa busca</h3><p>Novos concursos entram no catálogo com frequência. Diga qual é o seu e avisamos quando sair.</p><p><a class="b b-nv" href="{FB}" rel="noopener">Pedir meu concurso</a></p></div>
    <div class="ask"><div><h3>Não achou o seu concurso?</h3><p>Conte qual é pela nossa página no Facebook. Os pedidos ajudam a decidir os próximos materiais.</p></div><a class="b b-or" href="{FB}" rel="noopener">Pedir meu concurso</a></div>
   </div>
  </div>
 </div>
</section>

<section class="sec sec-alt" id="como-fazemos">
 <div class="w">
  <div class="sh"><div><span class="kick">Nosso método</span><h2>Como fazemos cada material</h2><p>Seis regras que todo material segue antes de ir para a vitrine.</p></div><a class="lk" href="/metodo/">Ver o método completo →</a></div>
  <div class="mt">{metodo}</div>
 </div>
</section>

<section class="sec">
 <div class="w">
  <div class="sh"><div><span class="kick">Sem complicação</span><h2>Como funciona a compra</h2></div></div>
  <div class="steps">
   <div class="st"><h3>Escolha o material</h3><p>Veja na página do concurso o que vem dentro, quais matérias cobre e as páginas de amostra.</p></div>
   <div class="st"><h3>Pague pela Hotmart</h3><p>Pix ou cartão, no ambiente seguro da Hotmart. Você não precisa criar senha aqui.</p></div>
   <div class="st"><h3>Receba na hora</h3><p>Assim que o pagamento é confirmado, o acesso aos PDFs chega no seu e-mail. Estude no celular ou imprima.</p></div>
  </div>
  <div class="seals"><span>{I_OK}Garantia de 7 dias</span><span>{I_OK}Pix ou cartão</span><span>{I_OK}Acesso imediato</span><span>{I_OK}Correções sem custo</span></div>
 </div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">
  <div class="gift">
   <div><span class="kick">Grátis · PM-SP</span><h3>Mini-simulado com 10 questões comentadas</h3><p>Estilo Vunesp, com o comentário de cada alternativa. PDF para baixar, sem cadastro.</p></div>
   <a class="b b-nv" href="/materiais/mini-simulado-gratis-pm-sp.pdf" data-lead="mini-simulado-pm-sp" download>Baixar o PDF grátis</a>
  </div>
 </div>
</section>

<section class="sec sec-alt">
 <div class="w">
  <div class="sh"><div><span class="kick">Para estudar hoje</span><h2>Conteúdo grátis</h2><p>Guias de prova, dicas e quizzes, sempre a partir do edital.</p></div><a class="lk" href="/conteudos/">Ver todos →</a></div>
  <div class="posts">{posts_html}</div>
 </div>
</section>

<section class="sec">
 <div class="w">
  <div class="sh"><div><span class="kick">Dúvidas</span><h2>Perguntas frequentes</h2></div></div>
  <div class="faq">{faq}</div>
 </div>
</section>
</main>
"""
    s += rodape(produtos) + fim()
    return s


def metodo_page(produtos):
    itens = "".join(f'<div><span class="n">{i+1}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(METODO))
    s = head("Como fazemos cada material · Edital no Ponto",
             "Edital primeiro, só fontes oficiais, toda afirmação com fonte, revisão independente, teste com provas da banca e erro corrigido em 48 horas.",
             "/metodo/")
    s += topo("metodo")
    s += f"""<section class="ph"><div class="w">
 <p class="crumb"><a href="/">Início</a> › Como fazemos</p>
 <h1>Como fazemos cada material</h1>
 <p class="lead">Não basta ser barato e fácil de ler: o material precisa estar certo. Por isso todo material do Edital no Ponto passa pelas mesmas seis regras antes de ir para a vitrine.</p>
</div></section>
<main>
<section class="sec"><div class="w"><div class="mt">{itens}</div></div></section>
<section class="sec sec-alt"><div class="w prose">
 <h2 style="margin-top:0">Na prática, passo a passo</h2>
 <ol>
  <li><b>Lemos o edital inteiro</b>: cargo, matérias, número de questões de cada uma, bibliografia, data de corte da legislação e regras de eliminação.</li>
  <li><b>Escolhemos o foco</b>: as matérias que mais pesam na prova e que mais eliminam candidatos. A página de cada material diz exatamente o que ele cobre e o que fica de fora.</li>
  <li><b>Escrevemos a partir da fonte</b>: lei seca no site oficial, normas do órgão, livros da bibliografia. Cada tópico traz a ideia em uma frase, a explicação, um exemplo, como a banca cobra e a pegadinha.</li>
  <li><b>Conferimos tudo de novo</b>: uma revisão independente compara cada trecho com a fonte; contas são refeitas; questões são resolvidas sem olhar o gabarito.</li>
  <li><b>Testamos contra provas anteriores</b> da mesma banca e corrigimos as lacunas antes de publicar.</li>
  <li><b>Publicamos com número de versão</b> (v1.0, v1.1...). Cada correção gera uma nova versão, enviada sem custo para quem comprou.</li>
 </ol>
 <h2>O que você não vai encontrar aqui</h2>
 <ul class="no-list">
  <li>Material copiado de cursinhos ou de outras apostilas.</li>
  <li>Promessa de aprovação. Nenhum material garante isso; o que garantimos é conteúdo certo e alinhado ao edital.</li>
  <li>Depoimentos inventados ou preço "de R$ 197 por R$ 25". O preço é o preço.</li>
  <li>Calhamaço de 800 páginas que ninguém termina.</li>
 </ul>
</div></section>
<section class="sec" id="achou-um-erro"><div class="w prose">
 <span class="kick">Canal aberto</span>
 <h2 style="margin-top:.2em">Achou um erro?</h2>
 <p>Errar é possível; deixar o erro lá, não. Se você encontrou algo errado ou desatualizado em qualquer material:</p>
 <ol>
  <li>Mande uma mensagem para a <a href="{FB}" rel="noopener">nossa página no Facebook</a>.</li>
  <li>Diga o nome do material, a página e o que está errado (uma foto ou print ajuda).</li>
  <li>Conferimos com a fonte oficial e, se for erro, corrigimos em até <b>48 horas</b>.</li>
 </ol>
 <div class="callout">Quem comprou recebe a nova versão sem custo. A correção também entra no registro de versões do material.</div>
 <p><a class="b b-nv" href="{FB}" rel="noopener">Avisar um erro pelo Facebook</a></p>
</div></section>
</main>
"""
    s += rodape(produtos) + fim()
    return s


def produto_page(p, produtos):
    url = f"/{p['slug']}/"
    nome = f"{p['sigla']} {p['ano']} · {p['cargo']}"
    ofertas = p["ofertas"]
    destaque = next((o for o in ofertas if o.get("destaque")), ofertas[-1])
    total = sum(d["q"] for d in p.get("distribuicao", [])) or 1
    cores = ["#14365d", "#1d5a96", "#e0702a", "#c4581c", "#2e7d9a", "#6a4c93"]
    barra, legenda, ci = "", "", 0
    for d in p.get("distribuicao", []):
        cor = cores[ci % len(cores)] if d["inclui"] else "#b7c0cc"
        ci += 1 if d["inclui"] else 0
        pct = 100 * d["q"] / total
        barra += f'<div style="width:{pct:.2f}%;background:{cor}" title="{e(d["materia"])}: {d["q"]} questões"></div>'
        legenda += f'<li><i style="background:{cor}"></i>{e(d["materia"])} <b>{d["q"]}</b>{"" if d["inclui"] else " <small>(não incluída)</small>"}</li>'
    fatos = "".join(f'<div><b>{e(n)}</b><span>{e(t)}</span></div>' for n, t in p.get("fatos", []))
    mods = "".join(f'<div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in p.get("modulos", []))
    kit = "".join(f'<div class="ki"><img src="{img}" alt="Capa: {e(t)}" loading="lazy"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for img, t, d in p.get("kit", []))
    amostras = "".join(f'<figure><img src="{img}" alt="{e(c)}" loading="lazy"><figcaption>{e(c)}</figcaption></figure>' for img, c in p.get("amostras", []))
    planos = ""
    for o in ofertas:
        inc = "".join(f"<li>{e(x)}</li>" for x in o.get("inclui", []))
        nao = "".join(f'<li class="no">{e(x)}</li>' for x in o.get("nao_inclui", []))
        top = '<span class="best">Mais completo</span>' if o.get("destaque") and len(ofertas) > 1 else ""
        cls = "b-or" if o.get("destaque") else "b-ln"
        planos += f"""<div class="plan{' on' if o.get('destaque') else ''}">{top}<h3>{e(o['nome'])}</h3><div class="vl">{preco(o['preco'])}</div><p class="note">Pagamento único · PDF</p><ul>{inc}{nao}</ul>
<a class="b {cls}" href="{o['checkout']}" target="_blank" rel="noopener" data-produto="{e(p['sigla'])} {e(o['nome'])}">Quero {e(o['nome'].lower())}</a></div>"""
    faq_itens = list(p.get("faq", [])) + [q for q in FAQ_GERAL if q[0] in ("Como recebo depois de pagar?", "Tem garantia?", "E se o edital mudar?", "Achei um erro. O que faço?")]
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in faq_itens)
    ld = {"@context": "https://schema.org", "@type": "Product", "name": p["titulo"], "description": p["resumo"],
          "image": DOM + p["capa"], "brand": {"@type": "Brand", "name": "Edital no Ponto"},
          "offers": [{"@type": "Offer", "name": o["nome"], "price": f"{o['preco']:.2f}", "priceCurrency": "BRL",
                      "availability": "https://schema.org/InStock", "url": DOM + url} for o in ofertas]}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    s = head(f"{p['titulo']} · {p['sigla']} {p['ano']} · Edital no Ponto", p["resumo"], url,
             noindex=p.get("noindex", False), view_content=True, extra=extra)
    s += topo()
    prova = f"Prova em {data_br(p['prova'])}" if p.get("prova") else "Data da prova a definir"
    cob = f'<div class="stamp">Cobre<b>{p["cobertura_pct"]}%</b>da prova objetiva</div>' if p.get("cobertura_pct") else ""
    s += f"""<section class="pp-h"><div class="w pp-in">
 <div>
  <p class="crumb"><a href="/">Início</a> › <a href="/?area={p['area']}#concursos">{e(AREAS.get(p['area'], p['area']))}</a> › {e(p['sigla'])}</p>
  <div class="tags"><span class="tg or">{e(p['banca'])}</span><span class="tg">{e(UFS.get(p['uf'], p['uf']))}</span><span class="tg">{e(p['cargo'])}</span></div>
  <h1>{e(p.get('h1', p['titulo']))}</h1>
  <p class="lead">{e(p.get('lead', p['resumo']))}</p>
  <div class="pp-cta"><a class="b b-or" href="#oferta">Ver opções a partir de {preco(menor_preco(p))}</a><span>{I_CAL} {prova}</span></div>
  <p class="pp-sm">PDF com acesso imediato · Pix ou cartão · garantia de 7 dias</p>
 </div>
 <div class="pp-book"><img src="{p['capa']}" width="{p['capa_w']}" height="{p['capa_h']}" alt="Capa: {e(p['titulo'])}">{cob}</div>
</div></section>
<main>
"""
    if p.get("distribuicao"):
        s += f"""<section class="sec"><div class="w">
 <div class="sh"><div><span class="kick">Raio-x da prova</span><h2>Onde estão as questões</h2><p>{e(p.get('distribuicao_txt', ''))}</p></div></div>
 <div class="dist">{barra}</div><ul class="dist-l">{legenda}</ul>
 {f'<div class="facts">{fatos}</div>' if fatos else ''}
 <p class="note">Conforme o {e(p.get('edital_ref', 'edital oficial'))}.</p>
</div></section>
"""
    if mods:
        s += f'<section class="sec sec-alt"><div class="w"><div class="sh"><div><span class="kick">Conteúdo</span><h2>O que tem dentro</h2><p>Cada capítulo é ligado a um item do edital.</p></div></div><div class="mods">{mods}</div></div></section>\n'
    if kit:
        s += f'<section class="sec"><div class="w"><div class="sh"><div><span class="kick">O kit</span><h2>Estudar, treinar, revisar</h2></div></div><div class="kit">{kit}</div></div></section>\n'
    if amostras:
        s += f'<section class="sec sec-alt"><div class="w"><div class="sh"><div><span class="kick">Amostra</span><h2>Veja por dentro</h2></div></div><div class="smp">{amostras}</div></div></section>\n'
    metodo = "".join(f'<div><span class="n">{i+1}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(METODO[:3] + METODO[5:]))
    s += f"""<section class="sec"><div class="w"><div class="sh"><div><span class="kick">Confiança</span><h2>Como garantimos o conteúdo</h2></div><a class="lk" href="/metodo/">Ver o método completo →</a></div><div class="mt mt4">{metodo}</div></div></section>
<section class="sec offer" id="oferta"><div class="w">
 <div class="sh" style="justify-content:center;text-align:center"><div><span class="kick">Escolha</span><h2 style="color:#fff">Como você quer se preparar</h2></div></div>
 <div class="plans n{len(ofertas)}">{planos}</div>
 <p class="note" style="color:#c9d6e6;text-align:center;margin-top:20px">Pagamento seguro pela Hotmart, por Pix ou cartão. Garantia de 7 dias: se não gostar, pede o reembolso por lá.</p>
</div></section>
<section class="sec"><div class="w"><div class="sh"><div><span class="kick">Dúvidas</span><h2>Perguntas frequentes</h2></div></div><div class="faq">{faq}</div>
<p class="note" style="margin-top:26px">Material independente de estudo, sem vínculo com {e(p.get('sem_vinculo', 'o órgão ou a banca'))}. Informações conforme o {e(p.get('edital_ref', 'edital oficial'))}; confira sempre o edital oficial. Nenhum material garante aprovação.</p></div></section>
</main>
<div class="sticky" role="region" aria-label="Comprar"><span><b>{e(p['sigla'])}</b> {e(destaque['nome'])} · {preco(destaque['preco'])}</span><a class="b b-or" href="{destaque['checkout']}" target="_blank" rel="noopener" data-produto="{e(p['sigla'])} {e(destaque['nome'])}">Comprar</a></div>
"""
    s += rodape(produtos) + fim()
    return s


POSTS = [
    ("/conteudos/prova-pm-sp-2027/", "Guia da prova · PM-SP", "PM-SP 2027: como é a prova de Aluno-Soldado e por onde começar", "60 questões, redação e mínimo de 30 acertos. Veja quanto vale cada matéria e qual estudar primeiro."),
    ("/conteudos/quiz-pm-sp-01/", "Quiz · PM-SP", "Quiz do Edital #1: você acerta estas 3 da PM-SP?", "Crase, colocação do pronome e porcentagem, com resposta explicada na hora."),
    ("/conteudos/virgula-na-prova-da-vunesp/", "Dica de Português", "Vírgula: os usos que mais aparecem na prova", "Enumeração, vocativo, aposto, termo deslocado e a regra de ouro: nunca separe o sujeito do verbo."),
    ("/conteudos/seduc-sp-gestao-de-sala-de-aula/", "Guia da prova · SEDUC-SP", "SEDUC-SP 2027: o que cai em Gestão de Sala de Aula", "Os 10 temas do edital, os 4 livros da bibliografia e os capítulos que a FGV vai cobrar."),
]


def escrever(rel, conteudo):
    caminho = os.path.join(RAIZ, rel)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("gerado:", rel)


def main():
    cat = json.load(open(os.path.join(FAB, "catalogo.json"), encoding="utf-8"))
    produtos = [p for p in cat["produtos"] if not p.get("oculto")]
    escrever("index.html", home(produtos, POSTS))
    escrever("metodo/index.html", metodo_page(produtos))
    for p in produtos:
        if p.get("pagina") == "gerada":
            escrever(f"{p['slug']}/index.html", produto_page(p, produtos))
    exemplo = os.path.join(FAB, "exemplo-produto.json")
    if os.path.exists(exemplo):
        escrever("modelo-produto/index.html", produto_page(json.load(open(exemplo, encoding="utf-8")), produtos))
    hoje = datetime.date.today().isoformat()
    urls = ["/", "/metodo/", "/conteudos/"] + [f"/{p['slug']}/" for p in ordenar(produtos)] + [u for u, *_ in POSTS]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"<url><loc>{DOM}{u}</loc><lastmod>{hoje}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    escrever("sitemap.xml", sm)


if __name__ == "__main__":
    main()
