import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CM_TO_K = 1.438776877
MU = 0.115
OMEGA = 277.8  # cm^-1, fixed


def tc(lam, omega=OMEGA, mu=MU):
    d = lam - mu * (1 + 0.62 * lam)
    return omega * CM_TO_K / 1.2 * math.exp(-1.04 * (1 + lam) / d)


ROOT = Path(__file__).resolve().parents[1]
out = ROOT / "results" / "superconductivity"
out.mkdir(parents=True, exist_ok=True)

for lam in (0.2, 0.5, 0.61, 0.8, 1.0, 1.5):
    print(f"lambda = {lam:4.2f}  Tc = {tc(lam):6.2f} K")

lams = np.linspace(0.2, 1.5, 200)
plt.figure(figsize=(6, 4))
plt.plot(lams, [tc(l) for l in lams], color="green")
plt.scatter([0.61], [tc(0.61)], color="darkgreen", zorder=3)
plt.xlabel("Electron-phonon coupling (lambda)")
plt.ylabel("Tc (K)")
plt.tight_layout()
plt.savefig(out / "lambda_sweep.png", dpi=200)
