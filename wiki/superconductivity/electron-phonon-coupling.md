# Electron–Phonon Coupling

Буцах: [[index]]

Холбоотой: [[phonon]], [[allen-dynes-formula]], [[monolayer-lic6]]

## Meaning

Electron–phonon coupling (EPC) describes interaction between electronic states and lattice vibrations. In this project the paper’s Eliashberg function α²F(ω), its integral coupling λ, and logarithmic phonon frequency ωlog are literature quantities unless a local EPC calculation explicitly produces them. A phonon frequency list or `projwfc` output alone does not determine λ.

## Literature values — not local QE results

Profeta, Calandra & Mauri, *Nature Physics* (2012), DOI [10.1038/nphys2181](https://doi.org/10.1038/nphys2181), present dynamical properties in Fig. 4 and the Eliashberg function in Fig. 5. The project’s `scripts/calculate_tc.py` labels these reference inputs as “Table 1” values: bulk LiC6 λ=0.33, ωlog=715.7 cm⁻¹; monolayer LiC6 λ=0.61, ωlog=277.8 cm⁻¹. This specific table attribution is unverified in the reviewed source; see [[research-results]].

## Local QE evidence

**Not Calculated:** no local α²F(ω), q-resolved EPC, or QE-derived λ/ωlog is present in the reviewed outputs. The only local phonons are 21 positive Γ-point frequencies for monolayer LiC6 (`runs/superconductivity/mono-phonon/ph.out`); there is no phonon dispersion, bulk phonon result, or EPC output. The Γ spectrum also lacks near-zero translational acoustic modes, an unresolved validation issue. `projwfc` files are orbital projections, not EPC calculations; the available Li projection is zero and the Li pseudopotential reports no generated atomic orbitals.

The existing [[allen-dynes-formula|Tc script]] inserts literature λ and ωlog rather than extracting them from QE. Its output is therefore formula arithmetic, not an independently calculated superconducting result. **Not Calculated:** EPC and superconductivity from the local QE data. See [[phonon|phonon evidence]] and [[monolayer-lic6|monolayer electronic evidence]].

Evidence locations and selected hashes: `runs/superconductivity/mono-phonon/ph.out` (`64de5991781936d4fca7c458d6c787fc8b89bd9e7d6de065e59126f8075ded0d`); script source `scripts/calculate_tc.py` (`c5b80d9bcf030a1c6436ae98a7af2ec76e2c6dd194f927da9f2b33dc47d3c58d`). Full registry: [[research-results#Evidence registry (selected SHA-256)]].
