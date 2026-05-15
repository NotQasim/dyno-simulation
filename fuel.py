import matplotlib

matplotlib.use("TkAgg")

from scipy.stats import linregress
from scipy.interpolate import interp1d, CubicSpline
import numpy as np
import matplotlib.pyplot as plt


lab_brake_power = np.array([0, 315.8, 465.5, 609.2, 769.9, 930.1, 1067, 1253])
lab_fuel_consumption_rate = np.array(
    [0.1167, 0.3167, 0.3000, 0.3833, 0.5167, 0.4000, 0.4833, 0.5167]
)

fcr_bp_func = CubicSpline(lab_brake_power, lab_fuel_consumption_rate)

np.random.seed(428165)

synthetic_brake_power = np.unique(np.random.randint(0, 1253, 100))
synthetic_fuel_consumption_rate = fcr_bp_func(synthetic_brake_power)

fig_1, ax_1 = plt.subplots(1, 1, figsize=(12, 17))

ax_1.scatter(
    lab_brake_power, lab_fuel_consumption_rate, color="red", label="Experimental Data"
)
ax_1.scatter(
    synthetic_brake_power,
    synthetic_fuel_consumption_rate,
    color="blue",
    label="Synthetic Data",
)
ax_1.legend()
ax_1.set_title("Experimental vs Synthetic Data")
ax_1.set_xlabel("Brake Power (W)")
ax_1.set_ylabel("Fuel Consumption Rate (g/s)")
fig_1.savefig("fuel_data_comparison.png", dpi=300, bbox_inches="tight")

slope, intercept = linregress(synthetic_brake_power, synthetic_fuel_consumption_rate)[
    :2
]
print(
    f"Willans Line: Fuel Consumption Rate (g/s) = {slope} * Brake Power (W) + {intercept}"
)

brake_power = np.arange(synthetic_brake_power.min(), synthetic_brake_power.max(), 1)
fuel_consumption_rate = np.array([(slope * bp + intercept) for bp in brake_power])

friction_power_func = interp1d(
    fuel_consumption_rate, brake_power, fill_value="extrapolate"
)
friction_power = friction_power_func(0)
print(f"Friction Power: {friction_power} W")
print(f"BSFC: {slope * 3.6e6} g/kWh")

fig_2, ax_2 = plt.subplots(1, 1, figsize=(12, 8))
ax_2.scatter(synthetic_brake_power, synthetic_fuel_consumption_rate, color="green")
ax_2.plot(brake_power, fuel_consumption_rate, color="green")
ax_2.plot(
    [friction_power, brake_power[0]], [0, fuel_consumption_rate[0]], color="green"
)
ax_2.scatter(friction_power, 0, color="green", marker="o")
fig_2.savefig("fuel.png", dpi=300, bbox_inches="tight")
