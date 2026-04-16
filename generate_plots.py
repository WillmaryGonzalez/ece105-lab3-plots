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
import matplotlib.pyplot as plt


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


# Create plot_scatter(sensor_a, sensor_b, timestamps, ax) that draws
# the scatter plot from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.


def plot_scatter(sensor_a, sensor_b, timestamps, ax):
    """Plot sensor readings against timestamps on an Axes object.

    Parameters
    ----------
    sensor_a : ndarray
        Temperature readings from Sensor A.
    sensor_b : ndarray
        Temperature readings from Sensor B.
    timestamps : ndarray
        Time values in seconds corresponding to each sensor reading.
    ax : matplotlib.axes.Axes
        Axes object to modify in place.

    Returns
    -------
    None
        This function modifies ``ax`` in place and returns nothing.
    """
    ax.scatter(timestamps, sensor_a, color="blue", alpha=0.6, label="Sensor A", s=50)
    ax.scatter(timestamps, sensor_b, color="orange", alpha=0.6, label="Sensor B", s=50)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Temperature (°C)")
    ax.set_title("Temperature Sensor Readings Over Time")
    ax.legend()
    ax.grid(True, alpha=0.3)

# Create plot_histogram(sensor_a, sensor_b, ax) that draws the histogram
# from the notebook onto the given Axes object. NumPy-style docstring.


def plot_histogram(sensor_a, sensor_b, ax):
    """Plot overlapping histograms for the two sensor datasets.

    Parameters
    ----------
    sensor_a : ndarray
        Temperature readings from Sensor A.
    sensor_b : ndarray
        Temperature readings from Sensor B.
    ax : matplotlib.axes.Axes
        Axes object to modify in place.

    Returns
    -------
    None
        This function modifies ``ax`` in place and returns nothing.
    """
    ax.hist(sensor_a, bins=30, alpha=0.5, label="Sensor A", color="blue")
    ax.hist(sensor_b, bins=30, alpha=0.5, label="Sensor B", color="orange")
    ax.axvline(
        sensor_a.mean(),
        color="blue",
        linestyle="--",
        linewidth=2,
        label=f"Sensor A Mean: {sensor_a.mean():.2f}°C",
    )
    ax.axvline(
        sensor_b.mean(),
        color="orange",
        linestyle="--",
        linewidth=2,
        label=f"Sensor B Mean: {sensor_b.mean():.2f}°C",
    )
    ax.set_xlabel("Temperature (°C)")
    ax.set_ylabel("Frequency")
    ax.set_title("Temperature Distribution: Sensor A vs Sensor B")
    ax.legend()
    ax.grid(True, alpha=0.3)


# Create plot_boxplot(sensor_a, sensor_b, ax) that draws the box plot from
# the notebook onto the given Axes object. NumPy-style docstring.


def plot_boxplot(sensor_a, sensor_b, ax):
    """Plot side-by-side box plots for the two sensor datasets.

    Parameters
    ----------
    sensor_a : ndarray
        Temperature readings from Sensor A.
    sensor_b : ndarray
        Temperature readings from Sensor B.
    ax : matplotlib.axes.Axes
        Axes object to modify in place.

    Returns
    -------
    None
        This function modifies ``ax`` in place and returns nothing.
    """
    ax.boxplot([sensor_a, sensor_b], labels=["Sensor A", "Sensor B"])
    overall_mean = np.mean(np.concatenate([sensor_a, sensor_b]))
    ax.axhline(
        overall_mean,
        color="red",
        linestyle="--",
        linewidth=2,
        label=f"Combined Mean: {overall_mean:.2f}°C",
    )
    ax.set_ylabel("Temperature (deg C)")
    ax.set_title("Temperature Distribution: Sensor A vs Sensor B")
    ax.legend()
    ax.grid(True, alpha=0.3, axis="y")

# Create main() that generates data, creates a 2x2 subplot figure,
# calls each plot function, uses the fourth panel for summary statistics,
# adjusts layout, and saves as sensor_analysis.png at 150 DPI.


def main():
    """Generate a 2x2 sensor analysis figure and save it to disk.

    Returns
    -------
    None
        This function generates the plots, saves the figure, and does not
        return a value.
    """
    seed = 4370
    sensor_a, sensor_b, timestamps = generate_data(seed)

    figure, axes = plt.subplots(2, 2, figsize=(14, 10))

    plot_scatter(sensor_a, sensor_b, timestamps, axes[0, 0])
    plot_histogram(sensor_a, sensor_b, axes[0, 1])
    plot_boxplot(sensor_a, sensor_b, axes[1, 0])

    summary_ax = axes[1, 1]
    summary_ax.axis("off")
    summary_text = (
        "Summary Statistics\n\n"
        f"Sensor A Mean: {sensor_a.mean():.2f} °C\n"
        f"Sensor A Std:  {sensor_a.std():.2f} °C\n\n"
        f"Sensor B Mean: {sensor_b.mean():.2f} °C\n"
        f"Sensor B Std:  {sensor_b.std():.2f} °C\n\n"
        f"Combined Mean: {np.mean(np.concatenate([sensor_a, sensor_b])):.2f} °C"
    )
    summary_ax.text(
        0.05,
        0.95,
        summary_text,
        transform=summary_ax.transAxes,
        va="top",
        fontsize=11,
    )

    figure.tight_layout()
    figure.savefig("sensor_analysis.png", dpi=150, bbox_inches="tight")
    plt.close(figure)


if __name__ == '__main__':
    main()


