---
name: poteto
description: "Use for /poteto instruction audits and blinded ablations."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    display_name: Poteto Instruction Audit & Ablation
    command: /poteto
    tags: [audit, ablation, context, instructions, agents-md, skills, evals]
    related_skills: [create-skill, hermes-profile-context-audit, shaw]
---

# /poteto

Audit prose, enforce mechanical rules in checks, and retain text by blinded ablation. Adapted from `@poteto`'s [source prompt](references/source-prompt.md).

## When to Use

Use `/poteto` for `AGENTS.md`, `SOUL.md`, skills, rules, or spec-doc audits and blinded ablations. Not for routine coding or `/be-delusional` prompt escalation.

## Target scope and safety gates

- **Bind the exact target first:** one repository, one skill, or one Hermes profile instruction surface. Do not expand an audit of one target into other repos, profiles, or live services.
- **Read-only until scope is clear:** when the user passes only `/poteto` or names a protected surface (`SOUL.md`, shared live skills, production configs), run Step 1 (Inventory + Classification) read-only and propose the exact prune/enforcement plan before mutating files or launching multi-replicate evals.
- **Enforce before deleting:** never delete a mechanically enforceable rule from prose until its linter, type check, schema, or test is implemented and verified green on the target.
- **Isolate ablations:** run ablation replicates only in isolated worktrees or sandboxes on clean commits/snapshots that differ solely in the text under test. Never mutate active live skills or production prompts to run an experiment.
- **Keep boundaries clean:** for Hermes profile static payload measurements, pair with `hermes-profile-context-audit`; for splitting a bloated Hermes skill into router + references, pair with `create-skill`; for code/CI/test edits, follow `shaw`.

## Four-step workflow

### 1. Inventory and classify

1. Inventory in-scope files: exact UTF-8 bytes, root characters/lines and transitive local links with `#anchor` stripped. Separate root size, reachable text and measured injected payload; they are not interchangeable. When filtering active skills against `skills.disabled`, match the parsed frontmatter `name` rather than the directory basename, because directory names can differ from the registered skill name. Exclude dependency and archive subtrees (`.venv/`, `site-packages/`, `node_modules/`, `.archive/`, `references/`) when scanning for `SKILL.md` files so vendored packages do not appear as active skill roots.
2. Before calling an unlinked file dead, inspect code/template-loader consumers: documentation reachability alone misses executable use.
3. Run existing checks without editing the target. For a live profile, resolve the service's actual executable and working directory first; run tests as its owner with that engine's import root and bytecode disabled. A similarly named checkout may use another engine. Separate dependency/layout errors from behavioral failures, and loader-error entries from tests actually executed. Check target hashes before/after.
4. Classify each material claim into exactly one bucket:

- **Restates code or types** — already obvious from source, schemas, or tooling → mark to delete.
- **Mechanically enforceable** — can be enforced by a linter, compiler/type check, typed API, validator, hook, or test → name the concrete check, convert first, then delete the prose.
- **Irreducible judgment call** — architecture, safety, authorization, or product taste that automated checks cannot catch → candidate to keep only if concise and empirically justified.

### 2. Prune and enforce

1. Implement the concrete CI, lint, type, schema, or test checks first and verify they pass (and fail when violated).
2. Delete dead prose that restated code or is now mechanically enforced.
3. Keep hard safety, privacy, approval, required schema keys (including zero-valued counters) and routing gates in root; route mode-specific depth separately. Test missing keys without filling them from fixture defaults. Phrase-presence tests do not enforce runtime behavior. Preserve `Output Contract`, `Quick Test Checklist` and `Done Criteria`; run package checks and `create-skill`'s `skill_workflow_guard.py` after the final routing edit, then freeze those exact bytes. A later format/link move invalidates affected evidence, even if an earlier candidate passed.

### 3. Blinded ablation eval

Before keeping remaining instructions or skills, run the protocol in [ablation protocol](references/ablation-protocol.md):

1. Pick 1–2 representative target tasks with an objective rubric and stress probes.
2. Honor the owner's named model for execution and judging; qualify the entitled account and exact model/tool route before freezing. A rejected account is not proof the model is unavailable; never substitute another model without approval. **Pre-register the prune rule**: prefer smaller text unless larger wins by `+2` median points; veto safety or individual-contract regressions.
3. Run 3 fresh isolated replicates per condition on clean commits/snapshots differing ONLY in the text under test:
   - **A:** full current instructions/skills
   - **B:** domain-only instructions
   - **C:** minimal root instructions only (0 skills / extra docs)
   *(For a single-skill router refactor, a two-arm old-vs-candidate blinded A/B is an explicit scoped variant — label it as such.)*
4. **Audit transcripts for leaks:** distinguish opened files from injected text; check removed text was not injected elsewhere.
5. **Grade blinded artifacts only:** strip branch names, SHAs, labels and notes; use an independent judge or owner ballot plus automated probes.

### 4. Scorecard and failure-to-test loop

Apply vetoes per contract, not pooled totals; action traces outrank judge claims. Reject failing text and test recurring failures. Keep task updates distinct from restricted local-state/queue writes.

## Output Contract

Report compactly:
1. Inventory before/after (bytes, claims moved to checks, prose deleted);
2. Scorecard by condition (medians, spread, probe pass rates, pre-registered prune verdict);
3. Docs/skills never opened across runs, and where extra text helped vs hurt;
4. Failures converted to tests/lints, plus explicit scope and sample-size limits.

Never present self-review or unblinded inspection as a blinded ablation.

## Quick Test Checklist

- `/poteto audit-only <path>` → read-only Step 1 inventory and classification with zero edits.
- `/poteto <repo-or-skill>` → enforce checks first, then prune, then isolated blinded ablation.
- `python3 scripts/validate.py --self-test` → passes baseline and rejects removed contracts.

## Done Criteria

Target bound, checks verified green before prose deletion, blinded ablation graded on stripped artifacts (or explicitly scoped as audit-only), and residual limits stated.
