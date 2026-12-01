---
name: context
description: Route tasks and retrieve only necessary Pisco context; avoid repeated reads.
---

General question: no project reads. Settled decision: answer using existing context, or load only relevant topic memory. Current implementation: verify specific source. Edit: inspect relevant symbol, callers and tests. High-risk hardware, security or OTA: expand review as needed.

From the actual Pisco checkout run `python "${CLAUDE_PLUGIN_ROOT}/scripts/memory.py" load TOPIC` only if existing conversation context is insufficient. Topics: design, expressions, widgets, hardware, firmware, simulator, documentation, ota, validator, architecture. SOURCE_MATCH validates listed source bytes only; STALE identifies changed sources; MISSING needs targeted discovery; UNVERIFIED_NOTE is not evidence of implementation. Do not reread unchanged information already available unless correctness requires it.

Use native targeted search (rg/LSP) and bounded reads, not whole-project scans. For noisy non-sensitive logs, use `python "${CLAUDE_PLUGIN_ROOT}/scripts/context.py" LOGFILE`; keep original log and exit status. Summaries are locators, not complete evidence. Update only affected topic notes after verified milestones. See memory skill. Never reduce output quality or omit necessary checks for savings.
