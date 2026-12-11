import os
# Páginas da v4. Cada função devolve um dicionário: slug, title, desc, html, e opcionalmente faq/crumbs para dados estruturados.
import ui
from ui import *
from content import *

def nome(slug):
    if slug in T: return T[slug]['rotulo']
    return {'inicio': 'Início', 'sobre': 'Sobre a Dra. Letícia', 'estetica-e-saude-intima': 'Estética e saúde íntima', 'mulher-40': 'Mulher 40+',
            'ginecologia': 'Ginecologia', 'tecnologias': 'Tecnologias', 'instituto': 'Nosso Instituto', 'blog': 'Blog', 'agendamento': 'Agendamento',
            'links': 'Links', 'privacidade': 'Política de privacidade'}[slug]

RESUMO = {
    'cirurgia-intima': 'Avaliação completa, planejamento individual e acompanhamento da recuperação.',
    'clareamento-intimo': 'Avaliação da mancha e tratamento definido conforme cada caso.',
    'flacidez-vaginal': 'Mudanças da região íntima ao longo da vida, avaliadas com tempo.',
    'ressecamento-intimo': 'Falta de lubrificação, ardência e desconforto nas relações.',
    'incontinencia-urinaria': 'Escapes ao tossir, espirrar ou fazer exercícios.',
    'saude-pelvica': 'Cuidado com a musculatura pélvica depois da gestação.',
    'menopausa': 'Sintomas, histórico e exames avaliados para definir o cuidado.',
    'soroterapia': 'Terapias injetáveis e vitaminas, quando clinicamente indicadas.',
    'ginecologia': 'Consulta de aproximadamente 1h30, com preventivo quando indicado.',
    'contracepcao': 'Escolha do método, inserção e acompanhamento.',
    'infeccoes-recorrentes': 'Coceira, corrimento e desconfortos frequentes.',
    'consulta-online': 'Atendimento a distância, com o mesmo tempo de escuta.',
    'emsella': 'Tecnologia não invasiva para o assoalho pélvico.',
    'laser-intimo': 'Procedimentos e protocolos selecionados de saúde íntima.',
    'ledterapia': 'Recurso complementar de cuidado e recuperação de tecidos.',
    'tecnologias': 'Laser íntimo, EMSella e LEDterapia, usados conforme a avaliação.',
    'instituto': 'Estrutura, galeria e localização.',
    'sobre': 'Formação, trajetória e forma de cuidar.',
    'estetica-e-saude-intima': 'Cirurgia íntima, clareamento, flacidez, ressecamento e perda de urina.',
    'mulher-40': 'Menopausa, saúde hormonal e reposição de vitaminas.',
}

def lista(slugs, anchor=None):
    return '<ul class="x-links">%s</ul>' % ''.join(
        '<li class="reveal"><a %s><b>%s</b><small>%s</small>%s</a></li>' % (a(s), nome(s) if s not in ('ginecologia',) else 'Consulta ginecológica', RESUMO[s], ARROW) for s in slugs)

def rel_cards(slugs):
    def tag(s):
        if s in T: return PILARES[T[s]['pilar']]
        return {'ginecologia': 'Ginecologia', 'instituto': 'Instituto', 'tecnologias': 'Tecnologias'}.get(s, 'Saiba mais')
    return '<div class="x-rel">%s</div>' % ''.join(
        '<a %s class="reveal lift"><span class="t">%s</span><b>%s</b><p>%s</p><span class="go">Saiba mais %s</span></a>' % (a(s), tag(s), nome(s) if s != 'ginecologia' else 'Consulta ginecológica', RESUMO[s], ARROW) for s in slugs)

def gloss_html(itens):
    return '<div class="x-gloss"><h3>Em palavras simples</h3><dl>%s</dl></div>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (t, d[0].upper() + d[1:]) for t, d in itens)

def ficha_html(rows=None, rot='Consulta'):
    rows = rows or [(rot, 'Cerca de 1h30'), ('Atendimento', 'Particular, com hora marcada'), ('Local', 'Instituto Letícia Fernandes, Lucas do Rio Verde – MT'), ('Agendamento', 'Pelo WhatsApp')]
    return '<aside class="x-ficha seq-img" aria-label="Informações do atendimento"><h2>Atendimento</h2><dl>%s</dl></aside>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % r for r in rows)

def avaliacoes_html(slug, n, titulo='O que as pacientes relatam <em>sobre o atendimento</em>.'):
    cards = ''
    for i, (txt, quem, trecho) in enumerate(AVALIACOES):
        bg = 'bg-sand/70' if i % 2 == 0 else 'border border-ink/10 bg-paper'
        tq = 'font-display text-xl leading-snug text-ink' if i == 0 else 'text-ink-soft'
        cards += ('<li class="w-[86%%] shrink-0 snap-start sm:w-[calc((100%%-1.25rem)/2)] xl:w-[calc((100%%-2.5rem)/3)]"><figure class="lift flex h-full flex-col rounded-3xl p-7 sm:p-8 %s"><span class="flex gap-1 text-clay" aria-hidden="true">%s</span>'
                  '<blockquote class="mt-5 flex-1 leading-relaxed %s">%s</blockquote><figcaption class="mt-6 border-t border-ink/10 pt-4 text-sm"><span class="font-medium">%s</span><span class="block text-ink-soft">Avaliação no Google%s</span></figcaption></figure></li>') % (bg, STAR * 5, tq, txt, quem, ' · trecho' if trecho else '')
    seta = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true" class="size-4"%s><path d="M4 10h12M11 5l5 5-5 5" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
    bt = 'flex size-11 items-center justify-center rounded-full border border-ink/25 transition-colors hover:border-ink hover:bg-ink hover:text-cream disabled:pointer-events-none disabled:opacity-30'
    return ('<section id="%s-avaliacoes" class="scroll-mt-24 py-20 lg:py-32"><div class="%s"><div class="flex flex-col justify-between gap-8 lg:flex-row lg:items-end">%s'
            '<p class="reveal max-w-xs text-sm leading-relaxed text-ink-soft"><strong class="font-medium text-ink">Nota %s no Google</strong>, com base em %s avaliações (consulta ao perfil em %s). Abaixo, trechos de avaliações públicas, publicadas pelas próprias pacientes no perfil do Instituto.</p></div>'
            '<div class="reveal mt-14" data-carousel><ul class="carousel flex snap-x snap-mandatory gap-5 overflow-x-auto pb-2" tabindex="0" aria-label="Avaliações de pacientes. Use as setas ou deslize para navegar.">%s</ul>'
            '<div class="mt-7 flex items-center justify-between gap-6"><div class="carousel-dots flex gap-2" aria-hidden="true"></div><div class="flex gap-2">'
            '<button type="button" data-prev class="%s" aria-label="Avaliações anteriores">%s</button><button type="button" data-next class="%s" aria-label="Próximas avaliações">%s</button></div></div></div>'
            '<div class="reveal mt-9"><a href="%s" target="_blank" rel="noopener noreferrer" class="%s">Ver todas as avaliações no Google%s</a></div></div></section>') % (
                slug, WRAP, head('Avaliações', titulo, n), NOTA_GOOGLE[0], NOTA_GOOGLE[1], NOTA_GOOGLE[2], cards, bt, seta % ' style="transform:rotate(180deg)"', bt, seta % '', MAPS, LINK, ARROW)

def revela_html(slug, n, fundo='bg-paper'):
    return ('<section id="%s-revela-se" class="scroll-mt-24 %s py-20 lg:py-28"><div class="%s x-cols"><div>%s</div>'
            '<div class="reveal x-prose"><p class="x-first">O Revela-se nasceu do propósito de criar espaços de conexão, conhecimento e autocuidado, valorizando a saúde, a intimidade e o bem-estar feminino.</p>'
            '<p>O projeto já teve quatro edições realizadas.</p>'
            '<p class="mt-8"><a href="%s" target="_blank" rel="noopener noreferrer" class="%s" style="text-decoration:none">Acompanhar pelo Instagram%s</a></p></div></div></section>') % (
                slug, fundo, WRAP, head('Revela-se', 'Conexão, conhecimento e <em>autocuidado</em>.', n), INSTA, LINK, ARROW)

# ------------------------------------------------------------------ INÍCIO
def inicio():
    s = 'inicio'; n = Num()
    selo = ('<div class="selo pointer-events-none absolute -bottom-7 -left-7 hidden size-28 items-center justify-center rounded-full bg-cream sm:flex lg:-bottom-9 lg:-left-10 lg:size-36" aria-hidden="true">'
            '<svg viewBox="0 0 200 200" class="selo-giro absolute inset-0 size-full"><defs><path id="selo-c" d="M100,100 m-78,0 a78,78 0 1,1 156,0 a78,78 0 1,1 -156,0"/></defs><text font-size="15.5" letter-spacing="1.9" fill="#17332f" style="text-transform:uppercase;font-family:var(--font-sans)"><textPath href="#selo-c">Ginecologista · Estética Íntima · Lucas do Rio Verde · </textPath></text></svg><img src="%s" alt="" width="240" height="241" class="x-selo-lf"/></div>') % img_src('lf-ouro.webp')
    h = ('<section class="relative overflow-hidden"><div class="%s x-abre relative grid items-center gap-12 pb-16 pt-10 lg:grid-cols-12 lg:gap-14 lg:pb-24 lg:pt-16"><div class="seq lg:col-span-7">'
         '<h1 class="x-h1 x-h1-home" style="margin-top:0">Sua nova versão <em>íntima</em> começa aqui.</h1>'
         '<p class="x-lead">Cuidado individualizado em estética íntima, saúde hormonal e ginecologia, unindo experiência médica, tecnologia e acolhimento em cada fase da mulher.</p>'
         '<div class="x-btn-row">%s%s</div>'
         '<p class="x-assin"><strong>Dra. Letícia Fernandes — %s</strong>Lucas do Rio Verde – MT | %s</p></div>'
         '<div class="seq-img relative mx-auto w-full max-w-[20rem] sm:max-w-[23rem] lg:col-span-5 lg:max-w-[29rem] lg:justify-self-end"><div class="retrato relative aspect-[4/5] w-full overflow-hidden rounded-[2rem] ">'
         '<img src="%s" alt="Dra. Letícia Fernandes segurando um lírio" width="1000" height="1500" fetchpriority="high" decoding="async" class="v3-cover" style="object-position:center 30%%"/></div>%s</div></div>') % (
             WRAP, btn_wa('Agende sua consulta'), btn('Conheça os tratamentos', 'estetica-e-saude-intima'), ASSIN, REG, img_src('flor.webp'), selo)
    # 02 indicadores
    ind = [('Formação médica', 'Mais de 10 anos'), ('Em Lucas do Rio Verde', 'Desde 2021'), ('Estética íntima', 'Cirurgia íntima a laser'), ('Atendimento', 'Consulta presencial e on-line')]
    cls = ['py-6 pr-4 ', 'py-6 pr-4 pl-5 border-l border-ink/10', 'py-6 pr-4 border-t border-ink/10 lg:border-t-0 lg:border-l lg:pl-5', 'py-6 pr-4 pl-5 border-l border-ink/10 border-t lg:border-t-0']
    h += '<div class="border-y border-ink/10 bg-paper"><dl class="%s grid grid-cols-2 lg:grid-cols-4">%s</dl></div></section>' % (
        WRAP, ''.join('<div class="%s"><dt class="text-[0.7rem] uppercase tracking-[0.16em] text-ink-soft">%s</dt><dd class="mt-1.5 font-medium">%s</dd></div>' % (c, k, v) for c, (k, v) in zip(cls, ind)))
    # 03 queixas
    cards = ''.join('<li class="reveal"><a %s class="x-queixa"><span class="n">%02d</span><h3>%s</h3><p>%s</p><span class="go"><span>Saiba mais</span> %s</span></a></li>' % (a(sl, an), i + 1, t, d, ARROW) for i, (t, d, sl, an) in enumerate(QUEIXAS))
    h += ('<section id="inicio-queixas" class="scroll-mt-24 py-20 lg:py-32"><div class="%s"><div class="flex flex-col justify-between gap-6 lg:flex-row lg:items-end">%s'
          '<p class="reveal max-w-sm leading-relaxed text-ink-soft">Escolha o que mais se parece com o que você sente. Cada tema tem uma página própria, com explicações em linguagem simples.</p></div>'
          '<ul class="x-queixas">%s</ul><p class="x-aviso reveal">Estas descrições não substituem a consulta: sintomas parecidos podem ter causas diferentes, e só a avaliação médica define o diagnóstico.</p></div></section>') % (
              WRAP, head('Como podemos ajudar você?', 'Comece pelo que <em>você sente</em>.', n()), cards)
    # 04-06 pilares
    def pilar(num, rot, tit, txt, slugs, foto, alt, pos, hub, hub_label, rev=False, fundo=''):
        return ('<section class="%s py-20 lg:py-28"><div class="%s x-pilar%s"><div class="reveal x-pilar-foto"><a %s aria-label="%s">%s</a></div>'
                '<div>%s<p class="reveal mt-6 max-w-xl text-lg leading-relaxed text-ink-soft">%s</p>%s<div class="reveal mt-8">%s</div></div></div></section>') % (
                    fundo, WRAP, ' rev' if rev else '', a(hub), hub_label, shot(foto, alt, pos), head(rot, tit, num), txt, lista(slugs), link(hub_label, hub))
    h += pilar(n(), 'Estética e saúde íntima', 'Conforto e autoestima, com <em>avaliação cuidadosa</em>.',
               'Do desconforto físico ao incômodo com a aparência, cada queixa é avaliada com tempo e tratada conforme a indicação.',
               ['cirurgia-intima', 'clareamento-intimo', 'flacidez-vaginal', 'ressecamento-intimo', 'incontinencia-urinaria', 'saude-pelvica'],
               'laser-b.webp', 'Dra. Letícia Fernandes ao lado do equipamento de laser de CO₂', 'center 30%', 'estetica-e-saude-intima', 'Ver estética e saúde íntima', fundo='bg-paper')
    h += pilar(n(), 'Mulher 40+', 'Saúde hormonal em uma fase de <em>mudanças</em>.',
               'Ondas de calor, alterações do sono, libido e cansaço merecem atenção. O cuidado considera sintomas, histórico e exames.',
               ['menopausa', 'soroterapia'], 'sobre.webp', 'Dra. Letícia Fernandes', 'center 20%', 'mulher-40', 'Ver Mulher 40+', rev=True)
    h += pilar(n(), 'Ginecologia', 'Prevenção e acompanhamento em <em>cada fase</em>.',
               'Uma consulta com tempo para ouvir, examinar e esclarecer dúvidas, no Instituto ou a distância.',
               ['ginecologia', 'contracepcao', 'infeccoes-recorrentes', 'consulta-online'], 'sala-exame.webp', 'Dra. Letícia Fernandes na sala de exame do Instituto', 'center 40%', 'ginecologia', 'Ver ginecologia', fundo='bg-paper')
    # 07 jornada
    h += ('<section id="inicio-jornada" class="relative scroll-mt-24 overflow-hidden bg-ink py-20 text-cream lg:py-32">%s<div class="%s relative">%s%s</div></section>') % (
        ORN % '-bottom-48 -left-40', WRAP, head('Jornada do cuidado', 'Da primeira conversa ao <em>acompanhamento</em>.', n(), dark=True), steps(JORNADA))
    # 08 sobre
    h += ('<section class="py-20 lg:py-32"><div class="v2-apres %s grid gap-10 lg:grid-cols-12 lg:gap-16"><div class="reveal lg:col-span-5"><a %s class="shot v2-foto relative block overflow-hidden bg-sand aspect-[4/5] w-full rounded-3xl" aria-label="Conhecer a Dra. Letícia">'
          '<img src="%s" alt="Dra. Letícia Fernandes no Instituto, diante de certificados emoldurados" width="1000" height="1500" loading="lazy" decoding="async" class="absolute inset-0 h-full w-full object-cover" style="object-position:center 70%%"/></a></div>'
          '<div class="lg:col-span-7">%s<div class="reveal x-prose mt-8"><p>Médica formada há mais de 10 anos, a Dra. Letícia Fernandes atua em Lucas do Rio Verde desde 2021, dedicando-se à ginecologia, à estética íntima e à qualidade de vida feminina.</p>'
          '<p>À frente do Instituto Letícia Fernandes, acredita em um cuidado que respeita a história, as necessidades e o momento de vida de cada mulher.</p></div>'
          '<p class="reveal mt-6 text-sm text-ink-soft">%s · %s</p><div class="reveal mt-9">%s</div></div></div></section>') % (
              WRAP, a('sobre'), img_src('apresentacao.webp'), head('Sobre a Dra. Letícia', 'Experiência médica, com <em>escuta e acolhimento</em>.', n()), ASSIN, REG, link('Conhecer a trajetória da Dra. Letícia', 'sobre'))
    # 09 tecnologias
    tc = [('laser-intimo', 'laser.webp', 'Dra. Letícia Fernandes ao lado do equipamento de laser de CO₂', 'center 35%', 'Saúde íntima', 'Laser íntimo'),
          ('emsella', 'emsella.webp', 'Dra. Letícia Fernandes sentada na cadeira EMSella, ao lado do equipamento', 'center 45%', 'Assoalho pélvico', 'Cadeira EMSella'),
          ('ledterapia', 'led.webp', 'Dra. Letícia Fernandes com o aplicador de LED', 'center 30%', 'Cuidado complementar', 'LEDterapia')]
    h += ('<section class="bg-paper py-20 lg:py-32"><div class="%s"><div class="flex flex-col justify-between gap-6 lg:flex-row lg:items-end">%s<div class="reveal">%s</div></div>'
          '<p class="reveal mt-8 max-w-2xl text-lg leading-relaxed text-ink-soft">Desde 2021, a Dra. Letícia Fernandes vem incorporando tecnologias voltadas à saúde íntima feminina em Lucas do Rio Verde. O Instituto reúne laser de CO₂, cadeira EMSella e LEDterapia, utilizados conforme a avaliação médica e as necessidades de cada paciente.</p>'
          '<ul class="v3-cards mt-14">%s</ul></div></section>') % (
              WRAP, head('Inovação e tecnologias', 'Inovação a serviço da <em>saúde feminina</em>.', n()), link('Ver todas as tecnologias', 'tecnologias'),
              ''.join('<li class="reveal"><a %s class="group block">%s<p class="mt-6 text-xs font-medium uppercase tracking-[0.18em] text-clay">%s</p><h3 class="mt-2 text-2xl">%s</h3><p class="mt-2 leading-relaxed text-ink-soft">%s</p><span class="mt-4 inline-flex items-center gap-2 text-sm font-medium">Saiba mais %s</span></a></li>' % (
                  a(sl), shot(f, alt, pos), tag, t, RESUMO[sl], ARROW) for sl, f, alt, pos, tag, t in tc))
    # 10 instituto e avaliações
    nn = n()
    h += ('<section class="relative"><div class="relative h-[34rem] overflow-hidden lg:h-[44rem]" data-parallax><img src="%s" alt="Fachada do Instituto Letícia Fernandes, em Lucas do Rio Verde" width="1672" height="941" loading="lazy" decoding="async" class="absolute inset-0 h-[116%%] w-full object-cover" style="object-position:38%% center"/>'
          '<div class="absolute inset-0 bg-gradient-to-t from-ink-deep/75 via-ink-deep/10 to-transparent" aria-hidden="true"></div><div class="absolute inset-x-0 bottom-0"><div class="%s pb-8 lg:pb-14"><div class="reveal max-w-xl rounded-3xl bg-cream p-8 lg:p-11">%s'
          '<h2 class="mt-5 text-balance text-[1.9rem] leading-[1.1] sm:text-[2.4rem]">Um espaço pensado para o <em>conforto</em> e a privacidade.</h2><p class="mt-5 leading-relaxed text-ink-soft">Instituto Letícia Fernandes, no Centro de Lucas do Rio Verde.</p><div class="mt-7">%s</div></div></div></div></div></section>') % (
              img_src('instituto-fachada.webp'), WRAP, eyebrow('Nosso Instituto', nn), link('Conhecer o Instituto', 'instituto'))
    h += avaliacoes_html(s, None)
    # 11 faq e blog
    fq = [('Como agendar uma consulta?', 'Pelo WhatsApp. Qualquer botão de agendamento do site abre a conversa com a equipe do Instituto.'),
          Q_CONVENIO, Q_DURACAO,
          ('Existe consulta online?', 'Sim. A Dra. Letícia realiza consulta online de aproximadamente 1h30, respeitando os limites do atendimento a distância.'),
          ('Onde fica o Instituto?', 'Na Rua Júlio de Castilho, 212-S, Centro, em Lucas do Rio Verde – MT.')]
    posts = ''.join('<article class="x-post reveal"><p class="t"><span>%s</span><span>Em breve</span></p><h3>%s</h3><a %s>Enquanto isso: %s %s</a></article>' % (tag, t, a(sl), nome(sl), ARROW) for t, sl, tag in (BLOG[0], BLOG[5]))
    h += ('<section id="inicio-duvidas" class="scroll-mt-24 py-20 lg:py-28"><div class="%s grid gap-12 lg:grid-cols-12 lg:gap-16"><div class="lg:col-span-7">%s<div class="reveal mt-10">%s</div></div>'
          '<div class="lg:col-span-5"><div class="reveal">%s</div><div class="x-blog mt-8" style="grid-template-columns:1fr">%s</div><div class="reveal mt-8">%s</div></div></div></section>') % (
              WRAP, head('Perguntas frequentes', 'Dúvidas <em>antes de agendar</em>.', n()), faq(fq), eyebrow('Blog'), posts, link('Ver os temas do blog', 'blog'))
    # 12 agendamento e localização
    h += cta(s, 'Sua nova versão <em>íntima</em> começa aqui.', 'Agende a sua consulta pelo WhatsApp. A equipe informa os horários disponíveis.', slogan=False,
             segundo='<a %s class="%s">Como chegar%s</a>' % (a('instituto', 'localizacao'), BTN_LINE_DARK, ARROW))
    return dict(slug=s, title='Dra. Letícia Fernandes | Ginecologista em Lucas do Rio Verde',
                desc='Estética íntima, saúde hormonal e ginecologia em Lucas do Rio Verde – MT. Cuidado individualizado com a Dra. Letícia Fernandes. Agende sua consulta.', html=h, faq=fq, wa=None)

# ------------------------------------------------------------------ TRATAMENTO / TECNOLOGIA
def tratamento(slug):
    p = T[slug]; n = Num(); pil = p['pilar']
    trail = [('Início', 'inicio'), (PILARES[pil], pil)]
    if p.get('foto'):
        f = p['foto']; lado = '<div class="x-hero-foto seq-img">%s</div>' % shot(f[0], f[1], f[2], radius='rounded-[2rem]', eager=True)
    else:
        lado = ficha_html(p.get('ficha'), 'Consulta')
    seg = btn('Entenda como funciona', slug, 'entenda')
    h = ('<section class="relative overflow-hidden border-b border-ink/10"><div class="%s x-hero"><div class="seq">%s<div class="mt-10">%s</div><h1 class="x-h1">%s</h1><p class="x-lead">%s</p><div class="x-btn-row">%s%s</div></div>%s</div></section>') % (
        WRAP, crumbs(trail, p['rotulo']), eyebrow(PILARES[pil]), p['h1'], p['lead'], btn_wa(p['botao'], p['wa']), seg, lado)
    corpo = ''.join('<p%s>%s</p>' % (' class="x-first"' if i == 0 else '', c) for i, c in enumerate(p['corpo']))
    ex = ''
    if p.get('extra'):
        aid, t, tx = p['extra']
        ex = '<h3 id="%s-%s" class="scroll-mt-24 mt-12 text-2xl">%s</h3>%s' % (slug, aid, t, ''.join('<p class="mt-3">%s</p>' % x for x in ([tx] if isinstance(tx, str) else tx)))
    if p.get('gloss'):
        ex += gloss_html(p['gloss'])
    f2 = ''
    if p.get('foto2'):
        g = p['foto2']
        f2 = '<div class="reveal mt-10 max-w-md">%s</div>' % (shot(g[0], g[1], g[2], ratio=g[3], w=g[4], h=g[5]) if len(g) > 3 else shot(g[0], g[1], g[2]))
    if p.get('video') and os.environ.get('COM_VIDEO'):
        v = p['video']
        f2 = ('<figure class="x-video reveal"><video controls playsinline preload="none" poster="%s" width="720" height="1280" aria-label="%s"><source src="%s" type="video/mp4"/></video><figcaption>%s</figcaption></figure>') % (img_src(v[1]), e(v[2]), img_src(v[0]), v[3])
    aviso = '' if p.get('sem_aviso') else '<p class="x-aviso">%s</p>' % NOTA
    h += ('<section id="%s-entenda" class="scroll-mt-24 py-20 lg:py-28"><div class="%s x-cols"><div>%s%s</div><div class="reveal x-prose">%s%s%s</div></div></section>') % (
        slug, WRAP, head('Entenda', p['h2a'], n()), f2, corpo, ex, aviso)
    nota = '<p class="x-nota reveal"><strong>Importante.</strong> %s</p>' % p['nota'] if p.get('nota') else ''
    h += ('<section class="bg-paper py-20 lg:py-28"><div class="%s x-cols"><div>%s</div><div><div class="reveal">%s</div>%s</div></div></section>') % (
        WRAP, head('Consulta' if pil != 'tecnologias' else 'Na prática', p['h2b'], n()), checks(p['aval']), nota)
    if p.get('tec'):
        minis = ''.join('<a %s class="x-tec-mini reveal lift">%s<div><b>%s</b><p>%s</p></div></a>' % (a(ts), shot(ti, tt + ', no Instituto Letícia Fernandes', 'center 35%', radius='rounded-2xl'), tt, td) for ts, tt, td, ti in p['tec'])
        h += ('<section class="py-20 lg:py-28"><div class="%s x-cols"><div>%s<p class="reveal mt-6 max-w-md leading-relaxed text-ink-soft">As tecnologias do Instituto são recursos de um plano médico e só são utilizadas quando há indicação.</p></div><div class="grid gap-4">%s</div></div></section>') % (
            WRAP, head('Tecnologias relacionadas', 'Recursos que <em>podem ser indicados</em>.', n()), minis)
    h += ('<section id="%s-duvidas" class="scroll-mt-24 %s py-20 lg:py-28"><div class="%s x-cols"><div>%s</div><div class="reveal">%s</div></div></section>') % (
        slug, 'bg-paper' if p.get('tec') else '', WRAP, head('Perguntas frequentes', 'Dúvidas <em>comuns</em>.', n()), faq(p['faq']))
    h += ('<section class="%s py-20 lg:py-28"><div class="%s">%s<div class="mt-12">%s</div></div></section>') % (
        '' if p.get('tec') else 'bg-paper', WRAP, head('Continue', 'Temas <em>relacionados</em>.', n()), rel_cards(p['rel']))
    h += cta(slug, p['cta'][0], p['cta'][1], p['botao'], p['wa'])
    return dict(slug=slug, title=p['title'], desc=p['desc'], html=h, faq=p['faq'], wa=p['wa'], trail=trail + [(p['rotulo'], slug)],
                img=p['foto'][0] if p.get('foto') else None)

# ------------------------------------------------------------------ PILARES (hubs)
def hub(slug, rot, h1, lead, sub, foto, slugs, h2, txt, title, desc, wa_msg, botao, queixas=None, extra='', fim='Agende a sua <em>consulta</em>.'):
    n = Num(); trail = [('Início', 'inicio')]
    h = ('<section class="relative overflow-hidden border-b border-ink/10"><div class="%s x-hero"><div class="seq">%s<div class="mt-10">%s</div><h1 class="x-h1">%s</h1><p class="x-lead">%s</p><div class="x-btn-row">%s%s</div></div><div class="x-hero-foto seq-img">%s</div></div></section>') % (
        WRAP, crumbs(trail, rot), eyebrow(sub), h1, lead, btn_wa(botao, wa_msg), btn('Ver os temas', slug, 'temas'), shot(foto[0], foto[1], foto[2], radius='rounded-[2rem]', eager=True))
    h += ('<section id="%s-temas" class="scroll-mt-24 py-20 lg:py-28"><div class="%s x-cols"><div>%s<p class="reveal mt-6 max-w-md leading-relaxed text-ink-soft">%s</p></div><div>%s</div></div></section>') % (
        slug, WRAP, head('Temas', h2, n()), txt, lista(slugs).replace('x-links"', 'x-links" style="margin-top:0"'))
    if extra: h += extra(n())
    h += ('<section class="relative overflow-hidden bg-ink py-20 text-cream lg:py-28">%s<div class="%s relative">%s%s</div></section>') % (
        ORN % '-bottom-48 -left-40', WRAP, head('Jornada do cuidado', 'Como o cuidado <em>acontece</em>.', n(), dark=True), steps(JORNADA))
    fq = [Q_AGENDAR, Q_CONVENIO, Q_DURACAO, Q_VALOR]
    h += ('<section id="%s-duvidas" class="scroll-mt-24 py-20 lg:py-28"><div class="%s x-cols"><div>%s</div><div class="reveal">%s</div></div></section>') % (
        slug, WRAP, head('Perguntas frequentes', 'Dúvidas <em>comuns</em>.', n()), faq(fq))
    h += cta(slug, fim, 'A equipe informa os horários disponíveis pelo WhatsApp.', botao, wa_msg)
    return dict(slug=slug, title=title, desc=desc, html=h, faq=fq, wa=wa_msg, trail=trail + [(rot, slug)], img=foto[0])

def estetica():
    return hub('estetica-e-saude-intima', 'Estética e saúde íntima', 'Estética e <em>saúde íntima</em>',
               'Cuidado para queixas de conforto, função e aparência da região íntima, sempre a partir de uma avaliação individual.', 'Pilar de cuidado',
               ('laser-b.webp', 'Dra. Letícia Fernandes ao lado do equipamento de laser de CO₂', 'center 30%'),
               ['cirurgia-intima', 'clareamento-intimo', 'flacidez-vaginal', 'ressecamento-intimo', 'incontinencia-urinaria', 'saude-pelvica'],
               'Encontre o tema que <em>fala com você</em>.', 'Cada página explica a queixa, como é a avaliação e quais caminhos podem ser discutidos em consulta.',
               'Estética e saúde íntima em Lucas do Rio Verde | Dra. Letícia Fernandes',
               'Cirurgia íntima a laser, clareamento, flacidez vaginal, ressecamento, perda de urina e saúde pélvica. Consulta com a Dra. Letícia Fernandes.',
               wa_info('a consulta de estética e saúde íntima'), 'Agende sua consulta')

def mulher40():
    sinais = lambda num: ('<section class="bg-paper py-20 lg:py-28"><div class="%s x-cols"><div>%s</div><div><div class="reveal">%s</div><p class="x-aviso reveal">%s</p></div></div></section>') % (
        WRAP, head('O que observar', 'Sinais que <em>merecem atenção</em>.', num), checks(['Ondas de calor', 'Alterações do sono', 'Mudanças na libido', 'Cansaço e indisposição']),
        'Esses sinais podem ter diferentes causas. A consulta avalia sintomas, histórico e exames antes de definir qualquer cuidado.')
    d = hub('mulher-40', 'Mulher 40+', 'Mulher <em>40+</em>',
            'Menopausa, saúde hormonal, libido, sono e disposição: um cuidado que considera sintomas, histórico e exames, com reposição de vitaminas e soroterapia quando indicadas.', 'Pilar de cuidado',
            ('sobre.webp', 'Dra. Letícia Fernandes', 'center 20%'), ['menopausa', 'soroterapia'],
            'Cuidado para <em>esta fase</em>.', 'As possibilidades são apresentadas com benefícios, riscos e alternativas, para que a decisão seja tomada em conjunto.',
            'Mulher 40+: menopausa e saúde hormonal | Dra. Letícia Fernandes',
            'Menopausa, saúde hormonal, libido, sono e cansaço. Consulta com a Dra. Letícia Fernandes, com reposição hormonal e de vitaminas quando indicadas.',
            WA_40, 'Agende sua consulta de saúde hormonal', extra=sinais, fim='Agende a sua consulta de <em>saúde hormonal</em>.')
    return d

def ginecologia():
    slug = 'ginecologia'; n = Num(); trail = [('Início', 'inicio')]
    msg = wa_info('a consulta ginecológica')
    h = ('<section class="relative overflow-hidden border-b border-ink/10"><div class="%s x-hero"><div class="seq">%s<div class="mt-10">%s</div><h1 class="x-h1">Consulta <em>ginecológica</em></h1>'
         '<p class="x-lead">Uma consulta de aproximadamente 1h30, com tempo para ouvir suas queixas, compreender seu histórico e esclarecer dúvidas.</p><div class="x-btn-row">%s%s</div></div><div class="x-hero-foto seq-img">%s</div></div></section>') % (
             WRAP, crumbs(trail, 'Ginecologia'), eyebrow('Ginecologia'), btn_wa('Agende sua consulta', msg), btn('Consulta online', 'consulta-online'),
             shot('sala-exame.webp', 'Dra. Letícia Fernandes na sala de exame do Instituto', 'center 40%', radius='rounded-[2rem]', eager=True))
    h += ('<section id="ginecologia-entenda" class="scroll-mt-24 py-20 lg:py-28"><div class="%s x-cols"><div>%s</div><div><div class="reveal x-prose"><p class="x-first">Inclui preventivo quando indicado e retorno em até 30 dias, conforme as condições do atendimento.</p></div>'
          '<div class="reveal mt-9">%s</div><div class="reveal">%s</div><p class="x-aviso reveal">%s</p></div></div></section>') % (
              WRAP, head('A consulta', 'Tempo para <em>ouvir e explicar</em>.', n()),
              checks(['Duração de aproximadamente 1h30', 'Escuta das queixas e do histórico', 'Preventivo, quando indicado', 'Retorno em até 30 dias, conforme as condições do atendimento', 'Atendimento particular, com hora marcada']),
              gloss_html([('Preventivo', 'exame de rastreamento do câncer do colo do útero, também chamado de Papanicolau.')]), NOTA)
    h += ('<section id="ginecologia-temas" class="scroll-mt-24 bg-paper py-20 lg:py-28"><div class="%s x-cols"><div>%s<p class="reveal mt-6 max-w-md leading-relaxed text-ink-soft">Temas frequentes no consultório, cada um com a sua página.</p></div><div>%s</div></div></section>') % (
        WRAP, head('Também em ginecologia', 'Cuidado para <em>cada necessidade</em>.', n()), lista(['contracepcao', 'infeccoes-recorrentes', 'consulta-online']).replace('x-links"', 'x-links" style="margin-top:0"'))
    fq = [Q_AGENDAR, Q_CONVENIO,
          ('A consulta inclui o preventivo?', 'Inclui, quando há indicação.'),
          ('Existe retorno?', 'Sim. O retorno ocorre em até 30 dias, conforme as condições do atendimento.'),
          ('Posso fazer a consulta online?', 'Sim. A consulta online tem aproximadamente 1h30 e respeita os limites do atendimento a distância.'), Q_VALOR]
    h += ('<section id="ginecologia-duvidas" class="scroll-mt-24 py-20 lg:py-28"><div class="%s x-cols"><div>%s</div><div class="reveal">%s</div></div></section>') % (
        WRAP, head('Perguntas frequentes', 'Dúvidas <em>comuns</em>.', n()), faq(fq))
    h += cta(slug, 'Agende a sua <em>consulta</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.', 'Agende sua consulta', msg)
    return dict(slug=slug, title='Consulta ginecológica em Lucas do Rio Verde | Dra. Letícia Fernandes',
                desc='Consulta ginecológica de aproximadamente 1h30 com a Dra. Letícia Fernandes, em Lucas do Rio Verde – MT. Preventivo quando indicado e consulta online.',
                html=h, faq=fq, wa=msg, trail=trail + [('Ginecologia', slug)], img='sala-exame.webp')

def tecnologias():
    slug = 'tecnologias'; n = Num(); trail = [('Início', 'inicio')]
    h = ('<section class="relative overflow-hidden border-b border-ink/10"><div class="%s x-hero"><div class="seq">%s<div class="mt-10">%s</div><h1 class="x-h1">Inovação a serviço da <em>saúde feminina</em>.</h1>'
         '<p class="x-lead">Desde 2021, a Dra. Letícia Fernandes vem incorporando tecnologias voltadas à saúde íntima feminina em Lucas do Rio Verde. O Instituto reúne laser de CO₂, cadeira EMSella e LEDterapia, utilizados conforme a avaliação médica e as necessidades de cada paciente.</p>'
         '<div class="x-btn-row">%s</div></div><div class="x-hero-foto seq-img">%s</div></div></section>') % (
             WRAP, crumbs(trail, 'Tecnologias'), eyebrow('Tecnologias'), btn_wa('Agende sua consulta'),
             shot('laser.webp', 'Dra. Letícia Fernandes ao lado do equipamento de laser de CO₂', 'center 35%', radius='rounded-[2rem]', eager=True))
    blocos = [('laser-intimo', 'laser-b.webp', 'Dra. Letícia Fernandes ao lado do equipamento de laser de CO₂', 'Laser <em>íntimo</em>', 'O Instituto dispõe de laser de CO₂ DEKA MonaLisa Touch para procedimentos e protocolos selecionados de saúde íntima.', 'Conhecer o laser íntimo'),
              ('emsella', 'emsella-b.webp', 'Dra. Letícia Fernandes sentada na cadeira EMSella', 'Cadeira <em>EMSella</em>', 'Tecnologia não invasiva que estimula contrações da musculatura do assoalho pélvico. As sessões duram aproximadamente 28 minutos e são realizadas com a roupa do corpo.', 'Conhecer a EMSella'),
              ('ledterapia', 'led.webp', 'Dra. Letícia Fernandes com o aplicador de LED', '<em>LED</em>terapia', 'Pode integrar protocolos complementares de cuidado e recuperação de tecidos, quando indicada pela Dra. Letícia.', 'Conhecer a LEDterapia')]
    for i, (sl, f, alt, t, tx, lb) in enumerate(blocos):
        h += ('<section id="tecnologias-%s" class="scroll-mt-24 %s py-20 lg:py-28"><div class="%s x-pilar%s"><div class="reveal x-pilar-foto"><a %s aria-label="%s">%s</a></div><div>%s<p class="reveal mt-6 max-w-xl text-lg leading-relaxed text-ink-soft">%s</p><div class="reveal mt-8">%s</div></div></div></section>') % (
            sl, 'bg-paper' if i % 2 else '', WRAP, ' rev' if i % 2 else '', a(sl), lb, shot(f, alt, 'center 30%'), head('Tecnologia', t, n()), tx, link(lb, sl))
    h += ('<section class="py-14"><div class="%s"><p class="x-nota reveal" style="margin-top:0"><strong>Importante.</strong> As tecnologias são recursos de um plano médico, não soluções para todos os casos. A indicação depende da avaliação, e os benefícios esperados, riscos e limitações são explicados em consulta.</p></div></section>') % WRAP
    h += cta(slug, 'Saiba qual recurso é <em>indicado para você</em>.', 'A equipe informa os horários disponíveis pelo WhatsApp.')
    return dict(slug=slug, title='Laser íntimo, EMSella e LEDterapia | Instituto Letícia Fernandes',
                desc='Laser íntimo de CO₂, cadeira EMSella e LEDterapia em Lucas do Rio Verde – MT, utilizados conforme a avaliação médica e as necessidades de cada paciente.',
                html=h, wa=None, trail=trail + [('Tecnologias', slug)], img='laser.webp')

# ------------------------------------------------------------------ SOBRE
def sobre():
    slug = 'sobre'; n = Num(); trail = [('Início', 'inicio')]
    h = ('<section class="relative overflow-hidden border-b border-ink/10"><div class="%s relative grid items-center gap-10 py-10 lg:grid-cols-12 lg:gap-14 lg:py-16"><div class="seq lg:col-span-7">%s<div class="mt-10">%s</div>'
         '<h1 class="mt-5 text-balance text-[2.85rem] leading-[1.02] sm:text-[4.2rem] lg:text-[5rem]">Dra. Letícia <em>Fernandes</em></h1><p class="mt-7 max-w-xl text-lg leading-relaxed text-ink-soft">%s</p>'
         '<dl class="mt-9 flex flex-wrap gap-x-12 gap-y-4 border-t border-ink/10 pt-7 text-sm"><div><dt class="text-[0.7rem] uppercase tracking-[0.16em] text-ink-soft">Registro profissional</dt><dd class="mt-1.5 font-medium">CRM-MT 13131</dd></div>'
         '<div><dt class="text-[0.7rem] uppercase tracking-[0.16em] text-ink-soft">Registro de especialista</dt><dd class="mt-1.5 font-medium">RQE 6242</dd></div>'
         '<div><dt class="text-[0.7rem] uppercase tracking-[0.16em] text-ink-soft">Atendimento</dt><dd class="mt-1.5 font-medium">Instituto Letícia Fernandes</dd></div></dl><div class="x-btn-row">%s%s</div></div>'
         '<div class="seq-img relative mx-auto w-full max-w-[20rem] sm:max-w-[23rem] lg:col-span-5 lg:max-w-[29rem] lg:justify-self-end"><div class="retrato relative aspect-[4/5] w-full overflow-hidden rounded-[2rem] ">'
         '<img src="%s" alt="Dra. Letícia Fernandes" width="1000" height="1500" fetchpriority="high" decoding="async" class="v3-cover" style="object-position:center 22%%"/></div></div></div></section>') % (
             WRAP, crumbs(trail, 'Sobre a Dra. Letícia'), eyebrow('Sobre a médica'), ASSIN, btn_wa('Agende sua consulta'), btn('Conheça os tratamentos', 'estetica-e-saude-intima'), img_src('sobre-estudio.webp'))
    h += ('<section class="py-20 lg:py-28"><div class="%s x-cols"><div>%s</div><div class="reveal x-prose">'
          '<p class="x-first">Médica formada há mais de 10 anos, a Dra. Letícia Fernandes atua em Lucas do Rio Verde desde 2021, dedicando-se à ginecologia, à estética íntima e à qualidade de vida feminina.</p>'
          '<p>Sua trajetória é marcada pela incorporação de tecnologias voltadas à saúde íntima e pelo desenvolvimento de protocolos individualizados.</p>'
          '<p>Sua atuação contempla cirurgia íntima a laser, flacidez vaginal, incontinência urinária, rejuvenescimento íntimo, ressecamento e cuidados relacionados à menopausa. O acompanhamento cirúrgico inclui um planejamento individualizado de recuperação, com foco no conforto e na cicatrização.</p>'
          '<p>À frente do Instituto Letícia Fernandes, acredita em um cuidado que respeita a história, as necessidades e o momento de vida de cada mulher.</p></div></div></section>') % (
              WRAP, head('Apresentação', 'Uma trajetória dedicada à <em>saúde da mulher</em>.', n()))
    form = [('2014', 'Graduação em Medicina', 'Universidade Iguaçu (UNIG) · Nova Iguaçu – RJ'),
            ('2018 a 2021', 'Residência Médica', 'Hospital Irmã Denise (CASU) e Centro Universitário de Caratinga (UNEC) · Caratinga – MG. Programa credenciado pela CNRM/MEC, com título de especialista (RQE 6242).')]
    h += ('<section id="sobre-formacao" class="scroll-mt-24 bg-paper py-20 lg:py-28"><div class="%s x-pilar"><div class="reveal x-pilar-foto">%s</div><div>%s<ol class="x-formacao">%s</ol>'
          '<p class="reveal x-aviso">Registro profissional: CRM-MT 13131. Registro de especialista: RQE 6242.</p></div></div></section>') % (
              WRAP, shot('certificados.webp', 'Dra. Letícia Fernandes diante dos diplomas e certificados, no Instituto', 'center 55%'), head('Formação', 'Formação e <em>especialização</em>.', n()),
              ''.join('<li class="reveal"><span class="a">%s</span><h3>%s</h3><p>%s</p></li>' % f for f in form))
    h += ('<section class="py-20 lg:py-32"><div class="%s v3-tec v3-quote"><div class="reveal v3-tec-foto">%s</div><figure class="reveal"><span class="block font-display text-7xl leading-[0.6] text-clay" aria-hidden="true">“</span>'
          '<blockquote class="mt-6 font-display font-light" style="line-height:1.2">Cuidar da autoestima e do bem-estar íntimo de cada mulher é uma missão que levo com amor e dedicação.</blockquote>'
          '<figcaption class="mt-8 text-sm text-ink-soft">Dra. Letícia Fernandes · em publicação no perfil do Instituto</figcaption></figure></div></section>') % (
              WRAP, shot('hero.webp', 'Dra. Letícia Fernandes', 'center 15%'))
    difs = [('Mais de 10 anos de formação médica', 'Com atuação em ginecologia, estética íntima e qualidade de vida feminina.'),
            ('Em Lucas do Rio Verde desde 2021', 'Com a incorporação de tecnologias voltadas à saúde íntima.'),
            ('Consulta de aproximadamente 1h30', 'Tempo para ouvir, examinar e esclarecer dúvidas.'),
            ('Acompanhamento individualizado', 'Planejamento de recuperação com foco no conforto e na cicatrização.')]
    h += ('<section class="relative overflow-hidden bg-ink py-20 text-cream lg:py-32">%s<div class="%s relative grid gap-12 lg:grid-cols-[0.8fr_1.2fr] lg:gap-20"><div>%s<div class="reveal mt-9">%s</div></div>'
          '<ul class="grid gap-x-10 gap-y-9 sm:grid-cols-2">%s</ul></div></section>') % (
              ORN % '-bottom-48 -left-40', WRAP, head('Diferenciais', 'O que orienta <em>o cuidado</em>.', n(), dark=True), link('Conhecer o Instituto', 'instituto', dark=True),
              ''.join('<li class="reveal border-t border-cream/15 pt-5"><h3 class="h-sans text-base font-medium text-cream">%s</h3><p class="mt-2 leading-relaxed text-cream/70">%s</p></li>' % d for d in difs))
    h += ('<section class="py-20 lg:py-28"><div class="%s">%s%s</div></section>') % (WRAP, head('Jornada do cuidado', 'Da primeira conversa ao <em>acompanhamento</em>.', n()), steps(JORNADA, claro=True))
    h += ('<section class="bg-paper py-20 lg:py-28"><div class="%s">%s<div class="mt-12">%s</div></div></section>') % (WRAP, head('Áreas de atuação', 'Três pilares de <em>cuidado</em>.', n()), rel_cards(['estetica-e-saude-intima', 'mulher-40', 'ginecologia']).replace('>Saiba mais</span><b>', '>Pilar</span><b>').replace('>Ginecologia</span><b>Consulta ginecológica</b>', '>Pilar</span><b>Ginecologia</b>'))
    h += cta(slug, 'Agende uma consulta com a <em>Dra. Letícia</em>.', 'O primeiro contato é feito pelo WhatsApp.')
    return dict(slug=slug, title='Sobre a Dra. Letícia Fernandes | Ginecologista em Lucas do Rio Verde',
                desc='Conheça a Dra. Letícia Fernandes, ginecologista com atuação em estética íntima em Lucas do Rio Verde – MT. CRM-MT 13131 | RQE 6242.',
                html=h, wa=None, trail=trail + [('Sobre a Dra. Letícia', slug)], img='sobre-estudio.webp', pessoa=True)

# ------------------------------------------------------------------ INSTITUTO
DIM = {'laser-c.webp': (1500, 1000), 'instituto-fachada.webp': (1672, 941), 'recepcao.webp': (1280, 720), 'recepcao-balcao.webp': (720, 1280), 'soroterapia.webp': (720, 1280), 'soroterapia-b.webp': (720, 1280), 'emsella-equip.webp': (720, 1280)}

def instituto():
    slug = 'instituto'; n = Num(); trail = [('Início', 'inicio')]
    h = ('<section class="relative"><div class="relative x-capa overflow-hidden" data-parallax><img src="%s" alt="Fachada do Instituto Letícia Fernandes, em Lucas do Rio Verde" width="1672" height="941" fetchpriority="high" decoding="async" class="absolute inset-0 h-[116%%] w-full object-cover" style="object-position:38%% center"/>'
         '<div class="absolute inset-0 x-grad" aria-hidden="true"></div><div class="absolute inset-x-0 bottom-0 text-cream"><div class="%s seq pb-10 lg:pb-16">%s'
         '<p class="mt-8 text-xs font-medium uppercase tracking-[0.18em] text-sage">Instituto Letícia Fernandes</p><h1 class="x-h1 max-w-3xl">Um espaço pensado para o <em>conforto</em> e a privacidade.</h1><div class="x-btn-row">%s<a %s class="%s">Como chegar%s</a></div></div></div></div></section>') % (
             img_src('instituto-fachada.webp'), WRAP, crumbs(trail, 'Nosso Instituto').replace('text-ink-soft', 'text-cream/70').replace('hover:text-ink', 'hover:text-cream').replace('class="text-ink"', 'class="text-cream"'), btn_wa('Agende sua consulta', None, BTN_CREAM), a('instituto', 'localizacao'), BTN_LINE_DARK, ARROW)
    h += ('<section class="py-20 lg:py-28"><div class="%s x-cols"><div>%s</div><div><div class="reveal x-prose"><p class="x-first">No Centro de Lucas do Rio Verde, o Instituto reúne consultório, salas de procedimentos e as tecnologias utilizadas pela Dra. Letícia, em um ambiente de conforto, privacidade e acolhimento.</p></div>'
          '<div class="reveal mt-9">%s</div></div></div></section>') % (
              WRAP, head('Estrutura', 'Tudo em <em>um só lugar</em>.', n()),
              checks(['Recepção', 'Consultório e sala de exame', 'Sala de procedimentos com laser de CO₂', 'Cadeira EMSella', 'LEDterapia', 'Sala exclusiva de soroterapia']))
    gal = [('recepcao.webp', 'Recepção do Instituto, com poltronas e balcão de atendimento', 'Recepção', 'center'),
           ('recepcao-balcao.webp', 'Balcão de atendimento da recepção do Instituto', 'Atendimento', 'center 60%'),
           ('soroterapia-b.webp', 'Sala de soroterapia do Instituto, com poltrona reclinável', 'Sala de soroterapia', 'center 60%'),
           ('soroterapia.webp', 'Poltronas reclináveis da sala de soroterapia', 'Poltronas de soroterapia', 'center 55%'),
           ('certificados.webp', 'Dra. Letícia Fernandes diante dos certificados, no Instituto', 'Sala de atendimento', 'center 55%'),
           ('laser-c.webp', 'Sala de procedimentos com o equipamento de laser de CO₂', 'Sala de procedimentos', 'center'),
           ('sala-exame.webp', 'Sala de exame ginecológico do Instituto', 'Sala de exame', 'center 45%'),
           ('emsella-equip.webp', 'Cadeira EMSella e seu equipamento, no Instituto', 'Cadeira EMSella', 'center 60%'),
           ('led.webp', 'Aplicador de LED, no Instituto', 'LEDterapia', 'center 30%'),
           ('instituto-fachada.webp', 'Fachada do Instituto Letícia Fernandes', 'Fachada', '38% center')]
    zoom = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" class="size-4"><path d="M8 3H3v5M12 17h5v-5M3 3l6 6M17 17l-6-6" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
    h += ('<section id="instituto-galeria" class="scroll-mt-24 bg-paper py-20 lg:py-28"><div class="%s"><div class="grid items-end gap-6 lg:grid-cols-12"><div class="lg:col-span-7">%s</div><p class="reveal text-sm leading-relaxed text-ink-soft lg:col-span-5">Fotografias do Instituto Letícia Fernandes. Selecione uma imagem para ampliá-la.</p></div>'
          '<div class="x-gal mt-14">%s</div></div></section>') % (
              WRAP, head('Galeria', 'Conheça <em>o espaço</em>.', n()),
              ''.join('<div class="reveal"><button type="button" data-lightbox data-caption="%s" aria-label="Ampliar fotografia: %s" class="shot group relative block overflow-hidden bg-sand text-left aspect-[4/5] w-full rounded-2xl"><img src="%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async" class="absolute inset-0 h-full w-full object-cover" style="object-position:%s"/>'
                      '<span class="shot-cap pointer-events-none absolute inset-x-0 bottom-0 flex items-end justify-between gap-4 p-5 text-cream"><span class="font-display text-xl">%s</span><span class="flex size-9 shrink-0 items-center justify-center rounded-full border border-cream/60" aria-hidden="true">%s</span></span></button></div>' % (c, c, img_src(f), alt, DIM.get(f, (1000, 1500))[0], DIM.get(f, (1000, 1500))[1], pos, c, zoom) for f, alt, c, pos in gal))
    com = [('Acessibilidade', ['Entrada acessível para pessoas em cadeira de rodas', 'Banheiro acessível', 'Vaga de estacionamento acessível']),
           ('Estacionamento', ['Estacionamento no local', 'Vagas cobertas e gratuitas']),
           ('Comodidades', ['Banheiro para pacientes', 'Atendimento com hora marcada']),
           ('Acolhimento', ['Ambiente que acolhe a comunidade LGBTQ+', 'Espaço seguro para pessoas transgênero'])]
    h += ('<section class="py-20 lg:py-28"><div class="%s">%s<ul class="mt-14 grid gap-x-10 gap-y-12 sm:grid-cols-2 xl:grid-cols-4">%s</ul></div></section>') % (
        WRAP, head('Comodidades e acessibilidade', 'Conforto e acolhimento em <em>cada detalhe</em>.', n()),
        ''.join('<li class="reveal border-t border-ink/20 pt-6"><h3 class="h-sans text-xs font-medium uppercase tracking-[0.18em] text-clay">%s</h3><div class="mt-5">%s</div></li>' % (t, checks(i)) for t, i in com))
    h += avaliacoes_html(slug, n())
    h += ('<section id="instituto-localizacao" class="scroll-mt-24 bg-ink py-20 text-cream lg:py-28"><div class="%s grid gap-12 lg:grid-cols-2 lg:gap-16"><div>%s'
          '<dl class="reveal mt-10 border-y border-cream/15 text-sm leading-relaxed [&>div+div]:border-t [&>div+div]:border-cream/15">'
          '<div class="grid grid-cols-[6.5rem_1fr] gap-4 py-4"><dt class="text-xs uppercase tracking-[0.16em] text-sage">Endereço</dt><dd class="text-cream/85">Rua Júlio de Castilho, 212-S<span class="block">Centro · Lucas do Rio Verde - MT</span><span class="block">CEP 78460-017</span></dd></div>'
          '<div class="grid grid-cols-[6.5rem_1fr] gap-4 py-4"><dt class="text-xs uppercase tracking-[0.16em] text-sage">Horários</dt><dd class="text-cream/85">%s<span class="block">Atendimento com hora marcada.</span></dd></div>'
          '<div class="grid grid-cols-[6.5rem_1fr] gap-4 py-4"><dt class="text-xs uppercase tracking-[0.16em] text-sage">Contato</dt><dd class="text-cream/85">WhatsApp %s</dd></div></dl>'
          '<div class="reveal mt-9 flex flex-col gap-3 sm:flex-row"><a href="%s" target="_blank" rel="noopener noreferrer" class="%s">Abrir no Google Maps%s</a><a %s class="%s">Agendamento%s</a></div></div><div class="reveal min-h-[22rem]">%s</div></div></section>') % (
              WRAP, head('Localização', 'Como <em>chegar</em>.', n(), dark=True), ''.join('<span class="block">%s</span>' % x for x in HORARIOS), TEL, MAPS, BTN_CREAM, ARROW, a('agendamento'), BTN_LINE_DARK, ARROW, mapa())
    h += cta(slug, 'Agende a sua consulta no <em>Instituto</em>.', 'Consultas com hora marcada, agendadas pelo WhatsApp.')
    return dict(slug=slug, title='Nosso Instituto | Instituto Letícia Fernandes, Lucas do Rio Verde – MT',
                desc='Conheça o Instituto Letícia Fernandes, no Centro de Lucas do Rio Verde – MT: estrutura, tecnologias, localização e horários.',
                html=h, wa=None, trail=trail + [('Nosso Instituto', slug)], img='instituto-fachada.webp')

# ------------------------------------------------------------------ BLOG
def blog():
    slug = 'blog'; trail = [('Início', 'inicio')]
    h = ('<section class="border-b border-ink/10"><div class="%s seq py-10 lg:py-16">%s<div class="mt-10">%s</div><h1 class="x-h1">Informação clara sobre a <em>saúde da mulher</em>.</h1>'
         '<p class="x-lead">Os primeiros artigos estão em preparação. Todos serão assinados e revisados pela Dra. Letícia Fernandes, com data de atualização e fontes clínicas.</p><div class="x-btn-row">%s%s</div></div></section>') % (WRAP, crumbs(trail, 'Blog'), eyebrow('Blog'), btn_wa('Agende sua consulta'), btn('Conheça os tratamentos', 'estetica-e-saude-intima'))
    h += ('<section class="py-16 lg:py-24"><div class="%s">%s<div class="x-blog mt-12">%s</div></div></section>') % (
        WRAP, head('Em preparação', 'Os primeiros <em>temas</em>.', '01'),
        ''.join('<article class="x-post reveal"><p class="t"><span>%s</span><span>Em breve</span></p><h3>%s</h3><a %s>Enquanto isso: %s %s</a></article>' % (tag, t, a(sl), nome(sl), ARROW) for t, sl, tag in BLOG))
    h += cta(slug, 'Prefere conversar com <em>a equipe</em>?', 'Tire suas dúvidas sobre o atendimento pelo WhatsApp.')
    return dict(slug=slug, title='Blog | Dra. Letícia Fernandes', desc='Artigos sobre saúde íntima, menopausa e ginecologia, assinados e revisados pela Dra. Letícia Fernandes. Primeiros temas em preparação.',
                html=h, wa=None, trail=trail + [('Blog', slug)])

# ------------------------------------------------------------------ AGENDAMENTO
def agendamento():
    slug = 'agendamento'; n = Num(); trail = [('Início', 'inicio')]
    passos = ['Envie uma mensagem pelo WhatsApp.', 'A equipe informa os horários disponíveis.', 'A consulta é confirmada, com as orientações de preparo.']
    h = ('<section class="relative overflow-hidden bg-ink text-cream">%s<div class="%s relative grid gap-12 py-12 x-ag-hero lg:items-end lg:gap-20 lg:py-20"><div class="seq">%s'
         '<p class="mt-10 text-xs font-medium uppercase tracking-[0.18em] text-sage">Agendamento</p><h1 class="x-h1">Agende a sua <em>consulta</em>.</h1>'
         '<p class="x-lead" style="color:rgba(246,242,234,.75)">O agendamento é feito pelo WhatsApp, diretamente com a equipe do Instituto. O atendimento é particular, presencial ou online.</p><div class="x-btn-row">%s</div></div>'
         '<div class="reveal"><p class="text-xs uppercase tracking-[0.18em] text-sage">Como agendar</p><ol class="mt-4 border-b border-cream/15">%s</ol></div></div></section>') % (
             ORN % '-right-32 -top-40', WRAP, crumbs(trail, 'Agendamento').replace('text-ink-soft', 'text-cream/70').replace('hover:text-ink', 'hover:text-cream').replace('class="text-ink"', 'class="text-cream"'),
             btn_wa('Agendar pelo WhatsApp', None, BTN_CREAM),
             ''.join('<li class="flex gap-4 border-t border-cream/15 py-4"><span class="font-display text-2xl font-light leading-none text-sage">%d</span><span class="text-cream/80">%s</span></li>' % (i + 1, p) for i, p in enumerate(passos)))
    li = 'reveal grid grid-cols-[2.75rem_1fr] items-center gap-x-5 gap-y-2 border-b border-ink/15 py-6 md:grid-cols-[2.75rem_11rem_1fr_auto] md:gap-x-8'
    ic = '<span class="flex size-11 items-center justify-center rounded-full bg-sand/70 text-ink">%s</span>'
    lk = 'inline-flex items-center gap-2 border-b border-ink/40 pb-1 text-sm font-medium transition-colors hover:border-ink'
    fone = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true" class="size-5"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z" stroke-linejoin="round"></path></svg>'
    def canal(icon, t, v, d, acao):
        return '<li class="%s">%s<h3 class="text-2xl">%s</h3><div class="col-start-2 md:col-start-auto"><p class="font-medium">%s</p><p class="mt-0.5 text-sm leading-relaxed text-ink-soft">%s</p></div><div class="col-start-2 md:col-start-auto md:justify-self-end">%s</div></li>' % (li, ic % icon, t, v, d, acao)
    h += ('<section class="py-20 lg:py-28"><div class="%s grid gap-10 lg:grid-cols-12 lg:gap-16"><div class="lg:col-span-4">%s</div><ul class="border-t border-ink/15 lg:col-span-8">%s%s%s</ul></div></section>') % (
        WRAP, head('Canais de atendimento', 'Fale com <em>o Instituto</em>.', n()),
        canal(wa_icon(), 'WhatsApp', TEL, 'Canal preferencial para agendamentos e remarcações.', '<a %s class="%s">Iniciar conversa%s</a>' % (wa(), lk, ARROW)),
        canal(fone, 'Telefone', TEL, 'Atendimento nos horários de funcionamento do Instituto.', '<a href="tel:+%s" class="%s">Ligar%s</a>' % (WA_NUM, lk, ARROW)),
        canal(INSTA_ICON.replace('size-4', 'size-5'), 'Instagram', '@draleticiaginecologista', 'Conteúdos informativos sobre saúde da mulher.', '<a href="%s" target="_blank" rel="noopener noreferrer" class="%s">Acessar o perfil%s</a>' % (INSTA, lk, ARROW)))
    h += ('<section id="agendamento-endereco" class="scroll-mt-24 bg-paper py-20 lg:py-28"><div class="%s grid gap-12 lg:grid-cols-2 lg:gap-16"><div>%s'
          '<div class="reveal mt-10 grid gap-8 sm:grid-cols-2"><div><h3 class="h-sans text-xs font-medium uppercase tracking-[0.18em] text-clay">Endereço</h3><address class="mt-4 space-y-1 not-italic leading-relaxed text-ink-soft"><p class="font-medium text-ink">Instituto Letícia Fernandes</p><p>Rua Júlio de Castilho, 212-S</p><p>Centro · Lucas do Rio Verde - MT</p><p>CEP 78460-017</p></address>'
          '<p class="mt-5"><a href="%s" target="_blank" rel="noopener noreferrer" class="%s">Abrir no Google Maps%s</a></p></div>'
          '<div><h3 class="h-sans text-xs font-medium uppercase tracking-[0.18em] text-clay">Horários de atendimento</h3><div class="mt-4 space-y-1 leading-relaxed text-ink-soft"><p>Segunda: 08h às 11h · 13h às 18h</p><p>Terça a sexta: 08h às 12h · 13h às 18h</p><p class="pt-2 text-sm">Atendimento com hora marcada.</p></div>'
          '<p class="mt-5">%s</p></div></div></div><div class="reveal min-h-[22rem]">%s</div></div></section>') % (
              WRAP, head('Endereço e horários', 'Onde e quando <em>atendemos</em>.', n()), MAPS, lk, ARROW, link('Conhecer o Instituto', 'instituto').replace(LINK, lk), mapa())
    h += ('<section id="agendamento-mensagem" class="scroll-mt-24 py-20 lg:py-28"><div class="%s x-cols"><div>%s<p class="reveal mt-6 max-w-md leading-relaxed text-ink-soft">Informe apenas o necessário para a equipe retornar. A mensagem abre pronta no WhatsApp do Instituto.</p></div>'
          '<form class="x-form reveal" data-wa="%s" novalidate aria-label="Pedido de agendamento">'
          '<div><label for="ag-nome">Nome</label><input id="ag-nome" name="nome" type="text" autocomplete="name" required aria-describedby="ag-nome-erro"/><p id="ag-nome-erro" class="x-erro" hidden>Informe o seu nome.</p></div>'
          '<div><label for="ag-contato">WhatsApp ou telefone</label><input id="ag-contato" name="contato" type="tel" inputmode="tel" autocomplete="tel" required aria-describedby="ag-contato-erro"/><p id="ag-contato-erro" class="x-erro" hidden>Informe um número para contato.</p></div>'
          '<fieldset><legend>Preferência de atendimento</legend><div class="x-opts"><label><input type="radio" name="preferencia" value="Presencial, no Instituto" checked/>Presencial, no Instituto</label><label><input type="radio" name="preferencia" value="Consulta online"/>Consulta online</label></div></fieldset>'
          '<p class="x-priv">Este formulário não armazena dados neste site e não pede informações de saúde: os três campos acima são enviados por você, pelo WhatsApp. Saiba mais na <a %s class="x-inline">política de privacidade</a>. Em situações de urgência, procure o pronto atendimento mais próximo.</p>'
          '<div><button type="submit" class="%s">%sEnviar pelo WhatsApp</button></div><p data-status role="status" aria-live="polite" class="x-priv"></p></form></div></section>') % (
              WRAP, head('Mensagem', 'Prefere que a equipe <em>retorne</em>?', n()), WA_NUM, a('privacidade'), BTN_INK, wa_icon())
    fq = [('Como é feito o agendamento?', 'Pelo WhatsApp. Qualquer botão de agendamento do site abre a conversa com a equipe do Instituto.'),
          ('O atendimento é realizado por convênios?', 'Não. O atendimento é particular.'),
          Q_DURACAO,
          ('Existe retorno?', 'Sim. Na consulta ginecológica, o retorno ocorre em até 30 dias, conforme as condições do atendimento.'),
          ('Há atendimento a distância?', 'Sim. A Dra. Letícia realiza consulta online de aproximadamente 1h30, respeitando os limites do atendimento a distância.'),
          ('É necessário agendar com antecedência?', 'Sim. O atendimento é realizado exclusivamente com hora marcada.'),
          ('Quais são os valores e as formas de pagamento?', 'A equipe informa os valores e as formas de pagamento pelo WhatsApp. Quando há indicação de procedimento, o orçamento é definido após a avaliação.')]
    levar = ['Documento de identificação com foto', 'Exames anteriores, inclusive os mais antigos', 'Relação dos medicamentos em uso', 'Dúvidas anotadas, para que nenhuma deixe de ser esclarecida']
    h += ('<section id="agendamento-duvidas" class="scroll-mt-24 bg-paper py-20 lg:py-28"><div class="%s grid gap-12 lg:grid-cols-12 lg:gap-16"><div class="lg:col-span-5">%s'
          '<div class="reveal mt-10 rounded-3xl bg-sand/70 p-7 sm:p-8"><h3 class="h-sans text-xs font-medium uppercase tracking-[0.18em] text-clay">Para a primeira consulta, recomenda-se trazer</h3><div class="mt-5">%s</div></div></div>'
          '<div class="reveal lg:col-span-7">%s</div></div></section>') % (WRAP, head('Dúvidas frequentes', 'Informações úteis <em>antes de agendar</em>.', n()), checks(levar), faq(fq))
    h += cta(slug, 'Sua nova versão <em>íntima</em> começa aqui.', 'Envie uma mensagem e a equipe informa os horários disponíveis.', 'Agendar pelo WhatsApp',
             segundo='<a %s class="%s">Conhecer o Instituto%s</a>' % (a('instituto'), BTN_LINE_DARK, ARROW))
    return dict(slug=slug, title='Agendamento | Dra. Letícia Fernandes, Lucas do Rio Verde – MT',
                desc='Agende sua consulta com a Dra. Letícia Fernandes pelo WhatsApp (65) 99985-1781. Atendimento particular, presencial ou online, de segunda a sexta.',
                html=h, faq=fq, wa=None, trail=trail + [('Agendamento', slug)])

# ------------------------------------------------------------------ LINKS (bio do Instagram)
def links():
    slug = 'links'
    bts = [('Agende sua consulta', wa()), ('Cirurgia íntima', a('cirurgia-intima')), ('Estética e saúde íntima', a('estetica-e-saude-intima')), ('EMSella', a('emsella')),
           ('Mulher 40+', a('mulher-40')), ('Consulta online', a('consulta-online')), ('Conheça a Dra. Letícia', a('sobre')), ('Nosso Instituto', a('instituto')),
           ('Localização', 'href="%s" target="_blank" rel="noopener noreferrer"' % MAPS), ('Site completo', a('inicio'))]
    h = ('<div class="x-bio"><div class="x-bio-in seq"><img src="%s" alt="" width="240" height="241" class="x-bio-logo"/>'
         '<div class="x-bio-foto"><img src="%s" alt="Dra. Letícia Fernandes" width="1000" height="1500" fetchpriority="high" decoding="async"/></div>'
         '<h1>Dra. Letícia Fernandes<span class="sr-only">: agendamento e links</span></h1><p class="s">%s</p><p class="slogan">%s</p><ul>%s</ul>'
         '<p class="reg">Lucas do Rio Verde – MT<br/>%s</p></div></div>') % (
             img_src('lf-ouro.webp'), img_src('hero.webp'), ASSIN, SLOGAN, ''.join('<li><a %s>%s%s</a></li>' % (at, t, wa_icon('size-5') if i == 0 else ARROW) for i, (t, at) in enumerate(bts)), REG)
    return dict(slug=slug, title='Links | Dra. Letícia Fernandes', desc='Agendamento, tratamentos, consulta online e localização do Instituto Letícia Fernandes, em Lucas do Rio Verde – MT.',
                html=h, wa=None, bare=True)

# ------------------------------------------------------------------ PRIVACIDADE
def privacidade():
    slug = 'privacidade'; trail = [('Início', 'inicio')]
    h = ('<section class="border-b border-ink/10"><div class="%s seq py-10 lg:py-16">%s<div class="mt-10">%s</div><h1 class="x-h1">Política de <em>privacidade</em></h1><p class="x-lead">Como este site trata as informações de quem o visita. Última atualização: 10 de dezembro de 2026.</p><div class="x-btn-row">%s</div></div></section>'
         '<section class="py-16 lg:py-24"><div class="%s"><div class="x-doc">'
         '<h2 style="margin-top:0">Quem é responsável</h2><p>Este site pertence ao Instituto Letícia Fernandes, localizado na Rua Júlio de Castilho, 212-S, Centro, Lucas do Rio Verde – MT, CEP 78460-017, CNPJ 44.432.866/0001-47. Responsável técnica: Dra. Letícia Ferreira Fernandes, CRM-MT 13131 | RQE 6242.</p>'
         '<h2>O que este site coleta</h2><ul><li>O site não utiliza cookies de publicidade nem ferramentas de rastreamento de comportamento.</li><li>O formulário de agendamento não armazena nada neste site: os dados que você digita são enviados por você, pelo WhatsApp.</li>'
         '<li>O provedor de hospedagem pode registrar dados técnicos de acesso, como endereço IP, data e hora, para segurança e funcionamento do serviço.</li></ul>'
         '<h2>WhatsApp, Instagram e Google Maps</h2><p>Os botões de agendamento abrem uma conversa no WhatsApp. O mapa interativo é fornecido pelo Google e só é carregado quando você o solicita. Esses serviços, assim como o Instagram, seguem as suas próprias políticas de privacidade.</p>'
         '<h2>Informações de saúde</h2><p>Não é necessário informar sintomas, exames ou diagnósticos para agendar. Esses assuntos são tratados em consulta, com sigilo médico. As informações enviadas pelo WhatsApp são utilizadas pela equipe do Instituto apenas para o atendimento e o agendamento.</p>'
         '<h2>Seus direitos</h2><p>Nos termos da Lei Geral de Proteção de Dados (Lei nº 13.709/2018), você pode solicitar a confirmação do tratamento, o acesso, a correção ou a eliminação dos seus dados pessoais. Para isso, fale com o Instituto pelo e-mail <a href="mailto:leticia.ginecologista@gmail.com">leticia.ginecologista@gmail.com</a> ou pelo WhatsApp %s.</p>'
         '<h2>Caráter educativo do conteúdo</h2><p>As informações deste site têm finalidade educativa e não substituem a consulta médica. A indicação de exames e tratamentos depende de avaliação individual.</p>'
         '<h2>Atualizações</h2><p>Esta política pode ser atualizada. A data da última revisão aparece no início desta página.</p></div></div></section>') % (
             WRAP, crumbs(trail, 'Política de privacidade'), eyebrow('Privacidade'), btn_wa('Falar pelo WhatsApp', None), WRAP, TEL)
    h += cta(slug, 'Ficou com alguma <em>dúvida</em>?', 'Fale com a equipe do Instituto pelo WhatsApp.', 'Falar pelo WhatsApp')
    return dict(slug=slug, title='Política de privacidade | Instituto Letícia Fernandes', desc='Saiba como o site do Instituto Letícia Fernandes, em Lucas do Rio Verde – MT, trata as informações de quem o visita e quais são os seus direitos.',
                html=h, wa=None, trail=trail + [('Política de privacidade', slug)])

def erro404():
    h = ('<section><div class="%s seq x-404">%s<h1 class="x-h1">Esta página <em>não foi encontrada</em>.</h1><p class="x-lead">O endereço pode ter mudado. Volte ao início ou fale com a equipe pelo WhatsApp.</p><div class="x-btn-row">%s%s</div></div></section>') % (
        WRAP, eyebrow('Erro 404'), btn('Voltar ao início', 'inicio', cls=BTN_INK), btn_wa('Falar pelo WhatsApp', None, BTN_LINE))
    return dict(slug='404', title='Página não encontrada | Dra. Letícia Fernandes', desc='Página não encontrada.', html=h, wa=None, noindex=True)

def todas():
    ps = [inicio(), sobre(), estetica()]
    ps += [tratamento(s) for s in ['cirurgia-intima', 'clareamento-intimo', 'flacidez-vaginal', 'ressecamento-intimo', 'incontinencia-urinaria', 'saude-pelvica']]
    ps += [mulher40(), tratamento('menopausa'), tratamento('soroterapia'), ginecologia()]
    ps += [tratamento(s) for s in ['contracepcao', 'infeccoes-recorrentes', 'consulta-online']]
    ps += [tecnologias()] + [tratamento(s) for s in ['laser-intimo', 'emsella', 'ledterapia']]
    ps += [instituto(), blog(), agendamento(), links(), privacidade()]
    return ps
