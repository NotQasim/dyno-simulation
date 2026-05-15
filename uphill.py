import matplotlib

matplotlib.use("TkAgg")

from scipy.interpolate import CubicSpline
import numpy as np
import matplotlib.pyplot as plt


lab_rpm = np.array([2558, 2777, 2892, 2974, 3005, 3091])
lab_torque = np.array([7.02, 5.97, 4.32, 3.13, 2.21, 0.065])

t_w_func = CubicSpline(lab_rpm, lab_torque)
print(f"Torque-RPM Function: {t_w_func}")

np.random.seed(428165)

rpm = np.unique(np.random.randint(2558, 3091, 100))
torque = t_w_func(rpm)
minutes = np.arange(1, rpm.size+1, 1)

fig, ax = plt.subplots(3, 1, figsize=(12, 25))

ax[0].plot(rpm, torque, color="red")
ax[0].set_title("Engine Torque vs Speed")
ax[0].set_xlabel("Engine Speed (RPM)")
ax[0].set_ylabel("Torque (N-m)")

ax[1].plot(minutes, rpm, color="blue")
ax[1].set_title("Engine Speed vs Time")
ax[1].set_xlabel("Time (minutes)")
ax[1].set_ylabel("Engine Speed (RPM)")

ax[2].plot(minutes, torque, color="green")
ax[2].set_title("Engine Torque vs Time")
ax[2].set_xlabel("Time (minutes)")
ax[2].set_ylabel("Torque (N-m)")

fig.savefig("uphill.png", dpi=300, bbox_inches="tight")
