# Reusable Workhunt manual-search prompt

<!-- Workhunt public prompt: unfilled candidate-configured workflow; completed requests stay private. -->

Execute this workflow only when the user explicitly invokes it as a new manual search. Attaching, copying, publishing, reviewing or repairing this document is not invocation and authorizes no search, new run or canonical-record changes. The instructions below apply only after that explicit invocation.

This is the complete public workflow. The [private search-request template](templates/search-request.template.md) supplies invocation parameters; it does not replace these phases. Resolve the current request and explicit private configuration into one complete run brief. Unknown facts remain unknown. This document supplies no candidate identity, country, technology stack, duration, requested minimum, result cap or permission to act externally. Store completed requests and all evidence under the selected workspace's ignored `.workhunt/` directory.

After invocation, carry out the authorized research and deliver the evidence-supported set of distinct, newly recommendable employment, contract and paid-client opportunities in the requested lanes. A plan alone is not delivery. Use only currently authorized public search/page tools and an isolated hidden/headless browser. This manual workflow does not authorize tests, collectors or platform API integrations, tool installation, product/skill changes, applications, bids, contact, CV uploads, account connections, access purchases, mailboxes, subscriptions or schedules. Ordinary local JSON parsing and evidence-record readback remain allowed. Do not interrupt the user with questions; continue independent work and report material blockers at the end. A later direct bounded instruction is a separate authorization, not a permission inferred from this prompt.

## 1. Read the project and preserve current criteria

Resolve the actual shared Workhunt checkout and selected private working directory from explicit workspace information and the documented resolution rules. Read [AGENTS.md](AGENTS.md), [shared context](docs/skills/WORKHUNT_CONTEXT.md), [tracking](docs/skills/JOB_TRACKING.md), `.workhunt/profile.json` and `.workhunt/profile-evidence.json`. Follow the private profile's `cv_manifest` pointer to the current language/role versions. Read the actual selected CV content and relevant direct user confirmations; a filename or matching hash does not prove that a CV was read. Missing or unconfigured settings block dependent research; do not invent defaults or modify the profile during a search.

Read `.workhunt/data/applied_jobs.json` and `.workhunt/data/jobs.json` before discovery. Inspect recent `search_runs` and relevant private research records for attempted sources, unresolved promising leads and recurring blockers. Historical records supply leads and history, not current verification.

Use the focused skills `workhunt-plan-search`, `workhunt-find-job-leads`, `workhunt-find-freelance-projects`, `workhunt-assess-job-fit`, `workhunt-check-job-freshness`, `workhunt-verify-application-route`, `workhunt-reconcile-job-history` and `workhunt-report-new-matches`. Read their canonical guidance and necessary references, the [placement map](docs/skills/SOURCE_AND_PLACEMENT_MAP.md) and relevant [playbook](JOB_SEARCH_PLAYBOOK.md) sections. The current direct request and current project contracts take precedence over stale packaged wording. Do not install or rewrite skills during this research.

Use [workhunt-search](skills/workhunt-search/SKILL.md) for orchestration, [workhunt-cv](skills/workhunt-cv/SKILL.md) for supported role/language selection, and [workhunt-apply](skills/workhunt-apply/SKILL.md) for local unsent drafts within the invoked scope. Selection and drafting do not authorize CV rewriting, uploading or sending. The package map describes available workflows, not tasks that must all be invoked; local helper use remains subject to the actual authorization and the exact-run requirement in section 2.

Read [manual discovery](sources/MANUAL_DISCOVERY.md), the [Angular employer directory](sources/ANGULAR_COMPANIES_ISRAEL.md), [Jobsworm](sources/JOBSWORM_REFERENCE.md), [Career Ops](sources/CAREER_OPS_REFERENCE.md), [career-repository adaptation](sources/CAREER_REPOSITORY_ADAPTATION.md), [AIHawk](sources/AIHAWK_REFERENCE.md), [JobSpy](sources/JOBSPY_REFERENCE.md) and the current registries before allocating source lanes. Preserve each origin's revision, attribution and evidence limits; Career Ops, AI Job Search, Community Portals, AIHawk and JobSpy are separate origins. Read the [AIHawk pipeline inventory](sources/upstream/aihawk/source-inventory.json) for its 37 entries and dispositions; overlaps, mirrors and deferred references are not additional independent boards. Software licenses do not establish rights over every original employer posting or dataset row. Historical counts or upstream/default freshness policies do not override the current JSON inventory or this run's resolved brief. Do not copy upstream code, datasets or seeds, refresh registries, alter source health or change employer overrides during a search.

For requested review of supplied JobSpy rows or comparable exports, use the existing lead-discovery skill and [result-review guidance](docs/skills/workhunt-find-job-leads/references/scraped-result-review.md). Review alone acquires no further data, starts no search and writes no canonical records. During an explicitly invoked search, supplied results without a preview-only restriction may proceed through the authorized exact-page, full-listing, fit, freshness, configured country/work-path, route and history checks and canonical evidence recording without another approval. Preview-only input stays unpersisted; reconcile its actual chat presentation before a later authorized import claims newness. Supplied employment results do not replace the separately requested paid-client-project search.

Retain input/file provenance, JobSpy version and Python/CLI/MCP interface if supplied, source/site, raw source ID, listing/direct URLs, query, requested versus effective country/location, hours and other filters, limit/offset, description mode and supplied diagnostics. The pinned version's Python and CLI/MCP defaults differ; neither establishes the actual provider set or Workhunt scope. Missing provenance stays unknown. Preserve warnings/errors/logs separately: ordinary CSV/JSON/JSONL row exports may lose them, and some per-row errors appear only in logs. MCP previews cap at 25 rows per site and omit descriptions/other fields, so a preview does not establish the full result set. Empty attributes/logs, an empty export or exit status 0 does not prove success, zero jobs or exhaustion. Record partial scopes and remaining pagination/details; source-prefixed IDs still require cross-board employer/requisition reconciliation.

Preserve original pay amount/range, currency, period and employer-stated versus estimated/inferred origin, including any annualization assumptions. In the pinned Indeed provider, `salary_source=direct_data` can still contain a board estimate. That label is not employer-confirmed pay. Do not annualize a client-project budget, infer a candidate pay preference or turn contract/temporary flags into a buyer brief. Missing descriptions can reflect omitted or failed detail fetching, not absence of requirements; scoring still needs the full description. JobSpy itself and regional reference-only providers add no selected source.

Use [workhunt-import-job-alerts](docs/skills/workhunt-import-job-alerts/SKILL.md) for supplied pasted or `.eml`/`.txt` alerts. Extract exact IDs, normalize genuine LinkedIn `/comm/jobs/view/{id}` to `/jobs/view/{id}`, and retain sanitized aliases and local input provenance. Remove recipient/tracking/token parameters while preserving required opportunity identity. Receipt, email-header and ingestion times do not establish publication or refresh. Preview-only input stays unpersisted with JSON unchanged; a later authorized import must reconcile its actual chat presentation. During an explicitly invoked search, supplied alerts without a preview-only restriction may proceed to the normal full-listing, freshness, eligibility, route and history checks under the existing search authorization. Intake alone neither starts a search nor connects an inbox or proves qualification.

Use [workhunt-plan-skill-gaps](docs/skills/workhunt-plan-skill-gaps/SKILL.md) only when gap planning is explicitly requested. It is optional and outside ordinary search completion; it must not delay the cards or rewrite CV/profile/history. Count canonical unique opportunities, distinguish missing capability from incomplete proof and eligibility constraints, and never treat proposed learning as acquired experience.

Read [evidence and answer review](skills/workhunt-apply/references/evidence-and-answer-review.md) and [answer provenance](skills/workhunt-apply/references/answer-provenance.md) for local fit/draft claims, answer origin/time and uncertain outcomes. The empty [answer-evidence worksheet](skills/workhunt-apply/assets/answer-evidence.md) is an optional private working aid, not a populated answer or new canonical schema. When an authorized local draft maps actual observed form fields, use [form-field review](skills/workhunt-apply/references/form-field-review.md) for exact wording/ownership, repeated-record identity, options, date precision, disclosure/commitment evidence and attachment purpose. These methods derive from the [FormFilla reference](sources/FORMFILLA_REFERENCE.md); they grant no extension operation, field entry, wizard advancement, upload or sending authority. Use [interview and skill-gap guidance](skills/workhunt-cv/references/interview-and-skill-gaps.md) only for explicitly requested preparation or practice. Such preparation distinguishes evidenced submitted versions from current selected or draft CVs and answers; it does not launch another gap analysis, training, follow-up or tracker.

## 2. Create a new manual run with the resolved fixed windows

Resolve the invocation's duration or source-specific durations, time zone, requested minimum, optional cap, tracks, capabilities, source selection and allowed methods from the current explicit request and confirmed private settings. A one-run override changes this run only. Do not reinterpret an attached example as an override or rewrite persistent preferences, collector/notification settings or historical snapshots.

Apply the resolved source windows consistently to employer directories, manual supplements, Career Ops and Community Portals candidates, AIHawk/JobSpy references, and supplied alert or scraped-result leads that are legitimately assessed. A duration override does not activate a deferred source or disabled route. Catalog defaults and upstream calendar-day or undated-offer policies do not replace the saved run bounds or establish freshness.

Capture one anchor **T** when the authorized search begins. For each applicable source group, calculate **S(group) = T minus its resolved elapsed-hour duration through UTC**; express the bounds in the configured IANA time zone as aware ISO timestamps. Keep each **[S(group), T]** fixed for the entire run, including clock changes. Calendar dates and fixed UTC offsets do not substitute for elapsed time.

Create a unique search-run ID and save a modern `search_brief` containing:

- `run_type: manual` and `execution_context: manual`.
- Actual `window_start`, `window_end` and `timezone`, with the resolved base window and anchor.
- The actual `requested_minimum` and `result_cap`; null means no cap only when that is the resolved instruction, not an invented target.
- Explicit `source_windows.other`, `source_windows.employer_registry` and `source_windows.techmap` with their resolved hours and bounds. If an explicit all-source override applies, record that same interval consistently in every group; otherwise preserve the resolved group distinctions.
- Requested tracks, supported capability criteria and source selection.
- Actual authorized methods/actions and attributed current policy provenance, without copying permission from historical notes.

Use computed timestamps, never literal placeholders. Do not carry a contradictory old fallback into a new snapshot or reuse an old run as this new invocation. Retain truthful source membership even when all groups share one window. Exact opportunity ID and listing URL must pair on one identity or evidenced alias for any source-specific exception; unsupported membership uses this run's recorded `other` window.

Read [runtime commands](docs/WORKHUNT_RUNTIME.md) and the [runtime schema](skills/workhunt-search/references/runtime.md) as documentation. Build the source inventory by reading JSON; CLI examples do not authorize automatic resolver or scanner execution. A scalar freshness preference does not replace explicit saved bounds. Collector, notification, assessment and fixture behavior remains 24 elapsed hours; do not invent widening flags, relabel a collector as manual or repair it during this search. Public research must cover the resolved manual interval. Scanner snapshots and zero-qualified counts are discovery evidence, not final results. If an authorized local renderer or packet helper is used, explicitly select this new run through its real selector. Bind each new assessment and unsent draft to this run. Keep saved run-ID/copied-brief context, provenance and original windows intact. Ordinary JSON parsing/readback is allowed; tests and collectors remain outside this search.

## 3. Maximize suitable opportunities without weakening qualification

Select the CV from the private manifest by the actual primary role or client deliverable and the application requirements. Use only configured role/language mappings and inspect the selected content. A platform name never selects a CV or expands eligibility. Keep the exact path, version, measured hash, review status and source evidence in the private canonical record; a missing or changed file remains explicit.

Use an adjacent-role or language fallback only when explicitly selected or accepted in the current request/private configuration; record its reason and any `adaptation_needed`. Missing or ambiguous role/language mappings remain unresolved; do not create a mapping during a search. Missing a dedicated variant or unresolved adaptation blocks attachment readiness, not an otherwise evidenced opportunity or truthful unsent introduction. Facts from another language version may inform a draft only with their source retained. Preserve originals; this search does not rewrite a CV. Show selected variant, language, role/deliverable focus and adaptation/attachment limitations in the card without exposing private paths. Use relevant sourced experiences and the actual role's needs, with no invented experience, automatic role substitution, attachment claim or universal character cap.

Keep advertisement language, application language and required working language separate. An ad's language alone neither proves nor rules out eligibility. Assess the actual required language and level against supported candidate facts; naming a language in a CV does not establish fluency or a proficiency level. Unsupported mandatory proficiency remains a zero-point gap, with material eligibility uncertainty assessed independently.

Pursue the resolved requested minimum across the selected engagement types. A minimum is a target, not a guarantee or an automatic stopping rule. Respect an explicit cap; otherwise continue accessible planned coverage without inventing one. When jobs and projects are both requested, research both throughout the run; extra jobs do not substitute for an unsearched project lane, and no quota per category is implied.

Snapshot the explicitly confirmed employment `required_stack` and separate `project_stack_policy` in each new authorized brief. Reusing a saved brief preserves its exact project policy or absence; current country/work-path checks remain independent.

Use only the profile/request's chosen role families, seniority, capabilities, accepted alternatives and engagement types. Search development, hands-on leadership, analysis or other families separately when selected. Concrete paid work may involve implementation, modernization, integration, performance, review or temporary leadership when supported and requested. Determine type from the actual brief, not the platform name. Label a genuinely accepted alternative; adjacent stacks, delivery-only work or other tracks require explicit inclusion. Broad discovery patterns do not change qualification criteria.

Read every introduction, requirements, preferred and additional section, including conditions missing from list summaries. Preserve mandatory versus preferred wording and accepted alternatives. A list row, truncated feed or missing detail section does not establish full fit. After reading the complete description, apply the exact fit rule:

- Extract distinct mandatory skill/experience criteria before scoring. Count each once. A skill plus its required duration is one criterion; explicitly accepted alternatives form one criterion.
- Exclude preferences, repeated wording, incidental mentions and general duties from the denominator. Do not omit difficult requirements or split easy ones to inflate the score.
- Supported requirement earns 1; unmet or unverified requirement earns 0 and stays in the denominator. Record evidence or a gap for every criterion.
- Accept exactly 75% with `4*M >= 3*N` before rounding. Show M/N, percentage and gaps. An ordinary gap is not an independent veto when the threshold is met. An incomplete description or no assessable requirements leaves the score unverified.
- A mandatory degree requires a supported qualifying degree or an explicitly accepted alternative that the candidate meets under the current degree policy. Studies alone do not prove completion.
- Apply only explicitly configured, evidence-backed limited-experience constraints. A duration above a supported limit may exclude unless a stated accepted alternative is met; unspecified duration or a preference does not automatically trigger that veto. CV omission does not establish limited experience.

Record evidence quality separately from the requirement outcome: `supported` means the conclusion traces to relevant current evidence; `partial` means decision-relevant support is incomplete; `unknown` means evidence is missing, contradictory or stale. A supported conclusion can establish that a requirement is unmet or an exclusion applies. Only evidence satisfying the complete criterion earns 1; unmet, partial or unknown fulfillment earns 0. These labels add no points and are neither upstream weighted/A-F scores, AIHawk model 1–5 scores, source ghost/quality scores nor hiring probabilities.

Use only actual sourced confirmations for version-specific experience. A general capability confirmation does not prove years on an individual release or unrelated tools. Never invent degree completion, proficiency, tools, rates, availability, dates or titles.

Verify role/capabilities, current geography/work path, freshness, exact response route and newness independently. High fit cannot offset another failed gate. Read current private `work_location_policy` and current eligible countries separately from saved freshness. Retain exact `work_eligibility` evidence: paired opportunity ID/listing URL, actual ad or verified linked form, aware observation time, nonblank evidence, full-ad review, country/work-path scope, authorization basis and assessed constraints. Evidence for a different country or path cannot qualify.

Apply explicitly selected exclusion conditions to supported mandatory foreign visa, permit, right-to-work, residency, relocation or office-base requirements. Sponsorship does not remove a visa requirement. Unknown, ambiguous or contradictory conditions stay outside recommendations. Publisher country, payouts, time-zone overlap and remote/freelance labels establish neither eligibility nor legal status. Supported optional alternatives remain separate. Absence of a condition in the full ad is limited evidence, not employer confirmation. Do not invent citizenship, permits, salary floors, commute limits, home-working days, clearance or relocation preferences.

## 4. Cover every relevant source set

Build a private coverage ledger by reading current registries and guides directly. Reconcile `sources/opportunity-sources.json` with `sources/manual-discovery.json`, applying documented `source_overrides` and source aliases. Retain lifecycle references as references, not automatically selected sources. Honor current selection and disabled-route states; an entry with no attempt stays `not_attempted` with its reason. Inventory, attempted/checked sources and unique opportunities are separate counts. Factual catalog/provider names do not make a geographic or technology route applicable to this candidate.

The public adaptation snapshot reviewed on 2026-11-28 contains:

| Inventory | Snapshot count | Meaning and authority |
| --- | ---: | --- |
| Base and supplemental manual sources | 47 + 2 = 49 | The two source JSON files; includes conditional/unverified candidates and deferred Freehire/Bayt, not 49 selected or checked sources. |
| ATS employer boards | 288 | `sources/employer-boards.json.boards`, subject to current private overrides. |
| Angular employer-directory records | 83 of 90 employer fallbacks | `manual-discovery.json.employer_fallbacks` with `origin.directory_id: angular_companies_israel`; seven other records are existing recovery routes. |
| Jobsworm portfolio directories | 16 | Employer-discovery references in its guide, not additional opportunity-source identities. |
| AIHawk upstream pipeline entries | 37, including six added source families | `sources/upstream/aihawk/source-inventory.json`; overlapping, conditional, deferred and out-of-scope references remain distinct from selected source counts. |
| Public skill packages | 19 | The placement map and package manifests; available workflows, not completed searches. |

Derive the actual inventory again when invoked; these groups overlap and cannot be summed into employers, checked sources, jobs or matches. Historical integration counts do not override current files. Record exact source/employer IDs, provenance, selected lane and scope before attempting a route.

### A. Employers, suppliers and local boards

Search relevant employer/supplier career pages and exact vacancies for the configured geography and role families. Include public recruiting posts as well as job-board listings where selected and authorized. Trace board/recruiter discoveries to the exact employer or supplier requisition where possible. A suppressed requisition does not suppress every role at its employer. Choose local-language and regional sources from explicit settings, not the origin of this project.

When selected and applicable, use the Jobsworm supplements: Workable public board (`workable_public_board`) is cross-employer discovery, distinct from one employer's Workable tenant; Drushim-Avodot (`drushimavodot`) is distinct from Drushim/Yad2. Both retain repository-reference evidence with current access and terms unverified. Workable's historical result caps and location ranking do not establish strict geography filters or complete coverage; inspect each full listing, deduplicate query unions and retain remaining scope. Keep Drushim-Avodot's source attribution and publication/expiry events separate. Documented API or partner routes authorize no API execution.

### B. Maintained employer boards and Techmap

Read shared `sources/employer-boards.json`, [employer maintenance](sources/EMPLOYER_SOURCES.md), private overrides/observed health and any explicitly selected supplemental directory. Before bulk-opening ATS landings, consult applicable documented `manual_routes` in `sources/manual-discovery.json`; use the recorded working URL/method first, subject to current evidence. Keep registry/tenant IDs and historical API health unchanged. Derive the actual inventory and enabled/applicable subset; do not turn the bundled 288-board snapshot or provider counts into a permanent coverage claim. Prioritize likely matches to configured capabilities, then continue remaining relevant boards through authorized public pages/search.

Include every configured Techmap category in planning, with separate discovery provenance. Inspect relevant titles even when a feed lacks full descriptions. An import, feed read or old health check does not verify a current vacancy. Preserve Itai Ahiraz/israel-job-search and Techmap attribution when using their data.

For a selected, applicable Angular employer-directory lane, read each row's stable ID, `origin`, `upstream_record`, `registry_relationships`, lifecycle/verification state and ordered `manual_routes`. Preserve directory provenance and original URLs. Historical directory membership does not prove current duties, a configured capability match, hiring or work-location eligibility.

Use only enabled URL/method pairs in documented order, respecting `selected_for_search:false` and `manual_routes[].enabled:false`. Keep wholly disabled/review-only rows unattempted with their recorded reason. A `needs_review` row with an enabled recovery route can be attempted on that route while uncertainty remains explicit. For `public_search`, treat the supplied query/target as discovery; do not claim the target page was opened. Preserve functional query parameters and section 4a's bounded recovery.

The directory revision of 2024-08-13 and import/review of 2026-11-28 are source events, never vacancy dates. Historical hiring/location marks remain historical. Verify current ownership, ATS, region and tenant from official navigation; company/domain similarity, acquisitions and old overlap annotations do not authorize guessed slugs or automatic identity merges. Reuse current-run coverage only for an evidenced same employer/board and query/page scope, linking both discovery origins without double-counting. Apply this run's resolved source window.

Use selected Jobsworm portfolio directories as employer-name/domain starting points, then trace actual official careers pages and board ownership. The historical 289 seed rows resolve to 283 identities already in the 288-board registry and add zero boards; do not copy or rerun the import. Preserve retired/moved history and private overrides. A directory or corporate page alone does not establish coverage of its jobs.

Retain the documented conditional Recruitee public-XML policy and token deadline; upstream anonymous-JSON assumptions do not grant access or authorize obtaining tokens. HiBob/Teamtailor support remains a future reference; an independently documented enabled employer-page route can still be inspected within scope. EchoJobs' upstream retirement and the closed Muse API/challenged alternative remain recorded limitations, not new active integrations. This workflow uses authorized public pages/search, not API/feed execution.

### C. Remote employment and contracts

Use applicable selected channels such as Himalayas, Remote OK, We Work Remotely, Jobicy, Remotive and identifiable Braintrust opportunities. Verify complete country, engagement and time-zone conditions. Remote/region labels, an ambiguous country abbreviation or platform payouts alone do not prove eligibility for this exact role from the configured location. Seek explicit supported terms without conflicting exclusions. Source API delay does not automatically describe website or original-employer delay.

Consider the seven Career Ops candidates through recorded public-page routes and relevant public searches only when selected and applicable:

| Candidate | Source ID | Evidence limit |
| --- | --- | --- |
| NoDesk | `nodesk` | The reviewed `/remote-jobs/` route still requires exact role, country and response checks; exclude ads, surveys and auto-apply promotions. |
| Jobspresso | `jobspresso` | Home/worldwide-category observations are bounded; daily additions and a removal policy do not date an exact job or settle country conditions. |
| Working Nomads | `working_nomads` | Use the reviewed `/jobs` route; verify geography and actual contract scope. Public and Premium inventories differ; no subscription follows. |
| Startup Jobs | `startup_jobs` | Upstream describes roughly 50 recent feed items without pagination; an unscoped feed does not establish complete window coverage. |
| 4 Day Week | `four_day_week` | Home/`/job-search` observations include flexible, compressed and reduced schedules. Verify actual days, hours and pay; Pro early access can limit public freshness. |
| a16z speedrun talent network | `a16z_speedrun` | Retain exact employer/requisition identity; portfolio membership or masked/Stealth names do not supply missing identity. |
| Arbeitnow | `arbeitnow` | EU/DACH-heavy inventory requires evidence for the configured country and work path; remote/EU labels alone are insufficient. |

`documented_endpoint_candidates` records upstream addresses, not verified endpoints, implemented collectors or execution permission. Preserve original evidence/provenance and `runtime_check` alongside later `follow_up_verification`, `follow_up_evidence` and `manual_route_reviews` for NoDesk, Jobspresso, Working Nomads and 4 Day Week. Those dated public-page observations lack exact timestamps and prove neither complete coverage nor an exact vacancy, eligibility or available form. Obtain current-run evidence; the other three candidates were not rechecked in that follow-up. The recorded unintended Working Nomads feed navigation was not collector verification. Do not rewrite source health from public-page research. Existing HN remains `hn`, counted once. Apply this run's resolved windows and every independent gate.

Keep the two Community Portals additions separate from the Career Ops seven:

| Candidate | Source ID | Selection/access boundary |
| --- | --- | --- |
| Freehire | `freehire` | Deferred documentation-only inventory, `selected_for_search:false`, with disabled manual routes. Keep `not_attempted` and its reason; do not activate routes, guess slugs, call an API or buy original-link access. |
| SOLID.Jobs | `solid_jobs` | A conditional public board at `https://solid.jobs/` with a bounded page observation. Polish remote/B2B wording does not establish eligibility from the configured country; verify country/residency/authorization, working language, currency/period and employment/B2B basis. |

For any separately authorized exact Freehire listing review, retain documented first-party limitations: `url` may be empty, `source_url` absent, `apply_url` a redirect, and `closed_at` may describe a closed job. Only the observed exact employer/requisition/response destination can satisfy the route gate. This does not activate disabled discovery routes or paid/API access. SOLID.Jobs' upstream calendar-day filters and undated-offer acceptance do not replace this run's resolved freshness checks.

### AIHawk and JobSpy discovery references

Use selected, applicable AIHawk candidates through documented bounded public-page routes. They are employment/contract discovery references, not paid-project marketplaces. All six retain upstream-documentation evidence, empty verified `endpoints` and `runtime_check.status: not_run`; original source-review observations are historical, not current feed, vacancy or form checks.

| Family and source ID | Evidence limit |
| --- | --- |
| Stapply / JobHive (`stapply`) | Retain the `jobhive` alias and original/corrected locators; documentation changes `/jobhive/v1/` to `/jobs/v1/`. A waitlisted hosted API grants no access or execution authority. |
| Argus / former roleBase (`argus`) | Retain `rolebase`; the documented index caps at 35 newest jobs per employer. Ghost scores and refresh cadence do not prove fit, vacancy freshness or complete coverage. |
| Scholarweave (`scholarweave`) | Preserve posting/lifecycle IDs and separate `posted_at`, `first_seen_at`, `last_seen_at` and `apply_url`. Malformed/future dates remain unresolved. |
| Open Apply (`open_apply`) | Daily partitions and ATS metadata are discovery evidence; a new partition can contain old jobs. |
| ConorsCode (`conorscode`) | Metadata/change feeds lack full descriptions; nullable `postedAt` differs from `scrapedAt`. Recover the original employer description and route. |
| ATS new jobs feed (`ats_new_jobs_feed`) | Append-only `jobs.csv` may retain closed jobs; `new_jobs.csv` records latest-run first sightings, not necessarily new publications. Free configured ATS coverage differs from paid broader offerings. |

Use only selected records and bounded public viewers/documents within the authorized search. No whole-snapshot downloads, ingestion, scrapers, accounts, paid access or source APIs follow from a documented URL. Trace leads to full employer descriptions and exact response routes, using the configured country/work path and saved bounds. Keep the inventory's dispositions: the AIHawk aggregate is secondary discovery, Jobicy's alternate dataset belongs to `jobicy`, `lookin4jobs` overlaps `conorscode`, and the two dtunkelang entries share a dataset. Aliases, copies, dated samples, country-restricted or adjacent-role collections do not expand selected lanes or multiply checks.

Use the four formalized JobSpy channel identities according to recorded manual selection and private applicability. All four retain repository-reference evidence, empty `endpoints` and `runtime_check.status: not_run`; enabled manual references are not current access or opportunity verification. The provider observations below concern JobSpy at `c1be997b61d6acefec8328f5f56c968ceef7e28a`, not universal behavior of the manual websites.

| Channel and source ID | Manual route and evidence boundary |
| --- | --- |
| LinkedIn Jobs (`linkedin`) | `https://www.linkedin.com/jobs/`; the pinned provider ignores requested remote/job-type filters and derives remote output heuristically. True, false or missing flags require the actual ad's engagement, work-format and configured location evidence. |
| Indeed (`indeed`) | The retained `https://il.indeed.com/` route is scoped by `eligible_countries_any: ["IL"]`; use it only when applicable to explicit candidate settings. Country/site, city/location and actual eligibility remain distinct. Do not inherit a provider's USA default or call documentation a successful regional search. |
| Glassdoor (`glassdoor`) | Conditional `https://www.glassdoor.com/`; the pinned provider skips `country_indeed=israel`. A location search on a supported domain is a separate untested possibility. A provider limitation does not prove a board has no jobs for that country. |
| Bayt (`bayt`) | Deferred: `selected_for_search:false` and all manual routes `enabled:false`; retain `not_attempted` with its reason. For supplied rows, preserve city-to-country-to-all-country widening and assess the actual configured country/work path without activating discovery. |

Regional JobSpy providers remain reference-only and add no selected lanes. Its pinned README documents Google Jobs as unavailable while callable provider code remains; do not label it removed, working or repaired. A returned country label, a location query or an ignored filter does not establish the geography actually covered. No JobSpy execution, installation, automatic acquisition/import, proxy rotation or anti-blocking workaround follows from this prompt; its software MIT license establishes neither board-access rights nor listing-reuse permission.

AIHawk's vendor-owned advice sites are attributed optional reading, not opportunity sources or proof of hiring outcomes. Its account registration, guessed candidate answers, uploads and automated applications are not adopted. The pinned workflow may perform external actions before its final dry-run boundary; do not execute it as part of manual research.

### D. Paid client projects

Use the configured client-project alternatives as well as the employment stack when explicitly selected. A real paid buyer brief may request a supported capability without the employment backend or with a different/absent backend. Record exact paid-client scope, deliverables and matching capability keys; retain every actual mandatory backend criterion in the 75% score. Generic titles need not say freelance/contract/project, and tags, bidder text, seller services or platform identity do not prove buyer scope. A contract uses this project path only with evidenced paid client deliverables. A hidden buyer name stays unknown when an exact brief and marketplace project ID identify it; separate proposal forms still require exact owner/project-ID and listing/navigation evidence.

Use the complete maintained `sources/opportunity-sources.json` catalog and project/platform-selection references. Derive its current inventory dynamically and preserve original identities. Search concrete briefs through applicable selected marketplaces, including XPlace, Upwork, Freelancer.com, Freelancehunt, PeoplePerHour, Workana, Freelancermap and Guru; FL.ru and Codeur additionally require supported language/country/payment applicability.

For Lemon.io, Proxify, Toptal, Malt, YunoJuno, Contra and Braintrust, inspect exact accessible or supplied client opportunities within current authorization. Fiverr needs an identifiable buyer request. Enrollment, generic screening, profiles, completed work, reviews and developer-recruitment pages are not opportunities. If membership, personal feeds or private matching are unavailable, record that once and continue independent sources. Do not create accounts, read mailboxes or fetch private feeds to unlock them.

Use current acquisition routes rather than historical API rankings. An unavailable API does not eliminate accessible public pages. Follow relevant newly discovered employer/ATS/project sources when they can add distinct leads, retaining provenance without turning the search into registry maintenance.

## 4a. Selected manual channels and bounded recovery

Read [manual discovery](sources/MANUAL_DISCOVERY.md) and `sources/manual-discovery.json`. Use Arc roles and exact HN hiring comments when selected and applicable. Keep comment ID/time separate from monthly thread date; independent HN job stories are a separate lane. Omit dead/deleted items and preserve exact evidenced employer/requisition aliases. Scalable Path/X-Team/Gun.io require actual roles or supplied client matches; admission is separate. Guru's historical API-documentation limitation does not negate public project/quote navigation. Do not enroll, authenticate, send quotes or spend credits.

Scoped historical URLs remain references. Apply explicit current country/capability criteria before recommending a filtered route; unknown or mismatched criteria do not inherit the original candidate's selection. A source-planning alias or acquisition relationship never merges opportunity identities.

Record each attempted **URL plus method** (`public_page`, `isolated_browser`, `public_search`), resolved redirect URL, query/page scope and actual result. Preserve functional `?embed=js`, `?ashby_jid=...` and requisition parameters; remove only recognized tracking parameters. Extractor failure does not consume a distinct authorized isolated-browser attempt at the same URL. Legacy URL-only attempts describe public-page attempts, not all possible methods.

Bind each observation and attempt to its actual source/employer ID or documented alias and exact observed route, with textual evidence. Keep paired navigation from the configured route when the result is a different detail URL. An Arc list cannot complete CodeValue coverage or consume CodeValue routes; a shared ATS hostname cannot bind either. Contradictory or ambiguous identity/URL evidence remains diagnostic and leaves the affected target not attempted. Keep separate per-target observations and their page/query/category scopes; never promote one completed category to whole-board coverage.

Use the applicable documented working route first. If real cards appear, follow pagination instead of restarting elsewhere. For an initial browser loading shell/footer, allow one bounded readiness wait of at most 20 seconds and at most two further DOM reads for actual content, explicit empty state, login or settled error. A remaining shell is partial/unknown, never empty. Do not retry snapshots indefinitely.

After failure, try at most three documented applicable alternatives, each URL/method pair once, then bounded per-employer exact original-ad discovery within the authorized coverage plan. Keep attempted-pair/redirect evidence to stop career-page/failed-iframe loops. Require actual role/detail links for board recovery; a reachable corporate page alone is insufficient. A mixed multi-employer query is discovery, not a separate check of every employer. Record each employer's result and continue independent lanes. Never bypass controls or guess tenants/APIs. The offline planner supplies bounded suggestions; its output is not proof that any URL or method was executed.

The following are historical public route references retained from the pinned source prompt dated 2026-11-26, not new checks or default source selections. Use them only for an applicable selected employer, recheck current content and retain conflicting earlier observations separately:

| Employer | Documented route/method | Limit |
| --- | --- | --- |
| CodeValue | `https://www.codevalue.com/career` | Singular career path; exact vacancy still needs verification. |
| CommIT | `https://www.comm-it.com/commit-jobs` | Empty categories do not establish an empty board. |
| Oktopost | `https://jobs.lever.co/oktopost`, isolated browser | Extractor and browser outcomes can differ. |
| Finout | `https://jobs.ashbyhq.com/finout`, isolated browser | A shell is not inspected inventory. |
| NESS | `https://www.ness-tech.co.il/careers/`, isolated browser | Regional source, subject to configured applicability. |
| The Trade Desk | `https://careers.thetradedesk.com/jobs`, public page | Reported totals/pages are not the count of inspected cards. |
| Candex | `https://jobs.ashbyhq.com/candex?embed=js`, isolated browser; `https://www.candex.com/site/careers/` | Bare-root failure and embedded success are distinct observations. Preserve actual observed `ashby_jid` detail parameters; never fabricate IDs. Talent pools are not vacancies. |

X-Team may show a loading message before roles appear. Recheck dates, listing details and response routes during the invoked run. Follow remaining pages when authorized; first-page diagnostics are only partial coverage. These references do not update catalog/tenant identity or collector health.

HTTP success, line count, shell, blank frame, generic login or access error is not an inspected list or zero opportunities. `checked_empty` requires explicit empty evidence for the completed selected scope, without contrary role links or remaining pages. Empty categories do not erase roles elsewhere. Store `checked`, `checked_empty`, `partial`, `blocked` and `not_attempted`. Current research coverage is separate from collector health.

## 5. Search broadly, then qualify precisely

Run separate searches for every selected role family in the configured search languages. Search individual capability terms and combinations; do not require every capability in the title/snippet. Use query families derived from explicit parameters, for example:

- `{role_title_variant} {capability} {configured_geography}`.
- `{second_capability} {accepted_role_alternative}`.
- `{selected_leadership_or_analysis_family} {technical_context}`.
- `{client_outcome} {capability} {contract_or_project_terms}`. Search each selected project capability independently of employment combinations; use alternate exact-title/client-outcome searches for incomplete categories or links, without merging similarly titled opportunities.
- Equivalent supported terms in each configured language.

Use [query guidance](docs/skills/workhunt-find-job-leads/references/queries.md) for CV-supported market-title aliases and abbreviations in configured languages. Retain the alias, selected lane, supporting CV section/direct confirmation, rationale and actual query scope privately. Retrieval aliases do not prove duties/seniority, create preferences or infer commute limits from CV location.

Expand relevant title/spelling variants, including consultant and contract terminology when selected. Do not apply a generic manager/lead/analyst blacklist or blanket `-degree` filter that hides preferred-degree/equivalent-experience roles. Query breadth does not relax the final criteria.

Use native recent/date filters and public search recency filters for discovery. Follow available pages, categories and result batches; first-page results and capped feeds do not prove exhaustion. Recover moved/blocked listings with employer plus exact ID. When duplicates dominate, change source, role wording or outcome terms instead of repeating the same query. Keep CV contents and private contact details out of queries and uploads.

Stage the work: broad discovery and early identity/hard-mismatch checks; full description, fit, freshness, geography and route verification; then tailored drafts. Do not draft recommendations for unqualified leads or let one inaccessible site stall other lanes.

Before scoring a social/community post, classify its whole-text intent: employer hiring or paid client demand versus job-seeker availability, service promotion, discussion or courses. Explicit hiring can coexist with first-person wording; do not exclude by a brittle pronoun or keyword rule. Retain exact public-post identity and any requested client result.

## 6. Verify freshness and application/proposal routes

Require original publication or a genuine opportunity-specific refresh/repost inside the applicable fixed window. An older original can qualify through supported recent refresh; retain both events and identify the qualifying one.

Record raw date wording, event type, source URL, observation time, precision and time zone. Metadata must belong to the exact listing. Crawl/index/discovery time, feed updates/addition dates, generic page modifications, deadlines and snippets alone are not publication/refresh evidence. Do not automatically promote Greenhouse `updated_at`, Comeet `time_updated` or Techmap updates into genuine reposts.

AIHawk aggregate `posted_at` can be filled from first-seen data or a backdated estimate, with future values clamped by the pinned build. Its NOTICE claims row-level source provenance, but the reviewed build output lacks a per-row source list/date-kind field. Recover origin and actual event meaning from the employer/source posting; do not treat a synthetic timestamp as publication or repeat the clamping. Build, partition, release and RSS-change timestamps establish source activity only.

In the pinned JobSpy version, exports can reduce dates to calendar-day precision. Indeed `dateOnIndeed` means board addition; the Glassdoor provider rounds requested hours up to days and can derive a UTC date from day age. Unknown dates may survive provider cutoffs. Preserve raw event labels, precision/time zone and observation/export time separately. Passing an upstream hours filter does not prove original publication or genuine refresh inside the applicable saved bounds. Do not invent timestamp precision or time-zone corrections; the supported-interval rule below still applies.

For date-only or relative wording, use its supported interval; the whole interval must fall within the applicable saved bounds. Seek a precise original source if the interval overlaps the cutoff. Missing, conflicting or future dates remain unresolved; never invent a timestamp or widen a window.

Open the exact listing and follow Apply/Submit proposal far enough to verify the destination's ID or exact title plus employer/client. Recheck qualifying routes during this run; route evidence older than 24 hours at evaluation cannot establish current availability. Record actual URL/navigation, identity linkage, status and check time. Preserve exact linked-form provenance; a project proposal form does not become an employment application form.

Use [ATS observation notes](docs/skills/workhunt-verify-application-route/references/ats-observation-notes.md) and the empty [route record](docs/skills/workhunt-verify-application-route/assets/record.md) for relevant hosts. These are dated observation hints, not verified selectors or form-operation authority. Retain employer, ATS host/region, tenant, native requisition, observed wording and destination. Distinguish identity-matched closure from inaccessible/unknown state and exact open-form or qualified-login evidence. HTTP 200, `not closed`, CAPTCHA, 403/429, timeout and blank shells do not prove an open route; a wrong-region 404 alone does not prove closure. Stop before upload, registration or a control that may submit, including intermediate ATS pages.

For supplied scraped rows, `job_url_direct` may be only a returned or decoded redirect. Preserve it alongside the board URL and verify the observed employer/requisition destination. Direct URLs, easy-apply flags, extracted email addresses and stored MCP records do not establish an exact open form, visible message field or current acceptance.

A readable listing, API apply URL, generic login, talent pool, unrelated form or email-only employment invitation does not pass. A login barrier needs independent current evidence that this exact opportunity accepts responses. Label it **Login required; not verified beyond this point**, translated faithfully to the configured report language. Do not imply authenticated-form inspection.

Record message-field visibility and observed length limits, or their absence/unknown state. For projects retain outcome, scope/deliverables, language, location/time zone, stated duration/deadline, budget/currency/hourly-or-fixed basis, proposal availability and visible fees/credits/membership restrictions. Unpublished budget is unresolved commercial information, not automatic exclusion. Missing credits, paywalls or unresolved account/country/payout conditions stay explicit; a login exception does not clear them.

If education is unstated after a complete read, report: **No degree requirement was stated in the full advertisement; this is not employer confirmation.** Ambiguous education stays unresolved; studies do not prove a completed degree.

Stop before entering personal data, autosaving external-form text, uploading, sending, paying or accepting terms. Use only a fresh isolated hidden/headless session, never personal desktop/windows/tabs/profile/cookies/credentials. Respect access controls and continue elsewhere when evidence is unavailable.

## 7. Reconcile history without losing legitimate new leads

For dataset/mirror discoveries, prefer observed ATS + employer/tenant + native requisition over hashes or company/title/city similarity. Keep discovery and employer URLs as attributed aliases, with the evidenced employer response route preferred. Preserve functional parameters such as ADP `cid` and `jobId`; remove only recognized tracking values. A mirror or repost does not reset suppression, while distinct native requisitions remain distinct.

If existing history or an unintended observation contains a possible submission, preserve actual action, exact identity, wording/URL/time and file version separately from outcome in existing private notes. Upload is attachment evidence; a click, silence, validation error or attributed report is not an independently observed receipt. Do not mark a submission verified from uncertainty or retry automatically. Reconcile exact available receipt evidence and retain user reports as attributed reports; uncertainty grants no sending authority or new status enum.

Recheck both private canonical history files immediately before finalizing, including concurrent changes. Deduplicate by employer/ATS/requisition or marketplace/project identity, evidenced aliases and identity-bearing URLs. Preserve functional job-ID parameters. Investigate supplier cross-posts of the same end-client requirement; count one underlying opportunity once. A changed ATS ID or migrated board is a possible alias to investigate, not permission to revive applied, declined, suppressed or previously presented work. Possible duplicates remain unresolved; different requisitions at one employer can remain distinct.

Reassess promising previously discovered but never reported leads under this new run, retaining IDs and earlier decisions. Reported, applied, explicitly declined or suppressed opportunities stay excluded despite a new URL/refresh. A past technical/freshness failure is not automatically a permanent user rejection. Preserve actual reasons and new evidence.

Read all exact standing suppressions and equivalent aliases from current private canonical history and explicit user instructions. This public prompt contains no personal exclusion list. Never suppress an entire employer or marketplace because of one requisition or an unresolved generic mention.

If history is unreadable, continue useful discovery with newness unverified; do not replace missing history with an empty file or count those leads as confirmed new.

## 8. Work through coverage and preserve progress

Only when current delegation policy permits research workers, assign non-overlapping batches with the same fixed windows, criteria, history and browsing/no-submission limits. No nested delegation. Use one canonical JSON writer to avoid conflicts; otherwise process lanes sequentially. This workflow does not override model, cost, worker-count or current scope limits.

For each source/employer lane retain its canonical ID, discovery provenance, enabled/disabled/review state, queries/navigation, pages/cursors/date coverage, observation time, inspected leads and actual coverage status. Give reasons for unattempted lanes, including disabled routes, unresolved identity, unavailable authorized access, irrelevance or a real resource limit. Record inspected scope and remaining details/pages; reading a registry or guide is not checking its job source. Failure is unknown coverage, not zero jobs. Preserve progress after source batches and provide concise updates without stopping for questions.

Do not stop merely at the minimum, after one dry source or after reading a registry. Complete accessible planned lanes and promising follow-ups within any explicit cap, then perform a focused gap-filling pass over undercovered tracks/sources. Stop at completed bounded coverage or a real tool/access/resource limit. State what remains; never claim a mathematically maximal or exhaustive internet search.

## 9. Deliver actionable results directly in chat

Use the configured report language and the supported listing/recipient language for each draft. Start with exact saved windows and verified distinct totals by employment, contracts and concrete paid projects. Give freshness-band counts appropriate to the resolved window when supported/requested; do not inherit fixed bands from a different-duration example. Per-source counts overlap and cannot be summed as unique opportunities.

Provide a compact ranked index and a card for every qualifying opportunity within the resolved delivery scope. Rank using evidenced fit, practical response route and freshness without inventing preferences. Each card includes:

- Exact title, requisition/project ID, employer/client and engagement type.
- Listing URL and exact verified application/proposal URL or observed navigation.
- City/country and on-site/hybrid/remote/unknown format, with current country/work-path eligibility evidence.
- Fit M/N and percentage, main supported requirements and material gaps.
- Selected CV variant, language and role/deliverable focus, with any fallback, missing/changed-file or attachment-readiness limitation; keep exact path/version/hash in private evidence. Selection is not upload and does not authorize rewriting the CV.
- Degree state and other eligibility/access conditions.
- Original publication and genuine refresh/repost evidence, the qualifying event and route-check time in the configured time zone.
- Message-field visibility and observed limits.
- Project outcome, scope, budget/payment basis, duration/deadline and material proposal conditions where applicable.
- A short tailored **Draft — not sent**, following [recipient contracts](skills/workhunt-apply/references/recipient-drafts.md): employer requirement/evidence/contribution; client result/bounded paid deliverable/acceptance; agency exact vacancy/team contribution. A network/admission draft is separate source-access material, never a qualifying card. Keep selected portfolio relevance and individual contribution/disclosure evidence. Unresolved placeholders or factual/terms reviews remain not-ready. Never claim an attachment, sending, unsupported capability, unconfirmed rate or availability. CV selection is not attachment.

Review local draft claims with [evidence and answer review](skills/workhunt-apply/references/evidence-and-answer-review.md). Map each actual requirement or screening question to the exact CV version/section or attributed user fact, the proposed narrow claim and any gap/conflict in the existing record. Distinguish individual contribution from team work, preserve supported chronology/scale, and use plain candidate wording. When observed screening questions are within the authorized draft scope, retain their order and separate fields; answer each or identify the evidence gap, and honor actual language and measured word/character limits. Repeated fields create no extra fit points. Do not invent questions, answers or generic limits. Keep missing-fact notes outside paste-ready copy and unresolved content visibly not-ready. This is local content review, not form filling, sending, independent career verification or an additional worker review; interview, practice and gap work still require their own request.

Apply [answer provenance](skills/workhunt-apply/references/answer-provenance.md) to supported local answers: retain exact question/opportunity/form context, origin, source/version and actual confirmation or observation time. A newer direct user correction may supersede an older confirmation with provenance; a later CV parse must not silently replace confirmed salary, notice, availability, relocation, geography or work-authorization facts. Preserve conflicts and omit dependent claims/actions while continuing supported preparation. Unknown values stay unknown, job requirements and budgets are not candidate facts or salary requests, and answers need context review before reuse. Completed worksheets remain private; this review authorizes no form entry, CV editing or sending.

After verified cards, show a separate compact promising-but-unverified table for strong unreported leads with supported fit of at least 75% that lack freshness, route, eligibility or identity resolution. Include every such new project within the explicitly selected project policy; do not reintroduce its employment-stack requirement at reporting. State score/gaps, exact link, missing evidence and the next check. This manual visibility rule does not change notification silence or activate alerts. They contribute zero to the verified count and receive no recommendation letters. Excluded, stale and suppressed records belong in the evidence/exclusion summary.

Finish with actual `checked`/`checked_empty`, `partial`, `blocked` and `not_attempted` coverage, reasons and unfinished scope. Account explicitly for the applicable Angular employer lane, Jobsworm supplements/portfolio discovery, Career Ops candidates, Community Portals entries, the six AIHawk families and JobSpy channel references; deferred Freehire and Bayt stay unattempted. Keep other AIHawk inventory dispositions and shared/secondary sources separate from selected independent lanes. For supplied exports, distinguish the artifact reviewed from actual current source checks; retain effective provider scope, missing diagnostics/details and unresolved gates. Keep unselected/inapplicable lanes visible without treating snapshot counts as checks or double-counting overlapping sources/employers. Include access limits and exclusion/duplicate counts. Report the real count and shortfall against the resolved minimum. This explicit manual invocation receives a result even at zero; notification silence does not apply. If output limits prevent every card, preserve the full private report, use numbered chat batches where possible and identify exactly what remains undelivered. Do not silently truncate.

## 10. Save evidence and verify the final count

Merge assessed opportunities, observations, source aliases, requirement evidence, unsent drafts and honest decisions into `.workhunt/data/jobs.json` under this new run. Preserve previous decisions, timestamps, provenance and unrelated/concurrent changes. Respect expressly preview-only supplied input, including alerts and scraped exports: keep its content/presentation unpersisted as instructed, and reconcile that actual chat preview before a later authorized import claims newness. This exception does not turn other authorized search records into previews. Keep applied/exclusion history intact; create no submission events from research. Legacy `applications.json`, `manual-opportunities.json` and `reviews.json` are read-only compatibility inputs, not new destinations.

Save the exact run policy, source/query coverage, qualified IDs/counts, unresolved leads, blockers and continuation state. Keep found, qualified, reported, prepared, uploaded and submitted states distinct. Mark reported only after actual chat delivery; a saved draft/report is neither delivery nor an application.

Validate JSON and read back the exact run ID, fixed bounds, source windows, unique qualified IDs, counts, exclusions and aware timestamps. Use the real runtime schema; never manufacture evidence flags to make a gate pass. Local validation is not independent proof of current availability. Reconcile the delivered cards with final history and verified IDs. Do not substitute code changes, a plan, raw links or a JSON file for the completed authorized search.
