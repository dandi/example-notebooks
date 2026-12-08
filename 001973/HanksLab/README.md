# DANDI:001973 Hanks Lab Fiber Photometry and Behavior Notebook

This notebook demonstrates how to access data from
[DANDI:001973](https://dandiarchive.org/dandiset/001973), "Dopamine fiber photometry in
prefrontal cortex and striatum during auditory working memory and two-armed bandit tasks in
rats", from the Hanks lab at the University of California, Davis.

Rats are implanted with optical fibers targeting up to four striatal and prefrontal regions
(nucleus accumbens, dorsomedial striatum, dorsolateral striatum, tail of striatum and prelimbic
cortex) and express the dopamine indicator dLight 3.8. Fluorescence is acquired with a Doric
system using lock-in detection at isosbestic and ligand excitation wavelengths. Two behavioral
protocols are controlled and recorded by Bpod: an auditory working memory delay response task
and a two-armed bandit task. A behavior video is recorded in each session.

The dandiset is currently embargoed. Until it is released, streaming needs a DANDI API key from
an account with access to the dandiset, set as the `DANDI_API_KEY` environment variable before
the notebook is started.

There is no publication for this dataset yet.

The data were converted to NWB with
[hanks-lab-to-nwb](https://github.com/catalystneuro/hanks-lab-to-nwb).

## Notebooks

### `001973_demo.ipynb`

Streams one working memory session (session 119247, subject 400) from DANDI and shows:

Part A, acquisition

1. Session and subject metadata, and the external ontology resources (HERD)
2. Fiber photometry hardware: the `FiberPhotometryTable`, devices and indicator, using
   [ndx-fiber-photometry](https://github.com/catalystneuro/ndx-fiber-photometry) and
   [ndx-ophys-devices](https://github.com/catalystneuro/ndx-ophys-devices)
3. The raw response series at about 6 kHz
4. The whole session from the decimated series
5. The behavior video, stored as a separate asset and played from S3

Part B, processed signals

6. The processed series
7. The preprocessing pipeline for one region, stage by stage
8. ΔF/F across all regions
9. Artifact intervals (`invalid_times`) and the samples they refer to

Part C, behavior

10. Task metadata and HED annotations, using
    [ndx-structured-behavior](https://github.com/rly/ndx-structured-behavior) and
    [ndx-hed](https://github.com/hed-standard/ndx-hed)
11. Bpod events, states and actions
12. The trials table
13. Fiber photometry aligned to task events
14. The state transition matrix and graph

## Installing the dependencies

The first code cell of the notebook installs the pinned dependencies, and the notebook can be
opened in Google Colab from the badge at the top. To run it locally:

```bash
git clone https://github.com/dandi/example-notebooks
cd example-notebooks/001973/HanksLab
pip install -r requirements.in jupyter
jupyter notebook 001973_demo.ipynb
```
