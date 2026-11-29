# Configurable manual fit policy

Apply the current user's confirmed fit policy when manually assessing or reassessing an opportunity. Read `.workhunt/profile.json.fit_policy`, its private evidence/provenance, and any `current_fit_reassessment` pointer before reusing an older score. Shared templates contain no candidate, technology list, experience assertion, adoption date or populated reassessment path.

## Select the policy explicitly

The manual `strong-fit-v1` method is available only when the private policy has `configured: true`, a nonblank `id`, `method: strong-fit-v1`, and a sourced user decision establishing its settings. Its scoring parameters are `base_score: 100`, `secondary_gap_penalty: 2` and `max_secondary_penalty: 10`. Configure `automatic_any`, `version_neutral`, the enabled `fit_blockers` and `blocking_technologies` from that user's explicit choices. A CV describes facts; it cannot choose preferences or this method. Missing or contradictory policy settings make the dependent assessment unresolved; do not silently fill them or fall back from a selected but invalid policy.

With no selected strong-fit policy, the existing legacy method remains available: enumerate distinct mandatory requirements once, credit supported fulfillment as 1 and unmet/unverified fulfillment as 0, retain all requirements in the denominator, and apply the exact 75% gate using `4*M >= 3*N`. Keep preferences outside the denominator and apply the evidence-backed degree/duration constraints. Label this method `legacy-requirement-ratio`; an incomplete description or zero denominator cannot yield its verified score. Never use it to override a selected current strong-fit policy or relabel an old score as newly calculated.

## Relevant work and any-capability alignment

Under `strong-fit-v1`, substantive work matching any one of the configured `automatic_any` capabilities establishes strong alignment. A user may explicitly include a role family as a capability; do not require every configured capability or both sides of a stack. Honor supported accepted alternatives and, when confirmed, version neutrality. Preserve separately selected software analysis, technical delivery and engineering-management tracks by their actual duties; a role title alone does not establish those duties.

Buyer deliverables, hiring intent and the actual listing control relevance. Technology tags, bidder text, seller services, generic platform categories and unrelated administrative, teaching or nonsoftware work do not establish alignment. Absence of a fit blocker alone cannot make unrelated work relevant. Search each selected capability and client-outcome term independently when the private policy allows any-capability matching. Preserve employment/project classification and the existing paid-project scope checks.

The current confirmed fit policy governs a newly authorized manual assessment, including its capability rule. Saved role/project policies, briefs and scores remain historical; do not rewrite them to claim the current choices were active earlier. Adopting a current manual policy does not activate sources, widen a search window or start a search.

## Strong-fit score and factual evidence

For aligned work, calculate `100 - min(10, 2 * secondary_gap_count)`. Count each distinct, material, still-unconfirmed secondary requirement once; do not fail an entire compound group because one part is unconfirmed. The aligned score stays between 90% and 100%. Record the requirement wording, candidate evidence and reason for each deduction.

Do not deduct for preferred requirements, repeated wording, an omission from one CV alone, supported direct user confirmations, or version/version-specific tenure covered by the confirmed version-neutral rule. Generic relevant education is not an explicit first-degree requirement. Keep unknown exact years, certifications and credentials unknown; a nonblocking requirement is not evidence that the candidate meets it. A real required capability without support after reviewing the available candidate evidence may be a secondary gap; distinguish that from a mere CV omission.

Attribute direct confirmations to the actual user statement, with date/locator if available, instead of claiming they came from the CV. Keep `met`, `unmet` and `unresolved` conclusions separate from evidence quality (`supported`, `partial`, `unknown`). This preference score is neither M/N, verified mastery, nor a probability of being hired. An aggregator/model score never replaces it.

## Only the configured fit blockers

`strong-fit-v1` supports these two categories, enabled only by explicit private policy:

1. `mandatory_first_degree_without_accepted_alternative`: an explicitly mandatory first degree that the candidate does not meet, with no accepted professional-experience alternative they meet. A supported completed qualifying degree passes. Preferred degrees, vague relevant education and supported alternatives do not block. Studies alone do not prove completion; unknown credentials remain unresolved.
2. `unmet_significant_mandatory_experience_in_listed_technology`: explicitly significant mandatory experience in a configured `blocking_technologies` entry that established candidate evidence does not meet. Preserve exact required years, substantial production-expertise wording or specialist ownership; do not invent a numerical significance cutoff.

Match exact technology identities and supported aliases, never a short name inside an unrelated longer name. Normalize an actual user typo only with clear context and retain its provenance; deduplicate repeated entries. Mentions, preferences, familiarity, integration work and an accepted alternative the candidate meets are not this blocker. Unknown significance or candidate experience is an unresolved check, not a fabricated exclusion. It prevents a claim of completed blocker clearance until resolved, without turning the item invisible.

Show any evidenced blocker separately from the numerical score; do not invent an arbitrary replacement percentage or allow a high score to clear it. Other secondary gaps use only the small deduction above. Freshness, closure, geography, history, duplicates and employment application access are independent status checks, not additional fit blockers or score deductions.

## Incomplete evidence and independent actionability

An identified discovery with actual title/description evidence of configured core work may receive a provisional strong-fit score. Record `assessment_complete: false`, `blocker_check: incomplete`, the exact evidence seen, missing sections and the score's limited basis. Do not represent it as a full-brief assessment or qualified recommendation. Without supported alignment, report `not scored` and the reason instead of inventing a percentage.

Full requirements and resolved blocker checks are needed for a completed fit decision. A completed high-fit assessment still needs the independently applicable freshness, closure, identity, geography, history and employment-route checks before qualification. Rescoring changes none of those facts. For identified paid projects, no stated explicit conflicting geographic restriction passes the available-evidence screen; proposal routes stay `not inspected`. Unknown credits, access and message fields do not suppress an otherwise qualified card or requested local draft. Employment retains its own country/work-path and exact-route checks.

## Private reassessment and complete reporting

`current_fit_reassessment` is an optional path to a private, manually reviewed overlay inside `.workhunt/`; it is null in shared templates. It is not a runtime setting. Check that the actual file belongs to the selected private workspace, its policy ID/settings agree with the current policy, and each row binds to an existing canonical opportunity identity or an explicitly evidenced alias. A missing, stale or ambiguous overlay cannot supply a current score; retain the prior assessment as historical and perform only the authorized dependent review.

For every row in an authorized reassessment, preserve the source run/row, exact identity, links and provenance, previous score/method, current policy ID/settings, current score, assessment completeness, blockers and evidence, secondary deductions, and independent actionability. Keep duplicate source rows while reconciling unique opportunity counts; never borrow another listing's requirements. Account for the entire requested row set and identify unresolved identities or missing evidence explicitly. Do not seed a fixed row count or a particular user's score in a public example.

Retain original canonical assessments, applied/declined/suppressed states, presentation history, fixed search windows and saved briefs. A current fit overlay is an attributed new view, not retroactive history, a new lead or a new freshness check. Preserve existing draft bodies and their original policy/claim provenance; do not silently regenerate drafts during rescoring. Requested draft revisions still require supported claims and unsent labels. Link-only repairs continue to preserve scores; only an explicitly requested reassessment creates a new score view.

Reports show prior versus current score/method, complete versus provisional assessment, actual blockers, small gaps and separate actionability. Use evidenced clickable links and label source-only fallbacks. Apply the current explicit report/draft threshold to the chosen score without changing qualification or submission state. Unqualified review drafts remain labeled as such and count zero qualified-new opportunities.

## Setup and runtime boundary

The CV-to-template skill may record this policy through a reviewed manual edit of the private profile, using the user's sourced instructions. Leave shared templates unchanged. The existing profile helper does not map `fit_policy` or `current_fit_reassessment` decision targets, and its validator does not validate this manual contract. Do not pass unsupported targets to it or interpret ordinary profile validation as fit-policy acceptance. Validate these fields by review against this guide; preserve existing private records and unknowns.

The automated qualifier, renderer, collector and packet helpers still use legacy requirement-ratio and stack rules. They do not read the new manual policy or overlay. Do not claim that adding fields changes their behavior, use an incompatible rejection to overrule the current manual assessment, or fabricate evidence/flags to satisfy them. Record the manual decision and helper limitation privately. Collector/notification behavior remains unchanged until separately implemented and verified.

## Review examples

| Generic case | Manual outcome under a configured strong-fit policy |
| --- | --- |
| One selected core capability and two distinct unconfirmed secondary requirements | 96%, with both deductions and their evidence shown. |
| A CV omits a capability directly confirmed by the user | No omission deduction; attribute the confirmation without inventing tenure. |
| A configured blocking technology is merely preferred | No significant-experience blocker. |
| Significant mandatory experience in a selected technology is provably unmet | Record the fit blocker separately; the score cannot clear it. |
| Candidate experience or the meaning of significance remains unknown | Unresolved blocker check, not an invented exclusion. |
| An aligned title is available but the full brief is missing | Provisional score, incomplete assessment and zero qualified count. |
| A rescored item was already applied to, closed or stale | Keep that independent state and original history. |

These examples are reasoning aids, not executed tests or populated candidate templates.
