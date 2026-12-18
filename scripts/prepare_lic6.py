from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "runs" / "superconductivity"
BOHR = 0.529177210903  # Angstrom

CARBON = [
    (1/3, 0),
    (1/3, 1/3),
    (0, 1/3),
    (2/3, 0),
    (2/3, 2/3),
    (0, 2/3),
]

TEMPLATE = """&CONTROL
  calculation = '{calculation}',
  prefix = 'lic6',
  outdir = './tmp',
  pseudo_dir = '../pseudo',
/
&SYSTEM
  ibrav = 4,
  celldm(1) = {celldm1:.8f},
  celldm(3) = {celldm3:.8f},
  nat = 7,
  ntyp = 2,
  ecutwfc = 65.0,
  occupations = 'smearing',
  smearing = 'mv',
  degauss = 0.02,
/
&ELECTRONS
  conv_thr = 1.0d-9,
  mixing_beta = 0.5,
/
ATOMIC_SPECIES
  C   12.011  C.pz-hgh.UPF
  Li   6.94   Li.pz-hgh.UPF
ATOMIC_POSITIONS crystal
{positions}K_POINTS automatic
  {k1} {k2} {k3} 0 0 0
"""


def prepare(name, a, c, h, scf_grid, dos_grid):
    folder = BASE / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "tmp").mkdir(exist_ok=True)

    z_c = 0.5
    z_li = (z_c + h / c) % 1.0
    positions = "".join(
        f"C {x:.10f} {y:.10f} {z_c:.10f}\n" for x, y in CARBON
    )
    positions += f"Li 0.0 0.0 {z_li:.10f}\n"

    for calc, grid, fname in (("scf", scf_grid, "scf.in"),
                              ("nscf", dos_grid, "nscf.in")):
        text = TEMPLATE.format(
            calculation=calc,
            celldm1=a / BOHR,
            celldm3=c / a,
            positions=positions,
            k1=grid[0], k2=grid[1], k3=grid[2],
        )
        (folder / fname).write_text(text)
    print(f"Prepared: {folder}")


if __name__ == "__main__":
    # PLACEHOLDER values (Angstrom): replace with the ones from your Docs
    prepare("mono-lic6", a=4.26, c=15.0, h=1.85, scf_grid=(8, 8, 1), dos_grid=(16, 16, 1))
    prepare("bulk-lic6", a=4.26, c=3.70, h=1.85, scf_grid=(8, 8, 6), dos_grid=(16, 16, 12))
