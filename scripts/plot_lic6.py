from pathlib import Path
import re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "runs" / "superconductivity"
RESULTS = ROOT / "results" / "superconductivity"
RESULTS.mkdir(parents=True, exist_ok=True)

systems = ["bulk-lic6", "mono-lic6"]

fig, axes = plt.subplots(
    2, 2, figsize=(10, 8), sharey=True,
    gridspec_kw={"width_ratios": [3, 1]}
)

for i, system in enumerate(systems):
    folder = BASE / system

    # Fermi energy of this system's SCF
    output = (folder / "scf.out").read_text()
    matches = re.findall(r"the Fermi energy is\s+([-+]?\d+\.\d+)", output)
    if not matches:
        raise ValueError(f"No Fermi energy: {system}")
    ef = float(matches[-1])

    # Bands
    bands = np.loadtxt(folder / "bands.dat.gnu")
    k = bands[:, 0]
    e = bands[:, 1] - ef
    nk = len(np.unique(k))
    ax = axes[i, 0]
    for n in range(len(k) // nk):
        ax.plot(k[n*nk:(n+1)*nk], e[n*nk:(n+1)*nk], color="tab:blue", lw=0.8)
    ax.axhline(0, color="k", ls="--", lw=0.6)
    ax.set_xlim(k.min(), k.max())
    ax.set_ylim(-6, 6)
    ax.set_ylabel("E - E_F (eV)")
    ax.set_title(f"{system} bands")

    # DOS
    dos = np.loadtxt(folder / "lic6.dos.dat")
    ax = axes[i, 1]
    ef_dos = float(open(folder / "lic6.dos.dat").readline().split("=")[-1].split()[0])
    ax.plot(dos[:, 1], dos[:, 0] - ef_dos, color="tab:red")
    ax.axhline(0, color="k", ls="--", lw=0.6)
    ax.set_xlabel("DOS (states/eV)")
    ax.set_title(f"{system} DOS")

plt.tight_layout()
out = RESULTS / "lic6-band-dos.png"
plt.savefig(out, dpi=200)
print("saved", out)
