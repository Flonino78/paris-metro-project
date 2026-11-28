# Paris Metro Digital Twin

## Data sources and preparation

- `data/raw/gtfs/` contains the original Île-de-France Mobilités schedule feed used for the metro extracts.
- `data/raw/validations/` contains the original rail validation files from 2021 through 2025, grouped by year. `daily/` contains `NB_FER` counts. `hourly/` contains `PROFIL_FER` shares by time slot and day type.
- `data/processed/metro/` contains the filtered GTFS routes, trips and stop times.
- `docs/` contains the project brief and source catalog exports.

Run `python src/filter_metro.py` with pandas installed and the GTFS files in place. The script requires the three output paths to be free before regeneration. Raw and processed datasets are excluded from Git.

## Data exploration and later stages

Use `notebooks/` for exploration, `src/` for reproducible processing, `results/` for analysis outputs, and `dashboard/` for the simulation and interface.

## Installation

### Prerequisites

- Python 3.12 or later
- Git
- Approximately 3 GB of available disk space

### Clone the repository

    git clone https://github.com/Flonino78/paris-metro-project.git
    cd paris-metro-project

### Install dependencies

    python -m pip install -r requirements.txt

### Download and install datasets

    python setup_data.py

The script downloads and verifies the original datasets
used in this project, including the GTFS snapshot,
historical passenger validations (2021-2025), and
processed metro datasets.

Data source: Île-de-France Mobilités Open Data.

### Run the notebooks

    jupyter lab

Open the notebooks in numerical order and run their cells.

Datasets are excluded from Git and only need to be
downloaded once.

## Digital Twin

The Digital Twin provides an interactive simulation of the Paris
metro network based on official GTFS schedules.

### Features

- 16 metro lines and 321 stations.
- Date-specific service calendar.
- Continuous train position interpolation.
- Client-side JavaScript animation.
- Adjustable simulation speed.
- Interactive geographic map.
- Real-time simulated activity indicators.
- Train status, destination and next-station tooltips.

### Numerical validation

The Python and JavaScript simulation engines were compared
at nine timestamps on November 23, 2026.

| Metric | Result |
|---|---:|
| Matching aggregate indicators | 27/27 |
| Compared train positions | 2,412 |
| Mismatches | 0 |
| Maximum coordinate error | 0 degrees |
| Observed animation frequency | 30 FPS |

### Limitations

- Train positions are simulated from scheduled GTFS data.
- Trajectories use linear interpolation between stations.
- Actual delays and passenger occupancy are not represented.
- The current OpenStreetMap basemap is intended for development.