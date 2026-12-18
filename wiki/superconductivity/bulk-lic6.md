# Bulk LiC6

Буцах: [[index]]

Холбоотой: [[pristine-graphene]], [[monolayer-lic6]], [[interlayer-state]], [[phonon]], [[electron-phonon-coupling]], [[research-results]]

## Local QE outputs

QE 7.6 SCF/NSCF/bands/DOS/projection files exist under `runs/superconductivity/bulk-lic6/`; inspected jobs end with `JOB DONE.` Current SCF/NSCF/bands inputs and SCF output use 65 Ry. The encoded hexagonal cell contains 6 C + 1 Li; meshes are 8×8×6 SCF and 16×16×12 NSCF. The band path is Γ–M–K–Γ followed by Γ–A–L–H–A.

SCF EF is 8.4612 eV; the DOS-file EF is 8.444 eV. The nearest DOS sample is 1.151 states/eV at 8.440 eV. Two sampled band traces span the SCF EF. Together these support metallicity in the local calculation, not an independently validated reproduction of the paper geometry.

## Limitations

- The NSCF log repeats `c_bands: 1 eigenvalues not converged` for several k points. It finishes, but the warning matters for detailed bands/DOS interpretation.
- `proj.out` reports zero projected charge on Li (atom 7); the Li HGH UPF lacks generated atomic orbitals for this projection. The projection cannot verify the interlayer-state character.
- No bulk phonon, α²F(ω), or EPC-derived λ output is present. Paper-attributed parameters and Tc arithmetic are distinguished in [[research-results|Research Results]].
- The current `runs/superconductivity/manifest.json` is stale against the present 65-Ry inputs and band results.

## Literature relation and provenance

Profeta, Calandra & Mauri (2012), DOI [10.1038/nphys2181](https://doi.org/10.1038/nphys2181): Fig. 1 structure, Fig. 2 bands, Fig. 4 dynamical properties, Fig. 5 Eliashberg function. These figure references are to the paper. QE output/input hashes are in [[research-results#Evidence registry (selected SHA-256)]]. Compare [[pristine-graphene|Pristine Graphene]] and [[monolayer-lic6|Monolayer LiC6]].
