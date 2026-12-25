import numpy as np
import matplotlib.pyplot as plt

k = 8.617e-5   # eV/K
T0 = 300
V = np.linspace(0, 3.5, 2000)

# name, Eg (eV), voltage at 10 A and 300 K
devices = [("Si", 1.12, 0.93), ("4H-SiC", 3.26, 2.8)]

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

for ax, (name, Eg, V0) in zip(axes, devices):
    Is0 = 10 * np.exp(-V0 / (k * T0))
    for T in [300, 400, 500]:
        Is = Is0 * (T/T0)**3 * np.exp(-Eg/k * (1/T - 1/T0))
        I = Is * (np.exp(V / (k * T)) - 1)
        ax.plot(V, I, label=f"{T} K")
    ax.set_title(name)
    ax.set_xlabel("Forward Voltage (V)")
    ax.set_ylabel("Forward Current (A)")
    ax.set_ylim(0, 10)
    ax.legend()
    ax.grid(True)

plt.savefig("iv_comparison.png", dpi=200)
plt.show()
