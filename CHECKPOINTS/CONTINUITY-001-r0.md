# ARISE OS — CONTINUITY-001-r0

Data / Date: 2026-12-08. Registro documental público / Public continuity record.

## Missão / Mission

Instalar e executar aplicativos e jogos Windows compatíveis a partir de EXE/MSI, sem configuração manual de Wine ou Proton, com gerenciamento automático de dependências e prioridade para funcionamento offline. Compatibilidade universal não prometida; homologação Linux pendente.

Install and run compatible Windows applications and games from EXE/MSI without manual Wine or Proton setup, automatically managing dependencies and prioritizing offline operation. Universal compatibility is not promised; Linux acceptance testing is pending.

## Estado de engenharia / Engineering status

| Componente / Component | Evidência / Evidence | Limitação / Limitation |
|---|---|---|
| Base Fedora 45 KDE | Receita de build preparada / Build recipe prepared | ISO ainda não confirmada / ISO not yet confirmed |
| Shadow Engine 004-r0 | 56 testes Windows aprovados conforme checkpoint de engenharia / 56 Windows tests passed as reported in engineering checkpoint | Integração e execução Linux pendentes / Linux integration and execution pending |
| ARISE Store 019-r0 | Código Rust + Qt6/QML integrado à receita / Source staged in recipe | Interface completa e testes Linux pendentes / Full UI and Linux tests pending |
| STORE-030-r0 | 3 testes unitários Rust no Windows; 6 arquivos UTF-8 validados; correção de guarda de build em cópia de trabalho / 3 Windows Rust unit tests; 6 UTF-8 files validated; build guard corrected in working copy | Não comprova operações Flatpak reais / Does not prove real Flatpak transactions |
| SYSTEM-027-r0 | Runtime KIWI 11.1.30 registrado em WSL2 / KIWI runtime registered in WSL2 | Ambiente de fabricação, não sistema final / Build environment, not final OS |
| BUILD-031-r0 | KVM CREATE_VM PASS; box Fedora verificada e inicializada / Verified Fedora box booted | Build interrompido pela ausência de tagmedia / Build blocked by missing tagmedia |
| BUILD-031-r1 | Último progresso informado: download de pacotes iniciado / Last reported progress: package download underway | Resultado final não recebido; workaround experimental desativa mediacheck, SHA-256 externo necessário / Final result not received; experimental workaround disables embedded media check, external SHA-256 required |
| ARISE FULL | Meta de instalação autossuficiente / Self-contained installation goal | Branding integral, Shadow, drivers, centros próprios e cobertura offline ainda não homologados / Full branding, Shadow, drivers, native centers and offline coverage not accepted |

Nenhuma ISO ou funcionalidade Linux declarada concluída neste checkpoint. / No ISO or Linux functionality declared complete here.

## Website

- WEB-001-r6: seção ARISE Store bilíngue; CI 805/805.
- WEB-001-r7: painel de doações próximo ao topo; CI 813/813.
- WEB-001-r8: missão EXE/MSI no hero e botão permanente Doações/Donate ao lado do menu; CI 813/813, zero falhas / zero failures.
- Commit WEB-001-r8: `7cf58b0a92693e26ba0bb96cb3a6394a14596bad`.
- [CI r8](https://github.com/arise-os/arise-os.github.io/actions/runs/48000062295).
- GitHub Pages: implantação pública e visual em navegador ainda não verificados / Public deployment and browser rendering not verified.
- Pix e PayPal ainda indisponíveis / Not accepting donations yet.

## Próxima etapa / Next step

1. Receber resultado e log de BUILD-031-r1; não iniciar build concorrente. / Obtain build result and log; avoid concurrent builds.
2. Se houver ISO, verificar SHA-256, conteúdo e boot; não chamar de FULL homologada. / If an ISO exists, verify SHA-256, contents and boot; do not call it accepted FULL.
3. Preservar fontes e checkpoints antes de qualquer instalação destrutiva; identificar o SSD externo fisicamente e proteger o sistema Windows existente. / Preserve sources and checkpoints before destructive installation; physically identify external SSD and protect existing Windows.
4. Integrar Shadow Engine com fluxo EXE/MSI automático e validar apps/jogos em hardware real; evoluir Store conforme conceito aprovado. / Integrate automatic EXE/MSI workflow and test apps/games on real hardware; evolve Store toward approved concept.
5. Atualizar checkpoint e site a cada implementação aprovada, com evidências e limites. / Update checkpoint and website at each accepted implementation, with evidence and limitations.

## Governança / Governance

Checkpoint de segurança antes de novos scripts; desenvolvimento local sem Work/Codex e sem API paga obrigatória. Preservar originais e discos não autorizados. Site bilíngue sincronizado; marca oficial preservada. Não confundir progresso de download, presença de código ou testes unitários com homologação funcional. Não publicar material interno sem autorização.

Safety checkpoint before new scripts; local development without Work/Codex or mandatory paid API. Preserve originals and unauthorized disks. Keep the bilingual site synchronized and official brand intact. Do not confuse downloads, source presence or unit tests with functional acceptance. Do not publish internal material without authorization.
