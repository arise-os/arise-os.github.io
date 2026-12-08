# ARISE OS — RISE BEYOND LIMITS

Site oficial | Official website — checkpoint WEB-001-r8 (missão EXE/MSI) + CONTINUITY-001-r0.

Site estático bilíngue, sem build, dependências externas de execução, analytics ou serviços pagos. Abra `index.html` para uma prévia local (a preferência de tema pode depender da política de armazenamento do navegador). Para servir localmente, use `python -m http.server 8080` a partir desta pasta e visite `http://localhost:8080`.

## Publicação / Deployment

GitHub Pages: branch `main`, pasta `/ (root)`. Os arquivos deste pacote devem ficar na raiz do repositório `arise-os/arise-os.github.io`. `.nojekyll` desativa o processamento Jekyll. O checkpoint r1 foi integrado à main; r2 acrescenta microanimações e área de apoio. Preserve o histórico existente e revise o diff antes de fazer push.

## Manutenção / Maintenance

- `index.html`: português brasileiro; `en/index.html`: English.
- `assets/site.css` e `assets/site.js`: interface e interações comuns.
- Marca: PNGs oficiais preservados sem alterações; wallpapers convertidos para WebP apenas para a apresentação web.
- Conteúdo técnico: atualizar ambos os idiomas simultaneamente. Não declarar integração concluída, compatibilidade, requisitos, benchmarks, ISO, doações ou datas sem validação e autorização.
- Downloads externos serão acrescentados somente após publicação de ISO validada, hashes e documentação.
- `robots.txt`, `sitemap.xml`: URLs canônicas para GitHub Pages.
- `AUDITORIA.md`, `audit-results.json`, `SHA256SUMS.txt`: evidências do checkpoint e integridade dos arquivos.

Status: visual verde aprovado; Pix e PayPal aguardam dados oficiais. Not an OS release.

Página 404 em `404.html`; política CSP local em ambas as páginas. Não insira segredos ou dados bancários privados no repositório.

## Apoio ao projeto / Support

Pix e PayPal são opções planejadas, sem cobrança ativa. Ativar somente após validação da chave/QR Pix oficial e link PayPal oficial; manter ambos os idiomas sincronizados. Não armazenar senhas, tokens ou credenciais.

## Pesquisa e central de conteúdo

- Search Console: propriedade prefixo de URL `https://arise-os.github.io/`; aguardar token/arquivo de verificação do proprietário; enviar `sitemap.xml` e solicitar indexação. Nenhuma indexação confirmada.
- Documentação: `/documentacao/` e `/documentation/`; central de mídia: `/videos/` e `/en-videos/`.
- Após aprovação de cada vídeo, criar página de visualização com título e descrição reais, vídeo oficial incorporado (preferir youtube-nocookie.com, carregamento sob ação do usuário), link direto, transcrição, capítulos, miniatura, data e duração verificadas; permitir apenas o host de frame necessário na CSP, nunca abrir CSP genericamente. Adicionar VideoObject e URL ao sitemap somente após conteúdo real publicado. Ver https://developers.google.com/search/docs/appearance/video . Não inventar identificadores ou canal.

## Continuidade do departamento web

Leia [CHECKPOINT-WEB-001-r3.md](CHECKPOINT-WEB-001-r3.md) para retomar o projeto em outra conversa, consultar as regras permanentes e executar a revisão r4 sem alterar a identidade aprovada.

## WEB-001-r4

- `/desenvolvimento/` e `/development/`: painel de engenharia, DevLog com links para commits públicos, imprensa com arquivos existentes e comunidade. Estados do OS são relatos internos, não homologação. Nenhuma ISO publicada.
- `assets/development.css`: apresentação das prévias de imprensa. Marca, CSS e JS originais preservados.
- Manutenção: sincronizar as duas páginas iniciais, as duas páginas de desenvolvimento e documentação ao publicar novos marcos; atualizar manifesto.

## WEB-001-r5 — qualidade automatizada

`python tools/audit_site.py` verifica o checkout Git atual (requer Python 3 e Node.js). A workflow Website quality executa as verificações no GitHub Actions, sem dependências externas, com permissões somente de leitura. Não substitui validação de navegador, hardware ou teste HTTP. Conferir o resultado da execução antes de declarar aprovação. A regra de proteção de branch ainda não foi configurada. SHA-256 é calculado sobre bytes do Git, não conversão CRLF local.

## WEB-001-r6 — ARISE Store

Seção bilíngue `#store` nas páginas iniciais e links no centro de desenvolvimento. Código Alpha integrado; três testes unitários Rust aprovados no Windows conforme evidência de engenharia. Compilação Linux e homologação pendentes. Recursos futuros rotulados como planejados. Sem novos binários, imagens conceituais ou downloads públicos. A aprovação desta revisão depende do CI.

## WEB-001-r7 — Doações / Donations

Painel de apoio movido para imediatamente após o hero nas duas páginas iniciais. Acesso no menu e no hero. Pix e PayPal permanecem indisponíveis; sem novos links de pagamento. Manifesto atualizado; integração condicionada à auditoria CI.

## WEB-001-r8 — Missão EXE/MSI

Hero bilíngue prioriza a meta de instalação e execução transparente de EXE/MSI compatíveis; Shadow Engine destacado. Botão Doações/Donate permanente ao lado do menu, inclusive no mobile. Capacidade ainda em desenvolvimento; pagamentos não ativos.

## Checkpoints de continuidade / Continuity checkpoints

[Checkpoint atual / Latest checkpoint](CHECKPOINTS/LATEST.md) — índice público de progresso, evidências, limitações e próxima etapa. Atualizar após cada implementação auditada; não substitui backup local dos fontes. / Update after each audited implementation; not a substitute for local source backups.
