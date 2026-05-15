import matplotlib

matplotlib.use("TkAgg")

from scipy.stats import linregress
from scipy.interpolate import interp1d, CubicSpline
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def clean_data(df):
    df = df.drop(columns=["Time - Plot 1"]).copy()
    df = df.rename(
        columns={
            "Time - Plot 0": "sample",
            "Amplitude - Plot 0": "pressure",
            "Amplitude - Plot 1": "raw_signal",
        }
    )

    samples_per_rev = 1000
    deg_per_sample = 360.0 / samples_per_rev

    df["angle"] = (df["sample"] % samples_per_rev) * deg_per_sample
    df["angle"] = np.deg2rad(df["angle"])

    return df


pv_data_1 = pd.read_excel("PV diagram data 1.xlsx")
pv_data_2 = pd.read_excel("PV diagram data 2.xlsx")

pv_data_1 = clean_data(pv_data_1)
pv_data_2 = clean_data(pv_data_2)

# All lengths in mm
bore = 68
stroke = 54
conrod_length = 110
comp_ratio = 8.5
displacement_volume = (np.pi / 4) * (bore**2) * stroke


def piston_displacement(theta):
    return (
        (conrod_length + stroke / 2)
        - (stroke / 2 * np.cos(theta))
        - (np.sqrt((conrod_length**2) - (stroke / 2 * np.sin(theta)) ** 2))
    )


def instantaneous_volume(theta):
    return (displacement_volume / (comp_ratio - 1)) + (
        (np.pi / 4) * (bore**2) * piston_displacement(theta)
    )


pv_data_1["volume"] = pv_data_1["angle"].apply(instantaneous_volume)
pv_data_2["volume"] = pv_data_2["angle"].apply(instantaneous_volume)

fig_1, ax_1 = plt.subplots(2, 1, figsize=(12, 17))

ax_1[0].plot(pv_data_1["angle"], pv_data_1["pressure"], color="red")
ax_1[0].set_title("Pressure vs Angle - First Dataset")
ax_1[0].set_xlabel("Crank Angle (radians)")
ax_1[0].set_ylabel("Pressure (bar)")

ax_1[1].plot(pv_data_1["volume"], pv_data_1["pressure"], color="blue")
ax_1[1].set_title("Pressure vs Volume - First Dataset")
ax_1[1].set_xlabel("Volume (mm³)")
ax_1[1].set_ylabel("Pressure (bar)")

fig_1.savefig("pressure_data_1.png", dpi=300, bbox_inches="tight")

fig_2, ax_2 = plt.subplots(2, 1, figsize=(12, 17))

ax_2[0].plot(pv_data_2["angle"], pv_data_2["pressure"], color="red")
ax_2[0].set_title("Pressure vs Angle - First Dataset")
ax_2[0].set_xlabel("Crank Angle (radians)")
ax_2[0].set_ylabel("Pressure (bar)")

ax_2[1].plot(pv_data_2["volume"], pv_data_2["pressure"], color="blue")
ax_2[1].set_title("Pressure vs Volume - First Dataset")
ax_2[1].set_xlabel("Volume (mm³)")
ax_2[1].set_ylabel("Pressure (bar)")

fig_2.savefig("pressure_data_2.png", dpi=300, bbox_inches="tight")
