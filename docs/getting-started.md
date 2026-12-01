# Getting started

Requires Claude Code, Git, Python 3.10+ and access to the private PDK repository.

## Installation

Inside Claude Code:
```text
/plugin marketplace add traceforge-lab/PDK
/plugin install pisco-development-kit@pisco-tools
```

If marketplace access fails, clone PDK locally and start Claude from the Pisco checkout using `claude --plugin-dir "C:\path\to\PDK"`. Replace the example path with the actual absolute path.

## Usage

Use `/pisco-development-kit:context` or `/pisco-development-kit:memory` from the actual Pisco checkout, not PDK.

```powershell
python C:\path\to\PDK\scripts\memory.py list
python C:\path\to\PDK\scripts\memory.py load design
python C:\path\to\PDK\scripts\memory.py save design --note-file note.txt --source src/display.cpp
python C:\path\to\PDK\scripts\context.py build.log
```

Paths are examples. Use actual evidence files and non-sensitive notes and logs. Delete temporary note files after saving.

## Updates and troubleshooting

Update the marketplace and plugin through the Claude Code plugin manager, or pull the local clone and restart Claude. Consult [Claude Code documentation](https://code.claude.com/docs/en/plugins) for version-specific commands.

Missing memory: populate after verifying relevant facts. Stale memory: inspect changed sources and affected dependencies. No Python: use native targeted search. Private repository denied: authenticate Git with an authorized account. Skills do not enforce tool interception.
