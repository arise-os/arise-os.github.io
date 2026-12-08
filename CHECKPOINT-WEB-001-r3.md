# ARISE OS — CHECKPOINT WEB-001-r3-CONTINUIDADE-r0
Data de registro: 2026-12-08. Escopo: exclusivamente website. Não é uma versão do sistema operacional.

## Autoridade e retomada
Proprietário: Lookdoc. Repositório oficial: https://github.com/arise-os/arise-os.github.io
Site: https://arise-os.github.io/
Branch de publicação: main, raiz, GitHub Pages. Organização: arise-os.
Base funcional congelada imediatamente anterior a este checkpoint:
- commit: 892fdb58a8a94605d94a6d0bfa98cdf0981ef7c6
- árvore: a78c2181cce6af4ffbe027fc410cc23008ebc203
O commit que adiciona este documento não altera o HTML, CSS, JS ou imagens do site.
A próxima conversa deve ler este documento e consultar a HEAD atual da main antes de editar. Se a HEAD avançou, revisar os commits posteriores e não sobrescrever trabalho novo.

## Estado confirmado
- WEB-001-r1: site estático bilíngue entregue; proprietário confirmou site público e aprovou a identidade verde neon. Auditoria histórica: 459 asserções r1, em audit-results.json; não representa validação das revisões posteriores.
- WEB-001-r2: microanimações leves, respeito a prefers-reduced-motion, área de apoio Pix e PayPal ainda desativada. Commit c0b682e7a8817f8fc42ddd8052ab3cc240aa4a68.
- WEB-001-r3: documentação e mídia bilíngues, sitemap de seis URLs e hreflang. Commit 87e5088da03460ae72863af28ec0ab04d34da7a1; 128 verificações estruturais, não testes de navegador.
- Google Search Console: tag instalada no head de index.html; alteração confirmada por leitura remota em 892fdb58a8a94605d94a6d0bfa98cdf0981ef7c6. Proprietário informou propriedade verificada, sitemap enviado e solicitação de indexação; inclusão efetiva no Google não confirmada. Preservar a tag de verificação.
- GitHub: erro HTTP 403 anterior resolvido após configuração da organização. Criação de branch, commits e atualização fast-forward de main funcionaram. GitHub Issues habilitado; Discussions desabilitado conforme consulta à API nesta data. Nenhuma alteração de configuração administrativa realizada.
- Publicação r3 após verificação Google: integração no GitHub confirmada; nova auditoria de navegador e dispositivos físicos pendente.
- Pix/PayPal: sem chave, QR Code ou link oficial publicados; aguardam proprietário.
- YouTube: nenhum vídeo ou canal oficial confirmado; central apenas preparada editorialmente.
- ISO pública, requisitos homologados, compatibilidade, benchmarks e instalação definitiva: sem comprovação pública; não anunciar como concluídos.

## Arquitetura
- index.html e en/index.html: páginas iniciais, PT-BR / EN.
- documentacao/index.html e documentation/index.html: documentação preliminar, instalação, engenharia e FAQ.
- videos/index.html e en-videos/index.html: mídia futura.
- assets/site.css e assets/site.js: interface, animações, menu móvel, tema e navegação.
- assets/logo-green.png, logo-violet.png, mark-green.png, mark-violet.png: logotipos oficiais imutáveis.
- assets/wallpaper-green.webp e wallpaper-violet.webp: wallpapers oficiais otimizados para web.
- 404.html, .nojekyll, robots.txt, sitemap.xml, README.md, AUDITORIA.md, SHA256SUMS.txt.
- Pacote de referência visual na biblioteca: ARISE-Visual-001-r0.zip. Não substituir ou regenerar logotipos.
- Referência conceitual: https://bazzite.gg/ (não copiar textos, marca ou código).

## Diretrizes permanentes
Manter fundo preto/grafite, verde neon como padrão aprovado, prata metálica, violeta opcional, slogan RISE BEYOND LIMITS. Design responsivo, animações discretas, acessibilidade, política CSP restritiva, SEO e performance. Preservar identidade visual e todo conteúdo válido. Não usar ChatGPT Work, Codex, API paga ou infraestrutura obrigatoriamente paga. Não atuar no desenvolvimento do OS nem tocar em discos de backup; se houver procedimento local autorizado, usar somente F: para o projeto e não D:. Não inventar testes, publicação, métricas, parceiros, datas, links ou resultados.

## Próxima ordem — WEB-001-r4 (autorizada, não executada neste checkpoint)
1. ARISE DevLog: histórico factual de marcos públicos, inicialmente do site, com links de evidência.
2. Development Center: painel de componentes com estados verificáveis, sem percentuais fictícios.
3. Central de imprensa: acesso a material oficial já autorizado, preservando arquivos da marca; não publicar ZIP ou imagens não aprovadas.
4. Comunidade: links reais para Issues do repositório do site e orientações para sugestões e bugs; separar suporte do site e do sistema; Discussions só se habilitado pelo proprietário.
5. Páginas e navegação bilíngues, sitemap/hreflang recíproco, política CSP, tema verde/violeta e acessibilidade.
6. Futuras etapas: banco de hardware, compatibilidade de jogos/aplicativos, segurança, newsletter, transparência financeira. Publicar dados apenas com evidências e autorização. Preparar YouTube e instalação definitiva após demonstrações reais.
7. Revisar links, IDs, caminhos, layout responsivo, temas, idioma, Google verification, e atualizar SHA256SUMS.txt. Documentar testes efetivamente executados e limitações. Não atribuir testes anteriores à nova revisão.

## Procedimento GitHub
Utilizar conexão GitHub autorizada no ChatGPT convencional. Consultar HEAD e árvore; ler arquivos atuais. Preferir commit atômico com árvore baseada na atual, novos blobs/arquivos, commit com HEAD como pai e atualização de ref fast-forward sem force, usando expected_sha. Conferir leitura remota e, separadamente, site público/Pages. Se houver erro, preservar main e explicar. Arquivos binários já existentes devem permanecer byte a byte. Se novos binários forem necessários e não puderem ser transferidos pela integração, entregar pacote e comando PowerShell de uma linha, sem usar D:. Registrar hashes e manter README/AUDITORIA atualizados.
