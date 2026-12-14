# DANDI:001828 Example Notebooks

This directory contains example notebooks demonstrating how to access and visualize
the dataset published at [DANDI:001828](https://dandiarchive.org/dandiset/001828/0.261203.1528).
The notebooks read version 0.261203.1528 of the Dandiset.

The dataset comes from the Meletis Lab at Karolinska Institutet and contains fiber
photometry, optogenetics, pose estimation, and behavioral event data across multiple
experimental protocols. It is described in
[Mantas et al. (2026)](https://doi.org/10.1101/2024.12.22.629963).

## Notebooks

| Notebook | Protocol                                                        |
|---|-----------------------------------------------------------------|
| `arrow_maze_choice_task.ipynb` | Arrow Maze choice task — pose estimation              |
| `open_field_test.ipynb` | Open Field Test — VAME motif sequences and fiber photometry     |
| `opto_dlight.ipynb` | Optogenetics + dLight — fiber photometry aligned to opto epochs |
| `reaching_test.ipynb` | Reaching Test — reach outcome events and palm kinematics        |
| `water_consumption.ipynb` | Water Consumption — fiber photometry and reach outcome events   |

All notebooks stream NWB files directly from the DANDI archive using the shared
`utils.py` helper. No DANDI account is needed.

## Installing the dependencies

Each notebook starts with an install cell that pins every package it needs, so it can be
run in Google Colab from the badge at the top of the notebook. To run the notebooks
locally, install the direct dependencies listed in `requirements.in`:

```bash
git clone https://github.com/dandi/example-notebooks
cd example-notebooks/001828/MeletisLab
pip install -r requirements.in jupyter
```

## Running a notebook

```bash
jupyter notebook arrow_maze_choice_task.ipynb
```
