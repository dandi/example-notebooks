# Microinvasive Probes for Monitoring Electrical and Chemical Neural Activity in Nonhuman Primates

These example notebooks demonstrate how to access the dataset published at [DANDI:002013](https://dandiarchive.org/dandiset/002013/0.261120.1306) for the study detailed in [_"Microinvasive Probes for Monitoring Electrical and Chemical Neural Activity in Nonhuman Primates"_](https://doi.org/10.1021/acschemneuro.5c00071).

This dandiset contains in vivo fast-scan cyclic voltammetry (FSCV) sessions and electrophysiology (EPhys) sessions from micro-invasive probes chronically implanted in the striatum of task-performing rhesus monkeys.
**FSCV and EPhys were recorded in separate sessions** (a given NWB file contains either FSCV or EPhys, not both).

## Tutorials

- [`002013_ephys_tutorial.ipynb`](./002013_ephys_tutorial.ipynb): Access an example **EPhys** NWB file (raw `ElectricalSeries`, bipolar LFP in `processing/ecephys`, and the trials and task events).
- [`002013_fscv_tutorial.ipynb`](./002013_fscv_tutorial.ipynb): Access an example **FSCV** NWB file (raw `FSCVResponseSeries` in `acquisition`, excitation waveform in `stimulus`, trial-aligned FSCV signals in `processing/fscv`, and the trials and task events).

The notebooks stream the files of version 0.261120.1306 from the DANDI Archive. No DANDI account is needed.

## Installing the dependencies

Each notebook starts with an install cell that pins every package it needs, so it can be run in Google Colab from the badge at the top of the notebook. To run the notebooks locally, install the direct dependencies listed in `requirements.in`:

```bash
git clone https://github.com/dandi/example-notebooks
cd example-notebooks/002013/SchwerdtLab
pip install -r requirements.in jupyter
```

## Running the notebooks

```bash
jupyter notebook 002013_ephys_tutorial.ipynb
# or
jupyter notebook 002013_fscv_tutorial.ipynb
```
