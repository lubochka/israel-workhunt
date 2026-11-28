# Employer source maintenance

The shared seed contains 288 public boards from the pinned MIT-licensed `israel-job-search` snapshot: 168 Comeet, 67 Greenhouse, 27 Ashby, 12 Lever, 11 SmartRecruiters and 3 Recruitee. It is separate from the 37 effective manual discovery sources: the 35-source base, preserving all previous 28 entries and adding seven Career Ops candidates, plus two unverified employment-board supplements. Imported enabled/priority fields are uniform defaults, not a candidate's choices; health starts unverified.

The exact snapshot is [companies-7e3a2a8.json](upstream/israel-job-search/companies-7e3a2a8.json), revision `7e3a2a8a21c7bea967ddccf6812163ee45adc2f2`, SHA-256 `a2cfbf275e043f0c133059f9aed54a226d8f682199d0d9e5713d15ffd24f657d`. The [MIT license](upstream/israel-job-search/LICENSE) remains unchanged. Comeet `uid::token` values are public board identifiers from this snapshot.

Profiles explicitly enable the registry and select its shared relative path. Runtime resolution first reads a private registry at that path if present, otherwise the selected shared release seed. Private `.workhunt/sources/employer-overrides.json` supports board corrections/additions; copy the empty [override template](employer-overrides.template.json). Private `source_health_file` holds actual observations and retains last-success evidence across later failures. No real observed health or candidate priorities are distributed.

Run `python tools/maintain_workhunt_sources.py --workspace PATH --snapshot sources/upstream/israel-job-search/companies-7e3a2a8.json --dry-run` for a local comparison. `--apply` writes a private registry; `--check` reports whether another import would change it. Imports preserve local metadata and mark missing upstream entries instead of deleting them. An upstream network refresh is separate, explicit work. No network refresh was performed to build this release.

Techmap exposes 19 category feeds when explicitly configured. Its title-only rows remain provisional discovery evidence; dates retain their provenance. Public source availability never substitutes for fit, freshness, geography, exact application-route or history checks.

The pinned Jobsworm seed has 289 rows and 283 distinct provider/region/tenant keys, all present in the unchanged public 288-board seed. The [comparison receipt and methods](JOBSWORM_REFERENCE.md) retain six duplicate groups, seven historical domain-gap resolutions and Amir Baldiga's MIT credit. Preserve the five registry-only keys and private overrides/health; shared historical identity does not prove current ownership, live access or a particular opportunity.

Manual recovery metadata in [MANUAL_DISCOVERY.md](MANUAL_DISCOVERY.md) is separate from the maintained 288-board registry. A documented career-page alternative neither changes a tenant nor proves collector health. Only separately authorized observed runs write private health, retaining prior success.

## Separate manual employer directory

The [Angular employer directory](ANGULAR_COMPANIES_ISRAEL.md) adds 83 records from pinned [eranshmil/angular-companies-israel](https://github.com/eranshmil/angular-companies-israel/tree/3d1458950d312e9d4245c07e6a1a1bcb41cb5bdd), under CC0-1.0, to `manual-discovery.json`. It preserves the seven existing manual recovery records, for 90 total, and uses the existing manual employer selector rather than a collector input or ATS import. The 21 supplied bounded route/lifecycle observations and 62 unchecked entries remain distinct; directory membership is not a current vacancy, capability/role match, work-location clearance or application route.

The directory's 14 company overlaps with the registry are references, including only three historical exact provider/tenant matches; no tenant is replaced. Follow the active saved `other` window, normally 24 hours for a new run. A registry extension requires an explicitly configured saved manual window and independently evidenced exact current opportunity membership in that board. Directory membership or company/tenant overlap supplies neither condition. Existing registry data, private overrides and source-health records remain unchanged.
