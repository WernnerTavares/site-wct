"""Gera o site estático da WCT Engenharia.

Uso:
  python3 build.py            -> gera ../docs (versão de produção, links limpos)
  python3 build.py --previa D -> gera a pasta D com links para index.html (prévia sem servidor)

Textos e dados ficam em conteudo.py. A silhueta de edifícios é a oficial da papelaria
(skyline.py, semente 42, mesma rampa da folha timbrada e dos slides).
"""
import datetime, html, json, os, random, shutil, sys

import skyline as SK
from conteudo import SITE, D, NAV, PUBLICOS, ETAPAS, CREDENCIAIS, CURSOS, SERVICOS

HERE = os.path.dirname(os.path.abspath(__file__))
PREVIA = '--previa' in sys.argv
OUT = sys.argv[sys.argv.index('--previa') + 1] if PREVIA else os.path.join(HERE, '..', 'docs')
ANO = datetime.date.today().year
VER = datetime.date.today().strftime('%Y%m%d')
e = html.escape
SEARCH = ('<meta name="claude:search" content="Prévia do site institucional da WCT Engenharia, empresa de perícias, laudos e consultoria condominial. '
          'Páginas de serviços, sobre e contato com formulário que abre o WhatsApp. Visual branco e grafite com acentos vermelhos e silhueta de edifícios.">\n')
BANNER = ('<div style="background:#3D1217;color:#fff;font-size:13px;text-align:center;padding:7px 12px">'
          'Prévia para aprovação: estas mudanças ainda não estão no ar em www.wct.eng.br</div>\n')
nb = lambda t: ' · '.join(f'<span class="nw">{html.escape(p)}</span>' for p in t.split(' · '))


# ---------- silhueta ----------
def _sky_paths():
    W, H = 1600.0, 270.0
    env = SK.ramp(0.18, 1.0, 0.15, 0.9)
    r = random.Random(42)
    b = SK._layer(W, H, r, env, 0.5, 0.97, H * 0.12, H * 0.3, H * 0.02, H * 0.09, 0.06)
    f = SK._layer(W, H, r, lambda t: env(t) * 0.62, 0.4, 0.95, H * 0.12, H * 0.28, H * 0.04, H * 0.2, 0.2)
    p = lambda rects: ''.join(f'M{x:.1f} {y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}z' for x, y, w, h in rects)
    return p(b), p(f)

SKY_B, SKY_F = _sky_paths()

def sky(scroll=True):
    cls = 'sky scroll' if scroll else 'sky'
    return (f'<div class="{cls}" aria-hidden="true"><svg viewBox="0 0 1600 270" preserveAspectRatio="xMaxYMax slice" '
            f'focusable="false"><path class="b" d="{SKY_B}"/><path class="f" d="{SKY_F}"/></svg></div>')


# ---------- links ----------
class Ctx:
    def __init__(self, depth, absolute=False):
        self.depth, self.absolute = depth, absolute

    @property
    def pre(self):
        if self.absolute:
            return '/'
        return '../' * self.depth

    def url(self, slug='', anchor=''):
        if PREVIA:
            u = self.pre + (f'{slug}/index.html' if slug else 'index.html')
        else:
            u = self.pre + (f'{slug}/' if slug else '')
            if not u:
                u = './'
        return u + anchor

    def asset(self, path):
        return f'{self.pre}assets/{path}'


def zap(uf, msg='Olá! Vim pelo site da WCT Engenharia.'):
    from urllib.parse import quote
    return f'https://wa.me/{D["zap"][uf]["num"]}?text={quote(msg)}'


# ---------- retrato ----------
ALT_FOTO = 'Engenheiro civil Wernner Castro Tavares, responsável técnico da WCT Engenharia'

def foto(c):
    a = lambda n: c.asset('img/' + n)
    s = '(max-width: 860px) 80vw, 440px'
    return (f'<figure class="retrato"><picture>'
            f'<source type="image/webp" srcset="{a("wernner-castro-tavares-480.webp")} 480w, {a("wernner-castro-tavares-800.webp")} 800w" sizes="{s}">'
            f'<img src="{a("wernner-castro-tavares-800.jpg")}" srcset="{a("wernner-castro-tavares-480.jpg")} 480w, {a("wernner-castro-tavares-800.jpg")} 800w" '
            f'sizes="{s}" width="800" height="1000" alt="{ALT_FOTO}" loading="lazy" decoding="async"></picture></figure>')

def rosto(c):
    return (f'<picture><source type="image/webp" srcset="{c.asset("img/wernner-rosto.webp")}">'
            f'<img src="{c.asset("img/wernner-rosto.jpg")}" width="88" height="88" alt="" decoding="async"></picture>')


# ---------- blocos comuns ----------
def header(c, current):
    items = ''.join(
        f'<li><a href="{c.url(slug)}"{" aria-current=\"page\"" if slug == current else ""}>{e(lbl)}</a></li>'
        for lbl, slug in NAV)
    return f'''<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="top">
  <div class="wrap">
    <a class="logo" href="{c.url()}" aria-label="WCT Engenharia, página inicial"><img src="{c.asset('img/wct-logo-horizontal.svg')}" alt="WCT Engenharia" width="184" height="51"></a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="menu"><i></i>Menu</button>
    <nav class="menu" id="menu" aria-label="Principal">
      <ul>{items}</ul>
      <a class="btn btn-red" href="{c.url('contato')}"{' aria-current="page"' if current == 'contato' else ''}>Contato</a>
    </nav>
  </div>
</header>'''


def cta(c, titulo='Precisa de um diagnóstico técnico?',
        texto='Conte o que está acontecendo. Quem responde é o próprio engenheiro responsável.'):
    z = D['zap']
    return f'''<section class="cta" aria-labelledby="cta-t">
  <div class="wrap">
    <div>
      <span class="kicker">Atendimento</span>
      <h2 id="cta-t">{e(titulo)}</h2>
      <p class="lead" style="margin-top:16px">{e(texto)}</p>
    </div>
    <div class="btns">
      <a class="btn btn-red" href="{zap('DF')}" rel="noopener"><span>WhatsApp Brasília</span><b>{z['DF']['texto']}</b></a>
      <a class="btn btn-red" href="{zap('GO')}" rel="noopener"><span>WhatsApp Goiânia</span><b>{z['GO']['texto']}</b></a>
      <a class="btn btn-line arrow" href="{c.url('contato')}">Formulário de contato</a>
    </div>
  </div>
</section>
{sky()}'''


def footer(c):
    z = D['zap']
    svcs = ''.join(f'<li><a href="{c.url(s["slug"])}">{e(s["nav"] if s["nav"] != "Projetos" else "Projetos estruturais")}</a></li>' for s in SERVICOS)
    return f'''<footer class="foot">
  <div class="wrap">
    <div class="brand">
      <img src="{c.asset('img/wct-logo-horizontal-negativo.svg')}" alt="WCT Engenharia" width="184" height="51">
      <p>{e(D['descritor'])}</p>
      <p>{e(D['equipe'])}</p>
      <p>{e(D['local'])}</p>
    </div>
    <nav aria-label="Serviços"><h2>Serviços</h2><ul>{svcs}</ul></nav>
    <div><h2>Contato</h2><ul>
      <li><a href="{zap('DF')}" rel="noopener">WhatsApp DF {z['DF']['texto']}</a></li>
      <li><a href="{zap('GO')}" rel="noopener">WhatsApp GO {z['GO']['texto']}</a></li>
      <li><a href="mailto:{D['email']}">{D['email']}</a></li>
      <li><a href="https://www.instagram.com/{D['instagram']}/" rel="noopener">Instagram @{D['instagram']}</a></li>
    </ul></div>
    <div><h2>Empresa</h2><ul>
      <li><a href="{c.url('sobre')}">Sobre a WCT</a></li>
      <li>{e(D['razao'])}</li>
      <li>CNPJ {D['cnpj']}</li>
      <li>Responsável técnico: Eng. Civil {e(D['resp'])}</li>
      <li>{nb(D['crea'])}</li>
    </ul></div>
    <div class="legal"><span>© {ANO} {e(D['razao'])}</span><span>Este site não usa cookies. <a href="{c.url('contato', '#privacidade')}">Privacidade</a></span></div>
  </div>
</footer>'''


def jsonld_org():
    return {
        '@context': 'https://schema.org',
        '@type': 'ProfessionalService',
        '@id': SITE + '/#empresa',
        'name': D['empresa'],
        'legalName': D['razao'],
        'taxID': D['cnpj'],
        'url': SITE + '/',
        'logo': SITE + '/assets/img/wct-logo-vertical.png',
        'image': SITE + '/assets/img/og-wct.png',
        'description': 'Perícias, laudos técnicos e consultoria de engenharia para condomínios em Goiânia e Brasília, com equipe multidisciplinar para obras e reformas.',
        'email': D['email'],
        'telephone': '+55-61-98177-8172',
        'contactPoint': [
            {'@type': 'ContactPoint', 'telephone': '+55-61-98177-8172', 'contactType': 'customer service', 'areaServed': 'BR-DF', 'availableLanguage': 'pt-BR'},
            {'@type': 'ContactPoint', 'telephone': '+55-62-99342-3774', 'contactType': 'customer service', 'areaServed': 'BR-GO', 'availableLanguage': 'pt-BR'},
        ],
        'areaServed': [
            {'@type': 'City', 'name': 'Goiânia'}, {'@type': 'City', 'name': 'Brasília'},
            {'@type': 'State', 'name': 'Goiás'}, {'@type': 'State', 'name': 'Distrito Federal'},
        ],
        'founder': {'@type': 'Person', 'name': D['resp'], 'jobTitle': 'Engenheiro civil e perito',
                    'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'Universidade de Brasília'}},
        'knowsAbout': ['Perícia de engenharia', 'Laudo técnico', 'Inspeção predial', 'Patologia das construções',
                       'Consultoria condominial', 'Avaliação de imóveis', 'Reformas', 'Manutenção predial',
                       'Projeto estrutural', 'Projeto de fundações'],
        'sameAs': [f'https://www.instagram.com/{D["instagram"]}/'],
    }


def page(c, path, title, desc, body, current='', ld=None, robots='index,follow', show_cta=True, cta_txt=None):
    canon = SITE + '/' + (path + '/' if path else '')
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    full_title = title if 'WCT' in title else f'{title} | WCT Engenharia'
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
{SEARCH if PREVIA else ''}<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#414142">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="WCT Engenharia">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/img/og-wct.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{c.asset('img/favicon.svg')}" type="image/svg+xml">
<link rel="icon" href="{c.asset('img/favicon-32.png')}" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{c.asset('img/apple-touch-icon.png')}">
<link rel="preload" href="{c.asset('fonts/ubuntu-regular.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{c.asset('fonts/ubuntu-medium.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{c.asset("css/site.css")}{"" if PREVIA else "?v=" + VER}">
{lds}
</head>
<body>
{BANNER if PREVIA else ''}{header(c, current)}
<main id="conteudo">
{body}
{(cta(c, *cta_txt) if cta_txt else cta(c)) if show_cta else sky()}
</main>
{footer(c)}
<script src="{c.asset("js/site.js")}{"" if PREVIA else "?v=" + VER}" defer></script>
</body>
</html>
'''


def crumbs(c, name):
    return (f'<ol class="crumbs"><li><a href="{c.url()}">Início</a></li><li aria-current="page">{e(name)}</li></ol>')


def breadcrumb_ld(path, name):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': name, 'item': f'{SITE}/{path}/'}]}


# ---------- páginas ----------
def home():
    c = Ctx(0)
    z = D['zap']
    pubs = ''.join(f'<article><h3>{e(t)}</h3><p>{e(p)}</p></article>' for t, p in PUBLICOS)
    def card(s, main):
        tags = ''.join(f'<li>{e(t)}</li>' for t, _ in s['itens']) if main else ''
        return (f'<a class="card{" main" if main else ""}" href="{c.url(s["slug"])}">'
                f'<h3>{e(s["h1"] if main else s["kicker"])}</h3>' + ('' if main else f'<p>{e(s["resumo"])}</p>')
                + (f'<ul class="tags">{tags}</ul>' if tags else '')
                + '<span class="link arrow">Saiba mais</span></a>')
    cards = ''.join(card(s, i < 2) for i, s in enumerate(SERVICOS))
    steps = ''.join(f'<li><h3>{e(t)}</h3><p>{e(p)}</p></li>' for t, p in ETAPAS)
    creds = ''.join(f'<li>{e(x)}</li>' for x in CREDENCIAIS)
    body = f'''<section class="hero" aria-labelledby="h1">
  <div class="wrap">
    <div>
      <span class="kicker">Engenharia diagnóstica</span>
      <h1 id="h1">Perícias, laudos e consultoria para condomínios em Goiânia e Brasília</h1>
      <p class="lead">Diagnóstico técnico de edificações conduzido diretamente pelo engenheiro responsável, com laudos fundamentados nas normas da ABNT e escritos em linguagem clara.</p>
      <div class="btns">
        <a class="btn btn-red arrow" href="{c.url('contato')}">Solicitar atendimento</a>
        <a class="btn btn-line" href="#servicos">Conhecer os serviços</a>
      </div>
      <p class="zap">WhatsApp: <a href="{zap('DF')}" rel="noopener">{z['DF']['texto']}</a> (DF) · <a href="{zap('GO')}" rel="noopener">{z['GO']['texto']}</a> (GO)</p>
    </div>
    <aside class="ficha" aria-label="Responsável técnico">
      <small>Responsável técnico</small>
      <div class="who">{rosto(c)}<div><strong>{e(D['resp'])}</strong><p class="cargo">{e(D['cargo'])}</p></div></div>
      <ul>
        <li>{nb(D['crea'])}</li>
        <li>Pós-graduado em auditoria, avaliação, patologia e perícia</li>
        <li>Formado em engenharia civil pela UnB</li>
      </ul>
      <a class="link arrow" href="{c.url('sobre')}">Conhecer o engenheiro</a>
    </aside>
  </div>
  {sky(scroll=False)}
</section>

<section class="sec dark pub" aria-labelledby="pub-t" style="padding-top:clamp(48px,7vw,88px)">
  <div class="wrap">
    <div class="head"><span class="kicker">Para quem</span><h2 id="pub-t">Diagnóstico técnico para quem precisa decidir com segurança</h2></div>
    <div class="grid g3">{pubs}</div>
  </div>
</section>

<section class="sec" id="servicos" aria-labelledby="svc-t">
  <div class="wrap">
    <div class="head"><span class="kicker">Serviços</span><h2 id="svc-t">Serviços para edificações e condomínios</h2><p class="lead">Perícias, laudos e consultoria condominial são o centro do trabalho. Para obras e reformas, a WCT conta com equipe multidisciplinar. Projetos e fiscalização completam a atuação.</p></div>
    <div class="svc">{cards}</div>
    <p class="svc-mais">Precisa de outro serviço de engenharia civil? <a class="link arrow" href="{c.url('contato')}">Conte o seu caso</a></p>
  </div>
</section>

<section class="sec soft" aria-labelledby="met-t">
  <div class="wrap">
    <div class="head"><span class="kicker">Como funciona</span><h2 id="met-t">Do primeiro contato ao laudo</h2></div>
    <ol class="steps grid g4">{steps}</ol>
  </div>
</section>

<section class="sec" aria-labelledby="rt-t">
  <div class="wrap rt foto">
    {foto(c)}
    <div>
      <span class="kicker">Responsável técnico</span>
      <h2 id="rt-t" class="sr">Responsável técnico</h2>
      <p class="nome">{e(D['resp'])}</p>
      <p class="cargo">{e(D['cargo'])}</p>
      <p class="crea">{nb(D['crea'])}</p>
      <div style="margin-top:22px">
        <p>Na WCT, você fala diretamente com o engenheiro que faz a vistoria e assina o laudo. Nas obras e reformas, ele coordena uma equipe multidisciplinar.</p>
        <p>A experiência em projeto de estruturas e fundações ajuda a ir além do sintoma: entender por que a trinca, o recalque ou a infiltração aconteceram.</p>
      </div>
      <ul class="checks" style="margin-top:26px">{creds}</ul>
      <p style="margin-top:22px"><a class="link arrow" href="{c.url('sobre')}">Formação e cursos</a></p>
    </div>
  </div>
</section>

<section class="sec soft" aria-labelledby="exp-t">
  <div class="wrap feature">
    <div>
      <span class="kicker">Experiência</span>
      <h2 id="exp-t">Obras públicas de segurança viária</h2>
      <p class="big" style="margin-top:18px">Fiscalização de obras de segurança viária para a GOINFRA, por meio do consórcio contratante.</p>
      <p style="margin-top:18px"><a class="link arrow" href="{c.url('fiscalizacao-de-obras')}">Fiscalização de obras</a></p>
    </div>
    <div>
      <span class="kicker">Onde atendemos</span>
      <h2>Goiânia e Brasília</h2>
      <div class="place">
        <div><b>Goiânia (GO)</b><span>e região metropolitana</span></div>
        <div><b>Brasília (DF)</b><span>e entorno</span></div>
      </div>
      <p class="muted" style="margin-top:18px">Outras localidades sob consulta.</p>
    </div>
  </div>
</section>'''
    return page(c, '', 'WCT Engenharia | Perícias, laudos e consultoria condominial em Goiânia e Brasília',
                'Perícias, laudos técnicos e consultoria para condomínios em Goiânia e Brasília, com atendimento direto do engenheiro civil e perito responsável.',
                body, '', [jsonld_org()])


def servico(s):
    c = Ctx(1)
    itens = ''.join(f'<article><h3>{e(t)}</h3><p>{e(p)}</p></article>' for t, p in s['itens'])
    quando = ''.join(f'<li>{e(x)}</li>' for x in s.get('quando', []))
    normas = ''.join(f'<dt>{e(a)}</dt><dd>{e(b)}</dd>' for a, b in s.get('normas', []))
    normas_box = (f'<aside class="normas" aria-label="Referências técnicas"><h3>Referências técnicas</h3><dl>{normas}</dl></aside>' if normas else '')
    sec_quando = ''
    if quando:
        sec_quando = f'''<section class="sec soft" aria-labelledby="q-t">
  <div class="wrap two">
    <div><span class="kicker">Quando contratar</span><h2 id="q-t" style="margin-bottom:24px">Situações comuns</h2><ul class="bul">{quando}</ul></div>
    {normas_box}
  </div>
</section>'''
    elif normas_box:
        sec_quando = f'<section class="sec soft"><div class="wrap two"><div></div>{normas_box}</div></section>'
    dest = ''
    if s.get('destaque'):
        t, p = s['destaque']
        dest = f'''<section class="sec dark" aria-labelledby="d-t">
  <div class="wrap feature">
    <div><span class="kicker">Diferencial</span><h2 id="d-t">{e(t)}</h2></div>
    <p class="big">{e(p)}</p>
  </div>
</section>'''
    faq = ''
    if s.get('faq'):
        qs = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in s['faq'])
        faq = f'''<section class="sec" aria-labelledby="f-t">
  <div class="wrap two">
    <div><span class="kicker">Dúvidas frequentes</span><h2 id="f-t">Perguntas comuns</h2></div>
    <div class="faq">{qs}</div>
  </div>
</section>'''
    outros = ''.join(f'<a class="arrow" href="{c.url(o["slug"])}">{e(o["h1"])}</a>' for o in SERVICOS if o is not s)
    body = f'''<section class="page-head">
  <div class="wrap">
    {crumbs(c, s['kicker'])}
    <span class="kicker">{e(s['kicker'])}</span>
    <h1>{e(s['h1'])}</h1>
    <p class="lead">{e(s['lead'])}</p>
    <div class="btns">
      <a class="btn btn-red arrow" href="{c.url('contato')}">Solicitar atendimento</a>
      <a class="btn btn-line" href="{zap('DF')}" rel="noopener">WhatsApp</a>
    </div>
  </div>
</section>
<section class="sec" aria-labelledby="i-t">
  <div class="wrap">
    <div class="head"><span class="kicker">O que inclui</span><h2 id="i-t">Serviços</h2></div>
    <div class="items">{itens}</div>
  </div>
</section>
{sec_quando}
{dest}
{faq}
<section class="sec{' soft' if not faq and not dest else ''}" style="padding-top:{'0' if faq else 'var(--sec)'}">
  <div class="wrap"><h2 class="sr">Outros serviços</h2><p class="muted" style="margin-bottom:16px">Outros serviços da WCT</p><nav class="others" aria-label="Outros serviços">{outros}</nav></div>
</section>'''
    ld = [breadcrumb_ld(s['slug'], s['kicker']),
          {'@context': 'https://schema.org', '@type': 'Service', 'name': s['h1'], 'description': s['desc'],
           'provider': {'@id': SITE + '/#empresa'}, 'areaServed': ['Goiânia', 'Brasília'],
           'url': f'{SITE}/{s["slug"]}/'}]
    return page(c, s['slug'], s['title'], s['desc'], body, s['slug'], ld, cta_txt=s.get('cta'))


def sobre():
    c = Ctx(1)
    creds = ''.join(f'<li>{e(x)}</li>' for x in CREDENCIAIS)
    cursos = ''.join(f'<li>{e(x)}</li>' for x in CURSOS)
    pilares = [
        ('Especialização', 'Pós-graduação em perícia e patologia das construções e normas técnicas citadas em cada laudo.'),
        ('Visão de projetista', 'Quem calcula estruturas e fundações entende a causa do problema, e não só o sintoma.'),
        ('Atendimento direto', 'O cliente fala com o engenheiro responsável, do primeiro contato à entrega do laudo.'),
        ('Clareza', 'Conclusões explicadas em linguagem que síndicos e proprietários entendem.'),
    ]
    pil = ''.join(f'<article><h3>{e(t)}</h3><p>{e(p)}</p></article>' for t, p in pilares)
    body = f'''<section class="page-head">
  <div class="wrap">
    {crumbs(c, 'Sobre')}
    <span class="kicker">Sobre a WCT</span>
    <h1>Engenharia diagnóstica com atendimento direto do engenheiro</h1>
    <p class="lead">A WCT Engenharia atua desde 2020 com perícias, laudos, consultoria para condomínios, obras e reformas, projetos e fiscalização de obras, com foco em Goiânia e Brasília.</p>
  </div>
</section>
<section class="sec" aria-labelledby="p-t">
  <div class="wrap">
    <div class="head"><span class="kicker">Como a WCT trabalha</span><h2 id="p-t">Quatro compromissos</h2></div>
    <div class="grid g4 pillars">{pil}</div>
  </div>
</section>
<section class="sec soft" aria-labelledby="rt-t">
  <div class="wrap rt foto">
    {foto(c)}
    <div>
      <span class="kicker">Responsável técnico</span>
      <h2 id="rt-t" class="nome">{e(D['resp'])}</h2>
      <p class="cargo">{e(D['cargo'])}</p>
      <p class="crea">{nb(D['crea'])}</p>
      <p style="margin-top:22px">Atua como perito, consultor, projetista e construtor. Baseado em Goiânia e com atuação frequente em Brasília, acompanha pessoalmente os trabalhos nas duas cidades. Nas obras e reformas, coordena uma equipe multidisciplinar.</p>
      <ul class="checks" style="margin-top:26px">{creds}</ul>
    </div>
  </div>
</section>
<section class="sec" aria-labelledby="c-t">
  <div class="wrap">
    <div class="head"><span class="kicker">Formação complementar</span><h2 id="c-t">Cursos</h2></div>
    <ul class="bul cols">{cursos}</ul>
  </div>
</section>
<section class="sec dark" aria-labelledby="x-t">
  <div class="wrap feature">
    <div><span class="kicker">Experiência</span><h2 id="x-t">Obras públicas de segurança viária</h2></div>
    <p class="big">Fiscalização de obras de segurança viária para a GOINFRA (Agência Goiana de Infraestrutura e Transportes), por meio do consórcio contratante.</p>
  </div>
</section>'''
    ld = [breadcrumb_ld('sobre', 'Sobre'),
          {'@context': 'https://schema.org', '@type': 'Person', 'name': D['resp'], 'jobTitle': 'Engenheiro civil e perito',
           'image': SITE + '/assets/img/wernner-castro-tavares-800.jpg',
           'worksFor': {'@id': SITE + '/#empresa'},
           'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'Universidade de Brasília'}}]
    return page(c, 'sobre', 'Sobre a WCT Engenharia e o engenheiro responsável',
                'Conheça a WCT Engenharia e o engenheiro civil e perito Wernner Castro Tavares (CREA-DF 23.896/D), com atuação em Goiânia e Brasília.',
                body, 'sobre', ld)


def contato():
    c = Ctx(1)
    z = D['zap']
    body = f'''<section class="page-head">
  <div class="wrap">
    {crumbs(c, 'Contato')}
    <span class="kicker">Contato</span>
    <h1>Fale com o engenheiro</h1>
    <p class="lead">Descreva o problema e, se tiver, envie fotos ou documentos. O retorno vem do próprio engenheiro responsável.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap contact">
    <div>
      <h2 style="margin-bottom:8px">Envie sua mensagem</h2>
      <p class="note" style="margin-bottom:24px">Informe um telefone ou e-mail para o retorno.</p>
      <form id="form-contato" data-endpoint="{e(D.get('form_url', ''))}" data-demo="{'1' if PREVIA else ''}" data-df="{z['DF']['num']}" data-go="{z['GO']['num']}" novalidate>
        <div><label for="f-nome">Seu nome</label><input id="f-nome" name="nome" autocomplete="name" required></div>
        <div class="row">
          <div><label for="f-tel">WhatsApp ou telefone</label><input id="f-tel" name="telefone" type="tel" inputmode="tel" autocomplete="tel"></div>
          <div><label for="f-email">E-mail</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
        </div>
        <div class="row">
          <div><label for="f-perfil">Você é</label><select id="f-perfil" name="perfil">
            <option value="">Selecione</option><option>Síndico ou administradora</option><option>Proprietário</option><option>Advogado</option><option>Outro</option></select></div>
          <div><label for="f-cidade">Local do imóvel</label><select id="f-cidade" name="cidade">
            <option value="">Selecione</option><option>Brasília e entorno</option><option>Goiânia e região</option><option>Outra localidade</option></select></div>
        </div>
        <div><label for="f-assunto">Assunto</label><select id="f-assunto" name="assunto">
          <option value="">Selecione</option><option>Perícia ou laudo</option><option>Consultoria para condomínio</option><option>Obra, reforma ou manutenção</option><option>Projeto estrutural ou de fundações</option><option>Fiscalização de obra</option><option>Outro assunto</option></select></div>
        <div><label for="f-msg">O que está acontecendo?</label><textarea id="f-msg" name="mensagem" required></textarea></div>
        <div id="f-anexos" hidden>
          <span class="lbl" id="f-arq-t">Fotos ou documentos <span class="opt">(opcional)</span></span>
          <div class="drop">
            <input id="f-arq" name="arquivos" type="file" multiple accept="image/*,.pdf,.doc,.docx,.xls,.xlsx" aria-labelledby="f-arq-t f-arq-b">
            <label for="f-arq" class="btn btn-line" id="f-arq-b">Escolher arquivos</label>
            <span class="note" id="f-info">Nenhum arquivo escolhido</span>
          </div>
          <p class="note" style="margin-top:6px">Até 5 arquivos e 15 MB no total. As fotos são reduzidas automaticamente antes do envio.</p>
          <ul class="files" id="f-lista"></ul>
        </div>
        <div class="hp" aria-hidden="true"><label for="f-site">Deixe este campo vazio</label><input id="f-site" name="site" tabindex="-1" autocomplete="off"></div>
        <div class="btns" style="margin-top:4px">
          <button class="btn btn-red" type="submit" id="f-enviar">Enviar mensagem</button>
          <a class="btn btn-line" id="f-zap" href="{zap('DF')}" rel="noopener">Prefiro o WhatsApp</a>
        </div>
        <p class="sent" id="form-ok" role="status" aria-live="polite"></p>
        <p class="note" id="privacidade">Privacidade: os dados e arquivos enviados são usados só para responder ao seu contato e preparar a proposta. Ficam guardados no e-mail e no Google Drive da WCT Engenharia e não são repassados a terceiros. Para pedir a exclusão, escreva para {D['email']}.</p>
      </form>
    </div>
    <div>
      <ul class="chan">
        <li><small>WhatsApp Brasília (DF)</small><a href="{zap('DF')}" rel="noopener">{z['DF']['texto']}</a></li>
        <li><small>WhatsApp Goiânia (GO)</small><a href="{zap('GO')}" rel="noopener">{z['GO']['texto']}</a></li>
        <li><small>E-mail</small><a href="mailto:{D['email']}">{D['email']}</a></li>
        <li><small>Instagram</small><a href="https://www.instagram.com/{D['instagram']}/" rel="noopener">@{D['instagram']}</a></li>
      </ul>
      <div class="box">
        <strong>{e(D['razao'])}</strong><br>CNPJ {D['cnpj']}<br>
        Responsável técnico: Eng. Civil {e(D['resp'])}<br>{nb(D['crea'])}<br>{e(D['local'])}
      </div>
    </div>
  </div>
</section>'''
    ld = [breadcrumb_ld('contato', 'Contato')]
    return page(c, 'contato', 'Contato: WhatsApp e e-mail da WCT Engenharia',
                'Fale com a WCT Engenharia pelo WhatsApp em Brasília (61) 98177-8172 ou em Goiânia (62) 99342-3774, ou por e-mail.',
                body, 'contato', ld, show_cta=False)


def nao_encontrada():
    c = Ctx(0, absolute=not PREVIA)
    body = f'''<section class="page-head" style="border:0">
  <div class="wrap">
    <span class="kicker">Erro 404</span>
    <h1>Página não encontrada</h1>
    <p class="lead">O endereço pode ter mudado. Comece pela página inicial ou fale com a WCT.</p>
    <div class="btns"><a class="btn btn-red arrow" href="{c.url()}">Página inicial</a><a class="btn btn-line" href="{c.url('contato')}">Contato</a></div>
  </div>
</section>'''
    return page(c, '404', 'Página não encontrada', 'Página não encontrada.', body, robots='noindex', show_cta=False)


# ---------- cartão digital (www.wct.eng.br/cartao/) ----------
# Página leve, só para celular, para enviar pelo WhatsApp: salvar na agenda (vCard), WhatsApp,
# e-mail, site, Instagram, serviços, enviar o cartão e QR code. Imagens fixas: cartao_extras.py.
VCF = 'wernner-castro-tavares.vcf'
CARTAO_URL = SITE + '/cartao/'
# Pedido do Eng. Wernner (19/12/2026): mostrar que também há equipe multidisciplinar para obras e reformas.
EQUIPE = D.get('equipe', 'Equipe multidisciplinar para obras e reformas')
CARTAO_MSG = 'Olá, Eng. Wernner! Recebi seu cartão digital da WCT Engenharia.'


def vcard():
    """Contato no formato vCard 3.0 (iPhone e Android), com foto embutida."""
    import base64
    esc = lambda s: s.replace('\\', '\\\\').replace(',', '\\,').replace(';', '\\;').replace('\n', '\\n')
    nome = D['resp'].split()
    z = D['zap']
    tel = lambda t: '+55 ' + t.replace('(', '').replace(')', '')  # (61) 98177-8172 -> +55 61 98177-8172
    with open(os.path.join(HERE, 'static', 'img', 'wernner-vcard.jpg'), 'rb') as f:
        foto64 = base64.b64encode(f.read()).decode()
    linhas = [
        'BEGIN:VCARD', 'VERSION:3.0',
        f'N:{esc(nome[-1])};{esc(nome[0])};{esc(" ".join(nome[1:-1]))};Eng.;',
        f'FN:{esc(D["resp"])}',
        f'ORG:{esc(D["empresa"])}',
        f'TITLE:{esc("Engenheiro Civil | Perito")}',
        f'item1.TEL;TYPE=CELL,VOICE,pref:{tel(z["DF"]["texto"])}',
        f'item1.X-ABLabel:WhatsApp {esc(z["DF"]["rotulo"])}',
        f'item2.TEL;TYPE=CELL,VOICE:{tel(z["GO"]["texto"])}',
        f'item2.X-ABLabel:WhatsApp {esc(z["GO"]["rotulo"])}',
        f'EMAIL;TYPE=INTERNET,WORK,pref:{D["email"]}',
        f'item3.URL:{SITE}/',
        'item3.X-ABLabel:Site',
        f'item4.URL:https://www.instagram.com/{D["instagram"]}/',
        'item4.X-ABLabel:Instagram',
        f'X-SOCIALPROFILE;TYPE=instagram:https://www.instagram.com/{D["instagram"]}/',
        f'NOTE:{esc(D["descritor"] + chr(10) + EQUIPE + chr(10) + D["crea"] + chr(10) + D["local"] + chr(10) + "Cartão digital: " + CARTAO_URL)}',
        f'PHOTO;ENCODING=b;TYPE=JPEG:{foto64}',
        'END:VCARD',
    ]

    def dobra(l):  # linhas de até 75 bytes, sem partir caracteres UTF-8
        out, cur, lim = [], '', 75
        for ch in l:
            if len((cur + ch).encode()) > lim:
                out.append(cur); cur = ' '; lim = 75
            cur += ch
        return '\r\n'.join(out + [cur])
    return '\r\n'.join(dobra(l) for l in linhas) + '\r\n'


IC = {  # ícones de traço (24 x 24)
    'add': '<circle cx="9" cy="8" r="4"/><path d="M2 21v-1a7 7 0 0 1 11.5-5.4M19 14v7M15.5 17.5h7"/>',
    'zap': '<path d="M3.5 20.5l1.3-4.2A8.6 8.6 0 1 1 8 19.4z"/><path d="M9 8.6c0 3.2 3.1 6.4 6.4 6.4l1.1-1.6-2.2-1.1-1 .9c-1.2-.5-2.3-1.6-2.8-2.8l.9-1-1.1-2.2z" stroke-width="1.4"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M3.5 6l8.5 7 8.5-7"/>',
    'web': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.7 2.6 4 5.6 4 9s-1.3 6.4-4 9c-2.7-2.6-4-5.6-4-9s1.3-6.4 4-9z"/>',
    'insta': '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".6" fill="currentColor"/>',
    'share': '<path d="M12 3v12M7.5 7.5L12 3l4.5 4.5M5 12v7.5h14V12"/>',
    'qr': '<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h2.5v2.5H14zM17.5 17.5H20V20h-2.5z"/>',
}
ico = lambda k: (f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" '
                 f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{IC[k]}</svg>')


def cartao():
    c = Ctx(1)
    z = D['zap']
    a = lambda p: c.asset(p)
    zp = lambda uf: zap(uf, CARTAO_MSG)
    nome_svc = {'Projetos': 'Projetos estruturais e de fundações', 'Fiscalização': 'Fiscalização de obras'}
    svcs = ''.join(f'<li><a href="{c.url(s["slug"])}">{e(nome_svc.get(s["nav"], s["nav"]))}</a></li>' for s in SERVICOS)
    if not any('reforma' in s['slug'] for s in SERVICOS):  # enquanto o site não tiver página própria de obras e reformas
        svcs += f'<li><a href="{zap("DF", CARTAO_MSG + " Quero falar sobre obras e reformas.")}" rel="noopener">Obras e reformas</a></li>'
    titulo = f'{D["resp"]} | WCT Engenharia'
    desc = ('Engenheiro civil e perito. Perícias, laudos, consultoria condominial e equipe multidisciplinar para obras e reformas, '
            'em Goiânia e Brasília. '
            'Toque para salvar o contato e falar pelo WhatsApp.')
    with open(os.path.join(HERE, 'static', 'img', 'qr-cartao.svg'), encoding='utf-8') as f:
        qr = f.read().replace('<svg ', '<svg role="img" aria-label="QR code que abre este cartão" ', 1)
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
{'<meta name="claude:search" content="Prévia do cartão de visita digital da WCT Engenharia para enviar pelo WhatsApp: retrato, nome, cargo e registro, botões para salvar o contato na agenda e chamar no WhatsApp, links para e-mail, site e Instagram, serviços, botão de enviar o cartão e QR code. Visual branco com acentos vermelhos e silhueta de edifícios em grafite no rodapé.">' + chr(10) if PREVIA else ''}<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{CARTAO_URL}">
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="profile">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="WCT Engenharia">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{CARTAO_URL}">
<meta property="og:image" content="{SITE}/assets/img/og-cartao.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Cartão digital de {e(D['resp'])}, engenheiro civil e perito da WCT Engenharia">
<meta property="profile:first_name" content="Wernner">
<meta property="profile:last_name" content="Castro Tavares">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{a('img/favicon.svg')}" type="image/svg+xml">
<link rel="icon" href="{a('img/favicon-32.png')}" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{a('img/apple-touch-icon.png')}">
<link rel="preload" href="{a('fonts/ubuntu-regular.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{a('fonts/ubuntu-medium.woff2')}" as="font" type="font/woff2" crossorigin>
<style>
@font-face{{font-family:Ubuntu;font-weight:400;font-display:swap;src:url({a('fonts/ubuntu-regular.woff2')}) format("woff2")}}
@font-face{{font-family:Ubuntu;font-weight:500;font-display:swap;src:url({a('fonts/ubuntu-medium.woff2')}) format("woff2")}}
:root{{--red:#BC1924;--red-d:#9E141E;--graf:#414142;--ink2:#5B5B5E;--line:#DCDCDE;--soft:#F4F4F5;--sky:#E7E7E8;color-scheme:light}}
*{{box-sizing:border-box;min-width:0}}
html{{background:var(--soft);-webkit-text-size-adjust:100%}}
body{{margin:0;color:var(--graf);font:400 16px/1.5 Ubuntu,"Segoe UI",Roboto,Arial,sans-serif;overflow-x:clip}}
img,svg{{display:block;max-width:100%}}
a{{color:inherit}}
:focus-visible{{outline:3px solid var(--red);outline-offset:3px}}
.card{{max-width:460px;margin:0 auto;background:#fff;min-height:100vh;min-height:100dvh;display:flex;flex-direction:column}}
@media (min-width:520px){{body{{padding:40px 16px}}.card{{min-height:0;box-shadow:0 1px 2px rgba(0,0,0,.06),0 12px 40px rgba(65,65,66,.12)}}}}
.id{{text-align:center;padding:30px 24px 0}}
.logo{{width:150px;height:auto;margin:0 auto}}
.foto{{display:block;width:112px;height:112px;border-radius:50%;margin:26px auto 0;border:3px solid #fff;box-shadow:0 0 0 1px var(--line)}}
.foto img{{width:100%;height:100%;border-radius:50%;object-fit:cover}}
h1{{font-size:1.65rem;font-weight:500;line-height:1.15;margin:18px 0 0;letter-spacing:-.005em}}
.role{{color:var(--red);font-weight:500;font-size:1.08rem;margin:6px 0 0}}
.reg{{color:var(--ink2);font-size:.92rem;margin:4px 0 0}}
.desc{{font-size:.95rem;margin:16px 0 0;padding-top:16px;position:relative}}
.team{{font-size:.95rem;color:var(--ink2);margin:2px 0 0}}
.desc::before{{content:"";position:absolute;left:50%;top:0;width:40px;height:3px;margin-left:-20px;background:var(--red)}}
.nw{{white-space:nowrap}}
.acts{{display:grid;gap:10px;padding:24px 20px 0}}
.btn{{display:flex;align-items:center;gap:14px;min-height:56px;padding:8px 18px;border:1.5px solid transparent;border-radius:2px;font:inherit;font-weight:500;line-height:1.2;text-decoration:none;cursor:pointer;width:100%;text-align:left;transition:background .15s,color .15s}}
.btn .i{{width:24px;height:24px;flex:none}}
.btn span{{display:flex;flex-direction:column;gap:2px}}
.btn small{{font-size:.8rem;font-weight:400;opacity:.85}}
.save{{background:var(--graf);color:#fff}}
.save:hover{{background:#2E2E2F}}
.zap{{background:var(--red);color:#fff}}
.zap:hover{{background:var(--red-d)}}
.zap b{{font-weight:500;font-size:1.08rem;letter-spacing:.01em}}
.links,.svc ul{{list-style:none;margin:0;padding:0}}
.links{{margin:22px 20px 0;border-top:1px solid var(--line)}}
.links a{{display:flex;align-items:center;gap:14px;min-height:56px;padding:6px 2px;border-bottom:1px solid var(--line);text-decoration:none}}
.links .i{{width:22px;height:22px;color:var(--red);flex:none}}
.links span{{display:flex;flex-direction:column;line-height:1.3;overflow-wrap:anywhere}}
.links small{{font-size:.78rem;color:var(--ink2)}}
.links a:hover span{{color:var(--red)}}
.svc{{margin:28px 20px 0}}
.svc h2{{font-size:.75rem;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--red);margin:0 0 6px}}
.svc a{{display:flex;align-items:center;min-height:46px;font-size:.95rem;text-decoration:none;border-bottom:1px solid var(--line)}}
.svc a::after{{content:"→";margin-left:auto;padding-left:8px;color:var(--red)}}
.svc a:hover{{color:var(--red)}}
.share{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;padding:28px 20px 0}}
.line{{border-color:var(--graf);color:var(--graf);background:#fff;justify-content:center;gap:8px;padding:8px 10px;white-space:nowrap}}
.line:hover,.line[aria-expanded=true]{{background:var(--graf);color:#fff}}
.qr{{margin:12px 20px 0;padding:20px;border:1px solid var(--line);text-align:center}}
.qr svg{{width:min(240px,100%);height:auto;margin:0 auto}}
.qr p{{font-size:.9rem;color:var(--ink2);margin:12px 0 0}}
.url{{text-align:center;font-size:.85rem;color:var(--ink2);margin:14px 20px 0}}
.sky{{margin-top:auto;padding-top:32px;line-height:0}}
.sky svg{{width:100%;height:96px}}
.sky .b{{fill:var(--sky)}}.sky .f{{fill:var(--graf)}}
.foot{{background:var(--graf);color:#D2D2D4;font-size:.8rem;text-align:center;padding:14px 20px 18px;margin-top:-1px}}
.foot a{{color:#fff;text-decoration:none}}
@media (max-width:339px){{.share{{grid-template-columns:minmax(0,1fr)}}}}
@media (prefers-reduced-motion:reduce){{.btn{{transition:none}}}}
</style>
</head>
<body>
{'<div style="background:#3D1217;color:#fff;font-size:13px;text-align:center;padding:7px 12px">Prévia para aprovação: ainda não publicada. Salvar na agenda e enviar o cartão funcionam depois da publicação.</div>' if PREVIA else ''}
<main class="card">
  <header class="id">
    <a href="{c.url()}" aria-label="WCT Engenharia, página inicial do site"><img class="logo" src="{a('img/wct-logo-horizontal.svg')}" alt="WCT Engenharia" width="184" height="51"></a>
    <picture class="foto"><source type="image/webp" srcset="{a('img/wernner-cartao-320.webp')}"><img src="{a('img/wernner-cartao-320.jpg')}" width="320" height="320" alt="Retrato do engenheiro civil {e(D['resp'])}"></picture>
    <h1>{e(D['resp'])}</h1>
    <p class="role">Engenheiro Civil | Perito</p>
    <p class="reg">{nb(D['crea'])}</p>
    <p class="desc">{nb(D['descritor'])}</p>
    <p class="team">{e(EQUIPE)}</p>
  </header>
  <div class="acts">
    <a class="btn save" href="{VCF}" type="text/vcard">{ico('add')}<span>Salvar na agenda<small>Nome, telefones, e-mail e site de uma vez</small></span></a>
    <a class="btn zap" href="{zp('DF')}" rel="noopener">{ico('zap')}<span><small>WhatsApp {e(z['DF']['rotulo'])}</small><b>{z['DF']['texto']}</b></span></a>
    <a class="btn zap" href="{zp('GO')}" rel="noopener">{ico('zap')}<span><small>WhatsApp {e(z['GO']['rotulo'])}</small><b>{z['GO']['texto']}</b></span></a>
  </div>
  <ul class="links">
    <li><a href="mailto:{D['email']}">{ico('mail')}<span><small>E-mail</small>{D['email']}</span></a></li>
    <li><a href="{c.url()}">{ico('web')}<span><small>Site</small>www.wct.eng.br</span></a></li>
    <li><a href="https://www.instagram.com/{D['instagram']}/" rel="noopener">{ico('insta')}<span><small>Instagram</small>@{D['instagram']}</span></a></li>
  </ul>
  <section class="svc" aria-labelledby="svc-t">
    <h2 id="svc-t">Serviços</h2>
    <ul>{svcs}</ul>
  </section>
  <div class="share">
    <button class="btn line" type="button" id="enviar">{ico('share')}<span id="enviar-t">Enviar cartão</span></button>
    <button class="btn line" type="button" id="qr-b" aria-expanded="false" aria-controls="qr">{ico('qr')}<span>QR code</span></button>
  </div>
  <div class="qr" id="qr" hidden>{qr}<p>Mostre esta tela: quem apontar a câmera do celular abre este cartão.</p></div>
  <p class="url" id="url">www.wct.eng.br/cartao</p>
  <div class="sky" aria-hidden="true"><svg viewBox="0 0 1600 270" preserveAspectRatio="xMaxYMax slice" focusable="false"><path class="b" d="{SKY_B}"/><path class="f" d="{SKY_F}"/></svg></div>
  <footer class="foot">{e(D['razao'])} · CNPJ {D['cnpj']}<br>{e(D['local'])}</footer>
</main>
<script>
{{
  const url = '{CARTAO_URL}';
  const b = document.getElementById('enviar'), t = document.getElementById('enviar-t');
  b.addEventListener('click', async () => {{
    const d = {{title: {json.dumps(titulo, ensure_ascii=False)}, text: 'Cartão digital do Eng. Wernner Castro Tavares, WCT Engenharia:', url}};
    if (navigator.share) {{
      try {{ await navigator.share(d); return; }} catch (err) {{ if (err.name === 'AbortError') return; }}
    }}
    try {{ await navigator.clipboard.writeText(url); t.textContent = 'Link copiado'; }}
    catch (err) {{ t.textContent = 'Copie o link abaixo'; }}
    setTimeout(() => {{ t.textContent = 'Enviar cartão'; }}, 3000);
  }});
  const q = document.getElementById('qr-b'), p = document.getElementById('qr');
  q.addEventListener('click', () => {{
    const abrir = p.hidden;
    p.hidden = !abrir;
    q.setAttribute('aria-expanded', String(abrir));
    if (abrir) p.scrollIntoView({{block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'}});
  }});
}}
</script>
</body>
</html>
'''


# ---------- saída ----------
def write(rel, content):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(content)


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(HERE, 'static'), os.path.join(OUT, 'assets'))
    write('index.html', home())
    for s in SERVICOS:
        write(f'{s["slug"]}/index.html', servico(s))
    write('sobre/index.html', sobre())
    write('contato/index.html', contato())
    write('404.html', nao_encontrada())
    write('cartao/index.html', cartao())
    with open(os.path.join(OUT, 'cartao', VCF), 'w', encoding='utf-8', newline='') as f:
        f.write(vcard())
    if not PREVIA:
        hoje = datetime.date.today().isoformat()
        urls = [''] + [s['slug'] for s in SERVICOS] + ['sobre', 'contato']
        sm = ''.join(f'<url><loc>{SITE}/{u + "/" if u else ""}</loc><lastmod>{hoje}</lastmod></url>' for u in urls)
        write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
        write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
        write('CNAME', 'www.wct.eng.br\n')
        write('.nojekyll', '')
    print('ok ->', os.path.abspath(OUT))


if __name__ == '__main__':
    main()
