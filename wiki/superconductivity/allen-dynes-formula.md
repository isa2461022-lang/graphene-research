# Allen–Dynes Formula

Буцах: [[index]]

Холбоотой: [[electron-phonon-coupling]], [[research-results]]

## Use and scope

The Allen–Dynes family estimates the superconducting critical temperature from an electron–phonon coupling λ, logarithmic phonon frequency ωlog, and Coulomb pseudopotential μ*. A commonly used expression is

`Tc = (ωlog / 1.2) exp[-1.04(1+λ)/(λ − μ*(1+0.62λ))]`,

with ωlog converted to temperature units. The full Allen–Dynes formulation can include strong-coupling and shape correction factors f1 and f2; the project scripts do not implement those factors. See [[electron-phonon-coupling]] for the provenance limits of the inputs and the Tc comparison in [[research-results]].

## Project implementation

`scripts/calculate_tc.py` uses μ*=0.115 and `1 cm⁻¹ = 1.438776877 K`, then applies the expression above with the 1.2 denominator. It hard-codes the literature-attributed inputs recorded in [[research-results]]:

- Bulk LiC6: λ=0.33, ωlog=715.7 cm⁻¹; reference Tc=0.9 K; script output=0.63 K.
- Monolayer LiC6: λ=0.61, ωlog=277.8 cm⁻¹; reference Tc=8.1 K; script output=8.17 K.

The paper DOI is [10.1038/nphys2181](https://doi.org/10.1038/nphys2181); Fig. 5 is captioned as the Eliashberg function. The script comment identifies its numbers as “Table 1” values, but that precise table attribution has not been independently verified. Do not interpret the close arithmetic values as numerical reproduction of the paper’s DFT/EPC calculation.

## Evidence classification

**Actual QE Tc: Not Calculated.** No local QE output supplies λ or ωlog; the local Γ-point phonon output is not an EPC result. The CSV `results/superconductivity/tc_comparison.csv` records formula arithmetic from the hard-coded literature inputs. This review did not run QE or recalculate the sweep. `scripts/sweep_lambda.py` fixes ωlog=277.8 cm⁻¹ and μ*=0.115 while varying assumed λ across 0.2, 0.5, 0.61, 0.8, 1.0 and 1.5; it is a sensitivity study, not a computed EPC curve. Its source SHA-256 is `ef92718ee5c01db400f573d77d3dcd90686b5af07ad556f4937012e7b7adaa8b`.

Selected source hashes: `scripts/calculate_tc.py` — `c5b80d9bcf030a1c6436ae98a7af2ec76e2c6dd194f927da9f2b33dc47d3c58d`; `results/superconductivity/tc_comparison.csv` — `74ab3aa45257ce39b18c7c79b60b7f91700da2962cf55f40cead362912424965`. Full context and warnings: [[research-results#Evidence registry (selected SHA-256)]].
