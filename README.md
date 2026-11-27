# Paris Metro Digital Twin

## Data sources and preparation

- `data/raw/gtfs/` contains the original Île-de-France Mobilités schedule feed used for the metro extracts.
- `data/raw/validations/` contains the original rail validation files from 2021 through 2025, grouped by year. `daily/` contains `NB_FER` counts. `hourly/` contains `PROFIL_FER` shares by time slot and day type.
- `data/processed/metro/` contains the filtered GTFS routes, trips and stop times.
- `docs/` contains the project brief and source catalog exports.

Run `python src/filter_metro.py` with pandas installed and the GTFS files in place. The script requires the three output paths to be free before regeneration. Raw and processed datasets are excluded from Git.

## Data exploration and later stages

Use `notebooks/` for exploration, `src/` for reproducible processing, `results/` for analysis outputs, and `dashboard/` for the simulation and interface.
