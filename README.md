<div align="center">

<img src="assets/logo-green.png" alt="ARISE OS" width="620">

<h1>RISE BEYOND LIMITS</h1>

<strong>Linux com a liberdade de ir além. | Linux without limits.</strong>

<strong>EXE · MSI · Gaming · Productivity · Performance</strong>

[![Website quality](https://github.com/arise-os/arise-os.github.io/actions/workflows/website-quality.yml/badge.svg?branch=main)](https://github.com/arise-os/arise-os.github.io/actions/workflows/website-quality.yml)

[Website oficial](https://arise-os.github.io/) · [English](https://arise-os.github.io/en/) · [Desenvolvimento](https://arise-os.github.io/desenvolvimento/) · [Checkpoints](CHECKPOINTS/LATEST.md) · [Apoie o projeto](https://arise-os.github.io/#donations)

**EM DESENVOLVIMENTO / IN DEVELOPMENT**

</div>

---

## A missão / The mission

> **Apps Windows no Linux. Sem configurar nada.**

O objetivo do ARISE OS é permitir instalar e executar aplicativos e jogos Windows compatíveis a partir de arquivos **EXE e MSI**, sem que o usuário tenha de configurar Wine, Proton ou dependências manualmente.

*Our goal is to install and run compatible Windows apps and games from EXE and MSI files without manual compatibility setup.*

```text
EXE / MSI  →  Shadow Engine  →  Instalar / Install  →  Executar / Run
```

Essa é a experiência pretendida, ainda não homologada em Linux. Compatibilidade universal não é garantida. / This is the target experience, not a validated Linux capability. Universal compatibility is not guaranteed.

## Ecossistema / Ecosystem

| Componente / Component | Propósito / Purpose | Estado / Status |
|:---|:---|:---|
| Shadow Engine | Compatibilidade Windows automática / Automatic Windows compatibility | 56 testes Rust aprovados no Fedora nativo / 56 Rust tests passed on native Fedora |
| ARISE Store | Central de aplicativos / App center | Implementada; Store 020: quatro testes Rust e inicialização offscreen aprovados; homologação integrada pendente / Implemented; four Rust tests and offscreen startup passed; integrated validation pending |
| ARISE OS Pro | Instalação autossuficiente / Self-contained installation | Alpha atual: escopo completo; base recuperada no Fedora nativo / Current Alpha: full scope; base recovered on native Fedora |
| Gaming Center | Jogos e ferramentas / Games and tools | Planejado / Planned |
| Performance Engine | Perfis e gestão de desempenho / Performance profiles | Planejado / Planned |
| Hardware Center | Drivers e hardware | Planejado / Planned |
| Update Center & Recovery | Atualizações e recuperação / Updates and recovery | Planejado / Planned |

Resultados de testes unitários não comprovam execução de aplicativos Windows no Linux. Nenhuma ISO pública disponível neste checkpoint.

## Arquitetura-alvo / Target architecture

Fedora 45 · KDE Plasma · Rust · Qt 6/QML · Wine · Proton · UMU · DXVK · VKD3D · Flatpak · DNF5.

Integrações sujeitas a auditoria, licenças e validação funcional. / Integrations subject to audit, licensing and functional validation.

## Explore ARISE

| Português | English |
|:---|:---|
| [Página inicial](https://arise-os.github.io/) | [Homepage](https://arise-os.github.io/en/) |
| [Shadow Engine](https://arise-os.github.io/#windows) | [Shadow Engine](https://arise-os.github.io/en/#windows) |
| [ARISE Store](https://arise-os.github.io/#store) | [ARISE Store](https://arise-os.github.io/en/#store) |
| [Centro de desenvolvimento](https://arise-os.github.io/desenvolvimento/) | [Development center](https://arise-os.github.io/development/) |
| [Documentação](https://arise-os.github.io/documentacao/) | [Documentation](https://arise-os.github.io/documentation/) |
| [Mídia](https://arise-os.github.io/videos/) | [Media](https://arise-os.github.io/en-videos/) |

## Engenharia & continuidade / Engineering & continuity

**[Abrir checkpoint mais recente / Open latest checkpoint](CHECKPOINTS/LATEST.md)**

Cada implementação auditada deve atualizar o histórico, as evidências e o website bilíngue. O manifesto SHA-256 e o GitHub Actions verificam a integridade e estrutura do site antes da integração.

- [Auditoria / Audit](AUDITORIA.md)
- [Manifesto SHA-256](SHA256SUMS.txt)
- [Histórico técnico e manutenção / Technical history and maintenance](docs/WEB-MAINTENANCE.md)
- [Website quality — GitHub Actions](https://github.com/arise-os/arise-os.github.io/actions/workflows/website-quality.yml)

Último resultado verificado antes desta revisão do README: **831/831 verificações estáticas aprovadas**, sem falhas ([CI](https://github.com/arise-os/arise-os.github.io/actions/runs/48034396277)). Não equivale a homologação do sistema operacional.

## Apoie o projeto / Support the project

O ARISE OS é um projeto independente. Pix e PayPal estão planejados, mas ainda não há pagamentos ativos. / Pix and PayPal are planned; donations are not being accepted yet.

[Área oficial de apoio / Official support page](https://arise-os.github.io/#donations)

---

<div align="center">

<img src="assets/logo-violet.png" alt="ARISE OS — tema violeta" width="330">

**ARISE OS — RISE BEYOND LIMITS**

Este repositório contém o site oficial e checkpoints públicos, não o código-fonte integral do sistema. / This repository contains the official website and public checkpoints, not the full OS source code.

</div>
