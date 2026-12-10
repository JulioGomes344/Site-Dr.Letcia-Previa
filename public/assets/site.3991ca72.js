(function () {
  'use strict';
  var d = document, body = d.body, root = d.documentElement;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Entrada gradual das seções; irmãos entram em sequência */
  var items = $$('.reveal');
  items.forEach(function (el) {
    var sibs = [].filter.call(el.parentNode.children, function (c) { return c.classList.contains('reveal'); });
    var i = sibs.indexOf(el);
    if (sibs.length > 1 && i > 0) el.style.transitionDelay = Math.min(i, 5) * 80 + 'ms';
  });
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -60px 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else { items.forEach(function (el) { el.classList.add('is-in'); }); }

  /* Cabeçalho compacto e barra de progresso de leitura */
  var topo = $('#topo'), bar = $('#progresso'), barra = $('#barra-movel'), ticking = false;
  var parallax = $$('[data-parallax]');
  function onScroll() {
    ticking = false;
    var y = window.scrollY || 0, max = root.scrollHeight - window.innerHeight;
    if (topo) topo.classList.toggle('is-scrolled', y > 12);
    if (barra) barra.classList.toggle('is-on', y > window.innerHeight * 0.6);
    if (bar) bar.style.setProperty('--p', max > 0 ? Math.min(1, y / max).toFixed(4) : 0);
    if (!calm) parallax.forEach(function (box) {
      var r = box.getBoundingClientRect(), vh = window.innerHeight;
      if (r.bottom < 0 || r.top > vh || !r.height) return;
      var p = Math.min(1, Math.max(0, (vh - r.top) / (vh + r.height)));
      box.firstElementChild.style.transform = 'translate3d(0,' + (-p * 13.8).toFixed(2) + '%,0)';
    });
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();

  /* Menu para dispositivos móveis */
  var btn = $('#menu-btn'), menu = $('#menu-mobile');
  function setMenu(open) {
    if (!btn || !menu) return;
    menu.classList.toggle('open', open);
    if (open) menu.removeAttribute('inert'); else menu.setAttribute('inert', '');
    btn.setAttribute('aria-expanded', String(open));
    btn.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
  }
  if (btn && menu) {
    $$('li', menu).forEach(function (li, i) { li.style.setProperty('--i', i); });
    btn.addEventListener('click', function () { setMenu(!menu.classList.contains('open')); });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.classList.contains('open')) { setMenu(false); btn.focus(); } });
    window.addEventListener('resize', function () { if (window.innerWidth >= 1024) setMenu(false); });
  }

  /* Atalho "Pular para o conteúdo" */
  var main = $('#conteudo'), skip = $('.skip');
  if (skip && main) skip.addEventListener('click', function (e) { e.preventDefault(); main.focus(); main.scrollIntoView(); });

  /* Índice lateral (Especialidades): destaca a seção em leitura */
  var spyLinks = $$('[data-spy]'), spyTargets = $$('[data-spy-target]');
  if (spyLinks.length && 'IntersectionObserver' in window) {
    var spy = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        spyLinks.forEach(function (a) {
          if (a.getAttribute('data-spy') === e.target.id) {
            a.setAttribute('aria-current', 'true');
            var tr = a.classList.contains('chip') && a.closest('ul');
            if (tr) tr.scrollTo({ left: a.offsetLeft - tr.clientWidth / 2 + a.clientWidth / 2, behavior: calm ? 'auto' : 'smooth' });
          } else a.removeAttribute('aria-current');
        });
      });
    }, { rootMargin: '-25% 0px -65% 0px' });
    spyTargets.forEach(function (el) { spy.observe(el); });
  }

  /* Carrossel de avaliações: setas, indicadores e deslize */
  $$('[data-carousel]').forEach(function (wrap) {
    var track = $('.carousel', wrap), prev = $('[data-prev]', wrap), next = $('[data-next]', wrap), dots = $('.carousel-dots', wrap);
    if (!track) return;
    var cards = [].slice.call(track.children), marks = [];
    function step() { return cards.length > 1 ? cards[1].offsetLeft - cards[0].offsetLeft : track.clientWidth; }
    function pages() { return Math.max(1, Math.round((track.scrollWidth - track.clientWidth) / step()) + 1); }
    function build() {
      if (!dots) return;
      dots.innerHTML = ''; marks = [];
      for (var i = 0; i < pages(); i++) { var s = d.createElement('span'); dots.appendChild(s); marks.push(s); }
      update();
    }
    function update() {
      var max = track.scrollWidth - track.clientWidth, x = track.scrollLeft;
      if (prev) prev.disabled = x <= 2;
      if (next) next.disabled = x >= max - 2;
      var cur = Math.round(x / step());
      marks.forEach(function (m, i) { m.classList.toggle('on', i === Math.min(cur, marks.length - 1)); });
    }
    if (prev) prev.addEventListener('click', function () { track.scrollBy({ left: -step(), behavior: calm ? 'auto' : 'smooth' }); });
    if (next) next.addEventListener('click', function () { track.scrollBy({ left: step(), behavior: calm ? 'auto' : 'smooth' }); });
    track.addEventListener('scroll', function () { requestAnimationFrame(update); }, { passive: true });
    window.addEventListener('resize', build);
    build();
  });

  /* Contagem progressiva de números ao entrar na tela */
  var counts = $$('[data-count]');
  if (counts.length && 'IntersectionObserver' in window && !calm) {
    var co = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        co.unobserve(e.target);
        var end = parseInt(e.target.getAttribute('data-count'), 10), t0 = null;
        if (!end) return;
        (function tick(ts) {
          if (t0 === null) t0 = ts;
          var p = Math.min(1, (ts - t0) / 1400), v = Math.round(end * (1 - Math.pow(1 - p, 3)));
          e.target.textContent = v;
          if (p < 1) requestAnimationFrame(tick);
        })(performance.now());
      });
    }, { threshold: 0.6 });
    counts.forEach(function (el) { co.observe(el); });
  }

  /* Dúvidas frequentes: abertura e fechamento com altura animada */
  $$('details').forEach(function (det) {
    var sum = $('summary', det), anim = null;
    if (!sum || calm || !det.animate) return;
    sum.addEventListener('click', function (e) {
      e.preventDefault();
      if (anim) anim.cancel();
      var from = det.offsetHeight, opening = !det.open;
      if (opening) det.open = true;
      var to = opening ? det.offsetHeight : sum.offsetHeight;
      det.style.overflow = 'hidden';
      anim = det.animate({ height: [from + 'px', to + 'px'] }, { duration: 320, easing: 'cubic-bezier(.22,1,.36,1)' });
      anim.onfinish = anim.oncancel = function () { if (!opening) det.open = false; det.style.overflow = ''; anim = null; };
    });
  });

  /* Galeria: ampliação de fotografias com navegação */
  var shots = $$('[data-lightbox]');
  if (shots.length && typeof HTMLDialogElement !== 'undefined') {
    var lb = d.createElement('dialog'), idx = 0, opener = null;
    lb.id = 'lightbox';
    lb.setAttribute('aria-label', 'Fotografia ampliada');
    var arrow = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true" width="18" height="18"><path d="M4 10h12M11 5l5 5-5 5" stroke-linecap="round" stroke-linejoin="round"></path></svg>';
    lb.innerHTML = '<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1.25rem;height:100%;padding:1.25rem">' +
      '<button type="button" class="lb-btn" data-close aria-label="Fechar" style="position:absolute;top:1.25rem;right:1.25rem"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true" width="18" height="18"><path d="M5 5l10 10M15 5L5 15" stroke-linecap="round"></path></svg></button>' +
      '<img alt=""/>' +
      '<div style="display:flex;align-items:center;gap:1.25rem"><button type="button" class="lb-btn" data-prev aria-label="Fotografia anterior" style="transform:rotate(180deg)">' + arrow + '</button>' +
      '<p style="min-width:12rem;text-align:center"><span data-cap style="font-family:var(--font-display);font-size:1.25rem"></span><span data-n style="display:block;font-size:.75rem;opacity:.65;margin-top:.15rem"></span></p>' +
      '<button type="button" class="lb-btn" data-next aria-label="Próxima fotografia">' + arrow + '</button></div></div>';
    body.appendChild(lb);
    var img = $('img', lb), cap = $('[data-cap]', lb), num = $('[data-n]', lb);
    function show(i) {
      idx = (i + shots.length) % shots.length;
      var src = $('img', shots[idx]);
      img.classList.remove('ready');
      setTimeout(function () {
        img.onload = function () { img.classList.add('ready'); };
        img.src = src.getAttribute('src'); img.alt = src.alt;
        if (img.complete) img.classList.add('ready');
        cap.textContent = shots[idx].getAttribute('data-caption') || '';
        num.textContent = (idx + 1) + ' de ' + shots.length;
      }, img.src ? 160 : 0);
    }
    function close() { lb.classList.remove('on'); setTimeout(function () { lb.close(); if (opener) opener.focus(); }, calm ? 0 : 280); }
    shots.forEach(function (b, i) { b.addEventListener('click', function () { opener = b; lb.showModal(); show(i); requestAnimationFrame(function () { lb.classList.add('on'); }); }); });
    $('[data-close]', lb).addEventListener('click', close);
    $('[data-prev]', lb).addEventListener('click', function () { show(idx - 1); });
    $('[data-next]', lb).addEventListener('click', function () { show(idx + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target === lb.firstElementChild) close(); });
    lb.addEventListener('cancel', function (e) { e.preventDefault(); close(); });
    lb.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') show(idx - 1); if (e.key === 'ArrowRight') show(idx + 1); });
    var x0 = null;
    lb.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1)); x0 = null; });
  }

  /* Formulário de contato em três etapas: mensagem, revisão e envio.
     O envio é feito pelo WhatsApp do consultório; se houver um serviço de formulários
     configurado (data-endpoint), a mensagem também pode seguir por e-mail. */
  var form = $('#form-contato');
  if (form) {
    var f = { nome: $('#f-nome'), tel: $('#f-tel'), assunto: $('#f-assunto'), msg: $('#f-msg') };
    var required = [[f.nome, $('#e-nome')], [f.msg, $('#e-msg')]];
    var send = $('#form-enviar'), again = $('#form-reabrir'), mail = $('#form-email'), base = send.getAttribute('href');
    var panes = { 1: $('#form-campos'), 2: $('#form-revisao'), 3: $('#form-ok') };
    var status = $('#form-status'), status2 = $('#form-status2'), preview = $('#form-previa');
    var endpoint = form.getAttribute('data-endpoint'), touched = false, text = '';
    if (endpoint && mail) mail.hidden = false;
    function step(n, focusEl) {
      Object.keys(panes).forEach(function (k) { panes[k].hidden = String(n) !== k; });
      $$('[data-passo]', form).forEach(function (li) { li.classList.toggle('on', Number(li.getAttribute('data-passo')) <= n); });
      if (focusEl) focusEl.focus();
    }
    function compose() {
      var l = ['Olá! Envio esta mensagem pelo site.', '', 'Nome: ' + f.nome.value.trim()];
      if (f.tel.value.trim()) l.push('Telefone: ' + f.tel.value.trim());
      l.push('Assunto: ' + f.assunto.value, '', f.msg.value.trim());
      text = l.join('\n');
      var url = base + '?text=' + encodeURIComponent(text);
      send.setAttribute('href', url); again.setAttribute('href', url);
      preview.textContent = text;
    }
    function validate(show) {
      var first = null;
      required.forEach(function (p) {
        var bad = !p[0].value.trim();
        if (show) { p[1].hidden = !bad; if (bad) p[0].setAttribute('aria-invalid', 'true'); else p[0].removeAttribute('aria-invalid'); }
        if (bad && !first) first = p[0];
      });
      return first;
    }
    function done(msg) { $('#form-ok-texto').textContent = msg; step(3, $('#form-ok-titulo')); }
    form.addEventListener('input', function () { if (touched) validate(true); status.textContent = ''; });
    form.addEventListener('submit', function (e) {
      e.preventDefault(); touched = true;
      var bad = validate(true);
      if (bad) { bad.focus(); status.textContent = 'Preencha os campos indicados para continuar.'; return; }
      compose(); status2.textContent = ''; step(2, $('#form-revisao-titulo'));
    });
    send.addEventListener('click', function () {
      setTimeout(function () { done('O WhatsApp foi aberto com a sua mensagem redigida. Conclua o envio na conversa com o consultório. Caso a janela não tenha sido aberta, utilize o atalho abaixo.'); }, 400);
    });
    $('#form-copiar').addEventListener('click', function () {
      var ok = function () { status2.textContent = 'Mensagem copiada.'; };
      var manual = function () {
        var r = d.createRange(); r.selectNodeContents(preview); var s = window.getSelection(); s.removeAllRanges(); s.addRange(r);
        status2.textContent = 'Texto selecionado: use copiar (Ctrl+C).';
      };
      try { navigator.clipboard.writeText(text).then(ok, manual); } catch (err) { manual(); }
    });
    if (mail) mail.addEventListener('click', function () {
      mail.disabled = true; status2.textContent = 'Enviando…';
      fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify({ nome: f.nome.value.trim(), telefone: f.tel.value.trim(), assunto: f.assunto.value, mensagem: f.msg.value.trim() }) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); done('A sua mensagem foi enviada ao consultório. A equipe responderá pelo contato informado.'); })
        .catch(function () { status2.textContent = 'Não foi possível enviar por e-mail. Utilize o WhatsApp.'; })
        .then(function () { mail.disabled = false; });
    });
    $('#form-editar').addEventListener('click', function () { step(1, f.msg); });
    $('#form-nova').addEventListener('click', function () { form.reset(); touched = false; validate(false); status.textContent = ''; step(1, f.nome); });
  }

  /* Prévia em arquivo único: cada página é uma rota por hash (#sobre, #contato…).
     No site publicado este bloco não é executado: cada página é um arquivo .html próprio. */
  if (body.getAttribute('data-router') === 'hash') {
    var views = {}, current = null;
    $$('[data-view]').forEach(function (v) { views[v.getAttribute('data-view')] = v; });
    function showView(name, anchor) {
      if (!views[name]) name = 'inicio';
      var changed = name !== current;
      if (changed) {
        Object.keys(views).forEach(function (k) { views[k].hidden = k !== name; views[k].classList.remove('view-in'); });
        if (current !== null) { void views[name].offsetWidth; views[name].classList.add('view-in'); }
        $$('[data-nav]').forEach(function (a) {
          if (a.getAttribute('data-nav') === name) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
        });
        body.setAttribute('data-page', name);
        d.title = views[name].getAttribute('data-title');
        current = name;
        window.dispatchEvent(new Event('resize'));
      }
      var target = anchor && d.getElementById(anchor);
      if (target) { target.scrollIntoView({ behavior: changed ? 'instant' : 'smooth', block: 'start' }); }
      else if (changed) { window.scrollTo({ top: 0, behavior: 'instant' }); }
      onScroll();
    }
    d.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"]');
      if (!a || a.classList.contains('skip')) return;
      var name = a.getAttribute('href').slice(1), anchor = a.getAttribute('data-anchor');
      if (!views[name]) return;
      e.preventDefault();
      if (name === current) { showView(name, anchor); if (!anchor) window.scrollTo({ top: 0, behavior: 'smooth' }); return; }
      showView(name, anchor);
      try { location.hash = name; } catch (err) { /* ambiente sem acesso ao endereço: a navegação já ocorreu */ }
    });
    window.addEventListener('hashchange', function () { showView(location.hash.slice(1)); });
    var start = 'inicio';
    try { start = location.hash.slice(1) || 'inicio'; } catch (err) {}
    showView(start);
  }
})();

(function () {
  'use strict';
  var d = document, body = d.body;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var single = body.getAttribute('data-router') === 'hash';

  /* Menu: destaca o pilar da página atual (na prévia em arquivo único, a cada troca de página) */
  function marca() {
    var page = body.getAttribute('data-page') || '';
    var pai = ((window.__PAIS || {})[page]) || page;
    $$('[data-nav]').forEach(function (a) {
      var n = a.getAttribute('data-nav');
      if (n === pai && n !== page) a.setAttribute('data-active', ''); else a.removeAttribute('data-active');
      if (single) { if (n === page) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); }
    });
  }
  marca();
  if (single) { window.addEventListener('resize', marca); window.addEventListener('hashchange', function () { setTimeout(marca, 0); }); }

  /* Site publicado: endereços antigos da prévia (#sobre, #contato…) levam à página nova */
  if (!single) {
    var antigos = { sobre: '/sobre', tratamentos: '/tecnologias', especialidades: '/ginecologia', consultorio: '/instituto', contato: '/agendamento' };
    var h = (location.hash || '').slice(1);
    if (location.pathname === '/' && antigos[h]) location.replace(antigos[h]);
  }

  /* Mapa: carregado somente quando a pessoa pede (não envia dados ao Google antes disso) */
  $$('[data-mapa]').forEach(function (box) {
    var b = $('button', box);
    if (!b) return;
    if (single) { b.remove(); var nota = $('p:last-child', box); if (nota) nota.textContent = 'No site publicado, este espaço exibe o mapa interativo.'; return; }
    b.addEventListener('click', function () {
      var f = d.createElement('iframe');
      f.src = box.getAttribute('data-mapa');
      f.title = 'Mapa: Instituto Letícia Fernandes, Rua Júlio de Castilho, 212-S, Centro, Lucas do Rio Verde - MT';
      f.loading = 'lazy'; f.referrerPolicy = 'no-referrer-when-downgrade'; f.setAttribute('allowfullscreen', '');
      box.innerHTML = ''; box.appendChild(f);
    });
  });

  /* Formulário curto: nome, contato e preferência. Nada é armazenado: a mensagem abre no WhatsApp. */
  $$('form[data-wa]').forEach(function (form) {
    var nome = $('[name=nome]', form), tel = $('[name=contato]', form), st = $('[data-status]', form);
    function erro(el, on) {
      var e = $('#' + el.id + '-erro', form);
      if (e) e.hidden = !on;
      if (on) el.setAttribute('aria-invalid', 'true'); else el.removeAttribute('aria-invalid');
    }
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var bad = null;
      [nome, tel].forEach(function (el) { var v = !el.value.trim() || (el === tel && el.value.replace(/\D/g, '').length < 8); erro(el, v); if (v && !bad) bad = el; });
      if (bad) { bad.focus(); if (st) st.textContent = 'Preencha os campos indicados para continuar.'; return; }
      var pref = $('[name=preferencia]:checked', form);
      var txt = 'Olá! Conheci o site da Dra. Letícia e gostaria de agendar uma consulta.\n\n' +
        'Nome: ' + nome.value.trim() + '\nContato: ' + tel.value.trim() + '\nPreferência de atendimento: ' + (pref ? pref.value : 'A definir');
      var url = 'https://wa.me/' + form.getAttribute('data-wa') + '?text=' + encodeURIComponent(txt);
      if (st) st.innerHTML = 'O WhatsApp foi aberto com a sua mensagem. Se a janela não abrir, <a class="x-inline" target="_blank" rel="noopener noreferrer" href="' + url + '">toque aqui</a>.';
      window.open(url, '_blank', 'noopener');
    });
    form.addEventListener('input', function (ev) { if (ev.target.hasAttribute('aria-invalid') && ev.target.value.trim()) erro(ev.target, false); });
  });
})();

;window.addEventListener('hashchange',function(){document.querySelectorAll('video').forEach(function(v){v.pause()})});

/* Menu do celular aberto: a página não rola por trás e o botão flutuante sai da frente */
(function () {
  var b = document.getElementById('menu-btn'); if (!b || !window.MutationObserver) return;
  new MutationObserver(function () { document.documentElement.classList.toggle('menu-aberto', b.getAttribute('aria-expanded') === 'true'); }).observe(b, { attributes: true, attributeFilter: ['aria-expanded'] });
})();
