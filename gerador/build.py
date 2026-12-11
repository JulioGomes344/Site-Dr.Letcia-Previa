# Gera o site em dois formatos, a partir do mesmo conteúdo (ver LEIA-ME.md):
#   saida/site/    site publicado: uma URL por página, CSS e fontes em arquivos, SEO completo
#   saida/previa/  prévia em arquivo único (rotas por #), para revisão interna
import os, re, json, shutil, hashlib, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ui, pages
from ui import *
from content import T, PILARES

ROOT = os.path.join(HERE, 'saida')            # tudo o que é gerado vai para gerador/saida/
IMG_SRC = os.path.join(HERE, 'img-base')      # fotos originais
rd = lambda f: open(os.path.join(HERE, f), encoding='utf-8').read()

NAV = [
    ('inicio', 'Início', []),
    ('sobre', 'Sobre a Dra. Letícia', []),
    ('estetica-e-saude-intima', 'Estética e saúde íntima', [(s, None, T[s]['rotulo']) for s in ['cirurgia-intima', 'clareamento-intimo', 'flacidez-vaginal', 'ressecamento-intimo', 'incontinencia-urinaria', 'saude-pelvica']]),
    ('mulher-40', 'Mulher 40+', [('menopausa', None, 'Menopausa e reposição hormonal'), ('soroterapia', None, 'Soroterapia e vitaminas')]),
    ('ginecologia', 'Ginecologia', [('ginecologia', None, 'Consulta ginecológica'), ('contracepcao', None, 'DIU e Implanon'), ('infeccoes-recorrentes', None, 'Infecções recorrentes'), ('consulta-online', None, 'Consulta online')]),
    ('tecnologias', 'Tecnologias', [('laser-intimo', None, 'Laser íntimo'), ('emsella', None, 'Cadeira EMSella'), ('ledterapia', None, 'LEDterapia')]),
    ('instituto', 'Nosso Instituto', [('instituto', 'galeria', 'Estrutura e galeria'), ('instituto', 'localizacao', 'Localização')]),
    ('blog', 'Blog', []),
    ('agendamento', 'Agendamento', []),
]
PAIS = {s: p['pilar'] for s, p in T.items()}

def cur(slug, page, exact_only=False):
    if slug == page: return ' aria-current="page"'
    return ''

def header(page, msg):
    nav = ''
    for slug, label, subs in NAV:
        extra = ' x-so-largo' if slug == 'inicio' else ''
        act = ' data-active' if PAIS.get(page) == slug else ''
        lk = '<a %s data-nav="%s" class="nav-link"%s%s>%s</a>' % (a(slug), slug, cur(slug, page), act, label)
        drop = ''
        if subs:
            drop = '<div class="x-drop">%s</div>' % ''.join('<a %s%s>%s</a>' % (a(s, an), cur(s, page) if not an else '', l) for s, an, l in subs)
        nav += '<div class="x-item%s">%s%s</div>' % (extra, lk, drop)
    mob = ''
    for slug, label, subs in NAV:
        act = ' data-active' if PAIS.get(page) == slug else ''
        sub = '<div class="x-msub">%s</div>' % ''.join('<a %s%s>%s</a>' % (a(s, an), cur(s, page) if not an else '', l) for s, an, l in subs) if subs else ''
        mob += '<li class="border-b border-ink/10"><a %s data-nav="%s" class="x-mlink"%s%s>%s%s</a>%s</li>' % (a(slug), slug, cur(slug, page), act, label, ARROW.replace('class="arrow size-4"', 'class="arrow size-4 text-clay"'), sub)
    return ('<header id="topo" class="sticky top-0 z-40 border-b border-ink/10 bg-cream/90 backdrop-blur-md">'
            '<div class="bar mx-auto flex h-[4.5rem] w-full max-w-[86rem] items-center justify-between gap-6 px-5 sm:px-8 lg:px-10">'
            '<a %s class="x-brand leading-none" title="Página inicial"><img src="%s" alt="" width="240" height="241" class="x-brand-lf"/><span class="x-brand-t"><span class="font-display text-[1.35rem] tracking-tight">Dra. Letícia Fernandes</span><span class="x-brand-sub">%s</span></span></a>'
            '<nav aria-label="Principal" class="x-nav">%s</nav>'
            '<div class="flex items-center gap-3"><span class="x-cta-top">%s</span>'
            '<a %s class="x-wa-mini" aria-label="Agendar pelo WhatsApp">%s</a>'
            '<button type="button" id="menu-btn" class="x-burger size-11 items-center justify-center rounded-full border border-ink/20" aria-expanded="false" aria-controls="menu-mobile" aria-label="Abrir menu">'
            '<span class="burger relative block h-3 w-5" aria-hidden="true"><span class="absolute left-0 top-0 h-px w-5 bg-ink transition-transform duration-300"></span><span class="absolute left-0 top-3 h-px w-5 bg-ink transition-transform duration-300"></span></span></button></div></div>'
            '<nav id="menu-mobile" aria-label="Menu" class="bg-cream" inert><div><ul class="border-t border-ink/10 px-5 pb-8 pt-2 sm:px-8">%s<li class="x-mcta" style="border:0">%s</li></ul></div></nav></header>') % (
                a('inicio'), img_src('lf-ouro.webp'), ASSIN, nav, btn_wa('Agendar', msg, BTN_INK, 'size-4', '!min-h-11 !px-5 !py-2.5 !text-sm'), wa(msg), wa_icon('size-5'), mob,
                btn_wa('Agende sua consulta', msg, BTN_INK, 'size-5', 'w-full'))

def footer(msg):
    def col(t, items):
        return '<nav aria-label="%s"><p class="text-xs uppercase tracking-[0.18em] text-sage">%s</p><ul class="mt-4 space-y-2.5 text-sm">%s</ul></nav>' % (
            t, t, ''.join('<li><a %s class="transition-colors hover:text-cream">%s</a></li>' % (a(s), l) for s, l in items))
    und = 'mt-3 inline-block text-cream/90 underline decoration-cream/30 underline-offset-4 hover:decoration-cream'
    return ('<footer class="bg-ink-deep pb-28 pt-14 text-cream/70 sm:pb-14"><div class="%s x-foot">'
            '<div><div class="x-foot-marca"><img src="%s" alt="" width="240" height="241" loading="lazy" decoding="async"/><p><span class="font-display text-2xl text-cream">Dra. Letícia Fernandes</span><span class="x-brand-sub" style="color:rgba(246,242,234,.7)">%s</span></p></div><p class="mt-5 text-sm">%s</p><p class="x-slogan-foot">%s</p>'
            '<a href="%s" target="_blank" rel="noopener noreferrer" class="mt-6 inline-flex items-center gap-2 text-sm text-cream transition-opacity hover:opacity-80">%s@draleticiaginecologista</a></div>%s%s'
            '<div class="text-sm"><p class="text-xs uppercase tracking-[0.18em] text-sage">Instituto</p><address class="mt-4 space-y-1 not-italic"><p>Rua Júlio de Castilho, 212-S</p><p>Centro · Lucas do Rio Verde - MT</p><p>CEP 78460-017</p></address>'
            '<a %s class="%s">Como chegar</a></div>'
            '<div class="text-sm"><p class="text-xs uppercase tracking-[0.18em] text-sage">Atendimento</p><div class="mt-4 space-y-1">%s<p>%s</p><p><a href="mailto:leticia.ginecologista@gmail.com" style="overflow-wrap:anywhere">leticia.ginecologista@gmail.com</a></p></div><a %s class="%s">Agendar pelo WhatsApp</a></div></div>'
            '<div class="%s x-legal mt-12 flex flex-col gap-2 border-t border-cream/10 pt-6 text-xs leading-relaxed text-cream/60 lg:flex-row lg:gap-10">'
            '<p>© 2026 Instituto Letícia Fernandes · CNPJ 44.432.866/0001-47. Responsável técnica: Dra. Letícia Fernandes, %s. As informações deste site têm caráter educativo e não substituem a consulta médica. <a %s>Política de privacidade</a>.</p>'
            '<p class="shrink-0">Desenvolvido por <a href="https://www.instagram.com/_connect.pro/" target="_blank" rel="noopener noreferrer">Connect Pro</a></p></div></footer>'
            '<aside id="barra-movel" aria-label="Agendamento rápido" class="fixed inset-x-0 bottom-0 z-30 border-t border-ink/10 bg-cream/95 p-3 backdrop-blur sm:hidden"><a %s class="flex min-h-12 items-center justify-center gap-2.5 rounded-full bg-ink text-[0.95rem] font-medium text-cream">%sAgende sua consulta</a></aside>'
            '<aside aria-label="Agendamento pelo WhatsApp" style="display:contents"><a %s aria-label="Agendar pelo WhatsApp" class="fab fixed bottom-6 right-6 z-30 hidden h-14 items-center rounded-full bg-ink text-cream shadow-lg shadow-ink/20 sm:flex"><span class="flex size-14 shrink-0 items-center justify-center">%s</span><span class="fab-label whitespace-nowrap text-sm font-medium">Agende sua consulta</span></a></aside>') % (
                WRAP, img_src('lf-claro.webp'), ASSIN, REG, SLOGAN, INSTA, INSTA_ICON,
                col('Cuidados', [('estetica-e-saude-intima', 'Estética e saúde íntima'), ('cirurgia-intima', 'Cirurgia íntima a laser'), ('mulher-40', 'Mulher 40+'), ('ginecologia', 'Ginecologia'), ('consulta-online', 'Consulta online'), ('tecnologias', 'Tecnologias')]),
                col('Institucional', [('sobre', 'Sobre a Dra. Letícia'), ('instituto', 'Nosso Instituto'), ('blog', 'Blog'), ('agendamento', 'Agendamento'), ('links', 'Links'), ('privacidade', 'Política de privacidade')]),
                a('instituto', 'localizacao'), und, ''.join('<p>%s</p>' % h for h in HORARIOS), TEL, wa(msg), und, WRAP, REG, a('privacidade'), wa(msg), wa_icon(), wa(msg), wa_icon('size-6'))

SKIP = ('<a href="#conteudo" class="skip sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-50 focus:rounded-full focus:bg-ink focus:px-5 focus:py-3 focus:text-cream">Pular para o conteúdo</a>'
        '<div id="progresso" class="pointer-events-none fixed inset-x-0 top-0 z-50 h-0.5 origin-left bg-clay" aria-hidden="true"></div>')
EXTRA_CSS = ''
FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#17332f"/><text x="32" y="42" text-anchor="middle" font-family="Georgia,serif" font-size="26" fill="#f6f2ea">LF</text></svg>'

def jsonld(p):
    U = '__SITE_URL__'
    path = '' if p['slug'] == 'inicio' else '/' + p['slug']
    clinic = {'@type': ['MedicalClinic', 'Physician'], '@id': U + '/#instituto', 'name': 'Instituto Letícia Fernandes', 'alternateName': 'Dra. Letícia Fernandes | Ginecologista | Estética Íntima',
              'url': U + '/', 'image': U + '/assets/img/og.jpg', 'logo': U + '/assets/img/lf-ouro.webp', 'telephone': '+55 65 99985-1781', 'email': 'leticia.ginecologista@gmail.com', 'medicalSpecialty': 'Gynecologic',
              'address': {'@type': 'PostalAddress', 'streetAddress': 'Rua Júlio de Castilho, 212-S', 'addressLocality': 'Lucas do Rio Verde', 'addressRegion': 'MT', 'postalCode': '78460-017', 'addressCountry': 'BR'},
              'areaServed': ['Lucas do Rio Verde', 'Mato Grosso'], 'hasMap': MAPS, 'sameAs': [INSTA],
              'openingHoursSpecification': [
                  {'@type': 'OpeningHoursSpecification', 'dayOfWeek': 'Monday', 'opens': '08:00', 'closes': '11:00'}, {'@type': 'OpeningHoursSpecification', 'dayOfWeek': 'Monday', 'opens': '13:00', 'closes': '18:00'},
                  {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'opens': '08:00', 'closes': '12:00'},
                  {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'opens': '13:00', 'closes': '18:00'}]}
    g = [clinic, {'@type': 'WebSite', '@id': U + '/#site', 'url': U + '/', 'name': 'Dra. Letícia Fernandes', 'inLanguage': 'pt-BR', 'publisher': {'@id': U + '/#instituto'}},
         {'@type': 'MedicalWebPage' if p['slug'] in T else 'WebPage', '@id': U + path + '/#pagina' if path else U + '/#pagina', 'url': U + (path or '/'), 'name': p['title'], 'description': p['desc'], 'inLanguage': 'pt-BR',
          'isPartOf': {'@id': U + '/#site'}, 'about': {'@id': U + '/#instituto'}, 'dateModified': '2026-12-04'}]
    if p.get('pessoa') or p['slug'] == 'inicio':
        g.append({'@type': 'Person', '@id': U + '/#dra-leticia', 'name': 'Letícia Fernandes', 'alternateName': 'Letícia Ferreira Fernandes', 'honorificPrefix': 'Dra.', 'jobTitle': 'Médica ginecologista', 'url': U + '/sobre', 'image': U + '/assets/img/sobre-estudio.webp',
                  'worksFor': {'@id': U + '/#instituto'}, 'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'Universidade Iguaçu (UNIG)'}, {'@type': 'CollegeOrUniversity', 'name': 'Centro Universitário de Caratinga (UNEC)'}], 'identifier': [{'@type': 'PropertyValue', 'propertyID': 'CRM-MT', 'value': '13131'}, {'@type': 'PropertyValue', 'propertyID': 'RQE', 'value': '6242'}], 'sameAs': [INSTA]})
    if p.get('trail'):
        g.append({'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': l, 'item': U + ('/' if s == 'inicio' else '/' + s)} for i, (l, s) in enumerate(p['trail'])]})
    if p.get('faq'):
        g.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': faq_txt(r)}} for q, r in p['faq']]})
    return '<script type="application/ld+json">%s</script>' % json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False, separators=(',', ':'))

def view(p, hidden=False):
    return '<div data-view="%s" data-title="%s"%s>%s</div>' % (p['slug'], e(p['title']), ' hidden' if hidden else '', p['html'])

def page_multi(p, css_href):
    U = '__SITE_URL__'; path = '/' if p['slug'] == 'inicio' else '/' + p['slug']
    og = '/assets/img/og.jpg'
    robots = '<meta name="robots" content="noindex, follow"/>' if p.get('noindex') or p['slug'] == 'links' else '<!--ROBOTS-->'
    canon = '' if p['slug'] == '404' else '<link rel="canonical" href="%s%s"/>' % (U, path)
    head = ('<!DOCTYPE html>\n<html lang="pt-BR"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/><meta name="theme-color" content="#f6f2ea"/>'
            '<title>%s</title><meta name="description" content="%s"/>%s%s'
            '<meta property="og:title" content="%s"/><meta property="og:description" content="%s"/><meta property="og:url" content="%s%s"/><meta property="og:site_name" content="Dra. Letícia Fernandes"/><meta property="og:locale" content="pt_BR"/><meta property="og:type" content="website"/>'
            '<meta property="og:image" content="%s%s"/><meta property="og:image:width" content="1200"/><meta property="og:image:height" content="630"/><meta name="twitter:card" content="summary_large_image"/>'
            '<meta name="format-detection" content="telephone=no"/><link rel="icon" href="/assets/img/favicon-96.png" type="image/png" sizes="96x96"/><link rel="apple-touch-icon" href="/assets/img/icone-180.png"/>'
            '<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin/><link rel="stylesheet" href="%s"/>'
            '<script>document.documentElement.className=\'js\'</script>%s</head>') % (
                e(p['title']), e(p['desc']), robots, canon, e(p['title']), e(p['desc']), U, path, U, og, FONT_MAIN, css_href, jsonld(p) if p['slug'] != '404' else '')
    msg = p.get('wa')
    if p.get('bare'):
        body = '<body data-page="%s"><main id="conteudo" tabindex="-1">%s</main><script src="%s" defer></script></body></html>' % (p['slug'], view(p), JS_HREF)
    else:
        body = '<body data-page="%s">%s%s<main id="conteudo" tabindex="-1">%s</main>%s<script>window.__PAIS=%s</script><script src="%s" defer></script></body></html>' % (
            p['slug'], SKIP, header(p['slug'], msg), view(p), footer(msg), json.dumps(PAIS, separators=(',', ':')), JS_HREF)
    return head + body

def copy_imgs(dst):
    os.makedirs(dst, exist_ok=True)
    for f in sorted(os.listdir(IMG_SRC)): shutil.copy2(os.path.join(IMG_SRC, f), os.path.join(dst, f))
    for f in sorted(os.listdir(os.path.join(HERE, 'marca'))):
        if f in ('emsella.mp4', 'emsella-video.webp') and not os.environ.get('COM_VIDEO'): continue  # vídeo só na prévia interna
        shutil.copy2(os.path.join(HERE, 'marca', f), os.path.join(dst, f))
    variantes(dst)

VARS = {}  # nome.webp -> (largura original, [larguras menores geradas])
def variantes(dst):
    """Gera versões menores (480 e 800 px de largura) das fotos, só por redimensionamento proporcional."""
    from PIL import Image
    cache = os.path.join(HERE, 'var'); os.makedirs(cache, exist_ok=True)
    for f in sorted(os.listdir(dst)):
        if not f.endswith('.webp') or f.startswith('lf-') or re.search(r'-(480|800)\.webp$', f): continue
        src = os.path.join(dst, f); im = Image.open(src); w, h = im.size
        if w < 900: 
            if w >= 700: larg = [480]
            else: continue
        else: larg = [480, 800]
        feitas = []
        for L in larg:
            nome = f[:-5] + '-%d.webp' % L; c = os.path.join(cache, nome)
            if not os.path.exists(c) or os.path.getmtime(c) < os.path.getmtime(src):
                im.convert('RGB').resize((L, round(h * L / w)), Image.LANCZOS).save(c, 'WEBP', quality=80, method=6)
            shutil.copy2(c, os.path.join(dst, nome)); feitas.append(L)
        VARS[f] = (w, feitas)

def com_srcset(html_text):
    def troca(m):
        tag = m.group(0)
        if 'srcset=' in tag: return tag
        sm = re.search(r'\ssrc="([^"]*/)([^"/]+\.webp)"', tag)
        if not sm or sm.group(2) not in VARS: return tag
        pre, nome = sm.group(1), sm.group(2); w, ls = VARS[nome]
        antes = html_text[max(0, m.start() - 700):m.start()]
        if 'data-lightbox' in antes[-420:]: sizes = '(min-width:1024px) 20vw, 50vw'
        elif 'data-parallax' in antes[-300:]: sizes = '100vw'
        else: sizes = '(min-width:1024px) 50vw, 100vw'
        ss = ', '.join('%s%s-%d.webp %dw' % (pre, nome[:-5], L, L) for L in ls) + ', %s%s %dw' % (pre, nome, w)
        return tag.replace(sm.group(0), '%s srcset="%s" sizes="%s"' % (sm.group(0), ss, sizes), 1)
    return re.sub(r'<img\b[^>]*>', troca, html_text)

def classes_ok(html_text, css_text):
    known = set(x.replace('\\', '') for x in re.findall(r'\.((?:\\.|[A-Za-z0-9_-])+)', css_text))
    used = set()
    for m in re.finditer(r'class="([^"]*)"', html_text): used.update(m.group(1).split())
    semcss = {'js', 'skip', 'bar', 'group', 'orn', 'seq', 'seq-img', 'carousel-dots', 'link-arrow', 'rule-card', 'x-item', 'x-burger', 'x-mcta', 'x-legal', 'x-bio-in', 'x-hero-foto', 'go', 'n', 't', 'k', 's', 'reg', 'slogan', 'x-priv', 'x-erro'}
    return sorted(c for c in used if c not in known and c not in semcss)

def main():
    global FONT_MAIN, JS_HREF
    js = rd('base.js') + '\n' + rd('v4.js')
    alvo = 'img.src = src.currentSrc || src.src;'; assert alvo in js
    js = js.replace(alvo, "img.src = src.getAttribute('src');")  # a ampliação usa sempre a foto original
    v4css = rd('v4.css') + EXTRA_CSS
    ouro = lambda c: c.replace('#9f5239', '#8a5a1f').replace('#e0ab98', '#dcb57e')
    # ---------- site publicado
    ui.MODE = 'multi'
    site = os.path.join(ROOT, 'site'); pub = os.path.join(site, 'public')
    if os.path.isdir(pub): shutil.rmtree(pub)
    os.makedirs(os.path.join(pub, 'assets', 'fonts'))
    css = ouro(rd('base.files.css') + '\n' + v4css)
    hcss = hashlib.md5(css.encode()).hexdigest()[:8]; hjs = hashlib.md5(js.encode()).hexdigest()[:8]
    open(os.path.join(pub, 'assets', 'site.%s.css' % hcss), 'w', encoding='utf-8').write(css)
    open(os.path.join(pub, 'assets', 'site.%s.js' % hjs), 'w', encoding='utf-8').write(js)
    JS_HREF = '/assets/site.%s.js' % hjs
    for f in os.listdir(os.path.join(HERE, 'fonts')): shutil.copy2(os.path.join(HERE, 'fonts', f), os.path.join(pub, 'assets', 'fonts', f))
    sans = re.search(r'Instrument Sans Variable;[^}]*?url\((/assets/fonts/[^)]+)\)', css).group(1); FONT_MAIN = sans
    copy_imgs(os.path.join(pub, 'assets', 'img'))
    for extra in ['og.jpg', 'icone-180.png']:
        if os.path.exists(os.path.join(HERE, extra)): shutil.copy2(os.path.join(HERE, extra), os.path.join(pub, 'assets', 'img', extra))
    ps = pages.todas() + [pages.erro404()]
    allhtml = ''
    for p in ps:
        out = com_srcset(page_multi(p, '/assets/site.%s.css' % hcss))
        name = 'index.html' if p['slug'] == 'inicio' else p['slug'] + '.html'
        open(os.path.join(pub, name), 'w', encoding='utf-8').write(out); allhtml += out
        assert out.count('<h1') == 1, (p['slug'], out.count('<h1'))
    rotas = [p['slug'] for p in ps if p['slug'] not in ('404', 'links')]
    open(os.path.join(site, 'rotas.json'), 'w').write(json.dumps({'paginas': rotas, 'todas': [p['slug'] for p in ps if p['slug'] != '404'], 'atualizado': '2026-12-10'}, indent=1))
    miss = classes_ok(allhtml, css)
    print('multi: %d páginas | classes sem CSS: %s' % (len(ps), miss))
    # ---------- prévia em arquivo único
    ui.MODE = 'single'
    prev = os.path.join(ROOT, 'previa')
    if os.path.isdir(prev): shutil.rmtree(prev)
    copy_imgs(os.path.join(prev, 'assets', 'img'))
    ps = pages.todas()
    css1 = ouro(rd('base.inline.css') + '\n' + v4css)
    views = ''.join(view(p, hidden=(p['slug'] != 'inicio')) for p in ps)
    out = ('<!DOCTYPE html>\n<html lang="pt-BR"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/><meta name="theme-color" content="#f6f2ea"/>'
           '<title>site dra v4</title><meta name="description" content="%s"/><meta name="robots" content="noindex, nofollow"/>'
           '<script>document.documentElement.className=\'js\'</script><style>%s</style></head>'
           '<body data-page="inicio" data-router="hash">%s%s<main id="conteudo" tabindex="-1">%s</main>%s<script>window.__PAIS=%s</script><script>%s</script></body></html>') % (
               e(ps[0]['desc']), css1, SKIP, header('inicio', None), views, footer(None), json.dumps(PAIS, separators=(',', ':')), js)
    out = com_srcset(out)
    open(os.path.join(prev, 'index.html'), 'w', encoding='utf-8').write(out)
    ids = re.findall(r'\sid="([^"]+)"', out); dup = sorted(set(i for i in ids if ids.count(i) > 1))
    hrefs = set(re.findall(r'href="#([^"]+)"', out)); vs = set(p['slug'] for p in ps) | {'conteudo', 'selo-c'}
    anchors = set(re.findall(r'data-anchor="([^"]+)"', out))
    print('single: %d KB | ids duplicados: %s | rotas inexistentes: %s | âncoras inexistentes: %s | classes sem CSS: %s' % (
        len(out) // 1024, dup, sorted(hrefs - vs), sorted(anchors - set(ids)), classes_ok(out, css1)))

if __name__ == '__main__':
    main()
