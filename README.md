# Silicon (Si) vs. Silicon Carbide (4H-SiC) Diode: Thermal Characteristics Comparison

## 📌 Project Overview
This project simulates and compares the temperature-dependent Forward Current-Voltage ($I-V$) characteristics of a conventional **Silicon (Si)** diode and a Wide-Bandgap **4H-Silicon Carbide (4H-SiC)** diode across a temperature range of **300 K (27°C) to 500 K (227°C)**.

## 🔬 Key Physics & Observations
- **Bandgap Energy ($E_g$):** 4H-SiC has a significantly wider bandgap ($3.26\text{ eV}$) compared to Silicon ($1.12\text{ eV}$), leading to a higher built-in potential and knee voltage.
- **Thermal Stability:** **Temperature effect:** From 300 K to 500 K, the forward voltage at 10 A
falls from 0.93 V to about 0.74 V for Si and from 2.80 V to about 2.43 V
for 4H-SiC. The relative change is smaller for 4H-SiC.

**Limitations:** Ideal diode model; series resistance and leakage
mechanisms are not included. The 300 K voltages are assumed values. alrunawaaSimulationmulation Resuvs
![Si vs SiC Thermal Comparison](download.png)

## 🛠️ Tools Used
- **Python 3** (NumPy, Matplotlib)
- **Google Colab**
