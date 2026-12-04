
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():
    # Import data
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    fig, ax = plt.subplots()

    ax.scatter(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    # First line of best fit using all data
    slope, intercept, r_value, p_value, std_err = linregress(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    years = np.arange(1880, 2051)

    ax.plot(
        years,
        intercept + slope * years,
        color="red"
    )

    # Second line of best fit using data from 2000 onwards
    recent_df = df[df["Year"] >= 2000]

    slope, intercept, r_value, p_value, std_err = linregress(
        recent_df["Year"],
        recent_df["CSIRO Adjusted Sea Level"]
    )

    recent_years = np.arange(2000, 2051)

    ax.plot(
        recent_years,
        intercept + slope * recent_years,
        color="green"
    )

    # Set title and labels
    ax.set_title("Rise in Sea Level")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")

    # Save figure
    fig.savefig("sea_level_plot.png")

    return ax
