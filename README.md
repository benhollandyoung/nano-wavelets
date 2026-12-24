# nano-wavelets

Nanopore sequencers produce noisy current traces, and turning them into a clean sequence of levels is a signal-processing problem. This project tackles one part of the usual workflow to apply wavelet shrinkage to denoise a trace, then detects change points to recover a piecewise-constant sequence of levels.

## Approach

1. Denoise the trace with a discrete wavelet transform (Haar), soft-thresholding the detail coefficients with a universal threshold.
2. Segment the cleaned trace into flat levels with change-point detection (ruptures).
3. Check the recovered levels against the known change points in simulated traces.

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest
```


