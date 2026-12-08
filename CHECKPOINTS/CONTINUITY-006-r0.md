# ARISE OS Pro — CONTINUITY-006-r0

Data / Date: 2026-12-08. Registro público / Public record.

Anterior / Previous: [CONTINUITY-005-r0](CONTINUITY-005-r0.md).

## Estado / Status

- ARISE Store: implementação confirmada pelo proprietário; preservar o trabalho existente. Store 020 já possui evidência anterior de compilação nativa Qt6/QML e Rust, quatro testes Rust e inicialização offscreen. Homologação funcional e integração na ISO continuam sendo gates separados. / Implementation confirmed by the owner; preserve existing work. Previous Store 020 evidence includes native Qt6/QML and Rust builds, four Rust tests and offscreen startup. Functional certification and ISO integration remain separate gates.
- NATIVE-056-r0: interface gráfica do instalador Shadow compilada; teste negativo offscreen aprovado. / Shadow installer GUI built; negative offscreen test passed.
- NATIVE-077-r1: inventário de Wine 11.22, DXVK 2.7.1, PipeWire 1.6.12, GStreamer 1.28.9, GE-Proton 11-17 e Steam Linux Runtime 4. Executável de teste MIR4 presente no prefixo preservado. / Compatibility inventory completed; MIR4 test executable present in preserved prefix.
- NATIVE-078-r0: integridade estrutural gzip/tar do GE-Proton 11-17 e xz/tar do Steam Linux Runtime 4 aprovada. Fontes UMU 1.4.4 presentes; launcher ainda ausente. Hashes locais calculados, não equivalem à autenticação do fornecedor. / Structural archive checks passed; UMU 1.4.4 sources present, launcher absent. Local hashes do not establish upstream authenticity.
- Dependências UMU ausentes no inventário: scdoc, build, hatchling, installer, pip, truststore, Xlib, pyzstd. urllib3 presente. / Missing dependencies in inventory; urllib3 available. Required versus optional dependencies still to be assessed.

## Identidade congelada / Frozen branding

BRAND-001-r0: pacote oficial verde destinado à ISO, 4,705,636 bytes; ZIP CRC e SHA-256 internos conferidos. / Official green ISO asset package; ZIP CRC and internal SHA-256 verified.

SHA-256: `6e95192c2d72726a6fb0cb030ede4da6aa6e540614bf53d8621727cd21b4b265`

| Asset | Dimensions | SHA-256 |
|---|---|---|
| ARISE-Brand-Master.png | 2172 × 724 | `7de3fc1af7f1111d24ae179aeda35f775663c9e3ebf498166c3e5006eda91c93` |
| ARISE-Logo-Green.png | 1544 × 641 | `8e85a376b38cc3ac124673d4054c4ec2835b906bcf4140e2861ed5f997ff3b5a` |
| ARISE-Start-Green-1024.png | 1024 × 1024 | `b55f941b92937b3e8b91ca6f6053fc99b79ccb21652bac429b7d0c2f96ec74de` |
| ARISE-Start-Green-native.png | 517 × 527 | `122199e37f61e7803496bdfb4ea06723f5d8d6022a36b0ba353e1c04dedabb4e` |
| ARISE-Wallpaper-Green.png | 1672 × 941 | `8140953439b5771cd77bd0220a03dd14d9194f1b072d35c84e8eb33a332a66bc` |

Preservar originais, sem redesenhar ou substituir marca sem autorização; ícone 1024 reamostrado, botão circular independente depende da interface. O pacote não é publicado neste checkpoint; assets atuais do site permanecem intactos. / Preserve originals; no unauthorized redesign or replacement. The 1024 icon is resampled; circular independent Start button is a UI requirement. Package not published in this checkpoint; existing website assets unchanged.

## Escopo integral / Full scope

Fedora 45 KDE Plasma, RPM/DNF5, Btrfs/Snapper; Desktop (três elementos flutuantes, temas verde/violeta, boot/login/instalador), Store, Shadow (EXE/MSI, Wine/UMU/GE-Proton, DXVK/VKD3D, dependências e persistência, GOM Player), Gaming (Steam/Heroic/Lutris/Bottles), Performance, Hardware, Security, Update, Recovery, Setup, System, Developer, aplicativos essenciais, navegador, distribuição assinada, licenças/SBOM, documentação, cobertura offline redistribuível, KIWI/Anaconda, UEFI/Legacy/Ventoy e instalação física em destino autorizado.

All previously authorized scope remains mandatory. No reduced candidate ISO, no VM in the native phase, no mandatory paid API, Work or Codex. Keep backup media protected; no destructive disk operations without explicit authorization. Prefixes are not security sandboxes. No universal EXE compatibility guarantee.

## Próximos gates / Next gates

Preparar UMU isolado com dependências auditadas; testar runtime e Proton em prefixo separado sem modificar o original; validar MIR4 e GOM Player; integrar e homologar Store existente, demais módulos e desktop. Resolver falha histórica EROFS e restaurar assinaturas RPM, contextos SELinux e verificação da mídia. Gerar candidata somente após integração do escopo integral; homologar em hardware físico. / Prepare isolated UMU, test Proton/runtime without modifying original prefix, validate MIR4 and GOM Player, integrate existing Store and remaining modules, resolve historical EROFS issue, restore RPM signatures, SELinux contexts and media verification, then build and physically validate full-scope candidate.

Nenhuma ISO gerada ou homologada neste marco. / No ISO generated or certified at this milestone.
