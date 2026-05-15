import matplotlib

matplotlib.use("TkAgg")

from scipy.stats import linregress
from scipy.interpolate import interp1d
import numpy as np
import matplotlib.pyplot as plt


lab_brake_power = np.array([0, 315.8, 465.5, 609.2, 769.9, 930.1, 1067, 1253])
lab_fuel_consumption_rate = np.array(
    [0.1167, 0.3167, 0.3000, 0.3833, 0.5167, 0.4000, 0.4833, 0.5167]
)

slope, intercept = linregress(lab_brake_power, lab_fuel_consumption_rate)[:2]
print(
    f"Willans Line: Fuel Consumption Rate (g/s) = {slope} * Brake Power (W) + {intercept}"
)

brake_power = np.arange(0, 1253, 1)
fuel_consumption_rate = np.array([(slope * bp + intercept) for bp in brake_power])

friction_power_func = interp1d(
    fuel_consumption_rate, brake_power, fill_value="extrapolate"
)
friction_power = friction_power_func(0)
print(f"Friction Power: {friction_power} W")

fig, ax = plt.subplots(figsize=(10, 10))

ax.scatter(lab_brake_power, lab_fuel_consumption_rate, color="red")
ax.plot(brake_power, fuel_consumption_rate, color="red")
ax.plot([friction_power, brake_power[0]], [0, fuel_consumption_rate[0]], color="red")
ax.scatter(friction_power, 0, color="red", marker="o")

ax.set_title("Willans Line")
ax.set_xlabel("Brake Power (W)")
ax.set_ylabel("Fuel Consumption Rate (g/s)")

fig.savefig("friction.png", dpi=300, bbox_inches="tight")
