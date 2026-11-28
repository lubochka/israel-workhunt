# Career Ops source and workflow reference

Adapted as public, profile-neutral guidance on 2026-11-28 from [Career Ops](https://github.com/career-ops-hq/career-ops), pinned to commit `e1987a979163147a68bdaaa6a6d0bdecc3825480`. The initial Career Ops integration was a documentation/source-candidate pass. Upstream documentation was read; the boards, endpoints, skills and opportunity/application routes were not exercised. No upstream executable code or employer rows were imported.

## Provenance and licensing

Career Ops' root MIT license credits **Copyright (c) 2026 Santiago Fernández de Valderrama**. Its complete notice is retained in [upstream/career-ops/LICENSE](upstream/career-ops/LICENSE). The following exact pinned files informed the adaptations:

| Upstream file | Workhunt use |
| --- | --- |
| [docs/SUPPORTED_JOB_BOARDS.md](https://github.com/career-ops-hq/career-ops/blob/e1987a979163147a68bdaaa6a6d0bdecc3825480/docs/SUPPORTED_JOB_BOARDS.md) | Seven discovery candidates and documented endpoint shapes; dated provider caveats below. |
| [providers/README.md](https://github.com/career-ops-hq/career-ops/blob/e1987a979163147a68bdaaa6a6d0bdecc3825480/providers/README.md) | Distinguish upstream provider support from a Workhunt adapter or current source verification. |
| [modes/_shared.md](https://github.com/career-ops-hq/career-ops/blob/e1987a979163147a68bdaaa6a6d0bdecc3825480/modes/_shared.md), evidence-confidence section | Supported/partial/unknown evidence labels, without importing global scoring, confidence tiers or candidate preferences. |
| [seeds/README.md](https://github.com/career-ops-hq/career-ops/blob/e1987a979163147a68bdaaa6a6d0bdecc3825480/seeds/README.md) | Employer/portfolio pointers as discovery starting points; registry and scanner are distinct. Workhunt does not adopt guessed ATS-slug probing. |
| [employers/README.md](https://github.com/career-ops-hq/career-ops/blob/e1987a979163147a68bdaaa6a6d0bdecc3825480/employers/README.md) and [THIRD_PARTY_NOTICES.md](https://github.com/career-ops-hq/career-ops/blob/e1987a979163147a68bdaaa6a6d0bdecc3825480/employers/THIRD_PARTY_NOTICES.md) | Board identity, attribution and retired/moved history; no dataset import. |
| [docs/LINKEDIN_JOBS.md](https://github.com/career-ops-hq/career-ops/blob/e1987a979163147a68bdaaa6a6d0bdecc3825480/docs/LINKEDIN_JOBS.md), [linkedin-import.mjs](https://github.com/career-ops-hq/career-ops/blob/e1987a979163147a68bdaaa6a6d0bdecc3825480/linkedin-import.mjs), and [lib/linkedin-import.mjs](https://github.com/career-ops-hq/career-ops/blob/e1987a979163147a68bdaaa6a6d0bdecc3825480/lib/linkedin-import.mjs) | Supplied-alert intake and canonical LinkedIn IDs, adapted to Workhunt history; no code, dashboard or mailbox integration copied. |
| [modes/upskill.md](https://github.com/career-ops-hq/career-ops/blob/e1987a979163147a68bdaaa6a6d0bdecc3825480/modes/upskill.md) | Aggregate requirement evidence into practical learning/proof plans. Career Ops credits the `/upskill` pattern to [MadsLorentzen/ai-job-search](https://github.com/MadsLorentzen/ai-job-search); this was indirect attribution in the initial pass. The later [AI Job Search review](CAREER_REPOSITORY_ADAPTATION.md) independently inspected a pinned revision and credits the exact methods. |

The upstream `employers/` registry is separately **CC BY 4.0**, with contribution manifests and third-party notices for other source licenses; the root MIT license does not replace those obligations. Upstream explicitly says its scanner does not read that registry. This integration imports zero employer rows, so it neither claims that registry's coverage nor redistributes its mixed-source dataset. Any future requested row import needs its own exact provenance, applicable attribution/license review, deduplication and local override preservation.

## Seven source candidates

The initial pass added seven entries to the existing 28-record [opportunity catalog](opportunity-sources.json), yielding 35 base identities plus two Jobsworm supplements. The later [source/method follow-up](CAREER_REPOSITORY_ADAPTATION.md) retains all seven, adds Freehire and SOLID.Jobs and appends dated observations for four. The later [AIHawk](AIHAWK_REFERENCE.md) and [JobSpy](JOBSPY_REFERENCE.md) references preserve those 37 records and add ten, bringing current totals to 47 base + 2 supplements = 49 reference identities. The original documentation-only fields and runtime checks remain historical evidence of the initial pass; the follow-up separately preserves the original source review's one unintended Working Nomads feed navigation. Its 90 employer fallbacks (seven original plus 83 Angular directory rows) and the separate 288-board employer registry remain unchanged. Hacker News already exists as `hn` and is not counted again. These are manual discovery candidates documented upstream, not verified feeds, implemented collectors or guaranteed eligible jobs for any candidate. `endpoints` stays empty; `documented_endpoint_candidates` preserves the unverified upstream addresses, and each new `runtime_check.status` is `not_run`.

| Source ID | Documented endpoint candidate | Useful scope and limit |
| --- | --- | --- |
| `nodesk` | `https://nodesk.co/remote-jobs/index.xml` | Remote-job discovery; exact hiring countries, duties and response route still required. |
| `jobspresso` | `https://jobspresso.co/feed/job_feed/?posts_per_page=100` | Remote-job feed; upstream describes 100 items per request rather than the default 10. A bounded feed is not exhaustive coverage. |
| `working_nomads` | `https://www.workingnomads.com/api/exposed_jobs/` | Board-wide remote-job feed; each role may restrict geography, time zone or engagement type. |
| `startup_jobs` | `https://startup.jobs/feeds/jobs` | Startup opportunities; upstream describes roughly 50 recent matching items without pagination. Unscoped feed results do not cover a whole day or all relevant work. |
| `four_day_week` | `https://4dayweek.io/api/jobs` | Reduced-hours roles; neither a four-day schedule nor a particular hours/pay preference is assumed for the candidate. |
| `a16z_speedrun` | `https://speedrun-talent-network.com/api/v1/jobs` | Portfolio-company opportunities; retain actual employer and requisition, including unknown/Stealth identity. A portfolio pointer is not a job. |
| `arbeitnow` | `https://www.arbeitnow.com/api/job-board-api` | EU/DACH-heavy discovery; compare exact country and work-path evidence with the configured private policy. Apply only explicitly selected foreign-condition exclusions; remote/EU wording alone does not establish eligibility. |

During an authorized manual search, select relevant candidates through [manual discovery](MANUAL_DISCOVERY.md) and the [remote-source guide](../docs/REMOTE_JOB_FEEDS.md). Treat their manual routes as unverified navigation starting points. Inspect the exact full listing and application route, dates, configured country/work-path eligibility and private canonical history. Apply the saved brief and shared freshness contract: source-specific windows require both manual run type and manual execution context, configured private policy and exact opportunity membership evidence. Missing membership falls back to the saved brief's ordinary window; collector, notification, assessment and fixture contexts remain exactly 24 hours. No fixed country, source window or technology preference is supplied by this reference. Catalog addition, feed update, email arrival and source popularity establish no publication event or qualification.

## Employer discovery and coverage tips

- During a requested search, retain the careers page of a relevant employer encountered in a listing, client brief or portfolio. Follow an observed official link and verify employer ownership, ATS, region, tenant and exact requisition before proposing a board entry. Do not manufacture an ATS slug from a company name or use an unrelated same-name tenant.
- Compare proposed boards with the existing employer registry, overrides, aliases and source provenance. Preserve prior identity and retired/moved/duplicate history; record a replacement relationship instead of silently deleting the old board. Source maintenance is a separate authorized action; an encountered employer does not activate a collector.
- Keep board pointers separate from jobs. A careers page, portfolio membership or accessible feed does not establish a matching vacancy, a full description, a fresh event or an open response route.
- Record actual query, category, pagination and returned-item scope. Small or global feeds may omit relevant work; a partial response, feed age or zero visible matches does not prove complete coverage or that an employer has no jobs. Deduplicate jobs across boards and suppliers before reporting totals.

## Focused workflow adaptations

[workhunt-import-job-alerts](../docs/skills/workhunt-import-job-alerts/SKILL.md) accepts pasted or supplied `.eml`/`.txt` content, normalizes exact LinkedIn IDs and reconciles canonical history. Receipt time remains discovery; no Gmail connection, login, subscription, live verification, search or sending follows from intake.

[workhunt-plan-skill-gaps](../docs/skills/workhunt-plan-skill-gaps/SKILL.md) counts unique relevant opportunities, cites requirement evidence and distinguishes missing capability, missing/partial evidence and hard eligibility. It proposes practical learning or proof without treating planned work as acquired experience or editing CV/profile. Supported/partial/unknown evidence labels enrich the existing fit record; the unweighted 75% M/N rule and independent exclusions remain unchanged.

Do not import Career Ops candidate archetypes, weighted/A-F scores, salary/location defaults, priority-company pass overrides or coding-disqualification examples. Preserve explicitly configured private roles, capabilities, requested minimum, saved freshness bounds and source policy, canonical history and current country/work-path eligibility. An unconfigured profile enables no sources and supplies no candidate defaults.

## Provider references not activated

HiBob and Teamtailor are future provider-reference candidates only; they add no Workhunt adapter or employer tenant here. Keep Workhunt's conditional public XML policy for Recruitee and its documented 2027-02-10 token deadline; the upstream anonymous-JSON description is not adopted. Upstream marks EchoJobs retired and describes The Muse public JSON API as closed, with challenges affecting its alternative parser. Do not present either as an operational new API. These are attributed upstream statements at the pinned revision, not new live measurements.
