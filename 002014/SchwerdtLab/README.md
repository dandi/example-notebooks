# Aseptic, semi-sealed cranial chamber implants for chronic multi-channel neurochemical and electrophysiological neural recording in nonhuman primates

This tutorial demonstrates how to access the NWB file of [DANDI:002014](https://dandiarchive.org/dandiset/002014/0.261120.0528) for the study detailed in [_"Aseptic, semi-sealed cranial chamber implants for chronic multi-channel neurochemical and electrophysiological neural recording in nonhuman primates"_](https://doi.org/10.1016/j.jneumeth.2025.110467).

The dataset contains one experimental session with recordings of **fast-scan cyclic voltammetry (FSCV)** and **electrophysiology (EPhys)** from the striatum of a task-performing rhesus monkey.

## Tutorial

- [`002014_fscv_ephys_tutorial.ipynb`](./002014_fscv_ephys_tutorial.ipynb): Access the raw `ElectricalSeries`, the bipolar LFP and thresholded spikes in `processing/ecephys`, the sorted units, the raw `FSCVResponseSeries` and its excitation waveform, the trial-aligned FSCV signals in `processing/fscv`, and the trials and task events.

The notebook streams the file of version 0.261120.0528 from the DANDI Archive. No DANDI account is needed.

## Installing the dependencies

The notebook starts with an install cell that pins every package it needs, so it can be run in Google Colab from the badge at the top of the notebook. To run it locally, install the direct dependencies listed in `requirements.in`:

```bash
git clone https://github.com/dandi/example-notebooks
cd example-notebooks/002014/SchwerdtLab
pip install -r requirements.in jupyter
```

## Running the notebook

```bash
jupyter notebook 002014_fscv_ephys_tutorial.ipynb
```
