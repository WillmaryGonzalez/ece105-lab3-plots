"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""
# Create a function generate_data(seed) that returns sensor_a, sensor_b,
# and timestamps arrays with the same parameters as in the notebook.
# Use NumPy-style docstring with Parameters and Returns sections.

import numpy as np


def generate_data(seed):
    """Generate synthetic temperature sensor data.

    Creates simulated temperature readings from two sensors and uniformly
    distributed timestamps using a seeded random number generator.

    Parameters
    ----------
    seed : int
        Seed value for the random number generator to ensure reproducibility.

    Returns
    -------
    sensor_a : ndarray
        Temperature readings from Sensor A with shape (200,) and dtype float64.
        Values normally distributed with mean 25°C and standard deviation 3°C.
    sensor_b : ndarray
        Temperature readings from Sensor B with shape (200,) and dtype float64.
        Values normally distributed with mean 27°C and standard deviation 4.5°C.
    timestamps : ndarray
        Time values with shape (200,) and dtype float64.
        Values uniformly distributed between 0 and 10 seconds.
    """
    rng = np.random.default_rng(seed=seed)

    sensor_a = rng.normal(loc=25, scale=3, size=200)
    sensor_b = rng.normal(loc=27, scale=4.5, size=200)
    timestamps = rng.uniform(low=0, high=10, size=200)

    return sensor_a, sensor_b, timestamps
