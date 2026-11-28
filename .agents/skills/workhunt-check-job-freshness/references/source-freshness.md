# Source-specific date evidence

Use the active brief's saved fixed bounds and time zone. Source-specific windows apply only when both run type and execution context are manual and the existing exact-opportunity membership evidence supports them. A newly selected source identity grants no freshness exception. Collector, notification, assessment and fixture contexts remain exactly 24 elapsed hours; saved runs retain their own recorded bounds and policy.

For paid-project pages or supplied alerts, separate publication, genuine refresh, alert receipt, match/discovery, submission deadline, project start and delivery date. Preserve explicit closure/expiry already visible in the buyer listing; do not inspect proposal routes or require acceptance evidence during search/assessment. A supplied alert needs exact full-brief/date evidence, not a proposal-form check. Route observations belong only to separately explicitly requested platform-response preparation or route inspection. Source marketing, profile/review dates and account-access findings cannot establish a project's freshness.

## Dataset and change-feed dates

The [AIHawk reference](workspace/sources/AIHAWK_REFERENCE.md.md) records limitations of the pinned upstream implementation. Its aggregate `posted_at` can represent original publication, first-seen or a synthetic backdate, and the inspected published row lacks a date-kind/source list. Future dates may be clamped upstream; do not treat a repaired value as current publication. Preserve raw values and recover employer date evidence before qualification.

ConorsCode `postedAt` and `scrapedAt`, Scholarweave `posted_at`/`first_seen_at`/`last_seen_at`, and ATS new jobs feed `posted_at`/`first_seen` are distinct events. `new_jobs.csv` means first seen in the latest run, while `jobs.csv` is accumulated history that may include closed jobs. A daily release, partition, snapshot, repository commit or source update is not a job refresh. Missing, malformed or future event dates remain unresolved; snapshot absence does not prove closure.

## Supplied JobSpy result dates

See [pinned provider evidence](workspace/sources/JOBSPY_REFERENCE.md.md) and [scraped-result review](../../workhunt-find-job-leads/references/scraped-result-review.md). The common `date_posted` output is date-only. Indeed `dateOnIndeed` is board addition; Glassdoor rounds hours to days and derives a UTC date from `ageInDays`; Bayt rows without active dates can pass its cutoff. Preserve raw event, precision, time zone and observation time rather than inventing an original publication or genuine refresh. A filter pass, export date or stored MCP record is not current freshness evidence. Explicit instructions for a new run do not rewrite historical briefs or activate deferred sources.
