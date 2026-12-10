# Gerador do site (Dra. Letícia Fernandes, v4)

As páginas em `../public/` não são escritas à mão: saem deste gerador. Para mudar texto, foto ou layout, edite aqui e gere de novo.

## Como gerar
Requisitos: Python 3 e a biblioteca Pillow (`pip install pillow`).

```
cd gerador
python3 build.py
```

O resultado vai para `gerador/saida/` (pasta ignorada pelo git):
- `saida/site/public/` e `saida/site/rotas.json`: o site publicado.
- `saida/previa/index.html`: prévia em arquivo único, para revisão interna.

## Como publicar
1. Apague `../public/` e copie `saida/site/public/` no lugar.
2. Copie `saida/site/rotas.json` para `../rotas.json`.
3. Envie para o repositório. `../server.js`, `../package.json` e `../README.md` não são gerados: edite direto.

## Onde está cada coisa
| Arquivo | Conteúdo |
| --- | --- |
| `content.py` | Textos das páginas de tratamento e tecnologia, perguntas frequentes, mensagens de WhatsApp, blog |
| `pages.py` | Montagem de cada página (home, sobre, instituto, agendamento, links, privacidade, 404) |
| `ui.py` | Telefone, assinatura, CRM/RQE, horários e componentes (botões, cabeçalhos, FAQ) |
| `build.py` | Menu, cabeçalho, rodapé, dados estruturados, versões menores das fotos e gravação dos arquivos |
| `v4.css`, `v4.js` | Estilos e scripts próprios desta versão |
| `base.*.css`, `base.js` | Base visual herdada da versão 3 (extraída por `extract.py`) |
| `img-base/`, `marca/` | Fotos originais e material de marca; `marca/` tem prioridade quando o nome se repete |
| `fonts/` | Fontes |

## Vídeo da EMSella
O vídeo não está neste repositório. Com os arquivos `marca/emsella.mp4` e `marca/emsella-video.webp` presentes, `COM_VIDEO=1 python3 build.py` inclui o vídeo na página da EMSella. Nesse caso o `server.js` precisa enviar arquivos `.mp4` em partes (cabeçalho `Range`), o que a versão publicada ainda não faz.
