# ARISE OS — CONTINUITY-002-r0

Data / Date: 2026-12-08. Registro público de continuidade / Public continuity record.

Anterior / Previous: [CONTINUITY-001-r0](CONTINUITY-001-r0.md).

## Decisão do proprietário / Owner decision

Migrar o ambiente de desenvolvimento de Windows + WSL2 + QEMU para Fedora 45 KDE nativo. Usar a ISO Fedora KDE já obtida, via Ventoy. A instalação no disco interno foi proposta pelo proprietário; a política de particionamento (dual boot ou substituição) ainda precisa de decisão explícita e backup verificado. Preservar os projetos, o disco virtual recuperado e os checkpoints no armazenamento externo. Não iniciar operações destrutivas sem verificar a preservação dos dados.

Move development from Windows + WSL2 + QEMU to native Fedora 45 KDE, using the previously obtained Fedora KDE ISO via Ventoy. The owner proposed installation on the internal disk; partitioning (dual boot or replacement) requires an explicit decision and verified backup. Preserve projects, recovered virtual disk and checkpoints on external storage. No destructive operations before verified data preservation.

## Evidências / Evidence

- BUILD-031-r1: instalação de 2.129 pacotes e 92 scripts, configuração e initrd concluídos; empacotamento interrompido. Causa original não comprovada. / 2,129 packages and 92 scripts, configuration and initrd completed; packaging interrupted. Original cause unproven.
- CLEAN-033-r2: quatro imagens de referência removidas após comparação SHA-256 com backup; 60,79 GiB livres naquele momento. Não equivale à auditoria integral do backup. / Four reference images removed after SHA-256 comparison with backup; 60.79 GiB free at that point. Not a full backup audit.
- BUILD-031-r2: 2.129 pacotes e 92 scripts; configuração, SELinux e bootloader concluídos; compressor ativo antes de QEMU receber SIGINT. / Package installation, configuration, SELinux and bootloader completed; compressor active before QEMU received SIGINT.
- DIAG-034-r0: executáveis Linux ARISE Store confirmados: Qt6 335.184 bytes e backend Rust 10.470.728 bytes. Testes funcionais e interface ainda não homologados. / Linux Store executables confirmed: Qt6 335,184 bytes and Rust backend 10,470,728 bytes. Functional and GUI acceptance pending.
- RECOVERY-035-r1: boot do disco QCOW2 persistente em snapshot temporário; filesystem preparado e binários Store recuperados, sem reinstalar pacotes. / Persistent QCOW2 booted with temporary snapshot; prepared filesystem and Store binaries recovered without reinstalling packages.
- RECOVERY-036-r2: template GRUB original restaurado; initrd gerado; mkfs.erofs com LZMA nível 6 sofreu segfault confirmado no log do kernel. / Original GRUB template restored; initrd generated; kernel log confirmed mkfs.erofs segmentation fault with LZMA level 6.
- RECOVERY-037-r0: LZ4 avançou além do ponto anterior, mas voltou ao prompt sem confirmação de ISO; causa desta interrupção ainda não confirmada. / LZ4 passed the previous failure point but returned to prompt without ISO confirmation; cause not yet confirmed.

## Estado / Status

ISO Alpha não concluída. Nenhum boot ou instalação do ARISE em hardware real homologado. Receita experimental Fedora 45 KDE, Wine/WoW64, ferramentas de desenvolvimento e gaming, Firefox e Store própria; inventário RPM individual e testes pós-boot pendentes. Mediacheck e verificação de assinaturas de pacotes desativados nesta receita experimental; restaurar antes de distribuição. Shadow Engine: 56 testes Windows aprovados conforme checkpoint anterior; integração Linux, EXE/MSI automático, Proton/UMU, identidade completa, Performance/Gaming/Update/Recovery Center e offline FULL pendentes.

Alpha ISO not completed. No ARISE boot or installation on real hardware accepted. Experimental Fedora 45 KDE recipe includes Wine/WoW64, development and gaming tools, Firefox and native Store; individual RPM inventory and post-boot tests pending. Embedded media check and package signature verification disabled in experimental recipe; restore before distribution. Shadow Engine: 56 Windows tests reported previously; Linux integration, automatic EXE/MSI, Proton/UMU, full branding, native centers and FULL offline coverage pending.

## Retomada / Resume

1. Preservar builder, receitas congeladas, código, logs, checkpoints, cache QCOW2 e kernel da box; verificar backups e hashes antes de instalar Fedora. / Preserve builder, frozen recipes, source, logs, checkpoints, QCOW2 cache and box kernel; verify backups and hashes before installing Fedora.
2. Confirmar destino físico e política de particionamento; não apagar Windows por inferência. / Confirm physical target and partitioning policy; do not erase Windows by inference.
3. No Fedora nativo, verificar versões e dependências KIWI, EROFS e alternativas; testar recuperação do root preparado preservando metadados Linux. Separar prepare/create. Não repetir build completa sem necessidade. / On native Fedora, check KIWI and filesystem tools; try recovery while preserving Linux metadata. Separate prepare/create. Avoid unnecessary full rebuilds.
4. Gerar ISO, validar SHA-256 e conteúdo, testar boot, instalar ARISE em hardware real somente após preservar dados. / Generate ISO, verify SHA-256 and contents, test boot, install ARISE on real hardware only after data preservation.
5. Prioridade: Shadow Engine EXE/MSI com duplo clique, primeiro teste GOM Player Windows, sem configuração manual. Evoluir loja, identidade e demais centros. / Priority: automatic EXE/MSI double-click workflow, first test Windows GOM Player without manual setup. Evolve Store, branding and other centers.

## Governança / Governance

Sem Work/Codex ou API paga obrigatória. Checkpoint antes de scripts, evidências reais e atualização bilíngue a cada implementação auditada. Sem publicação de dados privados, caminhos locais, scripts internos, logs integrais ou binários não autorizados. Este registro não substitui backup local.

No Work/Codex or mandatory paid API. Checkpoints before scripts, real evidence and bilingual updates after audited implementations. No publication of private data, local paths, internal scripts, full logs or unauthorized binaries. This record is not a local backup.
