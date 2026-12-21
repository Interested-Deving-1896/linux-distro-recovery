# linux-distro-recovery

[![Built with Ona](https://ona.com/build-with-ona.svg)](https://app.ona.com/#https://github.com/Interested-Deving-1896/linux-distro-recovery) [![KDE Eco](https://img.shields.io/badge/KDE%20Eco-certified-brightgreen?logo=kde&logoColor=white&style=flat-square)](https://eco.kde.org/) [![Blue Angel](https://img.shields.io/badge/Blue%20Angel-DE--UZ%20215-0055a4?style=flat-square)](https://www.blauer-engel.de/en/certification/criteria)



<!-- AI:start:what-it-does -->
This project provides a unified Linux system recovery toolkit designed for system administrators and advanced users. It addresses the need for creating modular, customizable recovery environments by supporting pluggable builders for Debian, Arch, and Unified Kernel Images (UKI). The toolkit integrates with penguins-eggs and includes utilities for bootloader packaging, secure boot signing, and filesystem recovery.
<!-- AI:end:what-it-does -->

## Architecture

<!-- AI:start:architecture -->
The project uses a modular architecture to build Linux system recovery toolkits. Key components include pluggable builders for Debian, Arch, and Unified Kernel Images (UKI), as well as integration with penguins-eggs for system recovery. Builders are standalone scripts or tools located in the `builders/` directory, each responsible for creating specific recovery artifacts. The `Makefile` orchestrates these builders and provides targets for building, packaging, and verifying recovery images. The `gui/` directory contains the QML-based graphical interface, while `common/` and `tools/` house shared utilities and scripts. Integration tasks and workflows are managed via GitHub Actions in the `.github/` directory.

Directory structure:
```plaintext
.
├── .github/               # CI/CD workflows
├── adapters/              # System-specific adapters
├── bin/                   # Executable scripts
├── bootloaders/           # Bootloader packaging and source
├── builders/              # Pluggable recovery builders
│   ├── debian/            # Debian-based ISO builder
│   ├── arch/              # Arch-based ISO builder
│   ├── uki/               # UKI builder
│   ├── uki-lite/          # Lightweight UKI builder
│   ├── verity-uki/        # Verified UKI builder
├── common/                # Shared utilities
├── gui/                   # QML-based graphical interface
├── recovery-manager/      # Recovery management tools
├── scripts/               # Helper scripts
├── tests/                 # Test cases
├── tools/                 # Additional tools
├── LICENSE                # License file
├── Makefile               # Build orchestration
└── README.md              # Project documentation
```
<!-- AI:end:architecture -->

## Repository identity

The canonical repository identity is `Interested-Deving-1896/linux-distro-recovery`.
The former `penguins-recovery` name remains only as a compatibility identifier for
existing CLI/install paths and historical references; it is not the canonical
GitHub repository slug. See [Repository identity policy](docs/repository-identity.md)
for the classification rules and read-only audit. Validate locally with `python3 scripts/audit_repository_identity.py` and `python3 -m unittest discover -s tests -p 'test_repository_identity.py'`.

## Install

<!-- Add installation instructions here. This section is yours — the AI will not modify it. -->

```bash
git clone https://github.com/Interested-Deving-1896/linux-distro-recovery.git
cd linux-distro-recovery
```

## Usage

<!-- Add usage examples here. This section is yours — the AI will not modify it. -->

## Configuration

<!-- Document configuration options here. This section is yours — the AI will not modify it. -->

## CI

<!-- AI:start:ci -->
The repository uses GitHub Actions for continuous integration and automation. Below are the workflows and their functions:

- **bootloaders-upstream-sync.yaml**: Synchronizes bootloader sources from upstream repositories. No secrets required.
- **mirror-osp-to-ooc.yaml**: Mirrors the repository from the open-source platform (OSP) to an organizational open-source copy (OOC). Requires `OOC_REPO_TOKEN` secret for authentication.
- **trigger-artifact-mirror.yml**: Triggers artifact mirroring to external storage or repositories. Requires `ARTIFACT_STORAGE_KEY` and `ARTIFACT_STORAGE_SECRET` secrets for access.

All workflows are located in the `.github/workflows` directory. Ensure required secrets are configured in the repository settings for workflows to function correctly.
<!-- AI:end:ci -->

## Mirror chain

<!-- AI:start:mirror-chain -->
The canonical source is [`Interested-Deving-1896/linux-distro-recovery`](https://github.com/Interested-Deving-1896/linux-distro-recovery).

The downstream repositories `OpenOS-Project-OSP/penguins-recovery` and `OpenOS-Project-Ecosystem-OOC/penguins-recovery` were verified to exist under their legacy slugs. They remain the current mirror destinations pending an FSA-coordinated rename/identity plan. This change does not write to or propagate changes to either destination.
<!-- AI:end:mirror-chain -->

## Contributors

<!-- AI:start:contributors -->
| Contributor | Commits |
|---|---|
| [@Interested-Deving-1896](https://github.com/Interested-Deving-1896) | 224 |
| [@github-actions[bot]](https://github.com/apps/github-actions) | 8 |
| [@ona-agent](https://github.com/ona-agent) | 1 |
<!-- AI:end:contributors -->

## Origins

<!-- AI:start:origins -->
This repository is independently maintained and integrates with upstream projects including `penguins-eggs`; see [INTEGRATIONS.md](INTEGRATIONS.md). Component-level source and license provenance is being reconciled separately.
<!-- AI:end:origins -->

## Resources

<!-- AI:start:resources -->
_No additional resource files found._
<!-- AI:end:resources -->

## Accessibility

<!-- AI:start:accessibility -->
This repo uses automated accessibility auditing via `check-accessibility.yml`.

Checks include: CODEOWNERS ownership coverage, README screen-reader compatibility,
WCAG 2.1 AA HTML compliance, audio overview (espeak-ng), and Braille output (liblouis).




Run the [Check Accessibility](https://github.com/Interested-Deving-1896/linux-distro-recovery/actions/workflows/check-accessibility.yml)
workflow to generate the first report and accessibility artifacts.
See the [W3C Web Content Accessibility Guidelines (WCAG)](https://www.w3.org/WAI/standards-guidelines/wcag/)
for the underlying accessibility reference.
<!-- AI:end:accessibility -->

## License

<!-- AI:start:license -->
`LICENSE` contains GNU GPL Version 3 text, while GitHub repository metadata currently reports `NOASSERTION`. The intended SPDX grant, rights-holder authority, and component-level provenance remain under review; the license text is not being silently reinterpreted by this identity change.
<!-- AI:end:license -->
