# Componentes de marcação da v4. MODE: 'multi' (site publicado, uma URL por página) ou 'single' (prévia em arquivo único).
import html, urllib.parse

MODE = 'multi'
WA_NUM = '5565999851781'
TEL = '(65) 99985-1781'
MAPS = 'https://maps.app.goo.gl/sjHxTCYgGf7JL4tLA'
MAPS_EMBED = 'https://www.google.com/maps?q=Instituto+Let%C3%ADcia+Fernandes,+Rua+J%C3%BAlio+de+Castilho,+212-S,+Centro,+Lucas+do+Rio+Verde+-+MT&output=embed'
INSTA = 'https://www.instagram.com/draleticiaginecologista/'
SLOGAN = 'Sua nova versão íntima começa aqui.'
ASSIN = 'Ginecologista | Estética Íntima'
REG = 'CRM-MT 13131 | RQE 6242'
WA_PADRAO = 'Olá! Conheci o site da Dra. Letícia e gostaria de agendar uma consulta.'

WRAP = 'mx-auto w-full max-w-[86rem] px-5 sm:px-8 lg:px-10'
H2 = 'mt-5 max-w-3xl text-balance text-[2.1rem] leading-[1.08] sm:text-[2.8rem] lg:text-[3.2rem]'
BTN = 'btn inline-flex min-h-12 items-center justify-center gap-2.5 rounded-full px-6 py-3 text-[0.95rem] font-medium '
BTN_INK = BTN + 'bg-ink text-cream hover:bg-ink-deep'
BTN_CREAM = BTN + 'bg-cream text-ink hover:bg-white'
BTN_LINE = BTN + 'border border-ink/25 text-ink hover:border-ink hover:bg-ink/[0.04]'
BTN_LINE_DARK = BTN + 'border border-cream/30 text-cream hover:border-cream hover:bg-cream/[0.06]'
LINK = 'link-arrow inline-flex items-center gap-2 border-b pb-1 font-medium transition-colors border-ink/40 hover:border-ink'
LINK_DARK = 'link-arrow inline-flex items-center gap-2 border-b pb-1 font-medium transition-colors border-cream/40 hover:border-cream text-cream'

ARROW = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true" class="arrow size-4"><path d="M4 10h12M11 5l5 5-5 5" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
CHECK = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 10.5l4 4 8-9" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
STAR = '<svg viewBox="0 0 20 20" fill="currentColor" class="size-4"><path d="M10 1.8l2.5 5.2 5.7.8-4.1 4 1 5.7L10 14.8l-5.1 2.7 1-5.7-4.1-4 5.7-.8L10 1.8Z"></path></svg>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="size-7"><path d="M12 21s7-6.1 7-11.5A7 7 0 0 0 5 9.5C5 14.9 12 21 12 21Z"></path><circle cx="12" cy="9.5" r="2.5"></circle></svg>'
ORN = '<svg viewBox="0 0 400 400" fill="none" stroke="#f6f2ea" stroke-width=".8" aria-hidden="true" class="orn pointer-events-none absolute size-[26rem] opacity-[0.13] lg:size-[34rem] %s"><circle cx="200" cy="200" r="198"/><circle cx="200" cy="200" r="150"/><circle cx="200" cy="200" r="102"/><circle cx="200" cy="200" r="54"/></svg>'
WA_PATH = 'M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.9-4.45 9.9-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2Zm0 1.67c2.2 0 4.27.86 5.82 2.42a8.2 8.2 0 0 1 2.41 5.83c0 4.54-3.7 8.23-8.24 8.23a8.2 8.2 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24Zm-3.5 4.4c-.17 0-.44.06-.67.31-.23.25-.87.85-.87 2.07 0 1.22.89 2.4 1.01 2.56.13.17 1.75 2.67 4.24 3.74.59.26 1.05.41 1.41.52.6.19 1.14.16 1.57.1.48-.07 1.47-.6 1.68-1.18.21-.58.21-1.08.14-1.18-.06-.11-.22-.17-.47-.29-.25-.13-1.47-.73-1.7-.81-.23-.08-.39-.12-.56.13-.16.25-.64.81-.78.97-.15.17-.29.19-.54.06-.25-.12-1.05-.39-2-1.23a7.5 7.5 0 0 1-1.38-1.72c-.15-.25-.02-.38.11-.51.11-.11.25-.29.37-.43.13-.15.17-.25.25-.42.08-.17.04-.31-.02-.43-.06-.13-.56-1.35-.77-1.85-.2-.48-.41-.42-.56-.43h-.46Z'
def wa_icon(size='size-5'):
    return '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" class="%s"><path d="%s"></path></svg>' % (size, WA_PATH)
INSTA_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true" class="size-4"><rect x="3.5" y="3.5" width="17" height="17" rx="5"></rect><circle cx="12" cy="12" r="4"></circle><circle cx="17.2" cy="6.8" r=".9" fill="currentColor" stroke="none"></circle></svg>'

def e(s): return html.escape(s, quote=True)

def a(slug, anchor=None):
    """Atributos de link interno."""
    if MODE == 'single':
        return 'href="#%s"' % slug + (' data-anchor="%s-%s"' % (slug, anchor) if anchor else '')
    path = '/' if slug == 'inicio' else '/' + slug
    return 'href="%s%s"' % (path, '#%s-%s' % (slug, anchor) if anchor else '')

def img_src(name): return ('assets/img/' if MODE == 'single' else '/assets/img/') + name

def wa(msg=None):
    return 'href="https://wa.me/%s?text=%s" target="_blank" rel="noopener noreferrer"' % (WA_NUM, urllib.parse.quote(msg or WA_PADRAO))

def btn_wa(label, msg=None, cls=None, icon='size-5', extra=''):
    return '<a %s class="%s %s">%s%s</a>' % (wa(msg), cls or BTN_INK, extra, wa_icon(icon), label)

def btn(label, slug, anchor=None, cls=None):
    return '<a %s class="%s">%s%s</a>' % (a(slug, anchor), cls or BTN_LINE, label, ARROW)

def link(label, slug, anchor=None, dark=False):
    return '<a %s class="%s">%s%s</a>' % (a(slug, anchor), LINK_DARK if dark else LINK, label, ARROW)

class Num:
    """Numeração das seções de cada página."""
    def __init__(self): self.n = 0
    def __call__(self):
        self.n += 1; return '%02d' % self.n

def eyebrow(label, n=None, dark=False):
    c = 'sage' if dark else 'clay'
    num = ('<span class="tabular-nums">%s</span><span class="h-px w-8 bg-%s" aria-hidden="true"></span>' % (n, 'sage/60' if dark else 'clay/50')) if n else ''
    return '<p class="flex items-center gap-3 text-xs font-medium uppercase tracking-[0.18em] text-%s">%s%s</p>' % (c, num, label)

def head(label, title, n=None, dark=False, hid=None, tag='h2'):
    return '<div class="reveal ">%s<%s%s class="%s">%s</%s></div>' % (eyebrow(label, n, dark), tag, ' id="%s"' % hid if hid else '', H2, title, tag)

def shot(name, alt, pos='center 30%', ratio='aspect-[4/5]', radius='rounded-3xl', eager=False, w=1000, h=1500):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return '<div class="shot relative overflow-hidden bg-sand %s w-full %s"><img src="%s" alt="%s" width="%d" height="%d" %s decoding="async" class="absolute inset-0 h-full w-full object-cover" style="object-position:%s"/></div>' % (ratio, radius, img_src(name), e(alt), w, h, load, pos)

def crumbs(trail, atual):
    """trail: lista de (rótulo, slug)."""
    it = ''.join('<li><a %s class="transition-colors hover:text-ink">%s</a></li><li aria-hidden="true">/</li>' % (a(s), l) for l, s in trail)
    return '<nav aria-label="Localização no site" class="text-xs text-ink-soft"><ol class="flex flex-wrap items-center gap-2">%s<li aria-current="page" class="text-ink">%s</li></ol></nav>' % (it, atual)

def checks(items):
    return '<ul class="x-checks">%s</ul>' % ''.join('<li>%s<span>%s</span></li>' % (CHECK, i) for i in items)

def faq_txt(r):
    """Resposta em texto corrido (para os dados estruturados)."""
    return r if isinstance(r, str) else '%s %s.' % (r[0], '; '.join((x[0].lower() + x[1:]).rstrip(';.') for x in r[1]))

def faq(items):
    def resp(r):
        if isinstance(r, str): return '<p class="max-w-2xl pb-7 leading-relaxed text-ink-soft">%s</p>' % r
        return '<div class="max-w-2xl pb-7 leading-relaxed text-ink-soft"><p>%s</p><ul class="x-faq-ul">%s</ul></div>' % (r[0], ''.join('<li>%s</li>' % x for x in r[1]))
    out = ''.join('<details class="group border-b border-ink/15"><summary class="flex items-center justify-between gap-6 py-6 text-lg font-medium">%s<span class="faq-icon flex size-8 shrink-0 items-center justify-center rounded-full border border-ink/20 text-xl font-light leading-none transition-transform duration-300" aria-hidden="true">+</span></summary>%s</details>' % (q, resp(r)) for q, r in items)
    return '<div class="border-t border-ink/15">%s</div>' % out

HORARIOS = ['Segunda: 08h às 11h · 13h às 18h', 'Terça a sexta: 08h às 12h · 13h às 18h']

EMAIL = 'leticia.ginecologista@gmail.com'
NOTA_GOOGLE = ('5,0', '385', '11 de dezembro de 2026')  # nota, nº de avaliações e data da consulta ao perfil

def cta(slug, titulo, texto, botao='Agende sua consulta', msg=None, segundo=None, slogan=False):
    """Bloco de encerramento com WhatsApp, horários e endereço."""
    seg = segundo or '<a %s class="%s">Informações de contato%s</a>' % (a('agendamento'), BTN_LINE_DARK, ARROW)
    rot = SLOGAN if slogan else 'Agendamento'
    return ('<section class="py-16 lg:py-24" aria-labelledby="%s-cta"><div class="%s"><div class="reveal relative overflow-hidden rounded-[2rem] bg-ink text-cream">%s'
            '<div class="relative grid gap-10 p-8 sm:p-12 lg:grid-cols-[1.15fr_1fr] lg:items-end lg:gap-20 lg:p-16">'
            '<div><p class="flex items-center gap-3 text-xs font-medium uppercase tracking-[0.18em] text-sage">%s</p><h2 id="%s-cta" class="mt-5 max-w-xl text-balance text-[2.1rem] leading-[1.08] sm:text-[2.8rem] lg:text-[3.2rem]">%s</h2>'
            '<p class="mt-5 max-w-md text-lg leading-relaxed text-cream/70">%s</p>'
            '<div class="mt-9 flex flex-col gap-3 sm:flex-row">%s%s</div></div>'
            '<dl class="border-y border-cream/15 text-sm leading-relaxed [&>div+div]:border-t [&>div+div]:border-cream/15">'
            '<div class="grid grid-cols-[6.5rem_1fr] gap-4 py-4"><dt class="text-xs uppercase tracking-[0.16em] text-sage">WhatsApp</dt><dd class="text-cream/85">%s</dd></div>'
            '<div class="grid grid-cols-[6.5rem_1fr] gap-4 py-4"><dt class="text-xs uppercase tracking-[0.16em] text-sage">E-mail</dt><dd class="text-cream/85"><a href="mailto:%s" class="underline decoration-cream/30 underline-offset-4 hover:decoration-cream" style="overflow-wrap:anywhere">%s</a></dd></div>'
            '<div class="grid grid-cols-[6.5rem_1fr] gap-4 py-4"><dt class="text-xs uppercase tracking-[0.16em] text-sage">Horários</dt><dd class="text-cream/85">%s</dd></div>'
            '<div class="grid grid-cols-[6.5rem_1fr] gap-4 py-4"><dt class="text-xs uppercase tracking-[0.16em] text-sage">Endereço</dt><dd class="text-cream/85">Rua Júlio de Castilho, 212-S<span class="block">Centro · Lucas do Rio Verde - MT</span></dd></div></dl>'
            '</div></div></div></section>') % (slug, WRAP, ORN % '-right-32 -top-40', rot, slug, titulo, texto,
                                              btn_wa(botao, msg, BTN_CREAM), seg, TEL, EMAIL, EMAIL.replace('@', '@<wbr>'), ''.join('<span class="block">%s</span>' % h for h in HORARIOS))

def mapa():
    return ('<div class="x-mapa" data-mapa="%s"><div class="x-mapa-capa">%s<p class="font-display text-2xl">Rua Júlio de Castilho, 212-S</p><p class="text-sm text-cream/60">Centro · Lucas do Rio Verde - MT</p>'
            '<button type="button" class="x-mapa-btn">Carregar mapa interativo</button>'
            '<a href="%s" target="_blank" rel="noopener noreferrer" class="%s text-sm">Abrir no Google Maps%s</a>'
            '<p class="mt-2 max-w-xs text-xs text-cream/60">O mapa é fornecido pelo Google e só é carregado quando você solicita.</p></div></div>') % (MAPS_EMBED, PIN, MAPS, LINK_DARK, ARROW)

def steps(items, claro=False):
    return '<ol class="x-steps%s">%s</ol>' % (' claro' if claro else '', ''.join('<li class="reveal"><span class="k" aria-hidden="true">%d</span><h3>%s</h3><p>%s</p></li>' % (i + 1, t, p) for i, (t, p) in enumerate(items)))

JORNADA = [
    ('Escuta e avaliação', 'Uma consulta de aproximadamente 1h30, com tempo para ouvir as suas queixas e examinar com calma.'),
    ('Planejamento individualizado', 'As alternativas são explicadas, e o plano de cuidado é definido junto com você.'),
    ('Tratamento conforme indicação', 'Cada recurso é utilizado somente quando há indicação médica para o seu caso.'),
    ('Recuperação e acompanhamento', 'O cuidado continua depois, com orientações e acompanhamento da evolução.'),
]
