# 04 — Data sources and verification register

## Primary source

UNDP Open Data Portal: https://open.undp.org/

API base URL previously identified for investigation: `https://api.open.undp.org/api/`

The following are candidate resources to verify, not a confirmed inventory of currently available endpoints.

| Resource | Candidate endpoint | Status |
|---|---|---|
| Donor index | `donor-index.json` | Pending live test |
| Annual project summary | `project_summary_{year}.json` | Pending year-by-year test |
| Donor-country index | `donor-country-index.json` | Pending live test |
| Operating-unit index | `operating-unit-index.json` | Pending live test |
| Region index | `region-index.json` | Pending live test |
| SDG index | `sdg-index.json` | Pending live test |
| Individual project records | Project-specific resource | Endpoint/schema to verify |
| Individual output records | Output-specific resource | Endpoint/schema to verify |

## Verification protocol

For every resource, record exact URL, retrieval timestamp (UTC), HTTP status, content type, size, checksum, schema, record count, years covered, financial definitions, identifier relationships, missingness, duplicate checks and applicable reuse terms.

## Historical coverage

Do not infer available study years from project start dates, closure dates or one annual file. Test the existence and comparability of each annual resource independently. Fix the study period only after verification.

## Financial definitions

Distinguish approved/estimated project budget, donor contribution, expenditure, commitment/obligation, source currency and exchange-rate basis. Similar-looking monetary fields must not be merged without documentation.

## Reproducibility

Preserve raw downloads without modification. Track scripts, retrieval metadata and documentation in Git. Avoid committing large raw data dumps unless redistribution is permitted and size is appropriate.

## Verification log

| Date | Resource | Result | Notes |
|---|---|---|---|
| Pending | API inventory | Not yet tested | Populate after live verification |