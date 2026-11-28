# Discovery identity and history

## Aggregated employment records

The [AIHawk identity method](workspace/sources/AIHAWK_REFERENCE.md.md) applies when reconciling employment datasets: retain observed ATS, employer/board/tenant and native requisition ID alongside every original discovery URL and verified employer route. Preserve identity-bearing parameters such as ADP `cid`/`jobId`; remove only demonstrably irrelevant tracking without changing canonical history. Company/title/city similarity alone cannot merge distinct requisitions.

A fork, aggregate dataset, new partition, changed URL or supplier repost does not reset prior presentation, exclusion or application evidence. Source-planning aliases do not merge opportunities by themselves. Reconcile exact identities against private `.workhunt/data/jobs.json` and `.workhunt/data/applied_jobs.json`; missing history remains unknown. Keep uncertain duplicates outside new-result counts until resolved, preserve the original provenance and use the existing [tracking contract](workspace/docs/skills/JOB_TRACKING.md.md).
