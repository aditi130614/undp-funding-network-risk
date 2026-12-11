# 07 — Funding-cut simulation framework

## Purpose

Estimate direct financial exposure of projects, countries and SDG portfolios to hypothetical reductions in a selected donor's recorded funding.

## Scenario calculations

For selected donor and proportional cut c, where 0 <= c <= 1:

`post_cut_funding = baseline_donor_funding * (1 - c)`

`direct_exposure = baseline_donor_funding * c`

Only records attributable to the selected donor are changed. Other donors' funding remains unchanged by default.

## Outputs

- Baseline funding attributable to selected donor.
- Amount reduced and remaining funding.
- Country, project and SDG exposure attributable to that donor.
- Updated donor shares and HHI where denominators remain meaningful.
- Baseline-versus-scenario portfolio comparisons.

## Allocation caveats

Where project/output funding maps to multiple SDGs or recipient units, do not replicate the full amount into every category and then sum it as though categories were mutually exclusive. Use source-provided allocations where available; otherwise use a clearly labelled allocation rule or present overlapping exposure.

## Assumptions

The baseline scenario assumes a proportional cut across the selected donor's observed records, other donors unchanged, no replacement funding and no model of project implementation or outcomes. Replacement-funding assumptions may be added as separate, explicitly labelled sensitivity scenarios.

## Interpretation

This is a static financial exposure simulation, not a prediction of donor behaviour, project cancellation, service disruption or development outcomes.