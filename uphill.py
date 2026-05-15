import matplotlib

matplotlib.use("TkAgg")

from scipy.interpolate import CubicSpline
import numpy as np
import matplotlib.pyplot as plt


lab_rpm = np.array([2558, 2777, 2892, 2974, 3005, 3091])
lab_torque = np.array([7.02, 5.97, 4.32, 3.13, 2.21, 0.065])

t_w_func = CubicSpline(lab_rpm, lab_torque)

np.random.seed(428165)

rpm = np.unique(np.random.randint(2558, 3091, 100))
torque = t_w_func(rpm)
minutes = np.arange(1, rpm.size + 1, 1)

fig_1, ax_1 = plt.subplots(1, 1, figsize=(12, 8))
ax_1.plot(rpm, torque, color="red")
ax_1.set_title("Engine Torque vs Speed")
ax_1.set_xlabel("Engine Speed (RPM)")
ax_1.set_ylabel("Torque (N-m)")
fig_1.savefig("torque_rpm_curve.png", dpi=300, bbox_inches="tight")

fig_2, ax_2 = plt.subplots(1, 1, figsize=(12, 8))
ax_2.plot(minutes, rpm, color="blue")
ax_2.set_title("Engine Speed vs Time")
ax_2.set_xlabel("Time (minutes)")
ax_2.set_ylabel("Engine Speed (RPM)")
fig_2.savefig("rpm_time_curve.png", dpi=300, bbox_inches="tight")

fig_3, ax_3 = plt.subplots(1, 1, figsize=(12, 8))
ax_3.plot(minutes, torque, color="green")
ax_3.set_title("Engine Torque vs Time")
ax_3.set_xlabel("Time (minutes)")
ax_3.set_ylabel("Torque (N-m)")
fig_3.savefig("torque_time_curve.png", dpi=300, bbox_inches="tight")
