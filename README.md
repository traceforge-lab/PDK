# Pisco Development Kit (PDK)

Claude Code plugin for the Pisco robot. Version 0.1.0 — initial skills-based implementation.

## Installation (Windows / PowerShell)
Clone the private repository (GitHub authentication required):

```powershell
git clone https://github.com/traceforge-lab/PDK.git
```

From the Pisco firmware project directory, run:

```powershell
claude --plugin-dir "C:\path\to\PDK"
```

Use `/pisco-development-kit:context`, `:design`, `:expressions`, `:widgets`, `:hardware`, `:firmware`, `:simulator`, `:documentation`, `:ota`, or `:validator` (each with the full plugin namespace). Skills can also be selected by relevance. See https://code.claude.com/docs/en/plugins for current CLI behavior.

## Marketplace installation
In Claude Code try `/plugin marketplace add traceforge-lab/PDK` then `/plugin install pisco-development-kit@pisco-tools`. Private repository access is required.

## Token discipline
Targeted search and reads, selective skills, concise results, evidence-driven edits. No guaranteed numerical token savings; measure comparable tasks with and without plugin. No runtime token interception, automatic MCP installation or telemetry.

## Validation
Run `python tests/validate.py` from this folder. This checks package structure, manifest consistency and skill metadata. A live Claude Code install, firmware build, Notion integration and physical hardware test are still required. External MCP connectors are optional and not bundled.

## Privacy
No credentials or private personal information included. Never commit signing keys, tokens, Wi-Fi secrets or raw user telemetry. Keep this repository private unless deliberately reviewed for publication.

