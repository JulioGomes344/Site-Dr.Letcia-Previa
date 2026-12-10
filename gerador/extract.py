# Extrai da v3 (sem alterá-la) o CSS base, as fontes e o script, para servir de base à v4.
import os
import re, base64, os, hashlib
SRC = os.environ.get('V3_INDEX', 'v3/index.html')  # só é necessário se a base da versão 3 mudar
OUT = os.path.dirname(os.path.abspath(__file__))
t = open(SRC, encoding='utf-8').read()
styles = re.findall(r'<style>(.*?)</style>', t, re.S)
assert len(styles) == 3
css_inline = '\n'.join(styles)                      # fontes embutidas (prévia em arquivo único)
open(os.path.join(OUT, 'base.inline.css'), 'w', encoding='utf-8').write(css_inline)
# versão com fontes em arquivos (site publicado)
os.makedirs(os.path.join(OUT, 'fonts'), exist_ok=True)
n = [0]
def repl(m):
    mime, data = m.group(1), m.group(2)
    raw = base64.b64decode(data)
    ext = 'woff2' if 'woff2' in mime else ('woff' if 'woff' in mime else 'bin')
    name = 'f-%s.%s' % (hashlib.md5(raw).hexdigest()[:8], ext)
    open(os.path.join(OUT, 'fonts', name), 'wb').write(raw); n[0] += 1
    return 'url(/assets/fonts/%s)' % name
css_files = re.sub(r'url\(data:([a-zA-Z0-9/+\-]+);base64,([A-Za-z0-9+/=]{200,})\)', repl, css_inline)
open(os.path.join(OUT, 'base.files.css'), 'w', encoding='utf-8').write(css_files)
i = t.rfind('</footer>'); s = t.find('<script>', i); e = t.rfind('</script>')
open(os.path.join(OUT, 'base.js'), 'w', encoding='utf-8').write(t[s+8:e])
print('fonts', n[0], 'css inline', len(css_inline), 'css files', len(css_files), 'js', e-s)
