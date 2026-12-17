# poteto

Instruction audit and blinded ablation skill (`/poteto`) for AI coding agents (Hermes Agent and compatible skill loaders).

Audit unstructured agent-facing prose (`AGENTS.md`, `SOUL.md`, skills, rules, spec docs), convert mechanically enforceable rules into executable checks/tests first, and retain remaining prose only when it earns its context window in a blinded ablation.

Adapted from Lauren Tan's (`@poteto`) [source prompt](references/source-prompt.md).

## Contents

- `SKILL.md` — skill entrypoint, safety gates, four-step workflow, and output contract.
- `references/ablation-protocol.md` — full protocol for freezing conditions, isolating replicates, auditing prompt/file-open leaks, blinded grading, and decision rules.
- `references/source-prompt.md` — verbatim source prompt and attribution boundary.
- `scripts/validate.py` — deterministic contract validator and negative self-tests.

## Quick Usage

- Read-only audit: `/poteto audit-only <path>`
- Full enforce-prune-ablate workflow: `/poteto <repo-or-skill>`

## Validation

```bash
python3 scripts/validate.py --self-test
```

## License

MIT — see [LICENSE](LICENSE).
