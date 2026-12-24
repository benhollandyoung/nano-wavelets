# nano-wavelets

Nanopore sequencers produce noisy current traces, and turning them into a clean sequence of levels is a signal-processing problem. This project tackles one part of the usual workflow to apply wavelet shrinkage to denoise a trace, then detects change points to recover a piecewise-constant sequence of levels.

## Approach

1. Denoise the trace with a discrete wavelet transform (Haar), soft-thresholding the detail coefficients with a universal threshold.
2. Segment the cleaned trace into flat levels with change-point detection (ruptures).
3. Check the recovered levels against the known change points in simulated traces.

## Results

We started by plotting a raw current trace for one of the reads:
![Raw trace of one read, with current in picoamps against time in seconds](figures/raw_trace.png)

We then plotted a normalised version of this current trace using median and median absolute deviation:
![Normalised trace of one read, with normalised current against time in seconds](figures/normalised_trace.png)


## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest
```


