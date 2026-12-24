# nano-wavelets

Nanopore sequencers produce noisy current traces, and turning them into a clean sequence of levels is a signal-processing problem. This project tackles one part of the usual workflow to apply wavelet shrinkage to denoise a trace, then detects change points to recover a piecewise-constant sequence of levels.

## Approach

1. Denoise the normalised trace with a non-decimated wavelet transform (Haar), soft-thresholding the detail coefficients with a universal threshold.
2. Segment the cleaned trace into flat levels with change-point detection (ruptures).

## Results

We started by plotting a raw current trace for one of the reads:
![Raw trace of one read, with current in picoamps against time in seconds](figures/raw_trace.png)

We then plotted a normalised version of this current trace using median and median absolute deviation:
![Normalised trace of one read, with normalised current against time in seconds](figures/normalised_trace.png)

After using wavelet shrinkage with a non-decimated wavelet transform we obtain a denoised version of the normalised trace current:
![Overlay of denoised and non-denoised normalised trace of one read, with denoised normalised current against time in seconds](figures/denoised_trace.png)

We then use change-point detection in ruptures to detect flat levels, though this was very naive and required an extra x1000 in the penalty to give reasonable results. See the following final plot:
![Overlay of segment/level estimation with denoised normalised trace of one read, with denoised normalised current against time in seconds](figures/denoised_levels_trace.png)

The current setup detects around 79 levels, we used a penalty factor of 1000 with a minimum segment size of 10 and a jump parameter of 1. We also used soft thresholding for the wavelet shrinkage. This setup has many limitations: it is very simple, it only uses one read with no ground truth, the thresholds are picked by hand. 

We used pytest to check that the change-point detection does indeed pick up changes.

## Future work
Use this model with a level lookup table to acquire predictions of the bases and compare to other models. 


## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest
```


