---
name: context
description: Find relevant project facts and minimize context consumption.
---

# Pisco — context

Inspect git status and targeted file names first. Search symbols with rg; read only relevant ranges. Load the hardware/design reference only if needed. Prefer concise diffs and summarized test output. Do not truncate failures needed for diagnosis. Treat existing repository code and verified documentation as evidence; identify conflicts. Return paths and unresolved questions, not a full project recap.

For project facts, read only the relevant section of ${CLAUDE_PLUGIN_ROOT}/references/project.md if available. If unavailable, locate the plugin reference manually. Treat it as a baseline, not verified current firmware. Finish with changes, evidence and unresolved issues.
