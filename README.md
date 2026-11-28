# Site Dra. Letícia Fernandes (v3)

Site estático servido por um servidor Node mínimo, sem dependências.

- `public/` — o site (`index.html` e `assets/img/`)
- `server.js` — serve a pasta `public` na porta definida em `PORT`
- `package.json` — `npm start` roda `node server.js`

## Rodar local

    npm start

Abre em http://localhost:3000

## Railway

Novo projeto a partir deste repositório. O Railway detecta o Node e roda `npm start`.
Depois, gere um domínio público nas configurações de rede do serviço.
