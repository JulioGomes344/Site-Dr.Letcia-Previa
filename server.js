// Servidor do site da Dra. Letícia Fernandes (sem dependências externas).
// Variáveis de ambiente (Railway > Variables):
//   SITE_URL        endereço oficial do site, sem barra no final. Ex.: https://www.dominio.com.br
//   ALLOW_INDEXING  "true" libera o site para o Google. Sem ela, o site fica bloqueado para buscadores (modo prévia).
const http = require('http');
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');

const PORT = process.env.PORT || 3000;
const PUB = path.join(__dirname, 'public');
const INDEXAR = String(process.env.ALLOW_INDEXING || '').toLowerCase() === 'true';
const ROTAS = JSON.parse(fs.readFileSync(path.join(__dirname, 'rotas.json'), 'utf8'));
const TIPOS = { '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.ico': 'image/x-icon', '.woff2': 'font/woff2', '.mp4': 'video/mp4', '.txt': 'text/plain; charset=utf-8', '.xml': 'application/xml; charset=utf-8' };
// Endereços antigos ou alternativos que levam à página correta (redirecionamento permanente)
const REDIRECIONA = { '/ninfoplastia': '/cirurgia-intima', '/cirurgia-intima-a-laser': '/cirurgia-intima', '/perda-de-urina': '/incontinencia-urinaria', '/rejuvenescimento-intimo': '/flacidez-vaginal',
  '/laser': '/laser-intimo', '/led': '/ledterapia', '/mulher-40-mais': '/mulher-40', '/nosso-instituto': '/instituto', '/consultorio': '/instituto', '/revela-se': '/instituto#instituto-revela-se',
  '/sobre-a-dra-leticia': '/sobre', '/contato': '/agendamento', '/agendar': '/agendamento', '/especialidades': '/ginecologia', '/tratamentos': '/tecnologias', '/diu': '/contracepcao', '/implanon': '/contracepcao',
  '/politica-de-privacidade': '/privacidade', '/index.html': '/' };

function base(req) {
  if (process.env.SITE_URL) return process.env.SITE_URL.replace(/\/+$/, '');
  const proto = (req.headers['x-forwarded-proto'] || 'http').split(',')[0].trim();
  return proto + '://' + (req.headers['x-forwarded-host'] || req.headers.host || 'localhost');
}
function envia(req, res, status, tipo, corpo, extra) {
  const h = Object.assign({ 'Content-Type': tipo, 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'strict-origin-when-cross-origin',
    'X-Frame-Options': 'SAMEORIGIN', 'Permissions-Policy': 'camera=(), microphone=(), geolocation=()', 'Strict-Transport-Security': 'max-age=31536000; includeSubDomains' }, extra || {});
  if (!INDEXAR) h['X-Robots-Tag'] = 'noindex, nofollow';
  const buf = Buffer.isBuffer(corpo) ? corpo : Buffer.from(corpo);
  const texto = /^(text\/|application\/(json|xml)|image\/svg)/.test(tipo);
  const aceita = String(req.headers['accept-encoding'] || '');
  const fim = (b, enc) => { if (enc) { h['Content-Encoding'] = enc; h['Vary'] = 'Accept-Encoding'; } h['Content-Length'] = b.length; res.writeHead(status, h); res.end(req.method === 'HEAD' ? undefined : b); };
  if (texto && buf.length > 1024 && /\bbr\b/.test(aceita)) return zlib.brotliCompress(buf, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 5 } }, (e, b) => fim(e ? buf : b, e ? null : 'br'));
  if (texto && buf.length > 1024 && /\bgzip\b/.test(aceita)) return zlib.gzip(buf, (e, b) => fim(e ? buf : b, e ? null : 'gzip'));
  fim(buf, null);
}
function pagina(req, res, arquivo, status) {
  fs.readFile(path.join(PUB, arquivo), 'utf8', (err, html) => {
    if (err) { return envia(req, res, 500, TIPOS['.txt'], 'Erro interno.'); }
    html = html.split('__SITE_URL__').join(base(req)).replace('<!--ROBOTS-->', INDEXAR ? '<meta name="robots" content="index, follow, max-image-preview:large"/>' : '<meta name="robots" content="noindex, nofollow"/>');
    envia(req, res, status, TIPOS['.html'], html, { 'Cache-Control': 'no-cache' });
  });
}

http.createServer((req, res) => {
  if (req.method !== 'GET' && req.method !== 'HEAD') return envia(req, res, 405, TIPOS['.txt'], 'Método não permitido.', { Allow: 'GET, HEAD' });
  let p;
  try { p = decodeURIComponent(new URL(req.url, 'http://x').pathname); } catch (e) { return pagina(req, res, '404.html', 404); }
  const busca = req.url.includes('?') ? req.url.slice(req.url.indexOf('?')) : '';
  if (p.length > 1 && p.endsWith('/')) { res.writeHead(301, { Location: p.replace(/\/+$/, '') + busca }); return res.end(); }
  if (p.endsWith('.html') && p !== '/index.html') { res.writeHead(301, { Location: p.slice(0, -5) + busca }); return res.end(); }
  if (REDIRECIONA[p.toLowerCase()]) { res.writeHead(301, { Location: REDIRECIONA[p.toLowerCase()] }); return res.end(); }
  if (p !== p.toLowerCase() && ROTAS.todas.includes(p.slice(1).toLowerCase())) { res.writeHead(301, { Location: p.toLowerCase() }); return res.end(); }

  if (p === '/robots.txt') {
    return envia(req, res, 200, TIPOS['.txt'], INDEXAR ? 'User-agent: *\nAllow: /\n\nSitemap: ' + base(req) + '/sitemap.xml\n' : 'User-agent: *\nDisallow: /\n', { 'Cache-Control': 'no-cache' });
  }
  if (p === '/sitemap.xml') {
    const b = base(req);
    const urls = ROTAS.paginas.map((s) => '<url><loc>' + b + (s === 'inicio' ? '/' : '/' + s) + '</loc><lastmod>' + ROTAS.atualizado + '</lastmod></url>').join('');
    return envia(req, res, 200, TIPOS['.xml'], '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + '</urlset>', { 'Cache-Control': 'no-cache' });
  }
  if (p === '/') return pagina(req, res, 'index.html', 200);
  const slug = p.slice(1);
  if (ROTAS.todas.includes(slug) && slug !== 'inicio') return pagina(req, res, slug + '.html', 200);

  // Arquivos estáticos (imagens, fontes, CSS, JS)
  const alvo = path.normalize(path.join(PUB, p));
  const ext = path.extname(alvo).toLowerCase();
  if (!alvo.startsWith(PUB + path.sep) || !TIPOS[ext] || ext === '.html') return pagina(req, res, '404.html', 404);
  if (ext === '.mp4') {
    // Vídeo: enviado em partes (Range), exigido pelo Safari/iPhone
    return fs.stat(alvo, (err, st) => {
      if (err || !st.isFile()) return pagina(req, res, '404.html', 404);
      const cab = { 'Content-Type': TIPOS[ext], 'Accept-Ranges': 'bytes', 'Cache-Control': 'public, max-age=604800', 'X-Content-Type-Options': 'nosniff' };
      if (!INDEXAR) cab['X-Robots-Tag'] = 'noindex, nofollow';
      const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.range || '');
      let ini = 0, fim = st.size - 1, status = 200;
      if (m && (m[1] || m[2])) {
        if (m[1]) { ini = parseInt(m[1], 10); if (m[2]) fim = Math.min(parseInt(m[2], 10), st.size - 1); }
        else { ini = Math.max(st.size - parseInt(m[2], 10), 0); }
        if (ini > fim || ini >= st.size) { res.writeHead(416, { 'Content-Range': 'bytes */' + st.size }); return res.end(); }
        status = 206; cab['Content-Range'] = 'bytes ' + ini + '-' + fim + '/' + st.size;
      }
      cab['Content-Length'] = fim - ini + 1;
      res.writeHead(status, cab);
      if (req.method === 'HEAD') return res.end();
      fs.createReadStream(alvo, { start: ini, end: fim }).on('error', () => res.destroy()).pipe(res);
    });
  }
  fs.readFile(alvo, (err, buf) => {
    if (err) return pagina(req, res, '404.html', 404);
    const longo = /\/assets\/(fonts\/|site\.[0-9a-f]{8}\.)/.test(p);
    envia(req, res, 200, TIPOS[ext], buf, { 'Cache-Control': longo ? 'public, max-age=31536000, immutable' : 'public, max-age=604800' });
  });
}).listen(PORT, '0.0.0.0', () => console.log('Site no ar na porta ' + PORT + (INDEXAR ? ' (liberado para buscadores)' : ' (modo prévia: bloqueado para buscadores)')));
