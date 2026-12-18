# Phonon

Буцах: [[index]]

Холбоотой: [[electron-phonon-coupling]], [[allen-dynes-formula]], [[bulk-lic6]], [[monolayer-lic6]]

## Local result

Only a monolayer LiC6 Γ-point phonon calculation is present: `runs/superconductivity/mono-phonon/ph.out` and `lic6.gamma.dyn`. QE 7.6 reports 21 positive modes, in cm⁻¹:

72.121, 80.197 (×2), 169.540 (×2), 261.140, 483.650 (×2), 502.799 (×2), 835.626, 993.516, 1003.995, 1200.341 (×2), 1203.961 (×2), 1369.561 (×2), 1414.570, 1432.588.

The PH job ends with `JOB DONE.` but reports an IEEE underflow flag. No mode is near zero although three translational acoustic modes are expected at Γ. This is an unresolved acoustic-sum-rule/structure/convergence warning; do not treat the list as a fully validated spectrum. No phonon dispersion or bulk/pristine phonon output was found.

## Literature relation

The paper's Fig. 4 is captioned “Dynamical properties”; Fig. 5 is “Eliashberg function,” DOI [10.1038/nphys2181](https://doi.org/10.1038/nphys2181). Local Γ modes alone do not provide α²F(ω), λ or ωlog and cannot produce a local Tc. See [[electron-phonon-coupling|Electron–Phonon Coupling]] and [[superconducting-critical-temperature|Superconducting Critical Temperature]]. Hashes: [[research-results#Evidence registry (selected SHA-256)]].
