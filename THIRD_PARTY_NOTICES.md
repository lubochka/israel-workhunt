# Third-party provenance and notices

Project-owned Workhunt modifications and guidance are licensed AGPL-3.0-only. The canonical project license does not replace upstream rights or provider terms.

## Shahar Bar and the Job Hunt Kit

**[Shahar Bar](https://www.linkedin.com/in/bshahar/)** is the creator of the **Job Hunt Kit**, supplied as a 17-page PDF for setting up a local job-search workflow with Claude Code. The kit is a foundational source for Workhunt's local search workflow. Workhunt's collector explicitly acknowledges adaptation from it in `scan.py`.

Credit covers the kit's profile setup, public employer-board scanning, review of matches against a CV, saved scan history, and local HTML results workflow. Appendix A supplies five files:

| Original kit file | PDF pages | Contribution documented in the kit |
| --- | --- | --- |
| `SKILL.md` | 5-6 | Profile questions, scanning, CV-based review, saved picks, reporting, and privacy guidance. |
| `scan.py` | 7-10 | Public Greenhouse, Ashby, Lever, and Comeet collection, profile filters, and per-run outputs. |
| `render.py` | 11-12 | Local results generation and comparison with earlier runs. |
| `page.html` | 13-16 | A filterable results page with new-role indicators, changes between scans, and per-role status controls. |
| `profile.example.json` | 17 | A configuration example with preferences, filters, extra boards, and search links. |

These references identify the supplied source material. Workhunt's current code and guidance include adaptations, reorganized modules, additional verification rules, and separate integrations.

The source identifies its author on page 2: "Made by Shahar Bar." It also states "Free to share." The kit separately credits **Shahar Polak** for the [who-is-hiring company directory](https://www.shaharpolak.com/who-is-hiring); that source credit is retained here.

The supplied PDF itself is not bundled in this repository. The sharing statement is positive evidence of permission to share; no explicit AGPL relicensing permission was found. This remains a licensing limitation requiring resolution before representing every inherited portion as AGPL-cleared.

## Itai Ahiraz and israel-job-search

**[Itai Ahiraz](https://www.linkedin.com/in/itai-ahiraz/)** created and shared **[israel-job-search](https://github.com/ahiraz/israel-job-search)**. Workhunt directly reuses its pinned employer directory and draws on its reference implementation for combining employer-board collection, Techmap discovery, and merged results. The inspected upstream revision is [`7e3a2a8a21c7bea967ddccf6812163ee45adc2f2`](https://github.com/ahiraz/israel-job-search/tree/7e3a2a8a21c7bea967ddccf6812163ee45adc2f2).

The repository now bundles the exact **288-record** upstream `data/companies.json` as `sources/upstream/israel-job-search/companies-7e3a2a8.json`: Comeet 168, Greenhouse 67, Ashby 27, Lever 12, SmartRecruiters 11, and Recruitee 3. Its SHA-256 is `a2cfbf275e043f0c133059f9aed54a226d8f682199d0d9e5713d15ffd24f657d`. The [source inventory](https://github.com/lubochka/israel-workhunt/blob/main/sources/upstream/israel-job-search/README.md) records the source URL, exact bytes, and retained notice.

| Contribution from israel-job-search | Evidence in the pinned upstream | Impact in Workhunt |
| --- | --- | --- |
| Employer directory and provider identifiers | `data/companies.json`; `jobsearch/companies.py` | The exact source records are bundled. `source_registry.upstream_board()` consumes their `name`, `domain`, `provider`, `token`, and `careers_url`, including the Comeet `uid::token` representation. |
| Provider coverage and collection reference | `jobsearch/adapters.py`; `jobsearch/discover.py` | The integration maps six provider families and adds SmartRecruiters and conditional Recruitee support in `adapters.py` and `scan.py`. The earlier Greenhouse, Ashby, Lever, and Comeet collector foundation remains separately credited to Shahar Bar. |
| Employer boards plus complementary Techmap discovery | `skills/find-jobs/SKILL.md`; `jobsearch/boards.py`; `jobsearch/techmap.py` | `scan.collect_boards()` combines explicitly selected sources. `TECHMAP_CATEGORIES` and `techmap_parse()` support the same 19 category feeds; Techmap remains separately attributed to Michael Lugassy. |
| Combined results with source information | `jobsearch/merge.py` | The upstream merge workflow informed Workhunt's combined discovery handling. `deduplicate_discoveries()` uses Workhunt's own identity rules and retains source observations, aliases, categories, and date provenance. |
| Source maintenance and personal additions | `jobsearch/companies.py`; `skills/update-companies/SKILL.md`; `jobsearch/discover.py` | The upstream separation of shared companies and personal additions is a reference for Workhunt's maintained registry. `maintain_workhunt_sources.py`, `build_registry()`, and `effective_boards()` import the attributed snapshot while preserving local overrides and recorded health. |

Workhunt uses its own skill interface and implementation. Its SmartRecruiters completeness checks, conditional Recruitee XML reader, registry state preservation, and fit/freshness/application/history verification are Workhunt adaptations and additions. This mapping credits the source data and integration reference without asserting that the upstream plugin, title matcher, or every adapter algorithm was imported unchanged.

The raw employer snapshot and a sanitized normalized shared seed are bundled. The seed uses uniform imported defaults and unverified health; no candidate priorities, private overrides, observed health or Techmap job data are bundled. Private registry updates remain explicit local actions, source switches are disabled in the shared profile, and a network scan requires direct current authorization plus configuration. The counts above describe the pinned source inventory; current board availability and open jobs require a separate live check.

**Upstream attribution chain:** israel-job-search's [Credits and sources](https://github.com/ahiraz/israel-job-search/blob/7e3a2a8a21c7bea967ddccf6812163ee45adc2f2/README.md#credits-and-sources) credits **[Amir Baldiga's jobsworm](https://github.com/baldiga/jobsworm)** for the board adapters and company list, and **[Michael Lugassy's Techmap](https://github.com/mluggy/techmap)** for the category job lists. Workhunt preserves these origins alongside the acknowledgement of Itai's integrated project and workflow.

The upstream **MIT notice is retained unchanged** at [sources/upstream/israel-job-search/LICENSE](sources/upstream/israel-job-search/LICENSE), including `Copyright (c) 2026 israel-job-search contributors`. The personal acknowledgement of Itai accompanies that collective copyright notice. Imported registry provenance retains the upstream repository, revision, source URL, snapshot hash, and MIT attribution.

## Amir Baldiga and Jobsworm

**Amir Baldiga's [Jobsworm](https://github.com/baldiga/jobsworm/tree/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52)** contributes the two manual source references (Workable public board and Drushim-Avodot), sixteen historical portfolio-directory links, seed-derived identity comparison data and methods adapted into eight existing skills. The [integration reference](sources/JOBSWORM_REFERENCE.md) distinguishes these contributions from current source access or opportunity verification. The upstream revision is `cee7dc5d9267bab98d9af00e2ef904f6d20e6c52`.

The unchanged [MIT notice](sources/upstream/jobsworm/LICENSE) includes `Copyright (c) 2026 Amir Baldiga`. Keep it with the comparison data and packaged references, separately from Workhunt's AGPL-3.0-only license and the Ahiraz/Techmap/TheRemoteFreelancer provenance. No upstream runtime, raw seed tokens, private records or live job dataset was imported.

The upstream [brand notice](https://github.com/baldiga/jobsworm/blob/cee7dc5d9267bab98d9af00e2ef904f6d20e6c52/docs/brand/NOTICE.md) excludes the Jobsworm name, Wormy mascot, logos and brand artwork from its open license. The name is used only to identify and credit the source; no artwork, product branding or endorsement is adopted.

## eranshmil and angular-companies-israel

**[eranshmil](https://github.com/eranshmil) and the contributors to [angular-companies-israel](https://github.com/eranshmil/angular-companies-israel)** supplied the historical Angular employer directory. Workhunt imports all **83 company rows** from revision [`3d1458950d312e9d4245c07e6a1a1bcb41cb5bdd`](https://github.com/eranshmil/angular-companies-israel/tree/3d1458950d312e9d4245c07e6a1a1bcb41cb5bdd), dated 2024-08-13, preserving their source values and 77 original Jobs URLs. The exact [README snapshot](https://github.com/eranshmil/angular-companies-israel/blob/3d1458950d312e9d4245c07e6a1a1bcb41cb5bdd/README.md) and [CC0-1.0 license](https://github.com/eranshmil/angular-companies-israel/blob/3d1458950d312e9d4245c07e6a1a1bcb41cb5bdd/LICENSE) are bundled under `sources/upstream/angular-companies-israel/` without changing their bytes or license.

This contribution is company-directory data, not upstream runtime code or current job evidence. Workhunt adds manual-route integration, explicit unchecked/unavailable states, source-attributed route/lifecycle observations and registry-overlap references. CC0 remains separate from project-owned AGPL-3.0-only material. The 83 rows do not alter the 288-board ATS seed or then-current 28-source base opportunity catalog, activate collection, or establish candidate fit, current hiring or eligibility.

## Other sources

- [TheRemoteFreelancer](https://github.com/engineerapart/TheRemoteFreelancer) informed work-location evidence research and the current resource discovery/channel classification. The pinned [README](https://github.com/engineerapart/TheRemoteFreelancer/blob/849f6c6c3b080bfbf9cd0722e72a8cfcf5aee407/README.md) credits **Codinronan** as originator and **Andy Chase** as maintainer since 2017. HN discovery is attributed to that README (HNHIRING); Arc, Scalable Path, X-Team, Gun.io and Guru are attributed to its pinned `docs/_data/sites.csv`. Its [Unlicense at revision 849f6c6c3b080bfbf9cd0722e72a8cfcf5aee407](https://github.com/engineerapart/TheRemoteFreelancer/blob/849f6c6c3b080bfbf9cd0722e72a8cfcf5aee407/LICENSE) remains separate from Workhunt's license. Selected resource names and classification are adapted with provenance; no CSV snapshot or runtime code was imported from that project, and platform-level research is not current opportunity verification.

- The optional Techmap adapter refers to Michael Lugassy's https://github.com/mluggy/techmap. Source data is ODbL-1.0; source credit and license URLs remain in adapter output. No Techmap dataset is bundled or relicensed.
- Provider names, official endpoints, attribution requirements and historical access observations are factual reference material. APIs, account access and data retention remain subject to their own terms; this project license grants no account access or data rights.

The project LICENSE was downloaded as bytes from https://www.gnu.org/licenses/agpl-3.0.txt. Canonical license references to other GPL versions and HTTP URLs remain intact.

## Career Ops

**Santiago Fernández de Valderrama and Career Ops contributors** are credited for [Career Ops](https://github.com/career-ops-hq/career-ops), inspected at [`e1987a979163147a68bdaaa6a6d0bdecc3825480`](https://github.com/career-ops-hq/career-ops/tree/e1987a979163147a68bdaaa6a6d0bdecc3825480). The full upstream MIT notice, including `Copyright (c) 2026 Santiago Fernández de Valderrama`, is retained verbatim at [sources/upstream/career-ops/LICENSE](sources/upstream/career-ops/LICENSE). Project-owned adaptations remain AGPL-3.0-only; this does not replace the retained upstream notice.

The [contribution map](sources/CAREER_OPS_REFERENCE.md) identifies exact pinned files: supported-board/provider documentation informed seven manual source candidates and endpoint references; shared evidence guidance informed supported/partial/unknown labels; employer/seed documentation informed ownership and coverage limits; LinkedIn import documentation/code informed supplied-alert identity handling; and `modes/upskill.md` informed requirement-based learning/proof plans. No upstream executable code, mailbox integration, scoring model or candidate defaults are imported. Career Ops itself credits [MadsLorentzen/ai-job-search](https://github.com/MadsLorentzen/ai-job-search) for the `/upskill` pattern; this remains preserved indirect attribution for the initial pass. The later [source/method review](sources/CAREER_REPOSITORY_ADAPTATION.md) independently pins AI Job Search and credits its exact methods; no upstream executable code is imported.

Career Ops' `employers/` registry is separately CC BY 4.0 with contribution manifests and third-party notices for other source licenses. No employer rows are imported here, no registry coverage is claimed, and the root MIT notice is not represented as licensing that mixed-source dataset. A future requested import requires its own exact provenance, applicable attribution and license review. Document-review dates and upstream provider claims are historical source evidence, not live board, endpoint, opportunity or application checks.

## AI Job Search and Community Portals

**Mads Lorentzen's [AI Job Search](https://github.com/ai-job-search-dev/ai-job-search/tree/f8934a4134a35fb5c80a268f15c271d0174c282d)** informs evidence-backed application answers, writing/form review, requested interview preparation and skill-gap guidance. Its exact [MIT notice](sources/upstream/ai-job-search/LICENSE), including Copyright (c) 2026 Mads Lorentzen, is retained.

**Mads Lorentzen and the [Community Portals contributors](https://github.com/ai-job-search-dev/community-portals/tree/24c17637c9cd226ae9df512a2f3dd352d359c8cc)** supply the Freehire and SOLID.Jobs discovery references. Their exact [MIT notice](sources/upstream/community-portals/LICENSE) remains separate from project-owned AGPL-3.0-only changes and all earlier notices.

The [source and method adaptation](sources/CAREER_REPOSITORY_ADAPTATION.md) maps exact pinned files to Workhunt guidance and preserves historical evidence limits, including the original source review's Working Nomads navigation incident. No upstream executable code, candidate profile examples, employer dataset, credentials, personal account access or automated application workflow is imported.

## Federico Elia / feder-cr and AIHawk

**Federico Elia / feder-cr and AIHawk contributors** are credited for [AIHawk / Jobs Applier AI Agent](https://github.com/feder-cr/Jobs_Applier_AI_Agent/tree/3cccf37c1a0567091d360b76e0c46366bc71e8e7), pinned to `3cccf37c1a0567091d360b76e0c46366bc71e8e7`. The exact [MIT license](sources/upstream/aihawk/LICENSE), including `Copyright (c) 2026 feder-cr`, and the complete upstream [NOTICE](sources/upstream/aihawk/NOTICE) are retained without modification.

The [contribution reference](sources/AIHAWK_REFERENCE.md) maps source discovery and date/identity/answer-evidence methods to pinned upstream files. Its 37-entry inventory records source metadata and inherited review limits; six source families join the catalog. No executable code, job rows, employer registry, candidate profile or automatic application workflow is imported. The upstream NOTICE identifies separate dataset rights, including Headcount Labs, OpenStreetMap/Overture and FDE Times; retaining it does not import those datasets or grant rights over employer postings. Project-owned adaptations remain AGPL-3.0-only while the original software, data and attribution rights remain separate.

## Cullen Watson and JobSpy

**Cullen Watson and JobSpy contributors** are credited for [speedyapply/JobSpy](https://github.com/speedyapply/JobSpy/tree/c1be997b61d6acefec8328f5f56c968ceef7e28a), pinned to `c1be997b61d6acefec8328f5f56c968ceef7e28a`. The unchanged [MIT notice](sources/upstream/jobspy/LICENSE) includes `Copyright (c) 2023 Cullen Watson`.

The [JobSpy contribution reference](sources/JOBSPY_REFERENCE.md) records provider-specific query, location, date, salary, description, URL and export limitations used in supplied-result review. LinkedIn, Indeed and Glassdoor are formalized manual references; Bayt remains deferred. No JobSpy package, source code, proxy mechanism, scraper, API/MCP adapter, supplied job export or personal record is imported. JobSpy's software license does not grant board access or listing-reuse rights. Project-owned guidance remains AGPL-3.0-only with the retained upstream notice.

## Ahmad Hassan (B-Ted) and FormFilla

**Ahmad Hassan (B-Ted) and FormFilla contributors** are credited for [AhmadHassan-BTed/FormFilla](https://github.com/AhmadHassan-BTed/FormFilla/tree/89b0bcb93b4e612ea9496b6a94a043d73c6d1fcd), pinned to `89b0bcb93b4e612ea9496b6a94a043d73c6d1fcd`. The exact upstream [MIT notice](sources/upstream/formfilla/LICENSE), including `Copyright (c) 2026 Ahmad Hassan (B-Ted)`, is retained without modification.

The [FormFilla method reference](sources/FORMFILLA_REFERENCE.md) attributes the original static source review and identifies the adapted field-label, repeated-record, option, date-precision, attachment and outcome-evidence guidance. These methods extend the existing local application workflow; FormFilla adds no opportunity source or skill identity. No upstream executable code, profile data, default answer, matching threshold, autofill or extension network/feedback action is imported. Source code capabilities and documentation discrepancies are historical review findings, not observed traffic, live form verification or a security audit. Project-owned adaptations remain AGPL-3.0-only with the original MIT notice preserved.
