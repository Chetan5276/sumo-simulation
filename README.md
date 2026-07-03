# SUMO Traffic Simulation

SUMO network definitions, trip files, and analysis notebooks for OD estimation and synthetic traffic data.

> Install [Eclipse SUMO](https://eclipse.dev/sumo/) separately for `sumolib` / `traci`.

## Setup

```bash
pip install -r requirements.txt
```

## Layout

- `network/` — `edges.edg.xml`, `nodes.nod.xml`, Sioux Falls GraphML and network image
- `trips/` — daily trip XML files (`day1.trips.xml` … `day30.trips.xml`)
- `notebooks/` — OD estimation, synthetic data generation, Sioux Falls benchmark

## Notebooks

| Notebook | Description |
|----------|-------------|
| `Sioux-Falls-Data.ipynb` | Sioux Falls benchmark network analysis |
| `OD Estimation.ipynb` | Origin-destination matrix estimation |
| `Python-Synthetic Data Generation.ipynb` | Synthetic traffic data for simulation |
