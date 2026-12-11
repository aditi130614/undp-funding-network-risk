# 03 — Data dictionary and target table design

This is a **provisional schema**. Column names will be revised to match actual source fields after inspection. Preserve source fields alongside standardised fields wherever practical.

## Target relational tables

### donors

| Standard field | Meaning |
|---|---|
| donor_id | Stable source donor identifier |
| donor_name | Source donor name |
| donor_name_standard | Standardised display name |
| donor_type | Donor classification, if provided |
| donor_country_code | Donor-country code, if provided |

### projects

| Standard field | Meaning |
|---|---|
| project_id | Stable source project identifier |
| project_title | Project title |
| operating_unit_id | Recipient operating-unit identifier |
| operating_unit_name | Recipient name |
| region_id | Region identifier, if available |
| start_date / end_date | Project dates |
| project_status | Source project status |

### funding

One row per verified donor–project/output–period–financial-measure relationship, unless the source defines a different grain.

| Standard field | Meaning |
|---|---|
| funding_record_id | Source record identifier where available |
| donor_id | Donor identifier |
| project_id | Project identifier |
| output_id | Output identifier, if applicable |
| reporting_period | Period represented by record |
| financial_measure | Budget, contribution, expenditure, etc. |
| amount | Numeric source amount |
| currency | Source currency |
| amount_usd | Converted amount only when method is documented |
| source_reference | File, endpoint and source record reference |

### project_sdg

| Standard field | Meaning |
|---|---|
| project_id | Project identifier |
| output_id | Output identifier if mapping is output-level |
| sdg_id | SDG identifier |
| mapping_level | Project, output or other source-defined level |
| source_reference | Traceable source record |

## Data-quality rules

- Preserve raw source identifiers and original names.
- Keep original and standardised values separately.
- Keep amounts and currencies in source form before conversion.
- Distinguish missing, unreported, not applicable and true zero values.
- Investigate duplicates at the documented record grain.
- Test donor-level totals against source-reported aggregates where possible.
- Record whether SDG mappings are project- or output-level.
- Do not sum project-level and output-level values together if they represent the same financing.

A final dictionary will be produced after the actual schemas have been inspected.