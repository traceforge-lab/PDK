# Architecture

PDK is a Claude Code plugin, not a separate inference engine.

| Layer | Responsibility |
|---|---|
| Manifests | Plugin discovery and installation |
| Skills | Task-specific guidance |
| References | Project baseline and efficiency rules |
| Memory helper | Topic notes under local Git metadata |
| Diagnostic helper | Bounded summaries of existing logs |
| Tests | Structural and helper validation |

## Memory lifecycle

The helper saves a topic note and SHA-256 fingerprints of listed evidence files. Loading returns MISSING, SOURCE_MATCH, STALE or UNVERIFIED_NOTE. New files and unlisted dependencies may matter. Notes are local per checkout/worktree, not synced or committed. They are populated progressively; no automatic ingestion of old chats or Notion.

## Quality boundary

Skills guide retrieval without enforcing an automatic hook. Current implementation claims require relevant verification. High-risk changes must expand review. Log summaries may omit diagnostics; preserve original output and exit status.

See [efficiency policy](../references/efficiency.md).
