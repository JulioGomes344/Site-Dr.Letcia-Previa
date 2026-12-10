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
