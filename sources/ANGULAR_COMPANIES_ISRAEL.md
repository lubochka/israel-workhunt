# Angular companies in Israel: employer discovery directory

Workhunt imports all **83 company records** from [eranshmil/angular-companies-israel](https://github.com/eranshmil/angular-companies-israel) into the existing `employer_fallbacks` section of [manual-discovery.json](manual-discovery.json). This adds traceable manual employer discovery routes to the seven existing recovery records, for **90 employer records** in that file. It leaves the **288 ATS registry entries** unchanged and remains separate from the current **35 base opportunity-source identities**. This is employer/product-company discovery; upstream excludes freelancers, consultancies, software contractors and open-source projects. It adds no paid-project marketplaces or paid-project catalog identities.

The directory is historical source material: its pinned revision is dated **2024-08-13**, and the import/review date is **2026-11-28**. Its Angular membership, locations and hiring marks do not prove current openings, configured capability or role fit, current locations, work-location eligibility, vacancy freshness or an available application form. The bounded route observations below were supplied by the [original Workhunt import](https://github.com/lubochka/workhunt/commit/6111fc6201f6f87572520f9778f778daa8947172); this public transfer retains their dates and limits without independently rechecking live boards.

## Provenance and contribution

Credit **[eranshmil](https://github.com/eranshmil) and the contributors to angular-companies-israel** for the company directory. Upstream declares **CC0-1.0**. Workhunt contributes the manual-route integration, explicit evidence states, registry-overlap references and bounded recovery/lifecycle notes. This source has its own `employer_directory_provenance` block; the existing TheRemoteFreelancer `directory_provenance`, Ahiraz registry and Techmap provenance retain their separate attribution.

| Provenance item | Value |
| --- | --- |
| Pinned revision | [`3d1458950d312e9d4245c07e6a1a1bcb41cb5bdd`](https://github.com/eranshmil/angular-companies-israel/tree/3d1458950d312e9d4245c07e6a1a1bcb41cb5bdd) |
| Revision timestamp | `2024-08-13T11:07:04Z` |
| Exact README snapshot | [README-3d14589.md](upstream/angular-companies-israel/README-3d14589.md) |
| README Git blob SHA-1 | `ca3c26d4c6feb661bf1bb9ac0f4f6c3147172f8f` |
| README SHA-256 | `fca39b9d356c29425d2311821de5e9473b55390d6d23b6cfc5864117bf48f3ef` |
| Exact upstream license | [LICENSE](upstream/angular-companies-israel/LICENSE) |
| License Git blob SHA-1 | `0e259d42c996742e9e3cba14c677129b2c1b6311` |
| License SHA-256 | `a2010f343487d3f7618affe54f789f5487602331c0a8d03f49e9a7c547cf0499` |
| Imported/reviewed on | `2026-11-28`; exact observation timestamps were not retained |

The pinned README and license retain their exact bytes. The README refers to upstream artwork and other relative resources that are not imported; use its pinned upstream link when those are needed. Every maintained row preserves its exact parsed `upstream_record`, including homepage literals, aliases, hiring markers, locations, reference links and all **77 original Jobs URLs**. The six originally missing Jobs links are Ayyeka, Craft.io, deepchecks, Graduway, Home365 and Solitics. All six now have a documented candidate or navigation route; this does not make all six boards accessible. Finastra's historical `refreshFacet` URL remains in provenance and as a disabled route.

## Counts and evidence limits

| Category | Count | Meaning |
| --- | ---: | --- |
| Imported companies | 83 | One record per upstream company, including unavailable and review-only entries. |
| Originally supplied Jobs links / missing Jobs links | 77 / 6 | All originals retained, including malformed or superseded links. |
| Companies with bounded route/lifecycle evidence / unchecked companies | 21 / 62 | Evidence ranges from opened careers pages to search results, access failures and third-party lifecycle reports. Not 21 verified boards. |
| Companies with at least one enabled manual route / all routes disabled | 77 / 6 | Enabled permits a later authorized manual discovery attempt only. Disabled rows remain in the catalog for review/provenance. |
| Existing registry company overlaps / unmatched companies | 14 / 69 | Company name/domain overlap is not proof of the same live ATS tenant. |
| Historical exact provider/tenant matches | 3 | Artlist, Claroty and Transmit Security; current vacancy membership still needs evidence. |

`verification.checked_on` records the bounded review date; unchecked rows retain null dates. `manual_routes[].verification_status` distinguishes what happened at each URL/method. `not_checked_with_isolated_browser` explicitly means that recovery method has not been tried. Opened corporate/navigation pages, official search results, unreadable ATS content and HTTP failures do not establish complete board coverage or zero opportunities. No specific role, publication event, country eligibility or application acceptance was assessed in this import, and `board_availability` remains unverified.

Selected review decisions are retained in the JSON with their evidence URLs:

- AudioCodes uses the observed `/careers` redirect target and separately corrects the upstream homepage literal `link`. Craft.io, deepchecks, Home365 and Solitics have opened official careers pages. Deepchecks' Check Point wording is recorded as a relationship requiring further interpretation.
- Ayyeka's official About navigation is enabled for recovery, while its employer-linked Breezy URL is disabled after a 404. Finastra and Graduway/Gravyty have official navigation links but unreadable ATS public-page results; isolated-browser recovery is available as an unchecked method. Graduway's presence among Gravyty products is a relationship, not a merged alias/ATS identity.
- AutoLeadStar/Fullpath has official rebrand search evidence. 888/evoke routes have official search-result evidence and require opportunity-level deduplication. Vdoo/JFrog is an acquisition relationship with all routes disabled pending board/identity review.
- Codefresh's exact upstream careers URL redirected to Octopus Deploy's opened careers page. Vulcan's related acquirer Tenable has an opened careers page; the old Vulcan response was stale cached content. These acquisitions do not prove shared ATS identities.
- Intelligo's old Greenhouse link returned 404; its opened official careers page links back to the company and displays Teamtailor attribution. Contentsquare's official careers navigation opened; the upstream Lever `department=RD` query remains intact with its public-page 403 and unchecked isolated-browser alternative.
- Zebra Medical Vision has an official Nanox.AI rebrand announcement, but the related Nanox careers page returned 403; only search discovery is enabled. Allegro AI is not silently replaced by ClearML: the identity mapping is unresolved. Guardicore/Akamai and Illusive/Proofpoint retain acquisition evidence with disabled inaccessible legacy routes and no invented replacement boards.
- Skybox Security is disabled because industry company Tufin reported its closure; this is not Skybox's own confirmation. Reali is disabled after its exact careers URL returned 404 and restructuring adviser Force 10 Partners described an out-of-court wind down. Both historical rows remain for review rather than disappearing.

## Use through the existing manual discovery path

The existing loader in `skills/workhunt-search/scripts/discovery_routes.py` reads `employer_fallbacks` from this same JSON and supports exact `--employer` names or stable IDs. It does not collect these pages or add them to the ATS registry. During a later authorized manual/planning task, either read the rows directly or use the existing offline selector, for example:

```text
python skills/workhunt-search/scripts/discovery_routes.py WORKSPACE --employer "Craft.io"
python skills/workhunt-search/scripts/discovery_routes.py WORKSPACE --employer angular_israel_finastra
```

These examples support explicitly authorized offline planning; they do not invoke a live search. The CLI selector returns catalog rows even when `selected_for_search` is false; the existing fallback planner skips each route with `enabled:false`. Therefore every withheld row has **all routes disabled**, rather than relying only on the top-level flag. Do not treat a selected record as proof of an active search source. Aliases are metadata; the employer CLI matches the displayed name or stable ID, not the alias list.

Use the ordered enabled URL/method pairs, follow [bounded recovery](MANUAL_DISCOVERY.md#bounded-recovery-from-access-failures), retain functional queries and record per-employer evidence. `public_search` means the URL is a search target with a supplied query; it does not claim its page opened. An isolated browser must be fresh and agent-owned. No personal browser session, credentials, guessed ATS/API tokens, accounts, subscriptions or external submissions are introduced.

The directory's manual source group is `manual_employer_directory`. Use the active saved brief's `other` window, normally **24 hours for a new run**; directory metadata does not override saved bounds. An extended registry window requires both an explicitly configured window in that saved manual brief and independently evidenced exact current opportunity membership in an existing `employer_registry` board. Import membership, company overlap and historical provider/tenant equality alone grant no extension. Directory revision, import/review time and old hiring markers are never vacancy publication or refresh events. Profile, collector/notification policy and saved runs remain unchanged.

Before recommending any discovered opportunity, read its full description and exact response route, apply the configured capability/role and current private work-location policy gates, establish a qualifying publication/refresh event, and check canonical history. Company overlaps, acquisitions and related group pages do not merge jobs or turn a previously reported opportunity into a new one.

## Company reference

This table is generated from the maintained Angular rows in `manual-discovery.json`; their JSON contains all routes, disabled alternatives, exact original values and evidence URLs. Locations are copied historical labels, including the old `Remote` labels, and do not establish present work eligibility. The three exact-tenant annotations compare the pinned directory with the existing registry, not today's live ATS state.

| Company and stable selector ID | Upstream location (historical) | Preferred discovery route | Evidence state on 2026-11-28 | Existing registry overlap |
| --- | --- | --- | --- | --- |
| 10Bis — `angular_israel_10bis` | Tel Aviv | [public_page](https://careers.takeaway.com/global/en/c/it-product-jobs) | Unchecked upstream route | None identified |
| 888 Holdings — `angular_israel_888_holdings` | Herzliya | [public_search](https://jobs.888.com/) | Review: official search results only | None identified |
| Algopix — `angular_israel_algopix` | Tel Aviv | [public_page](https://algopix.com/jobs) | Unchecked upstream route | None identified |
| Allegro AI — `angular_israel_allegro_ai` | Tel Aviv | None enabled; [historical row](https://github.com/eranshmil/angular-companies-israel/blob/3d1458950d312e9d4245c07e6a1a1bcb41cb5bdd/README.md#L35) | Review: unresolved identity; disabled | None identified |
| Apple — `angular_israel_apple` | Herzliya | [public_page](https://jobs.apple.com/en-us/search?sort=relevance&location=israel-ISR&team=apps-and-frameworks-SFTWR-AF) | Unchecked upstream route | None identified |
| Artlist — `angular_israel_artlist` | Ra'anana | [public_page](https://comeet.com/jobs/artlist/85.003) | Unchecked upstream route | `comeet::85.003` (historical exact tenant) |
| AudioCodes — `angular_israel_audiocodes` | Or Yehuda / Beer Sheva / Haifa | [public_page](https://www.audiocodes.com/careers) | Checked careers page; roles unverified | None identified |
| AutoLeadStar — `angular_israel_autoleadstar` | Jerusalem | [public_search](https://www.fullpath.com/careers/) | Review: official search results only | `comeet::54.002` (company only) |
| Ayyeka — `angular_israel_ayyeka` | Jerusalem | [public_page](https://www.ayyeka.com/about) | Review: About opened; linked board 404 | None identified |
| Beaconcure — `angular_israel_beaconcure` | Tel Aviv | [public_page](https://beaconcure.com/careers) | Unchecked upstream route | None identified |
| Belong — `angular_israel_belong` | Bnei Atarot | [public_page](https://belong.life/jobs/) | Unchecked upstream route | None identified |
| Britannica Knowledge Systems — `angular_israel_britannica_knowledge_systems` | Tel Aviv | [public_page](https://britannica-ks.com/careers) | Unchecked upstream route | None identified |
| ChargeAfter — `angular_israel_chargeafter` | Ramat Gan | [public_page](https://comeet.com/jobs/chargeafter/C5.004) | Unchecked upstream route | None identified |
| City Hive — `angular_israel_city_hive` | Tel Aviv | [public_page](https://cityhive.net/careers) | Unchecked upstream route | None identified |
| Claroty — `angular_israel_claroty` | Tel Aviv | [public_page](https://comeet.com/jobs/Claroty/F2.004) | Unchecked upstream route | `comeet::f2.004` (historical exact tenant) |
| Codefresh — `angular_israel_codefresh` | Tel Aviv | [public_page](https://octopus.com/company/careers) | Checked redirect/careers page; roles unverified | None identified |
| Contentsquare — `angular_israel_contentsquare` | Tel Aviv | [public_page](https://contentsquare.com/careers/) | Checked careers navigation; ATS page 403 | None identified |
| Convizit — `angular_israel_convizit` | Tel Aviv | [public_page](https://convizit.com/careers) | Unchecked upstream route | None identified |
| Craft.io — `angular_israel_craft_io` | Tel Aviv | [public_page](https://craft.io/careers/) | Checked careers page; roles unverified | None identified |
| CyberArk — `angular_israel_cyberark` | Petah Tikva | [public_page](https://careers.cyberark.com) | Unchecked upstream route | None identified |
| Cyberbit — `angular_israel_cyberbit` | Ra'anana | [public_page](https://cyberbit.com/company/careers) | Unchecked upstream route | None identified |
| Cybereason — `angular_israel_cybereason` | Tel Aviv | [public_page](https://cybereason.com/company/careers) | Unchecked upstream route | None identified |
| CyberProof — `angular_israel_cyberproof` | Tel Aviv | [public_page](https://cyberproof.com/career-opportunities) | Unchecked upstream route | None identified |
| Datorama — `angular_israel_datorama` | Tel Aviv | [public_page](https://salesforce.wd1.myworkdayjobs.com/datorama) | Unchecked upstream route | None identified |
| deepchecks — `angular_israel_deepchecks` | Tel Aviv | [public_page](https://deepchecks.com/careers/) | Checked careers page; roles unverified | None identified |
| driivz — `angular_israel_driivz` | Hod Hasharon | [public_page](https://driivz.com/careers) | Unchecked upstream route | `comeet::c4.00b` (company only) |
| Elevation — `angular_israel_elevation` | Tel Aviv | [public_page](https://comeet.com/jobs/elevation/E4.007) | Unchecked upstream route | None identified |
| Essence Group — `angular_israel_essence_group` | Herzliya | [public_page](https://www.essence-grp.com/about/careers/) | Unchecked upstream route | None identified |
| eToro — `angular_israel_etoro` | Bnei Brak | [public_page](https://etoro.com/about/careers) | Unchecked upstream route | `comeet::41.009` (company only) |
| Finastra — `angular_israel_finastra` | Kfar Saba | [isolated_browser](https://finastra.wd3.myworkdayjobs.com/FINC) | Review: official link; unreadable ATS | None identified |
| Forescout — `angular_israel_forescout` | Tel Aviv | [public_page](https://forescout.com/company/careers/open-positions) | Unchecked upstream route | None identified |
| Fortinet — `angular_israel_fortinet` | Herzliya | [public_page](https://fortinet.com/corporate/careers) | Unchecked upstream route | None identified |
| Genoox — `angular_israel_genoox` | Tel Aviv | [public_page](https://genoox.com/careers) | Unchecked upstream route | None identified |
| GetPackage — `angular_israel_getpackage` | Rishon LeZion | [public_page](https://getpackage.com/jobs) | Unchecked upstream route | None identified |
| Graduway — `angular_israel_graduway` | Ra'anana | [isolated_browser](https://gravyty.bamboohr.com/careers) | Review: official link; unreadable ATS | None identified |
| Guardicore — `angular_israel_guardicore` | Tel Aviv | None enabled; [historical row](https://github.com/eranshmil/angular-companies-israel/blob/3d1458950d312e9d4245c07e6a1a1bcb41cb5bdd/README.md#L67) | Review: acquired; careers unchecked; disabled | None identified |
| Home365 — `angular_israel_home365` | Ramat Gan | [public_page](https://www.home365.co/jobs/) | Checked careers page; roles unverified | None identified |
| HP — `angular_israel_hp` | Nes Ziona | [public_page](https://jobs.hp.com/en-us/?prefilters=none&CloudSearchLocation=Israel&CloudSearchValue=angular) | Unchecked upstream route | None identified |
| Illusive Networks — `angular_israel_illusive_networks` | Tel Aviv | None enabled; [historical row](https://github.com/eranshmil/angular-companies-israel/blob/3d1458950d312e9d4245c07e6a1a1bcb41cb5bdd/README.md#L70) | Review: acquired; careers unchecked; disabled | None identified |
| Intelligo Group — `angular_israel_intelligo_group` | Petah Tikva | [public_page](https://careers.intelligo.ai/) | Checked careers page; old board 404 | None identified |
| ironSource — `angular_israel_ironsource` | Tel Aviv | [public_page](https://company.ironsrc.com/careers) | Unchecked upstream route | None identified |
| Lightico — `angular_israel_lightico` | Tel Aviv | [public_page](https://lightico.com/careers) | Unchecked upstream route | None identified |
| LitiGate — `angular_israel_litigate` | Tel Aviv | [public_page](https://litigate.ai/careers) | Unchecked upstream route | None identified |
| LocusView — `angular_israel_locusview` | Herzliya | [public_page](https://locusview.com/careers) | Unchecked upstream route | None identified |
| Matific — `angular_israel_matific` | Ramat Gan | [public_page](https://comeet.com/jobs/matific/62.000) | Unchecked upstream route | None identified |
| Millennium — `angular_israel_millennium` | Ramat Gan | [public_page](https://mlp.com/job-listings/information-technology) | Unchecked upstream route | None identified |
| Morphisec — `angular_israel_morphisec` | Be'er Sheva | [public_page](https://morphisec.com/careers) | Unchecked upstream route | `comeet::65.00c` (company only) |
| Next Insurance — `angular_israel_next_insurance` | Kfar Saba | [public_page](https://nextinsurance.com/careers) | Unchecked upstream route | None identified |
| NoviSign — `angular_israel_novisign` | Kfar Saba | [public_page](https://novisign.com/about/careers) | Unchecked upstream route | None identified |
| NVIDIA — `angular_israel_nvidia` | Yokneam | [public_page](https://nvidia.wd5.myworkdayjobs.com/en-US/NVIDIAExternalCareerSite) | Unchecked upstream route | None identified |
| Optimove — `angular_israel_optimove` | Tel Aviv | [public_page](https://optimove.com/careers) | Unchecked upstream route | `greenhouse:us:optimove` (company only) |
| Otoma — `angular_israel_otoma` | Tel Aviv | [public_page](https://otoma.com/careers) | Unchecked upstream route | None identified |
| Parametrix Insurance — `angular_israel_parametrix_insurance` | Tel Aviv | [public_page](https://parametrixinsurance.com/careers) | Unchecked upstream route | None identified |
| Pecan — `angular_israel_pecan` | Tel Aviv | [public_page](https://pecan.ai/careers) | Unchecked upstream route | None identified |
| Project Verte — `angular_israel_project_verte` | Rishon LeZion | [public_page](https://projectverte.com/careers) | Unchecked upstream route | None identified |
| proteanTecs — `angular_israel_proteantecs` | Tel Aviv | [public_page](https://proteantecs.com/careers) | Unchecked upstream route | `comeet::d5.00e` (company only) |
| Ravin — `angular_israel_ravin` | Haifa | [public_page](https://ravin.ai/careers) | Unchecked upstream route | None identified |
| Reali — `angular_israel_reali` | Tel Aviv | None enabled; [historical row](https://github.com/eranshmil/angular-companies-israel/blob/3d1458950d312e9d4245c07e6a1a1bcb41cb5bdd/README.md#L89) | Review: 404 and adviser wind-down report; disabled | None identified |
| Remarkety — `angular_israel_remarkety` | Remote | [public_page](https://remarkety.com/category/jobs) | Unchecked upstream route | None identified |
| Riskified — `angular_israel_riskified` | Tel Aviv | [public_page](https://riskified.com/careers) | Unchecked upstream route | `greenhouse:us:riskified` (company only) |
| SeaLights — `angular_israel_sealights` | Remote | [public_page](https://sealights.io/careers) | Unchecked upstream route | None identified |
| SentinelOne — `angular_israel_sentinelone` | Tel Aviv | [public_page](https://sentinelone.com/jobs) | Unchecked upstream route | None identified |
| Shield — `angular_israel_shield` | Ramat Gan | [public_page](https://shieldfc.com/careers) | Unchecked upstream route | None identified |
| Siemplify — `angular_israel_siemplify` | Tel Aviv | [public_page](https://www.siemplify.co/careers) | Unchecked upstream route | None identified |
| Skybox Security — `angular_israel_skybox_security` | Herzliya | None enabled; [historical row](https://github.com/eranshmil/angular-companies-israel/blob/3d1458950d312e9d4245c07e6a1a1bcb41cb5bdd/README.md#L96) | Review: Tufin reported closure; disabled | None identified |
| Skyline Robotics — `angular_israel_skyline_robotics` | Tel Aviv | [public_page](https://skylinerobotics.com/careers) | Unchecked upstream route | None identified |
| Solitics — `angular_israel_solitics` | Tel Aviv | [public_page](https://solitics.com/careers/) | Checked careers page; roles unverified | None identified |
| Source Defense — `angular_israel_source_defense` | Rosh Haayin | [public_page](https://sourcedefense.com/company/careers) | Unchecked upstream route | None identified |
| Stanley Black & Decker — `angular_israel_stanley_black_decker` | Ness Ziona | [public_page](https://stanleyhealthcare.com/careers) | Unchecked upstream route | None identified |
| Tastewise — `angular_israel_tastewise` | Tel Aviv | [public_page](https://tastewise.io/careers) | Unchecked upstream route | None identified |
| Thales — `angular_israel_thales` | Petah Tikva | [public_page](https://jobs.thalesgroup.com/search-jobs/israel) | Unchecked upstream route | None identified |
| Tracxpoint — `angular_israel_tracxpoint` | Haifa | [public_page](https://tracxpoint.com/careers) | Unchecked upstream route | None identified |
| Transmit Security — `angular_israel_transmit_security` | Tel Aviv | [public_page](https://boards.greenhouse.io/transmitsecurity) | Unchecked upstream route | `greenhouse:us:transmitsecurity` (historical exact tenant) |
| UVeye — `angular_israel_uveye` | Tel Aviv | [public_page](https://uveye.com/careers/) | Unchecked upstream route | `comeet::92.00f` (company only) |
| Varonis — `angular_israel_varonis` | Herzliya | [public_page](https://info.varonis.com/careers) | Unchecked upstream route | None identified |
| Vdoo — `angular_israel_vdoo` | Tel Aviv | None enabled; [historical row](https://github.com/eranshmil/angular-companies-israel/blob/3d1458950d312e9d4245c07e6a1a1bcb41cb5bdd/README.md#L107) | Review: official search results only; disabled pending identity review | None identified |
| Vulcan — `angular_israel_vulcan` | Tel Aviv | [public_page](https://www.tenable.com/careers) | Checked related-parent careers; ATS identity unverified | None identified |
| WalkMe — `angular_israel_walkme` | Tel Aviv | [public_page](https://walkme.com/careers) | Unchecked upstream route | `lever:us:walkme` (company only) |
| WAY2VAT — `angular_israel_way2vat` | Tel Aviv | [public_page](https://way2vat.com/careers) | Unchecked upstream route | None identified |
| Yotpo — `angular_israel_yotpo` | Tel Aviv | [public_page](https://yotpo.com/jobs) | Unchecked upstream route | `greenhouse:us:yotpo` (company only) |
| Zebra Medical Vision — `angular_israel_zebra_medical_vision` | Shefayim | [public_search](https://www.nanox.vision/careers/) | Review: official result; page 403 | None identified |
| Zemingo — `angular_israel_zemingo` | Lod, Herzliya | [public_page](https://zemingo.com/join) | Unchecked upstream route | `comeet::80.005` (company only) |
| ZoomInfo — `angular_israel_zoominfo` | Ra'anana | [public_page](https://zoominfo.com/about/careers) | Unchecked upstream route | None identified |
