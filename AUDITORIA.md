# WEB-001-r1 — Auditoria de entrega

Base: WEB-001-r0, visual verde aprovado pelo proprietário. O tema violeta permanece opcional. Nenhum arquivo do sistema operacional foi alterado.

## Executado
- Revisão do manifesto r0; nenhuma divergência encontrada.
- 459 verificações aprovadas nesta revisão (detalhes em `audit-results.json`): arquivos entregues com HTTP 200 e bytes idênticos pelo servidor local Python (verificação cliente urllib), referências e âncoras locais, IDs, H1, textos alternativos, presença da política CSP, comparação dos quatro PNGs oficiais byte a byte, Chromium isolado em dois idiomas e cinco larguras (1440, 1024, 768, 390, 320 px), temas, menu e foco, FAQ, overflow e navegação móvel sem JavaScript.
- `node --check assets/site.js` aprovado.
- Correções: menu acessível com Escape, clique externo e foco restaurado; rótulos do menu dinâmicos; área de toque mínima nos controles; menu disponível sem JavaScript; manutenção da âncora ao trocar idioma; favicon acompanha o tema; carregamento preguiçoso das imagens não prioritárias; página 404; política CSP e referrer.
- GitHub: nova tentativa de criar branch `web-001-r0` retornou HTTP 403 (`Resource not accessible by integration`). Nenhuma publicação efetuada.

## Limitações reais
- Chromium bloqueou navegação HTTP local (`ERR_BLOCKED_BY_ADMINISTRATOR`). Os testes de interface usaram HTML em memória com CSS, JS e imagens incorporados exclusivamente pelo testador; CSP removida nesse documento de teste para permitir a incorporação. A política CSP está presente no HTML original, mas não foi testada em navegação HTTP real por navegador. Persistência do tema entre páginas e funcionamento de links externos em navegador permanecem pendentes.
- Sem testes em dispositivos físicos, Firefox/Safari ou pontuação Lighthouse/WCAG formal. O total de 459 é o número de asserções executadas, não uma certificação.
- Sem ISO pública, requisitos homologados, documentação final do instalador, canal de atualização ou doação ativa: dependem de evidência e autorização do projeto do SO. Nenhum benchmark ou data de lançamento foi inventado.
- O script separado de publicação local não foi executado em Windows nem autenticado no GitHub nesta sessão.

## Estado
Candidato para publicação após resolver o bloqueio de escrita e verificar o site hospedado. Conteúdo técnico mantém a distinção entre planejamento, desenvolvimento e lançamento público.

## WEB-001-r2 — microanimações e apoio

Alterações restritas a CSS, HTML PT/EN e documentação; marca e recursos binários intactos. Pix e PayPal são apresentados como indisponíveis, sem links de pagamento fictícios. As âncoras de doação e os textos bilingues foram conferidos por inspeção estrutural. CSS mantém respeito a prefers-reduced-motion. Os hashes dos arquivos modificados foram recalculados; audit-results.json continua sendo evidência histórica de r1. Teste de navegador da revisão r2 ainda pendente.

## WEB-001-r3 — pesquisa e documentação

Novas páginas bilíngues de documentação preliminar e mídia planejada, navegação interna, meta robots, metadados canônicos e hreflang, sitemap de seis URLs, e favicon comum corrigido para caminhos aninhados. Preservados os recursos de marca. Search Console aguarda verificação de propriedade; vídeos e instalação real aguardam evidências. Verificação estrutural dos novos HTML e sitemap, referências e hashes dos arquivos modificados; navegador físico e implantação pública desta revisão pendentes. audit-results.json permanece histórico de r1.

## WEB-001-r3 — verificação Google

Tag de verificação fornecida pelo proprietário inserida no head da página inicial. Manifesto atualizado. A verificação pelo Search Console e a implantação pública ainda devem ser confirmadas.

## WEB-001-r4 — Desenvolvimento, DevLog, imprensa e comunidade

337 verificações estruturais executadas por script (IDs, H1, presença CSP, controles, caminhos locais e âncoras disponíveis, tag Google, sitemap e links de idioma). Sem navegador, dispositivo físico, auditoria WCAG/Lighthouse ou teste HTTP público nesta revisão. Arquivos binários e CSS/JS principais preservados por árvore Git base; novo CSS isolado. Os estados do OS são relatos internos, não evidências públicas de execução. A auditoria r1 permanece histórica.

## WEB-001-r5 — automação

Adicionado auditor estático reproduzível e workflow Website quality. Escopo: manifesto completo, quatro PNG oficiais, navegação interna, IDs, H1, alt, CSP, Google verification, canonical/hreflang, sitemap, robots e sintaxe JavaScript. A aprovação depende da execução real; sem Lighthouse, teste de navegador ou links externos nesta etapa.

## WEB-001-r6 — ARISE Store

Seções e links bilíngues, usando estilos e imagens oficiais existentes. Status da Store baseado no registro de engenharia ARISE-STORE-030-r0 (3 testes unitários Rust Windows, UTF-8 validado); não equivale a homologação Linux. Manifesto recalculado. Auditoria automatizada desta revisão deve ser conferida no GitHub Actions antes da integração. Sem novos testes de navegador nesta etapa.

## WEB-001-r7 — Visibilidade de doações

Painel existente reposicionado acima da seção Sistema, com links no menu e no hero em PT-BR e EN. Avisos de indisponibilidade de pagamentos preservados. Sem alterações de marca, CSS ou JavaScript. Validação estática via CI; teste visual em navegador não realizado nesta revisão.

## WEB-001-r8 — Missão e navegação

Hero e seção Shadow Engine atualizados em PT/EN; botão de doações independente do menu com CSS responsivo. Marca e scripts preservados. Manifesto atualizado. Aprovação condicionada à auditoria CI; teste visual real não executado.
