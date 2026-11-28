# AGPL-3 release preparation

Project-owned content uses **AGPL-3.0-only**, with separate upstream notices. This legacy directory name is not a GPL declaration.

## Current public integration

The 2026-11-28 update adapts [FormFilla form-answer preparation](https://github.com/lubochka/workhunt/commit/91057218015767a5b2b8d3a6605b0ff32dbf5309) and the [expanded JobSpy supplied-result prompt](https://github.com/lubochka/workhunt/commit/1ae8caa6d714436c1fd7272391b4e18aee7c574a) onto public base [`523420abfddea627405aca0c97a61023ef7dfbb7`](https://github.com/lubochka/israel-workhunt/commit/523420abfddea627405aca0c97a61023ef7dfbb7). The earlier Angular, Jobsworm, Career Ops, AI Job Search, AIHawk and initial JobSpy integrations remain intact. Source changes after the listed prompt commit, including private search progress, are outside this transfer.

[FormFilla](../sources/FORMFILLA_REFERENCE.md) contributes method provenance and local form-answer review within the existing application skill. The existing blank answer worksheet gains observed field ownership, repeated-record identity, options, date precision, disclosure/commitment and attachment checks. No extension, upstream executable code, profile/default answer, automatic form entry, runtime schema or new source is introduced. All **47 base source records, two manual supplements, 90 employer fallback records, 288 employer boards and 19 skill identities** are preserved.

The five release requirements remain the scope:

| Requirement | Public contract |
| --- | --- |
| No secret tokens, connection strings, actual CVs or private derivatives | Keep populated profiles, CV references, history, observations, answers and drafts under ignored `.workhunt/` or outside the repository. Provenance-backed public board identifiers are distinct from secret credentials. Inspect the prepared inventory and clean export. |
| English comments and docstrings | Keep project commentary in English; import no upstream scraper or applicant code. |
| English skills, guidance and documentation | Adapt focused and runtime guidance in English; regenerate provider copies from the public canonical files. |
| Generic candidate names, technologies and experience | Keep shared templates empty and unconfigured. Private evidence and explicit preferences supply candidate criteria. Actual provider markets, source names and required author credits remain accurate. |
| Fill templates from the user's actual CV | Preserve [workhunt-configure-profile](../skills/workhunt-configure-profile/SKILL.md), its evidence-mapping rules and helpers, the [CV setup guide](../docs/CV_PROFILE_SETUP.md), and the complete [setup prompt](../israel-workhunt-cv-setup-prompt.txt). Setup reads a supplied or explicitly selected CV and fills private copies; its initialization helper does not parse a CV itself. |

The complete [manual-search prompt](../workhunt_prompt.md) now makes supplied-result preview and persistence boundaries explicit, retains requested/effective provider scope and missing diagnostics, and expands source-specific date, pay and redirect interpretation. A review alone starts no acquisition or canonical write. Within an already authorized search, non-preview supplied results can receive ordinary checks and authorized evidence recording; preview-only input stays unpersisted. All configured criteria, saved windows, exact 75% fit, independent gates and submission boundaries remain. The exact reviewed public prompt remains bound to the root-path/marker/digest export safeguard.

The existing CV setup workflow, templates, runtime, installer and tests remain unchanged. New guidance is English and candidate-neutral; original form labels belong in private evidence in their observed language, with interpretation kept separately. Shared examples contain no candidate facts or actual CV. Reading or publishing either prompt does not invoke it, install tools or operate a form.

The exact FormFilla MIT notice is retained at its pinned revision, with Ahmad Hassan (B-Ted) attribution. Existing licenses and notices remain intact; project-owned licensing stays AGPL-3.0-only. The [third-party notices](../THIRD_PARTY_NOTICES.md) preserve software/dataset distinctions and the earlier Job Hunt Kit sharing-statement limitation. Conditional upstream network and form-operation findings are attributed historical static observations, not current traffic, deployed-configuration or security-audit claims.

See [validation](VALIDATION.md) for the checks actually performed and their limits. Package regeneration, static inspection and clean export verification support this documentation-only update; no product tests, live forms, searches, source/API probes or personal installations are performed. Publication uses the reviewed current public ancestry without private Git history.
