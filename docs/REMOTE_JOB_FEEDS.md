# Remote job and contract sources

Read the authoritative [47-source base catalog](../sources/opportunity-sources.json). These are dated reference notes, not active collectors or fresh provider verification. Source selection follows explicit private preferences.

## Himalayas (`himalayas`)

https://himalayas.app/

Access: Public access without a key; optional free Bearer key for a separate account allowance.

Limitations: Check employmentType, locationRestrictions and timezoneRestrictions.; Use applicationLink and visible Himalayas source credit; preserve applicable API terms.

## Remote OK (`remote_ok`)

https://remoteok.com/

Access: No authentication required by the official public-feed guidance.

Limitations: Skip legal/metadata objects rather than treating every array element as a job.; Filter contract type, stack and location locally; retain original job links and credit.

## We Work Remotely (`we_work_remotely`)

https://weworkremotely.com/

Access: Public RSS; no authentication required in the observed request.

Limitations: RSS is the verified discovery interface; the separate partner posting API is not a search API.; Keep source attribution and links; deduplicate overlapping category feeds.

## Jobicy (`jobicy`)

https://jobicy.com/

Access: No key required for public listing URLs; paid/direct-ATS-link access is a separate optional service.

Limitations: Absence from the seven-day feed does not establish closure.; Credit Jobicy and preserve its listing links for public API data.; Discover current industry/location slugs rather than inventing them.

## Remotive (`remotive`)

https://remotive.com/

Access: Public API; no credentials used in the successful parent requests.

Limitations: Validate filters and coverage; match locally, and do not claim the observed 15 rows are a documented permanent cap.; Credit and link back to Remotive; redistribution and signup-gated listing restrictions apply.

## Braintrust (`braintrust`)

https://www.usebraintrust.com/

Access: Account saved-search settings; separately authorized mailbox access would be needed for ingestion.

Limitations: No public project-discovery API, RSS feed or global new-project webhook was verified.; Filter each opportunity for contract type, actual configured capabilities, country, hours and mandatory qualifications.; Payment-country support does not override client location restrictions.

## Career Ops candidates, documented 2026-11-28

Read [pinned provenance and endpoint candidates](../sources/CAREER_OPS_REFERENCE.md). NoDesk (`nodesk`), Jobspresso (`jobspresso`), Working Nomads (`working_nomads`), Startup Jobs (`startup_jobs`), 4 Day Week (`four_day_week`), a16z speedrun (`a16z_speedrun`) and Arbeitnow (`arbeitnow`) retain original upstream-documentation evidence, empty verified `endpoints` and `runtime_check.status: not_run`. Four now also carry separately dated historical source-page observations, as described below. Their public-page routes are candidate navigation starts; no Workhunt collector or current access check is implied.

| Source | Evidence and coverage limit |
| --- | --- |
| NoDesk | Inspect the exact remote role, hiring countries and response route. |
| Jobspresso | The documented bounded RSS feed is partial discovery; retain actual employer and original listing. |
| Working Nomads | A board-wide feed does not establish relevant-role coverage or country/work-path eligibility. |
| Startup Jobs | Upstream describes roughly 50 recent matches without pagination; one feed does not prove a full-day search. |
| 4 Day Week | Inspect actual hours and engagement type without inferring candidate schedule or pay preferences. |
| a16z speedrun | Resolve actual employer/requisition; portfolio membership or masked identity is not a full description. |
| Arbeitnow | EU/DACH-heavy discovery needs exact evidence matching configured private country/work-path policy. |

Apply the saved brief and shared freshness contract, including manual-context and exact-membership requirements for configured source windows. Employment versus client project comes from the actual brief. Supplied alert receipt is discovery, not publication; intake does not authorize live verification, mailbox access or sending. HN remains the existing `hn` identity.

## Later source and method review

The [AI Job Search follow-up](../sources/CAREER_REPOSITORY_ADAPTATION.md) adds Freehire and conditional SOLID.Jobs and retains bounded source-review observations for NoDesk, Jobspresso, Working Nomads and 4dayweek.io. Exact times remain unknown; this public transfer did not repeat the visits. Freehire remains documentation-only with disabled manual routes. Source-selection metadata does not enable a collector or an empty profile. Exact working-language, country/work-path, saved-date, history and response-route checks remain required.

## AIHawk and JobSpy reference additions

The [AIHawk guide](../sources/AIHAWK_REFERENCE.md) documents six manual dataset/feed families and 37 upstream entries with selection dispositions. Stapply, Argus, Scholarweave, Open Apply, ConorsCode and ATS new jobs feed remain discovery candidates; aggregate mirrors and Jobicy's alternate path do not create independent source or opportunity counts. The [JobSpy guide](../sources/JOBSPY_REFERENCE.md) adds channel references for LinkedIn, Indeed and Glassdoor, with Bayt deferred. JobSpy's library and regional reference-only providers are not new collectors or selected lanes.

Apply configured country/work-path and engagement criteria to each full advertisement. Supplied rows, snapshots and metadata-only feeds need original listing, date-kind, identity, history and response-route checks within saved bounds. Imported review observations are historical and attributed; this public transfer did not probe feeds, ATS APIs or application forms. No scraper, account, paid access or application automation is enabled.
