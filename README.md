# Hodgkin–Huxley Neuron Model

*A clear Python implementation of the Hodgkin–Huxley neuron and its 2D Krinsky–Korotkov reduction.*

## 🚀 Overview

This repository implements the classic **Hodgkin–Huxley (HH)** neuron model (Hodgkin & Huxley, 1952) — a conductance-based model describing the electrical activity of excitable membranes.
It also includes a **2D Krinsky–Korotkov (KK) reduction**, a simplified version that captures essential spiking dynamics with reduced dimensionality.

## 📁 Repository Contents

| File                           | Description                                                                                                                                          |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`PS1-HH.py`**                | Full 4D Hodgkin–Huxley model simulating voltage, gating variables, and ionic currents under a fixed applied current.                                 |
| **`PS1-HH-fI.py`**             | Sweeps injected current and computes the **f–I curve** (firing rate vs current).                                                                     |
| **`PS1-KK.py`**                | Implements the **2D Krinsky–Korotkov reduction**, approximating the HH model using two coupled differential equations (voltage & recovery variable). |
| **`PS1-KK-fI.py`**             | Computes the **f–I curve** for the 2D Krinsky–Korotkov model, allowing comparison with the full HH system.                                           |
| **`HH-I10.jpg`, `KK-I10.jpg`** | Example plots showing voltage traces for 10 µA/cm² stimulation in HH and KK models.                                                                  |
| **`PS1.pdf`**                  | Project sheet or documentation describing the assignment and theory.                                                                                 |

## 🧮 Requirements

* Python 3.x
* `numpy`
* `scipy` (for `odeint`)
* `matplotlib`

Install dependencies:

```bash
pip install numpy scipy matplotlib
```

## ▶️ Usage

Run the full Hodgkin–Huxley model:

```bash
python PS1-HH.py
```

Generate the f–I curve:

```bash
python PS1-HH-fI.py
```

Run the Krinsky–Korotkov reduced model:

```bash
python PS1-KK.py
```

Compute its f–I curve:

```bash
python PS1-KK-fI.py
```

Each script outputs plots of membrane voltage and firing rate as functions of input current.

## 💡 What You Can Explore

* Compare the **full HH** and **reduced KK** models.
* Examine differences in **threshold behavior** and **f–I curve slopes**.
* Study **computational efficiency** vs. **biophysical accuracy**.
* Modify parameters to model different neuron types or bursting behaviors.

## 🧠 Background

The HH model captures ionic conductances for Na⁺, K⁺, and leakage channels via nonlinear differential equations.
The KK reduction simplifies this 4D system to a 2D model, retaining key excitable dynamics while being faster to simulate—useful for theoretical analysis and network modeling.