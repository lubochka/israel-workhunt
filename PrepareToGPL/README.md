# AGPL-3 release preparation

Project-owned content uses **AGPL-3.0-only**, with separate upstream notices. This legacy directory name is not a GPL declaration.

## Current public integration

The 2026-11-28 update adapts [the freelance search and foreign-applicant screening correction](https://github.com/lubochka/workhunt/commit/37551c5a0ee6170143fa502edec10920d69440c8) onto public base [`00a0460d038e200664e6695fb5a4aecce49966e3`](https://github.com/lubochka/israel-workhunt/commit/00a0460d038e200664e6695fb5a4aecce49966e3). The earlier Angular, Jobsworm, Career Ops, AI Job Search, AIHawk, JobSpy and FormFilla integrations remain intact. Private profile values, application history, CVs and earlier private search progress are not release inputs.

The change is a manual guidance correction. Identified paid client projects retain full buyer-brief identity, supported fit, freshness and history. Search and supplied-listing assessment do not inspect proposal, bid, quote, login or response forms. Unknown access, credits, membership, payout setup or message fields cannot exclude, demote, reduce the qualifying count or suppress a requested local draft. Cards show the evidenced listing or supporting source and honest `not inspected` response fields. Explicit closure or expiry already visible in the listing remains relevant.

For international paid projects and remote client work, a complete buyer brief and known applicable conditions with no explicit foreign-applicant restriction pass the geographic search screen. No affirmative base-country/worldwide permission is required. Actual restrictions, incomplete requirements and material ambiguity remain relevant; the finding is not legal assurance or candidate citizenship/permit evidence. Employment and employee-style contracts retain their existing application-route and geographic checks.

The five release requirements remain the scope:

| Requirement | Public contract |
| --- | --- |
| No secret tokens, connection strings, actual CVs or private derivatives | Keep populated profiles, CV references, history, observations, answers and drafts under ignored `.workhunt/` or outside the repository. Provenance-backed public board identifiers are distinct from secret credentials. Inspect the prepared inventory and clean export. |
| English comments and docstrings | Keep project commentary in English; import no upstream scraper or applicant code. |
| English skills, guidance and documentation | Adapt focused and runtime guidance in English; regenerate provider copies from the public canonical files. |
| Generic candidate names, technologies and experience | Keep shared JSON templates empty and unconfigured. Private evidence and explicit preferences supply candidate criteria. Actual provider markets, source names and required author credits remain accurate. |
| Fill templates from the user's actual CV | Preserve [workhunt-configure-profile](../skills/workhunt-configure-profile/SKILL.md), its evidence-mapping rules and helpers, the [CV setup guide](../docs/CV_PROFILE_SETUP.md), and the complete [setup prompt](../israel-workhunt-cv-setup-prompt.txt). Setup reads a supplied or explicitly selected CV and fills private copies; its initialization helper does not parse a CV itself. |

The complete [manual-search prompt](../workhunt_prompt.md), [playbook](../JOB_SEARCH_PLAYBOOK.md), focused skills, runtime-facing guidance, blank records and [private search-request template](../templates/search-request.template.md) express the corrected branch consistently. The source's private listing-packet prompt changes map onto existing public application/CV guidance; that private prompt and its candidate assumptions are not copied. The profile-schema explanation distinguishes manual policy provenance from implemented fields; no new executable profile keys or status values are introduced. The reviewed root prompt remains bound to the exact root-path/marker/digest export safeguard.

The qualifier, renderer and packet helpers remain unchanged and still enforce older project route and positive country/work-path requirements. They do not implement the corrected manual policy. Use factual manual assessment and supported local cards/drafts when a helper is incompatible, retaining its limitation separately in existing private notes. Do not fabricate form, acceptance, route or geographic evidence to satisfy it. Preserve saved briefs and historical decisions. Project-form inspection requires a separate explicit request for response preparation through the platform or route inspection; a local search draft alone grants no such authority.

All **47 base source records, two manual supplements, 90 employer fallback records, 288 employer boards and 19 skill identities** remain intact. Shared profile/CV JSON templates, runtime code, installer, upstream snapshots and tests are preserved. The existing generator synchronizes public canonical references and all three provider skill copies without changing skill identities or portable workspace metadata. No new collector, source, dependency or personal installation is introduced. New guidance is English and candidate-neutral; shared examples contain no candidate facts or actual CV. Reading or publishing a prompt does not invoke it.

Existing licenses and notices remain intact; project-owned licensing stays AGPL-3.0-only. The [third-party notices](../THIRD_PARTY_NOTICES.md) retain their real upstream licenses, software/dataset distinctions and the earlier Job Hunt Kit sharing-statement limitation. Conditional upstream network and form-operation findings remain attributed historical static observations, not current traffic, deployed-configuration or security-audit claims.

See [validation](VALIDATION.md) for the checks actually performed and their limits. Package regeneration, static inspection and clean export verification support this documentation-only update; no product tests, live forms, searches, source/API probes or personal installations are performed. Publication uses the reviewed current public ancestry without private Git history.
