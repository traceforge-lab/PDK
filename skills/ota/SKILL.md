---
name: ota
description: Design secure firmware release and beta update workflows.
---

# Pisco — ota

Inspect partition layout and bootloader support. Require authenticated device access where relevant, TLS, signed firmware, verified manifests, hardware compatibility, staged rollout and rollback testing. Stable/beta opt-in must be explicit and telemetry separately consented, minimal and revocable. Never deploy or publish releases without authorization. Do not invent a server or signing keys.

For project facts, read only the relevant section of ${CLAUDE_PLUGIN_ROOT}/references/project.md if available. If unavailable, locate the plugin reference manually. Treat it as a baseline, not verified current firmware. Finish with changes, evidence and unresolved issues.
