# Source code

Reusable functions belong here. Keep retrieval, transformation, network, risk and scenario logic separate.

Planned modules:
- `download_data.py`: source retrieval and manifest creation.
- `clean_data.py`: standardisation and validation.
- `network_analysis.py`: graph construction and metrics.
- `risk_analysis.py`: concentration and exposure metrics.
- `simulation.py`: deterministic funding-cut scenarios.

Scripts should use explicit input/output paths, log errors and never silently treat missing financial amounts as zero.