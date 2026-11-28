# AGPL-3 release preparation

Project-owned content uses **AGPL-3.0-only**, with separate upstream notices. This legacy directory name is not a GPL declaration.

## Current public integration

The requested source commits are `c1cab1e941362dcdd621e1cd85b56f040fde68e4` (AI Job Search guidance and source follow-ups) and `11c1f7d7c880546376551b56d4a083fd4a79b203` (the main search prompt). During preparation, the Career Ops prerequisite was published as public `91f77583d14d0d1f1559bf0875b13717271379e8`, followed by the AI Job Search transfer as `803cf4d23ab3199eb8660bb88aefc357bf2739ce`. The current release builds on that latest public base and preserves both completed transfers.

The remaining transfer updates the complete [manual-search prompt](../workhunt_prompt.md), binds its reviewed hash to the existing strict exporter, and generalizes three inherited Proxify/Toptal/Braintrust source-limitation sentences and their applicable guide copies. The prompt connects current source inventory, role/language CV routing, supplied-alert intake, evidence-backed application answers and explicitly requested interview or skill-gap work. Candidate roles, capabilities, country, language, requested counts and source windows stay configurable; private fixed settings and CV facts are not copied. Reading or publishing the prompt is not invocation.

The [Career Ops reference](../sources/CAREER_OPS_REFERENCE.md) and [AI Job Search / Community Portals mapping](../sources/CAREER_REPOSITORY_ADAPTATION.md) describe the preserved source integrations. The current catalog contains 37 base identities plus two manual supplements, 39 total; Freehire remains deferred with disabled routes. The nineteen public skills include CV setup, supplied-alert intake and gap planning. All 288 employer boards, 90 recovery records, existing runtime code, blank templates and retained third-party notices remain intact. Source observations are historical evidence, not new live verification.

The five release requirements remain the scope:

| Requirement | Public contract |
| --- | --- |
| No secret tokens, connection strings, CVs or private derivatives | Inspect the candidate and clean export; populated profiles, CV references, history, observations and drafts stay under ignored `.workhunt/` or outside the repository. Public board identifiers with pinned provenance are distinct from secret credentials. |
| English comments and docstrings | Retain English project commentary; no upstream collector code is imported. |
| English skills, guidance and documentation | Adapt reusable guidance in English and regenerate provider copies from those authorities. |
| Generic candidate names, technologies and experience | Keep shared templates empty and unconfigured. The selected private profile supplies candidate facts and explicit preferences. Source names and required author credits remain accurate. |
| Fill templates from the user's actual CV | Preserve [workhunt-configure-profile](../skills/workhunt-configure-profile/SKILL.md), its evidence-mapping rules and helpers, and the [CV setup guide](../docs/CV_PROFILE_SETUP.md). Setup reads the actual supplied or explicitly selected CV and writes private copies; its helper does not parse a CV by itself. |

The existing [CV setup prompt](../israel-workhunt-cv-setup-prompt.txt), empty templates, CV configuration helper, application runtime scripts and packaging safeguards remain unchanged. Only the accepted root-prompt digest changes in the exporter; its marker, exact path and privacy checks remain. Existing public inventory assertions are retained without running product tests. Reading or publishing either prompt does not invoke it. No actual CV, private profile, application history or source-health state is needed for this integration.

See [validation](VALIDATION.md) for checks performed on this candidate, the clean export and the limits of static verification. Earlier test results remain historical; this documentation/catalog transfer does not repeat product tests, live source probes, searches or application actions. Source access and application availability remain unverified.

Project-owned licensing remains separate from the retained Career Ops, AI Job Search and Community Portals MIT notices, Jobsworm's MIT notice, the Ahiraz snapshot's MIT notice, the Angular directory's CC0-1.0 notice, Techmap ODbL-1.0 attribution and TheRemoteFreelancer's Unlicense. Existing credits and the unresolved scope of the Job Hunt Kit sharing statement remain in [third-party notices](../THIRD_PARTY_NOTICES.md). Public publication uses the existing public history only, after review of the prepared changes.
