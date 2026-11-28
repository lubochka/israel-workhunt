# ATS observation notes

Read when an exact application route uses a host below. These dated hints are adapted from the [pinned AIHawk reference](workspace/sources/AIHAWK_REFERENCE.md.md), recorded in the source integration on 2026-11-28. They describe upstream implementation observations, not current selectors, verified vacancies or permission to click through a form. Inspect the current employer, host/region, requisition and page state within the authorized isolated context. The route skill's existing decisions and qualified-login rule remain authoritative.

| ATS | What to distinguish during observation |
| --- | --- |
| Lever | The posting and `/apply` may be separate routes. A resume-upload success message is not an application receipt. Retain employer and posting ID across navigation. |
| Ashby | Autofill upload and the resume attachment may be different controls; custom questions vary by employer. Do not upload to discover the form or assume field IDs from another company. |
| Greenhouse | Retain ordinary versus EU board host and observed board ownership. An exact employer-list redirect with `error=true` can be a closure clue, but needs corroborating identity/wording. A wrong-region API 404 is not proof of closure. |
| Workday | Preserve tenant and native requisition; an account wall does not expose the application form. Use the existing qualified-login exception only with separate current vacancy-specific acceptance evidence. |
| iCIMS | Account and intermediate-looking pages may contain a final Submit action. Do not click submission controls to inspect what follows; no registration or mailbox access is implied. |
| Other/custom | Retain observed labels and identity; unsupported-host behavior is unknown, not alive by default. Never invent a known-ATS interpretation. |

Keep three evidence classes separate: explicit identity-matched closure, unresolved/inaccessible, and the exact observed open form or qualified-login evidence. CAPTCHA, 403/429, timeout, blank shell, unsupported host, HTTP 200 or a library returning `not closed` cannot upgrade the route. An identity-matched tombstone or disabled acceptance message supports closure; a route observation does not establish final server acceptance.

Use the existing [route record](../assets/record.md) for host/region, destination, matching ID, actual wording, observed fields and time. Stop before personal data entry, upload, registration, paid access or any action that might submit. If an unintended action occurs, record the actual action and uncertainty without asserting success or retrying automatically.
