# ARISE OS — RISE BEYOND LIMITS

Site oficial | Official website — checkpoint WEB-001-r1.

Site estático bilíngue, sem build, dependências externas de execução, analytics ou serviços pagos. Abra `index.html` para uma prévia local (a preferência de tema pode depender da política de armazenamento do navegador). Para servir localmente, use `python -m http.server 8080` a partir desta pasta e visite `http://localhost:8080`.

## Publicação / Deployment

GitHub Pages: branch `main`, pasta `/ (root)`. Os arquivos deste pacote devem ficar na raiz do repositório `arise-os/arise-os.github.io`. `.nojekyll` desativa o processamento Jekyll. A publicação não foi realizada nesta revisão: a integração retornou HTTP 403 ao criar branch. Preserve o histórico existente e revise o diff antes de fazer push.

## Manutenção / Maintenance

- `index.html`: português brasileiro; `en/index.html`: English.
- `assets/site.css` e `assets/site.js`: interface e interações comuns.
- Marca: PNGs oficiais preservados sem alterações; wallpapers convertidos para WebP apenas para a apresentação web.
- Conteúdo técnico: atualizar ambos os idiomas simultaneamente. Não declarar integração concluída, compatibilidade, requisitos, benchmarks, ISO, doações ou datas sem validação e autorização.
- Downloads externos serão acrescentados somente após publicação de ISO validada, hashes e documentação.
- `robots.txt`, `sitemap.xml`: URLs canônicas para GitHub Pages.
- `AUDITORIA.md`, `audit-results.json`, `SHA256SUMS.txt`: evidências do checkpoint e integridade dos arquivos.

Status: visual verde aprovado; candidato para publicação. Not an OS release.

Página 404 em `404.html`; política CSP local em ambas as páginas. Use o script de publicação separado se a integração GitHub continuar bloqueada.
