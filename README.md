# SP Forward Model & Grid Search Inversion

A Python script that forward-models a **Self-Potential (SP)** geophysical anomaly and performs a **grid-search inversion** to estimate the best-fit source depth and polarization angle against observed field data.

## Background

Self-Potential (SP) surveys measure naturally occurring electrical potentials at the surface, commonly used to detect buried mineralized bodies, groundwater flow, or subsurface structures. The SP anomaly from a point-pole source can be modeled as a function of:

- **x** — horizontal offset from the source (station position)
- **z** — depth to the source
- **θ (theta)** — polarization angle of the source
- **q** — shape/decay exponent
- **K** — a scaling constant related to source strength

This script implements that forward model and searches a grid of depth/angle combinations to find the parameters that best reproduce a given set of real observed SP measurements.

## Requirements

```bash
pip install numpy matplotlib
```

## How It Works

1. **Observed data** — A set of 11 real observed SP values (`observed_base`) at stations spaced 50 ft apart from -250 to 250 ft.
2. **Forward model (`compute_sp`)** — Computes the synthetic SP response for a given source depth `z` and angle `theta`, using the point-pole SP equation with fixed `q=1.5` and `K=10763`.
3. **Scaling & misfit (`scale_and_compare`)** — Applies a least-squares optimal amplitude scale factor to each synthetic curve (minimizing squared error against the observed data), then computes the RMS misfit between the scaled synthetic curve and the actual observed data.
4. **Grid search (`best_fit`)** — Sweeps over a range of depths (`z = 40–80 ft`) and angles (`theta = -80° to -40°`), computing the forward model and RMS misfit against the real observed data for each combination, and selects the parameter set with the lowest RMS error.

## Usage

```bash
python sp_forward_model.py
```

Running the script prints the best-fit depth, angle, and RMS error to the console, then produces three plots:

1. **Best Fit Curve** — Observed data vs. the best-fitting synthetic SP curve
2. **Variation with z** — How the SP curve (and RMS error) changes across tested depths, at the best-fit angle
3. **Variation with theta** — How the SP curve (and RMS error) changes across tested angles, at the best-fit depth

## Notes

This is an exhaustive grid-search inversion, not a continuous nonlinear optimizer — it evaluates every depth/angle combination on the specified grid and picks the minimum-RMS result. Coefficients `q` and `K` are held fixed. The synthetic curve at each grid point is scaled using a least-squares optimal factor (minimizing RMS directly) rather than simple peak-amplitude matching, so the RMS error is a genuine measure of fit quality against the real observed data.
