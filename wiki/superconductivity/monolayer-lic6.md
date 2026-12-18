# Monolayer LiC6

Буцах: [[index]]

Холбоотой: [[bulk-lic6]], [[interlayer-state]], [[quantum-confinement]], [[pristine-graphene]], [[phonon]], [[electron-phonon-coupling]], [[superconducting-critical-temperature]]

## Local QE outputs

QE 7.6 SCF/NSCF/bands/DOS/projection files are under `runs/superconductivity/mono-lic6/`; inspected jobs end with `JOB DONE.` The 6-C/1-Li hexagonal model uses c≈15 Å, 65 Ry, SCF mesh 8×8×1, NSCF mesh 16×16×1 and Γ–M–K–Γ bands path.

SCF EF is −0.3412 eV; the DOS header gives −0.313 eV. The nearest DOS grid sample is 1.957 states/eV at −0.310 eV. Three sampled band traces span SCF EF. These outputs support metallic bands and finite DOS near EF.

`scripts/plot_lic6.py` centers the band panel using SCF EF but the DOS panel using the DOS-file EF, which differ by about 28 meV. Keep that alignment caveat in mind when reading the local combined plot.

## What remains literature-only

The paper's Fig. 3 interlayer-state wavefunction and Fig. 5 Eliashberg function are not reproduced by these bands/DOS/projection outputs. The Li projection is zero because the available Li UPF has no generated atomic orbitals for this workflow; no state-resolved real-space density is supplied. The local Γ phonon output is separate and has acoustic-mode concerns; see [[phonon|Phonon]].

The values λ=0.61 and ωlog=277.8 cm⁻¹ are hard-coded as paper-attributed inputs in `scripts/calculate_tc.py`. The 8.17 K output is formula arithmetic, not a QE-derived Tc; see [[electron-phonon-coupling|Electron–Phonon Coupling]] and [[superconducting-critical-temperature|Superconducting Critical Temperature]].

## Paper source

Profeta, Calandra & Mauri (2012), DOI [10.1038/nphys2181](https://doi.org/10.1038/nphys2181): Fig. 1 structure, Fig. 2 bands, Fig. 3 interlayer-state wavefunction, Fig. 4 dynamical properties, Fig. 5 Eliashberg function. Local QE paths/hashes: [[research-results#Evidence registry (selected SHA-256)]].
