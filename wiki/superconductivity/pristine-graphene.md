# Pristine Graphene

Буцах: [[index]]

Холбоотой: [[bulk-lic6]], [[monolayer-lic6]], [[research-results]], [[superconducting-critical-temperature]]

## Local electronic structure

The baseline is the bundled QE-SSP-style output under `runs/graphene/`; calculations are stored in `reference/`. These are QE 7.0 example outputs, not a new calculation performed for this comparison.

The band reference follows Γ–K–M–Γ and ends with `JOB DONE.` Its SCF output gives EF = −1.6767 eV. The DOS NSCF output gives EF = −1.7241 eV; the nearest DOS grid sample is −1.729 eV with 4.46×10⁻⁴ states/eV. This is consistent with a Dirac-point DOS minimum, not a claim of an exact zero.

The SCF converged total energy but also reports repeated `c_bands` eigenvalue non-convergence notices. The SCF and DOS Fermi references differ by about 47 meV; finite sampling and smearing limit quantitative precision.

## Comparison and source

Li decoration produces finite local DOS near EF in [[bulk-lic6|Bulk LiC6]] and [[monolayer-lic6|Monolayer LiC6]]. The relevant paper comparison is Fig. 2, electronic band structure; it is not the source of the bundled pristine QE data. Paper: Profeta, Calandra & Mauri (2012), DOI [10.1038/nphys2181](https://doi.org/10.1038/nphys2181).

Local evidence paths: `runs/graphene/bands/reference/{scf.out,bands.out,gr.bands.gnu}` and `runs/graphene/edos/reference/{nscf.out,gr.dos}`. Exact hashes: [[research-results#Evidence registry (selected SHA-256)]].
