<div align="center">

<img src="assets/pdk-banner.svg" alt="Pisco Development Kit" width="100%">

[![Version](https://img.shields.io/badge/version-0.2.0-253649?style=flat-square)](CHANGELOG.md)
[![Validation](https://github.com/traceforge-lab/PDK/actions/workflows/validate.yml/badge.svg)](https://github.com/traceforge-lab/PDK/actions/workflows/validate.yml)
[![Python](https://img.shields.io/badge/Python-3.10%2B-253649?style=flat-square)](docs/getting-started.md)
[![Skills](https://img.shields.io/badge/skills-11-36856b?style=flat-square)](docs/skills.md)

**A quality-first Claude Code plugin for the Pisco robot.**

[Quick start](#quick-start) · [Architecture](docs/architecture.md) · [Skills](docs/skills.md) · [Benchmarks](docs/benchmark.md) · [Changelog](CHANGELOG.md)

</div>

## Overview

PDK combines topic-specific skills, persistent local checkpoints and compact diagnostic summaries to reduce redundant context without sacrificing necessary engineering verification.

| Capability | Purpose |
|---|---|
| Selective context | Retrieve only information relevant to the task. |
| Persistent memory | Reuse topic notes and check associated source fingerprints. |
| Compact diagnostics | Highlight errors and repeated log messages while preserving raw logs. |
| Design workflows | Guide pixel-eye expressions, LCD widgets and motion. |
| Embedded engineering | Guide ESP32-S3 firmware, hardware, simulation and OTA development. |
| Quality gates | Preserve necessary verification and expand review for high-risk changes. |

## Quick start

Requires Claude Code, Git, Python 3.10+ for helpers, and access to this private repository.

Inside Claude Code:

```text
/plugin marketplace add traceforge-lab/PDK
/plugin install pisco-development-kit@pisco-tools
```

Alternatively clone the repository, then run Claude from the actual Pisco checkout:

```powershell
git clone https://github.com/traceforge-lab/PDK.git
claude --plugin-dir "C:\path\to\PDK"
```

[Installation and troubleshooting guide](docs/getting-started.md)

## How it works

```mermaid
flowchart TD
    A[User request] --> B{Task type}
    B -->|General question| C[No project reads]
    B -->|Known decision| D[Relevant topic checkpoint]
    B -->|Code change or current fact| E[Targeted source inspection]
    D --> F{Listed sources match?}
    F -->|Yes| G[Reuse relevant context]
    F -->|Stale or missing| E
    E --> G
    G --> H[Implement or answer]
    H --> I[Relevant quality checks]
    I --> J[Update affected checkpoints]
```

This is the intended skill-guided workflow, not an enforced automatic runtime. Fingerprints cover listed sources only; other dependencies may require verification.

## Skills

| Context & efficiency | Design & experience | Engineering |
|---|---|---|
| [Context](skills/context/SKILL.md) | [Design](skills/design/SKILL.md) | [Hardware](skills/hardware/SKILL.md) |
| [Memory](skills/memory/SKILL.md) | [Expressions](skills/expressions/SKILL.md) | [Firmware](skills/firmware/SKILL.md) |
| [Documentation](skills/documentation/SKILL.md) | [Widgets](skills/widgets/SKILL.md) | [OTA](skills/ota/SKILL.md) |
| [Validator](skills/validator/SKILL.md) | [Simulator](skills/simulator/SKILL.md) | |

Example: `/pisco-development-kit:design`

## Performance

| Metric | Evidence status |
|---|---|
| Token savings | Not benchmarked |
| End-to-end latency | Not benchmarked |
| Cost per task | Not benchmarked |
| Quality parity | Not benchmarked |

[Controlled benchmark protocol](docs/benchmark.md). No estimated percentage is presented as a measured result.

## Repository layout

```text
PDK/
├── .claude-plugin/      Plugin and marketplace manifests
├── .github/             Validation workflows and templates
├── assets/              Project branding
├── docs/                User and developer guides
├── references/          Project baseline and efficiency policy
├── scripts/             Local memory and log helpers
├── skills/              Eleven modular Claude skills
├── tests/               Structural and helper tests
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
└── README.md
```

## Validation

```bash
python tests/validate.py
python -m unittest discover -s tests -p 'test_*.py' -v
```

CI is configured to run both checks. Actual Claude Code installation and matched performance testing remain separate verification steps.

## Project status

**0.2.0 — early development.** Helpers run on demand through skills or manually. Automatic ingestion of old conversations, Notion synchronization, mandatory routing hooks and token interception are not implemented. No automatic model downgrade or guaranteed token saving.

[Roadmap](docs/roadmap.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

---

<div align="center"><sub>PDK · Pisco engineering toolkit · Traceforge Lab</sub></div>
