---
name: workhunt-plan-skill-gaps
description: Plan learning or stronger evidence from recurring requirements in Workhunt opportunity assessments. Use when asked what to learn, which gaps recur, or how to prove skills for a supplied role or selected history; count canonical opportunities once and separate capability gaps, evidence gaps and hard eligibility.
---

# Plan evidence-based skill gaps

Read the private profile/evidence ledger and `docs/skills/WORKHUNT_CONTEXT.md` in the selected workspace. The latter is a project reference; installed packages carry a shared copy in `references/context.md`. Use `references/playbook.md` and `references/tracking.md` when installed outside the repository. Do not infer candidate criteria from this package. Preserve user scope, privacy, uncertainty and actual evidence. Keep supplied personal data, input provenance and completed outputs in ignored `.workhunt/`; shared assets remain empty.

Read the [workflow](references/workflow.md), then use the [empty record](assets/gap-plan.md) for the requested output. Read [Career Ops provenance](references/CAREER_OPS_REFERENCE.md) for attribution and adaptation limits. A template or planned check is not completed evidence.

## Workspace resolution

Run this skill's `scripts/resolve_workspace.py [--workspace PATH]` when the workspace is uncertain. Precedence is explicit path, current checkout, then private `workspace.local.json` fallback; `workspace.json` is an unbound portable descriptor. Shared references under `references/workspace/` point to exact files in that resolved workspace; private records and CVs are never bundled. Keep automatic skill selection enabled.
