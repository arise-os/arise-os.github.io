# ARISE OS — CONTINUITY-003-r0

Data / Date: 2026-12-08. Registro público / Public record.

Anterior / Previous: [CONTINUITY-002-r0](CONTINUITY-002-r0.md).

## Decisão vinculante do proprietário / Binding owner scope decision

A Alpha **atual**, ainda não concluída, deve incorporar todo o escopo já definido do ARISE OS FULL antes da geração da ISO candidata. Não produzir primeiro uma Alpha reduzida para adiar os componentes próprios para outra versão. Desenvolvimento e integração incremental no ambiente Fedora nativo, com checkpoints internos, testes por componente e auditoria conjunta antes de empacotar. Não confundir integração planejada com conclusão ou homologação.

The **current** unfinished Alpha must incorporate the entire previously defined ARISE OS FULL scope before generating the candidate ISO. Do not first produce a reduced Alpha that defers native components to another release. Develop and integrate incrementally on native Fedora, with internal checkpoints, component tests and combined audits before packaging. Planned integration is not completion or acceptance.

## Migração / Migration evidence

- Backup do builder: 1.220 diretórios, 3.193 arquivos, 924,24 MB reportados pelo Robocopy, zero falhas; 3.193 hashes SHA-256 comparados individualmente sem divergência. / Builder backup: 1,220 directories, 3,193 files, 924.24 MB reported by Robocopy, zero failures; all 3,193 file hashes matched.
- Disco virtual WSL preservado no armazenamento externo: 28.941.746.176 bytes, estado Stopped após wsl shutdown. Existência e encerramento confirmados; recuperação e integridade interna ainda não testadas no Linux nativo. / External WSL virtual disk retained: 28,941,746,176 bytes, Stopped after shutdown. Presence and shutdown confirmed; internal integrity and native Linux recovery untested.
- ISO de referência Fedora 45 KDE copiada para Ventoy, SHA-256 de origem e destino iguais: 79703d9f3b21a4f7873f2874ec129d6511cb00a08532d8f9b36daacaa96e97a5. Comparação local, não autenticação independente da origem. / Reference Fedora ISO copied to Ventoy with matching source and destination SHA-256; local comparison, not independent upstream authentication.
- Proprietário informou instalação do Fedora em andamento. Boot pós-instalação e hardware ainda não confirmados. Trata-se do Fedora de desenvolvimento, não do ARISE. / Owner reports Fedora installation underway. Post-install boot and hardware not confirmed. This is the development host, not ARISE.
- CONTINUITY-002-r0: main f4f61538eed57fb043c27267cecc4b3b3630528b; CI 825/825, zero falhas / zero failures: [audit](https://github.com/arise-os/arise-os.github.io/actions/runs/48020774889).

## Escopo obrigatório da Alpha atual / Current Alpha required scope

| Componente / Component | Meta de integração / Integration target |
|---|---|
| Base | Fedora 45 KDE, Wayland, instalador, boot UEFI/Legacy, identidade ARISE / installer, UEFI/Legacy boot, ARISE branding |
| Shadow Engine | EXE/MSI por duplo clique, dependências, prefixes, atalhos, persistência; Wine, Proton GE, UMU, DXVK, VKD3D-Proton e compatibilidade aplicável / double-click EXE/MSI, dependencies, prefixes, shortcuts, persistence, applicable compatibility engines |
| ARISE Store | Qt6/Rust, identidade aprovada, Flatpak, RPM/DNF5, jogos, apps Windows, biblioteca, atualizações e feedback de operações / approved identity, Flatpak, RPM/DNF5, gaming, Windows apps, library, updates and operation feedback |
| Gaming Center | Steam, Heroic, Lutris, Bottles e integração de motores, perfis, métricas e gerenciamento / engine integration, profiles, metrics and management |
| Performance Engine | Perfis de energia/desempenho, CPU/GPU, temperatura, gestão adaptativa sem violar limites seguros / energy/performance profiles, CPU/GPU, thermal and adaptive management without unsafe limits |
| Hardware Center | Detecção e gestão de drivers, GPU integrada/dedicada, NVIDIA e seleção de GPU / detection, driver management, integrated/discrete GPU and GPU selection |
| Update & Recovery | Atualizações assinadas, verificação, snapshots, restauração, recuperação segura / signed updates, verification, snapshots, safe restore and recovery |
| Visual | Logotipo oficial, grafite/prata, verde/violeta, wallpapers, boot, login, desktop, ícones e instalador / official logo, graphite/silver, green/violet, wallpapers, boot, login, desktop, icons and installer |
| FULL offline | Componentes e dependências redistribuíveis, inventário e licenças; instalação sem rede dentro do escopo validado / redistributable components and dependencies, inventory and licenses; offline installation within validated scope |

O escopo acima é requisito, não afirmação de que todas as funções já existem. Preservar as especificações anteriores e auditar fontes, dependências, licenças e segurança. Não prometer execução universal de aplicativos Windows ou distribuição de componentes sem direitos.

The scope above is a requirement, not a claim that every function already exists. Preserve prior specifications and audit source, dependencies, licensing and security. No universal Windows app support or unauthorized redistribution promises.

## Sequência / Sequence

1. Confirmar Fedora inicializado, hardware, espaço e montagem segura do armazenamento externo. / Confirm Fedora boot, hardware, space and safe external storage mounting.
2. Recuperar VHDX/QCOW2 e receitas com preservação de metadados; manter originais; verificar hashes e integridade. / Recover VHDX/QCOW2 and recipes preserving metadata; retain originals; verify hashes and integrity.
3. Auditar escopo completo, integrar componentes em ambiente nativo, testar cada um e conjunto; priorizar Shadow Engine e GOM Player sem setup manual. / Audit full scope, integrate and test components individually and together; prioritize Shadow Engine and GOM Player without manual setup.
4. Restaurar verificação de assinaturas e integridade da mídia; validar cobertura offline, licenças, conteúdo, drivers, boot e instalação. / Restore signature and media integrity checks; validate offline coverage, licensing, contents, drivers, boot and installation.
5. Empacotar a Alpha FULL atual somente após integração do escopo; registrar lacunas e falhas sem ocultá-las. / Package the current FULL Alpha only after scope integration; record gaps and failures transparently.

Sem Work/Codex ou API paga obrigatória. Preservar discos e projetos não autorizados. Atualizar site PT-BR/EN e checkpoint após cada implementação auditada. Nenhuma ISO ARISE disponível ou homologada neste registro.

No Work/Codex or mandatory paid API. Preserve unauthorized disks and projects. Update PT-BR/EN website and checkpoints after audited implementations. No ARISE ISO available or accepted in this record.
