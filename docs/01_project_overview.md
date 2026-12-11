# 01 — Project overview

## Purpose

Build a reproducible analytical tool for examining UNDP funding relationships and the financial exposure created by donor concentration.

The central unit is a documented funding relationship between a donor and a project or output for a defined period and financial measure. Projects may then be connected to recipient operating units and SDG classifications where the source supports those links.

## Intended outputs

- A documented, validated set of source and derived tables.
- Descriptive analysis of donor, country, region and SDG funding patterns.
- A typed, weighted funding network.
- Concentration and donor-dependency indicators.
- Scenario simulations for hypothetical donor funding reductions.
- An interactive Streamlit dashboard.
- A final methodology and findings report.

## Unit of analysis

The preferred funding observation is a donor–project (or donor–output) financial record with a stable source donor identifier, stable project/output identifier, reporting period, financial measure, amount, currency and source reference.

The implementation must establish whether project- or output-level records are the authoritative level for donor allocation. Aggregated project budgets must not be divided among donors without evidence.

## Initial scope

| Dimension | Decision |
|---|---|
| Geography | Global coverage of recipient units present in valid records |
| Donors | All identifiable donors with usable financial links |
| SDGs | All mapped SDGs, retaining mapping level and provenance |
| Years | Pending historical availability and comparability checks |
| Financial measure | Pending source-field review; contributions preferred for donor-flow analysis |
| Currency | Preserve source currency and document conversions |

## Out of scope unless supported by data

- Causal claims about donor withdrawal and development outcomes.
- Estimation of unmet development need from funding totals alone.
- Claims of formal donor collaboration based only on shared countries.
- Treating project budgets as donor contributions.