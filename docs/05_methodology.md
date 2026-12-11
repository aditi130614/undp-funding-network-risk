# 05 — Methodology

## 1. Data acquisition

Retrieve official UNDP resources using documented endpoints or official bulk downloads. Preserve unmodified raw files and record retrieval metadata. Record failed requests explicitly.

## 2. Data preparation

- Parse source records without discarding identifiers.
- Standardise dates, recipient labels and donor labels.
- Retain original currencies and amounts.
- Identify the financial grain of each record.
- Resolve relationships using stable source keys.
- Document duplicate and missing-value treatment.
- Validate financial totals at the relevant reporting level.

## 3. Descriptive analysis

Describe recorded financial values by year, donor, country, region and SDG. Report the financial measure and coverage of underlying observations alongside each aggregate.

## 4. Network representation

Use a typed graph with donor, project, recipient operating-unit/country and SDG nodes. Edges represent source-supported relationships. Donor–project edges are weighted only by verified donor-level financial amounts.

Network projections (such as donor similarity through shared projects) must be distinguished from the original heterogeneous network.

## 5. Concentration measures

For a defined portfolio and consistent financial measure, donor i's share is:

`s_i = donor funding_i / total funding in the portfolio`

Herfindahl-Hirschman Index:

`HHI = sum(s_i^2)`

Use decimal shares for HHI from 0 to 1, or percentage shares for a scale from 0 to 10,000. State the scale in every output.

Effective number of donors:

`N_effective = 1 / HHI`

This is an equivalent number of equally sized donors, not a literal donor count.

## 6. Scenario analysis

For donor d and funding record r, a proportional cut c is:

`scenario_amount_r = baseline_amount_r * (1 - c)`

`exposure_r = baseline_amount_r * c`

Aggregate exposure through verified country, project and SDG mappings. Where records map to multiple SDGs or countries, avoid counting the full amount independently in every category unless the output is explicitly non-additive.

## 7. Validation and sensitivity

- Reconcile donor-level totals with source aggregates where possible.
- Compare financial measures only when definitions permit.
- Test alternative time windows.
- Assess incomplete donor and SDG mappings.
- Validate calculations with hand-worked examples and unit tests.

## 8. Interpretation

Scenario outputs are accounting exposure under hypothetical changes. They are not forecasts of donor behaviour, programme interruption or development outcomes.