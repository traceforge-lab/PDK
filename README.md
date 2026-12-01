# Pisco Development Kit (PDK)

Version 0.2.0 — Ultra Efficiency. Eleven Claude Code skills, local persistent project memory and quality-first context routing. Requires Git and Python 3.10+ for helpers.

## Install
Within Claude Code: `/plugin marketplace add traceforge-lab/PDK` then `/plugin install pisco-development-kit@pisco-tools`. Private repo access required. Alternatively clone and run `claude --plugin-dir "C:\path\to\PDK"` from the Pisco checkout. Existing users can update the marketplace and plugin through the Claude Code plugin manager.

## Persistent memory
Use `/pisco-development-kit:context` or `/pisco-development-kit:memory` from the actual Pisco checkout. General questions require no repository read; settled decisions reuse available context or one topic note. Current implementation and edits require relevant verification. Checkpoints survive sessions under the checkout's Git metadata (`pdk-memory`); SHA-256 checks listed source bytes, including uncommitted changes. Unlisted dependencies and new files still need review where relevant. Initial notes are populated as work is verified; no automatic ingestion of old chats or Notion. Helpers are invoked by skills or manually, not mandatory hooks. No automatic model selection, token interception, telemetry or cloud sync.

```powershell
python C:\path\to\PDK\scripts\memory.py load design
python C:\path\to\PDK\scripts\memory.py save design --note-file note.txt --source src/display.cpp
python C:\path\to\PDK\scripts\context.py build.log
```

Only use non-sensitive notes and logs. Filename exclusions are not a complete secret scanner. Never commit credentials. Keep repo private unless reviewed.

## Validation
Run `python tests/validate.py` and `python -m unittest discover -s tests -p 'test_*.py' -v`. CI runs both. Actual Claude installation and matched token/quality benchmark still required. See `references/efficiency.md`.
