---
name: workhunt-check-job-freshness
description: Separate original publication, genuine refresh/repost, discovery and verification before describing an opportunity as recent.
---

# Check freshness

Read the private profile/evidence ledger and `docs/skills/WORKHUNT_CONTEXT.md` in the selected workspace. The latter is a project reference; installed packages carry a shared copy in `references/context.md`. Use `references/playbook.md` and `references/tracking.md` when installed outside the repository. Do not infer candidate criteria from this package. Preserve user scope, privacy, uncertainty and actual evidence. Use public read-only sources or isolated hidden browsing; no personal desktop, tabs, profile or credentials.


Read [workflow](references/workflow.md) for this task, then use [record](assets/record.md) for the requested local output. Keep completed records in `.workhunt/`. Do not count this template as a completed check.

Apply source-specific date semantics only to the documented channel. Follow the [ATS and repository-reference cautions](references/workflow.md#ats-and-repository-reference-cautions): retain original publication and provider update separately rather than adopting an upstream collapsed `postedAt` value. Historical API delays do not establish website or email delays and do not authorize monitoring.

Read [dataset, change-feed and provider date semantics](references/source-freshness.md) for AIHawk or JobSpy-derived evidence. For supplied scraped rows, use [scraped-result review](../workhunt-find-job-leads/references/scraped-result-review.md). Upstream hours filters, board-added dates, rounded day ages and missing dates that pass cutoffs do not establish publication/genuine refresh inside the active fixed bounds. Preserve configured new-run choices, saved historical windows and the separate 24-hour collector/notification/assessment/fixture rule.

For paid projects, distinguish publication/refresh, submission deadline, project start and delivery date. Record explicit expiry or closure already visible in the buyer listing. Do not inspect proposal routes or seek separate current-acceptance evidence during project search/assessment; response access is not a freshness gate.

## Workspace resolution

Run this skill's `scripts/resolve_workspace.py [--workspace PATH]` when the workspace is uncertain. Precedence is explicit path, current checkout, then private `workspace.local.json` fallback; `workspace.json` is an unbound portable descriptor. Shared references under `references/workspace/` point to exact files in that resolved workspace; private records and CVs are never bundled. Keep automatic skill selection enabled.
