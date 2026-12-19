# Particle clustering in Rossby-wave turbulence

Selected scripts and figures from an undergraduate group project at Imperial College London.

How do particle clusters move in a periodic Rossby-wave flow as the divergent component changes? The simulation evolves stochastic wave phases, reconstructs the velocity field and tracks particle positions and concentrations. The analysis compares cluster trajectories and drift across three values of gamma.

## Cluster centre tracks at 1,000 days

| Gamma 0.1 | Gamma 0.3 | Gamma 0.5 |
| --- | --- | --- |
| ![Tracks for gamma 0.1](figures/cluster_centre_trajectories_t1000_gamma_0.1.png) | ![Tracks for gamma 0.3](figures/cluster_centre_trajectories_t1000_gamma_0.3.png) | ![Tracks for gamma 0.5](figures/cluster_centre_trajectories_t1000_gamma_0.5.png) |

Open the [figures](figures/) directory for the original plots of drift distributions, cluster counts, mass fractions and numerical checks.

## Quick check

From the repository root, run the following in a Python virtual environment.

```bash
python -m pip install -r requirements.txt
python test.py
```

The script plots trajectories in the field $(u,v)=(-y,x)$. The unwrapped paths should be circles. The second panel shows how the paths are displayed across periodic boundaries. This visual check uses `runge_kutta_multi.py`. The simulation scripts use `runge_kutta_multi_1.py`, which handles simultaneous crossings of both coordinate boundaries differently.

## Experiments

- `python mass_centre.py` tracks cluster centres using periodic DBSCAN and estimates drift from unwrapped trajectories. The default uses 10,000 particles and 1,000 time steps.
- `python "concentration with mass.py"` compares the fraction of particles above the concentration threshold with their share of total concentration. This script defaults to 3,000 steps.
- `python "cluster trajectors.py"` provides a separate velocity analysis and enables GIF export by default.

These experiments run immediately when launched and may require substantial memory and time. Set `GAMMA` near the top of each script before running. The included plots are archived outputs. Random phases and script settings can vary between runs. New plots are written to the working directory. Close interactive plot windows to allow the scripts to continue.
