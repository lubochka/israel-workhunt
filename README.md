# Workhunt

Workhunt provides evidence-based job and paid-project research skills, an optional public-listing collector, and private local review records. Discovery is not an application or a verified match.

Project-owned code and documentation are **AGPL-3.0-only**. See [LICENSE](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md). The original supplied Job Hunt Kit's sharing statement is not explicit AGPL relicensing permission; that provenance limitation remains documented before public distribution.

## Special thanks

Thank you to the people who shared resources that helped make this project possible:

- **[Itai Ahiraz](https://www.linkedin.com/in/itai-ahiraz/)** — for creating and sharing **[israel-job-search](https://github.com/ahiraz/israel-job-search)**. Workhunt includes its pinned directory of **288 employer boards** and uses its combined employer-board and Techmap search design as a reference for registry imports, SmartRecruiters and conditional Recruitee support, optional discovery across **19 Techmap categories**, and merging results with source provenance. See [detailed attribution](THIRD_PARTY_NOTICES.md#itai-ahiraz-and-israel-job-search).
- **[Shahar Bar](https://www.linkedin.com/in/bshahar/)** — for creating and sharing the **Job Hunt Kit** for Claude Code, a foundation for Workhunt's local job-search workflow. Workhunt's collector is adapted from his kit, which also provided a workflow for setting up a profile, reviewing matches against a CV, retaining scan history, and displaying results locally. See [detailed attribution](THIRD_PARTY_NOTICES.md#shahar-bar-and-the-job-hunt-kit).

## Private setup

Use [workhunt-configure-profile](skills/workhunt-configure-profile/SKILL.md) with a CV you supply or explicitly select. It maps supported facts and explicit preferences into `.workhunt/profile.json`, keeps provenance/conflicts in `.workhunt/profile-evidence.json`, prepares a private summary, and records the explicitly selected CV in a private version manifest with its measured hash. Unknown role/language mappings remain unresolved; a matching hash does not establish content review. Shared [templates](templates/profile.template.json) stay empty. No default identity, stack, geography, degree, skill tenure or enabled source is supplied.

The CV should stay outside this repository. `.workhunt/` is ignored and contains all populated profiles, histories, runs, drafts, selected CV references and generated pages. Ignore rules are not permission to publish that directory. Do not import private Git history into a public repository.

Read the [configurable manual fit policy](docs/FIT_POLICY.md) for user-confirmed any-capability alignment, small secondary deductions and separately evidenced blockers. Shared policy fields are empty; actual settings and identity-bound reassessments stay private. The CV setup skill records supported confirmations without choosing preferences from a CV. This manual policy does not change the legacy automated qualifier, renderer or collector.

### Configure from your CV in Codex

Use the complete [CV setup prompt](israel-workhunt-cv-setup-prompt.txt) to adapt this checkout to your own supported experience and confirmed preferences. Open a Codex chat in the checkout, paste the whole prompt, and attach your CV or explicitly select its local path. [The setup guide](docs/CV_PROFILE_SETUP.md) explains first setup, safe updates, private outputs and readiness checks. Reading, copying or publishing the prompt does not invoke it; setup does not authorize a search or rewrite the original CV.

## Local use

Python 3.11 or newer is supported. `requirements.txt` supplies IANA time zones on systems lacking a time-zone database. Dependency installation is a separate user action.

```console
python skills/workhunt-configure-profile/scripts/configure_profile.py . --initialize
python skills/workhunt-search/scripts/scan.py . --fixtures /path/to/synthetic-listings.json
python skills/workhunt-search/scripts/render.py . --fixture
```

Initialization creates empty private copies; it does not authorize or enable scanning. Complete evidence and explicit search settings first. A valid profile needs configured role/title/capability patterns, country identifiers, location pattern, time zone, language and capability keys. Empty or match-all patterns are rejected before network access. `--network` is an explicit opt-in for an authorized public search; fixture mode is offline. Source discovery is disabled until explicitly selected.

Review exact listings using [the playbook](JOB_SEARCH_PLAYBOOK.md). Employment and employee-style contracts retain application-route and country/work-path checks. For an identified paid client project, no stated conflicting geographic restriction means show it and pass geography on the available evidence. No complete brief, affirmative base-country/worldwide permission or proof of absence is needed for that screen. Disclose ambiguous wording while showing the candidate. Full requirements, fit, dates, identity and history remain separate qualification checks; visibility is not a qualified count. Project search does not inspect proposal forms, and unknown access, credits or message fields cannot suppress an otherwise qualified card or local draft.

The collector never applies. Its qualifier, renderer and packet helpers retain the older project route and positive country/work-path gates; this guidance update does not change that code. Do not use an incompatible helper to veto the corrected manual assessment or fabricate flags to make it pass. Keep factual manual evidence and the helper limitation in existing private notes. Source failures never prove closure.

```console
python -B -m unittest discover -s skills/workhunt-search/tests -v
python tools/refresh_workhunt_references.py --check
python tools/install_workhunt_skills.py --home /explicit/sandbox/home
python tools/install_workhunt_skills.py --home /explicit/sandbox/home --check
```

The installer uses an explicit destination or this checkout and refuses unowned or locally modified conflicts. It installs fifteen focused skills plus four runtime skills and shared empty references into supported provider roots. It never chooses the current user's home implicitly. See [source and placement map](docs/skills/SOURCE_AND_PLACEMENT_MAP.md).

Shared templates resolve independently of profile existence. Installed packages use an explicit shared path, current checkout, or private local binding; distributed descriptors contain no machine paths. The [runtime contract](docs/WORKHUNT_RUNTIME.md) documents private packet preparation, outcome reports and canonical history. The [source maintenance guide](sources/EMPLOYER_SOURCES.md) describes the pinned 288-board public seed, separate from the 49 effective discovery sources (47 base entries plus two manual supplements). The [Jobsworm integration](sources/JOBSWORM_REFERENCE.md) adds Workable public board and Drushim-Avodot as unverified source references, sixteen historical portfolio directories and practical search guidance. All sources remain disabled in the empty profile.

## Release preparation

[Validation](PrepareToGPL/VALIDATION.md) records actual checks and limitations. `tools/export_release.py DESTINATION` exports a reviewed tracked inventory to a new directory without `.git` or ignored/private files; it refuses an existing destination. Publication, push, account connection, applications and outreach are separate actions.

Use the complete [manual-search prompt](workhunt_prompt.md) when explicitly invoking a new search or completing an interrupted run. It retains the ten-stage workflow, source coverage, verification, recovery and chat delivery. The [tracking contract](docs/skills/JOB_TRACKING.md) preserves recovered windows, bounds execution, accounts for all requested candidate rows and separates explicitly requested review drafts from qualified recommendations. Fill the accompanying [search request template](templates/search-request.template.md) privately with current criteria and bounds; it supplies parameters rather than replacing the full workflow. Reviewing or attaching either document grants no execution authority. The public prompt contains no candidate defaults or personal suppression list; actual profile/history and completed requests stay private.

[Supplied-alert intake](docs/skills/workhunt-import-job-alerts/SKILL.md) organizes pasted or supplied alerts without mailbox access or automatic verification. [Skill-gap planning](docs/skills/workhunt-plan-skill-gaps/SKILL.md) uses cited requirements to propose learning or stronger evidence without changing CVs or claiming acquired skills. Both keep completed outputs private. [Career Ops](sources/CAREER_OPS_REFERENCE.md) contributes seven documentation-only source candidates and these workflow ideas, with its pinned MIT notice preserved; no executable code, employer dataset or new collector is imported.

The [AI Job Search and community-portal follow-up](sources/CAREER_REPOSITORY_ADAPTATION.md) adds Freehire and conditional SOLID.Jobs, retains dated source-page observations for four Career Ops entries, and connects evidence-backed application answers with explicitly requested interview preparation and existing gap planning. The 19 skill identities and public profile setup remain intact. No source-page observation establishes a current vacancy, candidate eligibility or an open application form.

[AIHawk](sources/AIHAWK_REFERENCE.md) adds six manual discovery families and a 37-entry provenance inventory with overlaps and deferred sources kept explicit. [JobSpy](sources/JOBSPY_REFERENCE.md) adds LinkedIn, Indeed, Glassdoor and deferred Bayt channel references, plus guidance for reviewing supplied scraped results. These are source and evidence references: no upstream scraper, dependency, collector or application automation is installed. The complete [manual-search prompt](workhunt_prompt.md) connects raw date meanings, exact ATS identity, supplied-result limitations and [answer provenance](skills/workhunt-apply/references/answer-provenance.md) to the existing qualification and private-record rules.

[FormFilla review methods](sources/FORMFILLA_REFERENCE.md) extend local application-answer preparation with observed field meaning, repeated-record identity, exact option wording, date precision, disclosure and attachment checks. The [form-field review guide](skills/workhunt-apply/references/form-field-review.md) uses the existing private answer worksheet and record contracts. It adds no source, skill identity, extension, automatic form entry or candidate default; original form wording stays separate from interpretation, and preparation stays separate from an authorized external action.
