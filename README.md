# Site Dra. Letícia Fernandes (v4)

Site institucional do Instituto Letícia Fernandes, por Connect Pro. Node puro, sem dependências.

## Publicar no Railway
1. Envie todo o conteúdo desta pasta para o repositório do GitHub (substituindo os arquivos da versão anterior).
2. O Railway detecta o `package.json` e roda `npm start`.

## Variáveis (Railway > Variables)
| Variável | Para que serve | Quando definir |
| --- | --- | --- |
| `SITE_URL` | Endereço oficial, sem barra no final (ex.: `https://www.dominio.com.br`). Usado nas URLs canônicas, no sitemap e nos dados estruturados. | Quando o domínio definitivo estiver apontado. |
| `ALLOW_INDEXING` | `true` libera o site para o Google. | Somente após a aprovação final. |

Sem `ALLOW_INDEXING=true` o site fica em **modo prévia**: `robots.txt` bloqueia tudo e todas as páginas saem com `noindex`.

## Estrutura
- `server.js`: servidor, redirecionamentos, `robots.txt` e `sitemap.xml`.
- `rotas.json`: lista de páginas (gerada junto com o site).
- `gerador/`: código que produz as páginas de `public/` (ver `gerador/LEIA-ME.md`). O servidor não usa esta pasta.
- `public/`: uma página `.html` por endereço (`/cirurgia-intima` usa `public/cirurgia-intima.html`), imagens, fontes, CSS e JS.

## Domínio definitivo

O domínio escolhido pelo cliente é `draleticiafernandes.com.br`. Na hospedagem definitiva, defina `SITE_URL=https://www.draleticiafernandes.com.br` (ou sem `www`, conforme o apontamento) e, depois da aprovação final, `ALLOW_INDEXING=true`.
