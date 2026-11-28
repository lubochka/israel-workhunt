# AGPL-3 release preparation

Project-owned content uses **AGPL-3.0-only**, with separate upstream notices. This legacy directory name is not a GPL declaration.

## Current public integration

The 2026-11-28 update adapts three reusable Workhunt changes onto public `israel-workhunt` base [`23f6961b32b4aab943fe0e9c74989a5860153e67`](https://github.com/lubochka/israel-workhunt/commit/23f6961b32b4aab943fe0e9c74989a5860153e67): [AIHawk sources and application evidence](https://github.com/lubochka/workhunt/commit/17ed15462c5df14a2d457ec55a959b109cf420dd), [its main-prompt follow-up](https://github.com/lubochka/workhunt/commit/3ba7f2dfc2028e036710f3dac27ba35f442b993f), and [JobSpy references and supplied-result review](https://github.com/lubochka/workhunt/commit/e8d14aa9baa9d242670672bf50973854514c9abf). The already published Angular, Jobsworm, Career Ops, AI Job Search and first prompt-alignment integrations are preserved. Private source history and candidate configuration are not release inputs.

The [AIHawk guide](../sources/AIHAWK_REFERENCE.md) adds six manual discovery families and a metadata-only inventory of 37 upstream pipeline entries, with aliases, overlap, rights and selection limits. The [JobSpy guide](../sources/JOBSPY_REFERENCE.md) formalizes LinkedIn, Indeed and Glassdoor manual channels plus deferred Bayt. The catalog has **47 base identities plus two unchanged manual supplements, 49 reference identities**. All 37 previous base records, 90 employer fallback records and the 288-board registry retain their evidence. A source identity is not a checked source or verified opportunity. Freehire and Bayt retain disabled manual routes; no source is enabled in an empty profile.

The five release requirements remain the scope:

| Requirement | Public contract |
| --- | --- |
| No secret tokens, connection strings, actual CVs or private derivatives | Keep populated profiles, CV references, history, observations, answers and drafts under ignored `.workhunt/` or outside the repository. Provenance-backed public board identifiers are distinct from secret credentials. Inspect the prepared inventory and clean export. |
| English comments and docstrings | Keep project commentary in English; import no upstream scraper or applicant code. |
| English skills, guidance and documentation | Adapt focused and runtime guidance in English; regenerate provider copies from the public canonical files. |
| Generic candidate names, technologies and experience | Keep shared templates empty and unconfigured. Private evidence and explicit preferences supply candidate criteria. Actual provider markets, source names and required author credits remain accurate. |
| Fill templates from the user's actual CV | Preserve [workhunt-configure-profile](../skills/workhunt-configure-profile/SKILL.md), its evidence-mapping rules and helpers, the [CV setup guide](../docs/CV_PROFILE_SETUP.md), and the complete [setup prompt](../israel-workhunt-cv-setup-prompt.txt). Setup reads a supplied or explicitly selected CV and fills private copies; its initialization helper does not parse a CV itself. |

The complete [manual-search prompt](../workhunt_prompt.md) connects the new source references, supplied-result limitations, raw date meanings, ATS/tenant identity and answer provenance to the existing ten-phase workflow. It retains configured criteria, fixed saved windows, exact 75% fit, independent eligibility/route/history gates and unsent drafts. Its exact reviewed bytes remain bound to the root-path/marker/digest export safeguard. Reading or publishing either prompt does not invoke it.

The existing 19 skill identities and all runtime/profile behavior remain intact. New references and a blank answer worksheet provide manual review guidance without a collector, dependency, executable adapter, database schema, automatic import or application transport. Existing inventory assertions are aligned with 49 effective sources; product tests and live job-source probes are not part of this documentation/catalog transfer. Repository package generation and export checks do not execute product workflows or install personal skills.

The retained AIHawk MIT license and NOTICE and JobSpy MIT license remain verbatim. Project AGPL-3.0-only licensing does not replace them or license every original employer posting. Existing MIT, CC0-1.0, ODbL-1.0 and Unlicense notices, earlier origin credits, and the recorded Job Hunt Kit sharing-statement limitation remain in [third-party notices](../THIRD_PARTY_NOTICES.md).

See [validation](VALIDATION.md) for the checks actually performed and their limits. Earlier test results remain historical. Publication uses the existing public ancestry after review of the prepared changes; no private Git ancestry is imported.
