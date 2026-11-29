# Jobsworm source reference

[baldiga/jobsworm](https://github.com/baldiga/jobsworm/tree/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52) was reviewed at commit `cee7dc5d9267bab98d9af00e2ef904f6d20e6c52` on 2026-11-28. Its README reports that the hosted service retired in October 2026 and its database was deleted. Use the repository for historical source discovery and selected methods, not as a live job feed, current availability evidence or permission to collect.

## Source integration

The existing resolver combines 47 base identities in `opportunity-sources.json` (the previous 37 plus six AIHawk families and four JobSpy channel references) with the two Jobsworm records in `manual-discovery.json`: **49 discovery reference identities**. The [career repository follow-up](CAREER_REPOSITORY_ADAPTATION.md) preserves the earlier source and employer integrations. Both new records have `repo_reference_unverified` evidence. No public board, provider API, application form or current terms were checked for this integration. No new paid-project marketplace was identified; keep employment and client-project searches separate.

| Manual source | Use during a later authorized search | Limits retained from the pinned implementation |
| --- | --- | --- |
| [Workable public board](https://jobs.workable.com) (`workable_public_board`) | Search across Workable employers for the explicitly configured role families and geography; follow each exact listing to its employer and actual response route. This is distinct from a single employer's Workable board. | [Upstream implementation](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/apps/worker/jobswarm_scrape/sources/workable.py) describes a historical 20-result cap, ignored offset and location ranking rather than strict filtering. Its probe list adds 24 city queries and 24 role queries: 48, not 576. Query unions are partial coverage; deduplicate provider IDs and verify each row's country. Recheck behavior before any future authorized automation. |
| [Drushim-Avodot](https://www.drushimavodot.co.il) (`drushimavodot`) | A separate general Israeli board; compare actual duties with the configured role policy, then inspect the complete ad and exact application. | [Upstream implementation](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/apps/worker/jobswarm_scrape/sources/drushimavodot.py) documents a partner feed, but current access and terms are unverified. This is not Drushim/Yad2; do not alias them. Preserve the original attributed URL separately from canonical identity, and keep `published_at` distinct from `expires_at`. |

These sources use the resolved active brief and its saved source windows. Shared manual preferences remain empty; a directory record or company alias cannot grant an extended employer-registry window. The exact opportunity must independently satisfy the existing source-membership contract. Keep collector and notification contexts at their existing 24-hour bounds. Apply the [current fit policy](../docs/FIT_POLICY.md), configured role scope and applicable blockers while preserving independent private country/work-path eligibility, freshness and history checks, with response-route verification for employment only. The legacy exact 75% rule applies only to assessments using that method; source discovery never selects a candidate fit policy. Catalog presence does not enable a source or authorize a search. The Drushim-Avodot route is scoped to an explicitly configured eligible country of IL; this is a source-scope check, not candidate nationality or legal clearance.

## Employer seed reconciliation

The pinned [289-row seed](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/data/companies.seed.json) contains **283 distinct provider/region/tenant identities, all already in the 288-board Workhunt registry**. Six extra rows duplicate those identities. No employer board was added, enabled, renamed or removed; all five registry identities absent from this older seed remain intact. The [static comparison receipt](upstream/jobsworm/seed-review.json) records the pinned upstream and current public seed hashes, normalization, counts, duplicate groups and the seven apparent domain gaps resolved by exact board identity. The public comparison is separate from the earlier source review; private overrides and health were not read or distributed.

Domains were normalized by case, a leading `www.` and a trailing dot, without collapsing unrelated subdomains. `bit.ly` was excluded as an employer-domain key. Provider/region/tenant identity then resolves Akeyless, Riverside, Elementor, Fullpath, Kela, Sentrycs and Tenable to existing boards. These are historical identity clues from the two snapshots, not current corporate/rebrand verification. They do not merge separate requisitions, override local corrections or reset opportunity history. Public board tenant identifiers were used only for comparison; tokens, feed query URLs, historical confidence and job counts were not imported as current evidence.

For future employer discovery, the [VC portfolio](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/scripts/seed/vc_portfolios.py), [TASE](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/scripts/seed/tase_companies.py) and [identity-review](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/scripts/seed/qa_identity.py) references suggest a useful sequence: discover employer name/domain, find its actual official careers page, and establish the board's ownership from that page. Do not guess tenants, brute-force tokens or promote a directory entry into an open job. Preserve Lever's observed US/EU region and keep unresolved ownership unverified.

The pinned VC script names these 16 portfolio directories. They are employer-discovery references, not 16 additional opportunity sources or proof that every employer hires in Israel. Their current pages were not checked. The TASE script instead accepts a supplied CSV; it provides no download endpoint or live API to adopt.

| Directory | Historical discovery URL |
| --- | --- |
| Glilot Capital | https://www.glilotcapital.com/portfolio/ |
| TLV Partners | https://tlv.partners/portfolio/ |
| Grove Ventures | https://www.grove.vc/portfolio |
| Entree Capital | https://www.entree.vc/portfolio |
| 83North | https://www.83north.com/portfolio |
| Vintage Investment Partners | https://vintageinvestments.com/portfolio/ |
| Team8 | https://www.team8.vc/portfolio |
| Hetz Ventures | https://hetz.vc/portfolio |
| Aleph | https://www.aleph.vc/portfolio |
| Pitango | https://www.pitango.com/portfolio/ |
| Viola Group | https://www.viola-group.com/portfolio/ |
| StageOne Ventures | https://stageonevc.com/portfolio/ |
| JVP | https://www.jvpvc.com/portfolio/ |
| Magma Venture Partners | https://www.magmavc.com/portfolio |
| Qumra Capital | https://www.qumra.com/portfolio |
| Redpoint Ventures | https://www.redpoint.com/portfolio/ |

## Practices adapted into existing skills

- **Establish intent before fit.** The [seeker classifier](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/packages/core/src/seeker.ts) separates employer hiring and paid client demand from job-seeker availability, freelancer service advertisements, discussions and courses. Workhunt deliberately reviews the complete post rather than adopting the upstream classifier's default 400-character prefix: explicit client hiring can coexist with first-person text. A keyword or first-person rule alone is insufficient. Retain the exact public post and client deliverable; this does not authorize logged-in collection or paid providers.
- **Read complete requirements.** [Lever](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/packages/adapters/src/providers/lever.ts), [Comeet](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/packages/adapters/src/providers/comeet.ts) and [Recruitee](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/packages/adapters/src/providers/recruitee.ts) illustrate distinct introduction, requirements, preferred criteria and additional sections. Preserve those sections, alternatives and raw wording. A list row with missing details cannot establish fit. Match each required criterion to supported CV evidence; prefer an explicit supported/total calculation over a keyword score.
- **Preserve event semantics.** Do not copy upstream date collapsing: Comeet `time_updated` is an update, Greenhouse `first_published` and `updated_at` are separate, and Ashby `publishedAt` and `updatedAt` stay separate. An update needs its event meaning supported before it qualifies as genuine refresh; discovery, source-feed generation and repository revision dates do not date a vacancy. Recruitee feed dates retain Workhunt's existing conditional semantics.
- **Measure actual coverage.** The pinned [SmartRecruiters adapter](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/packages/adapters/src/providers/smartrecruiters.ts) defaults to a 400-listing limit (overridable through `maxJobs`) and caps detail fetches at 100. Never import those limits as complete coverage or infer missing requirements are absent. Workhunt's existing pagination/detail handling stays authoritative. Record list count, inspected details and unresolved remainder separately; prioritize productive role/country searches without dropping the independent project track.
- **Retain history and uncertainty.** The [lessons](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/docs/lessons-learned.md) motivate employer/role/location comparisons alongside exact requisitions and aliases, rather than boilerplate hashes. A changed ATS ID is a candidate alias to investigate, never permission to resurrect applied, suppressed or previously presented work. The [link checker](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/apps/worker/jobswarm_scrape/linkcheck.py) can treat non-200 ambiguity as alive; do not adopt that behavior. A block, timeout, shell or generic redirect is unverified, while an exact vacancy tombstone is separate closure evidence. HTTP 200 does not prove a current form.

## Deliberately not imported

The pinned repository provides no `SKILL.md` packages to install. Its methods were adapted into existing Workhunt project skills; no per-site or personal skills were created. The [data README](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/data/README.md) says generated Facebook group lists were not committed, so the historical claim of 332 groups supplies no group URLs to add. A group discovery hit also does not establish publicness, freshness or collection permission.

RevHub remains outside this integration: its documented GTM/business focus did not establish relevance to the source review's software-role scope, and upstream noted stale feed data. Another user's configured scope must be assessed separately. A future explicit relevant brief would need exact role, date and route verification; `generated_at` is not job publication. No paid-provider setup, accounts, schedules, social scraping or automatic failover were imported. New vocabulary from upstream mining is a review suggestion, not a silent change to established match rules.

## Attribution and scope

Seed-derived comparison data is credited to **Amir Baldiga**, `baldiga/jobsworm`, under the retained [MIT license](upstream/jobsworm/LICENSE). The pin and SHA-256 are recorded in the comparison receipt. Jobsworm's name, Wormy mascot, logos and brand artwork are excluded by its [brand notice](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/docs/brand/NOTICE.md); no artwork or branding was copied. Existing Ahiraz, Techmap and TheRemoteFreelancer provenance remains separate.

This integration consists of repository source reading, local static JSON/text comparison and deterministic project skill packaging. It does not establish live source access, changed collector behavior, successful searches, application availability or future skill execution.
