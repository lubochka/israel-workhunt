---
name: workhunt-reconcile-job-history
description: Compare employment/project identities against prior reports, suppressions, applications and cross-postings before calling them new.
---

# Reconcile history

Apply [bounded recovery](references/tracking.md#bounded-runs-and-interrupted-run-recovery) when continuing saved work and [concurrent private checkpoints](references/tracking.md#concurrent-private-checkpoints) before an authorized save. Reconcile against the current branch head and canonical histories, preserve each source run and all concurrent events, and verify the resulting commit/content. A report threshold or review draft changes neither suppression nor qualification; unknown chat delivery cannot be inferred from a saved report.

Read the private profile/evidence ledger and `docs/skills/WORKHUNT_CONTEXT.md` in the selected workspace. The latter is a project reference; installed packages carry a shared copy in `references/context.md`. Use `references/playbook.md` and `references/tracking.md` when installed outside the repository. Do not infer candidate criteria from this package. Preserve user scope, privacy, uncertainty and actual evidence. Use public read-only sources or isolated hidden browsing; no personal desktop, tabs, profile or credentials.


Read [workflow](references/workflow.md) for this task, then use [record](assets/record.md) for the requested local output. Keep completed records in `.workhunt/`. Do not count this template as a completed check.

Source-planning aliases and ownership relationships never merge opportunity identities by themselves. Optional supplied effort, spend, reply, interview and paid-engagement events stay private, dated and evidenced. Unknown categories remain unknown; saved outcome reports are not fresh verification or conversion estimates.

Compare alternate boards, alerts, direct-client pages and supplier posts. A changed URL, title spelling, ATS ID or repost date does not automatically create a new opportunity or clear applied, suppressed or presented history. Use employer, normalized role, location, description and exact IDs together; boilerplate excerpt hashes alone are insufficient. Historical employer aliases from a source seed are identity clues, not authority to merge distinct requisitions. Retain the original attribution URL separately from a normalized comparison key.

For aggregated employment feeds, read [identity and mirror cautions](references/project-identity.md#aggregated-employment-records). Preserve ATS/tenant/native IDs, functional parameters and all original discovery references; neither a new dataset row nor a supplier repost resets history.

Distinguish pre-run presentation from progress first shown in the current requested run. Reconcile earlier chat progress, unverified tables and clarification notes before an identity's first presentation. A current-run progress item can receive its final completion/card/draft in that run, labeled already shown and counted at most once after qualification; a mention is not a qualified result or submission. Older presented/applied/declined identities remain non-new or suppressed, including when shown to explain a requested filtering decision. Retain actual presentation and run context in existing private notes without new schema fields or fabricated helper flags. Private GitHub persistence, when expressly requested, is complete only after a successful authorized private write with its commit/link; this public repository is never the destination for populated history.

## Workspace resolution

Run this skill's `scripts/resolve_workspace.py [--workspace PATH]` when the workspace is uncertain. Precedence is explicit path, current checkout, then private `workspace.local.json` fallback; `workspace.json` is an unbound portable descriptor. Shared references under `references/workspace/` point to exact files in that resolved workspace; private records and CVs are never bundled. Keep automatic skill selection enabled.
