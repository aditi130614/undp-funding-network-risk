# UNDP Funding Flow Network & Systemic Risk Detector

**Mapping development-finance relationships, donor concentration and funding-cut exposure**

> Independent analytical project using publicly available UNDP information. This is not an official UNDP product.

## Project overview

Development programmes are financed through relationships among donors, projects, recipient countries and development priorities. Aggregate funding totals can hide structural features: some countries or programme areas may rely on a narrow donor base, while others have more diversified funding relationships.

This project aims to build a reproducible framework to:

1. Organise UNDP project and financial information into traceable donor–project–country–SDG relationships.
2. Describe funding distribution across donors, recipient countries, regions and Sustainable Development Goals (SDGs).
3. Use network analysis to examine connectivity and shared funding portfolios.
4. Measure donor concentration and financial exposure using transparent indicators.
5. Simulate hypothetical reductions in donor funding and estimate direct financial exposure.

Weighted donor-to-project links will only be created when donor-level amounts can be supported by source records. Project budgets, donor contributions, expenditure and commitments will not be treated as interchangeable.

## Research questions

- How is recorded UNDP funding distributed across donors, projects, recipient countries and SDGs?
- How concentrated is funding within each recipient country, region or SDG portfolio?
- Which donors have the broadest or most financially significant connections in the observed project network?
- Which countries and development areas have the greatest exposure to reductions in funding from individual donors?
- How do hypothetical donor funding reductions change the portfolio's funding distribution and concentration?

## Scope and study period

- **Geography:** All recipient countries and territories represented in valid selected UNDP records.
- **Donors:** All identifiable donors with usable funding relationships.
- **Development priorities:** SDGs where valid project- or output-level mappings are available.
- **Study period:** To be finalised after historical availability, financial definitions and reporting consistency have been verified.
- **Financial measure:** To be selected after reviewing source definitions; donor-level contributions are preferred for donor-flow analysis.

The analysis will distinguish a record's reporting period from a project's start and end dates.

## Analytical workflow

1. Source verification: inspect official documentation, endpoints, available years, schemas and financial definitions.
2. Data acquisition: download source files and preserve raw copies with retrieval metadata.
3. Data engineering: standardise identifiers, dates, currencies and classifications; document missingness and duplicates.
4. Exploratory analysis: describe portfolio totals, donor participation, country coverage, SDG mappings and temporal patterns.
5. Network construction: build a typed network linking donors, projects, countries and SDGs using verified relationships.
6. Risk analysis: calculate donor shares, top-donor shares, HHI and effective number of donors at defined analytical levels.
7. Scenario analysis: apply transparent funding-reduction assumptions and trace exposure through observed funding links.
8. Dashboard and reporting: present filters, charts, network views, scenario outputs, methods and limitations.

## Repository structure

```text
.
├── README.md
├── docs/                 # Research design, data dictionary and methods
├── data/
│   ├── raw/              # Unmodified source files (not committed)
│   └── processed/        # Derived tables (not committed by default)
├── notebooks/            # Exploration and analytical development
├── src/                  # Reusable Python modules and scripts
├── app/                  # Streamlit application
├── outputs/
│   ├── figures/
│   └── tables/
├── reports/              # Findings and final report
├── tests/                # Data and calculation checks
└── requirements.txt
```

## Technology

Python, Requests, pandas, NumPy, SciPy, NetworkX, Plotly, Streamlit, Jupyter, pytest and Git/GitHub. Dependencies will be refined as implementation develops.

## Methodological principles

- **Traceability:** preserve source identifiers and record the origin of each derived field.
- **Financial validity:** keep budgets, contributions, expenditures and commitments separate unless source documentation justifies a transformation.
- **No invented edges:** do not infer donor-to-project amounts from project totals.
- **Missing is not zero:** distinguish missing, unreported, not applicable and true zero values.
- **Allocation discipline:** avoid double-counting where project/output records map to multiple SDGs or countries.
- **Reproducibility:** document download, cleaning, analysis and simulation steps.
- **Careful interpretation:** funding-cut scenarios estimate accounting exposure under stated assumptions; they do not predict programme cancellation or development outcomes.

## Project status

**Current stage: repository setup and source verification.**

- [x] Create public GitHub repository
- [x] Establish initial documentation structure
- [ ] Verify current UNDP API and bulk-download documentation
- [ ] Confirm annual summary availability and schema
- [ ] Identify donor-level financial fields in project/output records
- [ ] Finalise study period and financial measure
- [ ] Build reproducible download pipeline
- [ ] Clean and validate relational tables
- [ ] Complete exploratory and network analysis
- [ ] Implement concentration and scenario analysis
- [ ] Build Streamlit dashboard
- [ ] Publish final methodology and findings

## Data source and attribution

Primary planned source: [UNDP Open Data](https://open.undp.org/).

Exact API endpoints, bulk-download resources, retrieval dates, data definitions and applicable reuse terms will be recorded in [docs/04_data_sources.md](docs/04_data_sources.md) after verification. UNDP source material will be attributed according to the terms stated by the source.

## Limitations

The project depends on the coverage, definitions, completeness and update practices of underlying UNDP records. Donor-level allocations, SDG mappings and time coverage may differ across records and years. Limitations identified during validation will be documented before results are interpreted.

## Disclaimer

This is an independent analytical project. It is not produced, approved or endorsed by the United Nations Development Programme (UNDP). Results describe the data and assumptions used and should not be interpreted as official UNDP financial statements or forecasts.

## License

Original code and documentation in this repository are licensed under the MIT License. Third-party data remain subject to their own terms and attribution requirements.
