---
name: workhunt-maintain-sources
description: Maintain the public employer-board registry, private overrides, provenance and observed health for a requested source import or registry check. Does not start a job search or connect accounts.
---

# Maintain employer sources

Read the [shared context](references/workspace/docs/skills/WORKHUNT_CONTEXT.md.md) and [source maintenance guide](references/workspace/sources/EMPLOYER_SOURCES.md.md). Resolve the shared release root independently of the private `.workhunt` directory. The pinned public snapshot contains board identities, including public Comeet identifiers; an import is not a successful live probe.

1. Establish the requested import/check scope. Use the pinned snapshot for offline checks. A source refresh or live board probe needs explicit current authorization; this skill does not supply it.
2. Read the shared registry, private registry if present, private override file and observed health. Keep stable provider/region/tenant identities. Local disabled overrides win over directory discovery and extra-board settings.
3. Run `tools/maintain_workhunt_sources.py --workspace PATH --snapshot SNAPSHOT --dry-run` from the shared release. Inspect provenance, counts, additions, missing-upstream markers and conflicts. `--check` exits nonzero when the candidate differs.
4. Apply only the requested local registry change with `--apply`. The write target is private `.workhunt/sources/`; do not populate the distributed shared seed with personal choices or runtime observations. Repeat the check to establish idempotence.
5. Preserve previous successful observations when a new check fails. Missing upstream is not a closed employer; imported is not verified; an accessible board is not an available application route. Record only actual observations with timestamps.
6. Report actual changed counts and limitations. Retain attribution and pinned provenance. Never upload CVs, connect accounts, submit applications, replace private overrides, or infer authorization from saved notes.

Read [manual discovery](references/MANUAL_DISCOVERY.md) and the 37 effective discovery sources: the 35-entry base preserves all previous 28 IDs and evidence and adds seven unverified Career Ops candidates; Workable public board and Drushim-Avodot remain two unverified manual employment-board supplements. Select routes using current candidate settings and the active request. Offline `discovery_routes.py` resolves aliases for source planning only; it neither fetches nor updates health. Generic intake does not count as an opportunity; exact agency vacancy screening remains eligible for the normal checks. A reviewed or attached request template does not invoke a search.

Prefer documented working URL/method pairs before known failing defaults; preserve functional queries and redirects, bounded readiness and per-employer evidence. Continue actual partial-list pagination and stop completed scopes or exhausted pairs. Read the manual guide for historical recovery limits. Exact identified project invitations may undergo normal qualification; generic intake cannot. Keep HN item identity separate from normalized, explicitly evidenced employer requisition aliases.

Bind each observation and attempt to one consistent source/employer identity and exact route or paired navigation before coverage/fallback decisions. Other targets stay `not_attempted`; shared hosts and conflicting identities do not establish ownership. Keep one explicit bounded observation per target and retain private diagnostics without merging categories into whole-board coverage. Read the manual guide's binding contract.

Read the [Jobsworm source reference](references/JOBSWORM_REFERENCE.md) for its pinned seed comparison and source limitations. Its 289 rows contain 283 identities already present in the 288-board shared seed; they do not add new employers. Preserve the shared seed and every private correction or additional board. The two manual supplements do not become live health observations. For new directories, trace employer identity to an official careers page and observed ATS owner; do not guess tenants or copy historical confidence. Keep provider/region/tenant, including Lever US/EU, and deduplicate before adding candidates. A shortener is not an employer domain.

Read [Career Ops provenance and candidates](references/CAREER_OPS_REFERENCE.md) for the seven additive catalog entries. Preserve empty verified `endpoints`, separate `documented_endpoint_candidates`, `upstream_documented_not_live_verified` evidence and `runtime_check.status: not_run`. Preserve existing evidence, health, overrides and employer identities; verify observed official careers ownership, ATS, region and tenant before a separately authorized registry change. Do not guess ATS slugs. The MIT documentation notice does not replace the separately licensed employer registry's obligations; no employer rows are imported here. Use [alert intake](../workhunt-import-job-alerts/SKILL.md) for supplied content without connecting an inbox or activating sources.

## Workspace resolution

Run this skill's `scripts/resolve_workspace.py [--workspace PATH]` when the workspace is uncertain. Precedence is explicit path, current checkout, then private `workspace.local.json` fallback; `workspace.json` is an unbound portable descriptor. Shared references under `references/workspace/` point to exact files in that resolved workspace; private records and CVs are never bundled. Keep automatic skill selection enabled.
