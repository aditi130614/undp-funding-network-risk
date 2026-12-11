# Data directory

## Raw data

Place unmodified source downloads in `raw/`. Do not edit raw files manually. Record retrieval timestamp, source URL, response metadata and checksum in a data acquisition manifest.

## Processed data

Place reproducibly derived datasets in `processed/`. Each processed file should be traceable to its sources, script/notebook version, transformations, data grain, financial measure, currency and retrieval date.

## Version control

Large raw files and restricted material should not be committed. The repository tracks documentation and lightweight placeholders. Follow source reuse terms when deciding whether derived datasets can be redistributed.