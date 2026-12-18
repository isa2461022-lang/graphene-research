import math
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results" / "superconductivity"
RESULTS.mkdir(parents=True, exist_ok=True)

CM_TO_K = 1.438776877
MU_STAR = 0.115


def calculate_tc(lam, omega_cm, mu=MU_STAR):
    if lam <= 0 or omega_cm <= 0:
        raise ValueError("Invalid physical parameters")
    omega_kelvin = omega_cm * CM_TO_K
    denominator = lam - mu * (1 + 0.62 * lam)
    if denominator <= 0:
        raise ValueError("Formula outside valid domain")
    exponent = -1.04 * (1 + lam) / denominator
    return omega_kelvin / 1.2 * math.exp(exponent)


# Reference values from Table 1 of the paper.
# (name, lambda, omega_log [cm^-1], paper Tc [K])
materials = [
    ("Bulk CaC6", 0.68, 284.3, 11.5),
    ("Mono CaC6", 0.40, 309.9, 1.4),
    ("Bulk LiC6", 0.33, 715.7, 0.9),
    ("Mono LiC6", 0.61, 277.8, 8.1),
]

rows = []
for name, lam, omega, paper_tc in materials:
    tc = calculate_tc(lam, omega)
    rows.append({
        "Material": name,
        "lambda": lam,
        "omega_log_cm": omega,
        "Paper_Tc_K": paper_tc,
        "Python_Tc_K": round(tc, 2),
        "Abs_diff_K": round(abs(tc - paper_tc), 2),
    })

df = pd.DataFrame(rows)
print(df.to_string(index=False))
df.to_csv(RESULTS / "tc_comparison.csv", index=False)

x = range(len(df))
w = 0.38
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar([i - w / 2 for i in x], df["Paper_Tc_K"], w, label="Paper")
ax.bar([i + w / 2 for i in x], df["Python_Tc_K"], w, label="Python")
ax.set_xticks(list(x))
ax.set_xticklabels(df["Material"], rotation=15)
ax.set_ylabel("Tc (K)")
ax.legend()
plt.tight_layout()
plt.savefig(RESULTS / "tc_comparison.png", dpi=200)
print("saved", RESULTS)
