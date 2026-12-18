# Research Results: Lithium-Decorated Graphene

Буцах: [[index]]

Холбоотой: [[pristine-graphene]], [[bulk-lic6]], [[monolayer-lic6]], [[interlayer-state]], [[quantum-confinement]], [[phonon]], [[electron-phonon-coupling]], [[allen-dynes-formula]], [[superconducting-critical-temperature]], [[future-research]]

## Scope and evidence labels

This page reviews existing outputs; no calculation was run for this report. “Local QE result” means data present in the workspace logs/data files. It does not by itself establish an independent reproduction of the cited paper. “Paper-attributed” values are hard-coded as reference values in the local Tc script. “Formula recalculation” is not a new QE or electron–phonon calculation.

Primary reference: A. Profeta, C. Calandra and F. Mauri, “Phonon-mediated superconductivity in graphene by lithium deposition,” *Nature Physics* 8, 131–134 (2012), DOI [10.1038/nphys2181](https://doi.org/10.1038/nphys2181).

The publisher article page captions identify Fig. 1 as crystal structure, Fig. 2 as electronic band structure, Fig. 3 as interlayer-state wavefunction, Fig. 4 as dynamical properties, and Fig. 5 as Eliashberg function. These are literature references, not figures produced from the local calculations.

## Executive summary

- The pristine-graphene files under `runs/graphene/*/reference/` are bundled QE 7.0 example outputs, not a new pristine run made for this comparison.
- Local bulk and monolayer LiC6 QE 7.6 SCF, NSCF, bands, DOS and projection outputs are present. Inspected jobs end with `JOB DONE.` Band traces span their SCF Fermi references and the DOS is finite near EF.
- Only a monolayer LiC6 Γ-point phonon calculation is present. It reports 21 positive frequencies from 72.121 to 1432.588 cm⁻¹, not a dispersion or EPC calculation. No bulk or pristine phonon output was found.
- No local α²F(ω), q-resolved EPC, or independently calculated λ output is present. λ and ωlog in the Tc script are paper-attributed inputs. Its Tc values are formula arithmetic using μ*=0.115, not results derived from the QE runs.
- The existing run manifest is stale relative to current inputs/outputs: it records 60 Ry and says the bands path is missing, while current SCF/NSCF/bands inputs/logs use 65 Ry and bands outputs exist.
- H1, H2 and H3 were not defined in the repository or supplied research request. They cannot be scored without inventing the hypotheses.

## Evidence classes

| Class | Evidence | Interpretation |
|---|---|---|
| Bundled QE reference | `runs/graphene/{bands,edos}/reference/` | Actual QE 7.0 example outputs; not a new independent calculation in this review. |
| Local QE outputs | `runs/superconductivity/bulk-lic6/`, `mono-lic6/`, `mono-phonon/` | Actual QE 7.6 output/data files. Some convergence and physical-consistency warnings remain. |
| Paper-attributed inputs | `scripts/calculate_tc.py` | λ, ωlog and reference Tc are hard-coded in the script; not parsed from local QE output. Its comment calls the source “Table 1”; that specific table attribution is unverified here. |
| Formula recalculation | `results/superconductivity/tc_comparison.csv` | Local formula outputs from literature inputs and μ*=0.115; not an ab initio prediction. |
| Hypotheses | No H1/H2/H3 statements found | Not evaluable until exact statements are recorded. |

## Electronic structure and DOS

The band-crossing count below is a discrete data check: it counts traces in the sampled band file whose energy range spans the SCF Fermi reference. It is not a Fermi-surface calculation.

| System and evidence | Local observation | Interpretation / limitation |
|---|---|---|
| Pristine graphene, bundled reference | SCF EF = −1.6767 eV; DOS header EF = −1.724 eV. Nearest DOS sample is −1.729 eV with 4.46×10⁻⁴ states/eV. One discrete band trace spans the SCF EF. | Consistent with a Dirac-point DOS minimum and band crossing. EF references differ by 47 meV; finite grid/smearing and reference-run provenance limit precision. SCF logs contain repeated `c_bands` eigenvalue non-convergence notices. |
| Bulk LiC6, local QE 7.6 | SCF EF = 8.4612 eV; DOS header EF = 8.444 eV. Nearest DOS sample is 1.151 states/eV at 8.440 eV. Two discrete band traces span SCF EF. | Metallic crossing and finite near-EF DOS are supported. NSCF reports one eigenvalue not converged at several k points; retain this caveat. |
| Monolayer LiC6, local QE 7.6 | SCF EF = −0.3412 eV; DOS header EF = −0.313 eV. Nearest DOS sample is 1.957 states/eV at −0.310 eV. Three discrete band traces span SCF EF. | Metallic crossing and finite near-EF DOS are supported. SCF and NSCF/DOS EF differ by about 28 meV. |

The local monolayer path is Γ–M–K–Γ. The bulk path is Γ–M–K–Γ followed by Γ–A–L–H–A. `scripts/plot_lic6.py` centers bands with SCF EF but DOS with the DOS-file EF, so the panels do not use precisely the same zero. Paper Fig. 2 is the literature band-structure comparison, not the source of these QE data.

## Interlayer state and dimensionality

Paper Fig. 3 is captioned “Interlayer-state wavefunction.” Local LiC6 bands and `projwfc` output do not establish this spatial character. The Li HGH UPF does not provide generated atomic orbitals for the projection, and `proj.out` gives zero projected charge for Li (atom 7). No state-resolved real-space wavefunction/density visualization is included in the reviewed results. The interlayer-state mechanism is therefore a literature result here, not an independently reproduced result.

Bulk and monolayer inputs differ in c-axis cell size and Li z coordinate. This comparison is relevant to [[quantum-confinement|dimensionality/confinement]], but it does not isolate confinement from simultaneous changes to periodic spacing and geometry.

## Phonons, EPC and critical temperature

Only `runs/superconductivity/mono-phonon/ph.out` provides local phonon frequencies. Its 21 positive Γ modes in cm⁻¹ are: 72.121, 80.197 (×2), 169.540 (×2), 261.140, 483.650 (×2), 502.799 (×2), 835.626, 993.516, 1003.995, 1200.341 (×2), 1203.961 (×2), 1369.561 (×2), 1414.570, 1432.588. No mode is near zero even though three translational acoustic modes are expected at Γ. The PH job ends with `JOB DONE.` and reports an IEEE underflow flag. Audit acoustic sum rule, structure and convergence before treating this as a validated physical spectrum.

| System | λ (paper-attributed) | ωlog (paper-attributed, cm⁻¹) | Paper Tc (K) | Formula output (K) | Absolute difference (K) |
|---|---:|---:|---:|---:|---:|
| Bulk LiC6 | 0.33 | 715.7 | 0.9 | 0.63 | 0.27 |
| Monolayer LiC6 | 0.61 | 277.8 | 8.1 | 8.17 | 0.07 |

The local formula script uses μ*=0.115. Because λ and ωlog are paper-attributed hard-coded inputs, agreement in Tc arithmetic is not numerical reproduction of the QE/EPC calculation. Pristine graphene has no Tc entry in the local comparison CSV. See [[electron-phonon-coupling|Electron–Phonon Coupling]], [[allen-dynes-formula|Allen–Dynes Formula]], and [[superconducting-critical-temperature|Superconducting Critical Temperature]].

## H1–H3

No definitions for H1, H2 or H3 were found in the repository or supplied request. Assigning claims to these labels would invent the hypotheses. Once written down, available evidence can be mapped carefully: Fermi crossings/DOS are locally supported; the interlayer-state wavefunction and EPC mechanism remain literature-only; Tc is formula arithmetic from paper-attributed inputs.

## Warnings and unresolved work

- Inspected jobs end with `JOB DONE.`, but `bulk-lic6/nscf.out` repeats `c_bands: 1 eigenvalues not converged`; `mono-lic6/bands.out` also has this warning. Pristine-reference SCF logs contain repeated instances. These are preserved as warnings, not treated as clean convergence.
- QE outputs report IEEE floating-point flags. They are not fatal by themselves when the job completes, but deserve review.
- The monolayer Γ spectrum lacks near-zero acoustic modes. There is no bulk phonon output or full phonon dispersion.
- No local EPC/α²F/λ output exists. The λ sweep varies an assumed λ at fixed ωlog and μ*; it is sensitivity analysis, not a computed coupling.
- `runs/superconductivity/manifest.json` is stale against current files: it records 60 Ry and no bands path. Current inputs/logs show 65 Ry and bands outputs. Reconcile before relying on it as the as-run provenance manifest.
- `scripts/prepare_lic6.py` explicitly labels lattice/height inputs as placeholders; the output runs are real QE calculations for the encoded geometry, but agreement with the paper structure remains unverified.
- No fatal/aborted marker was found in the inspected target outputs; this does not erase the convergence warnings above.

## Paper figure map

Profeta, Calandra & Mauri, DOI [10.1038/nphys2181](https://doi.org/10.1038/nphys2181): Fig. 1 crystal structure; Fig. 2 electronic band structure; Fig. 3 interlayer-state wavefunction; Fig. 4 dynamical properties; Fig. 5 Eliashberg function. These numbers refer to the paper, not local PNGs.

## Evidence registry (selected SHA-256)

Paths/hashes below identify files inspected for this synthesis. Raw QE outputs were not edited.

| Evidence file | SHA-256 |
|---|---|
| `runs/graphene/bands/reference/scf.out` | `1cd96c4cb10b89d4695bb7037eddfc9b695a5bb3d6856a9977ef9817fa6df57f` |
| `runs/graphene/bands/reference/bands.out` | `1841746eb28c9754699addc410ab71c919f35dacb63d98d344b48724f3dc0949` |
| `runs/graphene/bands/reference/gr.bands.gnu` | `2d2229dc2a8ebfd14f34559fae3e41c9cdcf1086707d61cf89b06f27e651ac2b` |
| `runs/graphene/edos/reference/nscf.out` | `ca38924f675202651abbdc1628e81cd83ed73e2283fd8844aa82147913458036` |
| `runs/graphene/edos/reference/gr.dos` | `7c6b54d65311ec0dd17927a730f2b0f72684374d0211422d7b3c926b0c60e41c` |
| `runs/superconductivity/bulk-lic6/scf.out` | `904381779b9e5e375a7a2c2b9b1eae0fb175620a8b5a920e2e1d3b37a475df47` |
| `runs/superconductivity/bulk-lic6/nscf.out` | `10556fccf76fe372e109cc6e56b31aadf227853480a68b4b0e829c3837967c52` |
| `runs/superconductivity/bulk-lic6/bands.out` | `acd44060b24b53c6fb00f5eaba84358fcb81b343a1702c9c761bf5006bee07b4` |
| `runs/superconductivity/bulk-lic6/bands.dat.gnu` | `c8f59a3860830f7c1c189c2f56abfb91e92d0cb724d0316bb7f0545b447611a5` |
| `runs/superconductivity/bulk-lic6/lic6.dos.dat` | `15a5c784e9dc1cbcf9ef14245f9f9ffe0459a0b2d09f95262edfd37dc15915ff` |
| `runs/superconductivity/bulk-lic6/proj.out` | `619057641f1293ec07ddc4b6e57d3fa561f3c187cfbd40848d77c5e023d3783b` |
| `runs/superconductivity/mono-lic6/scf.out` | `87be8eb46d23b4b180f34a4a893a8cf23026b2c52ba16ee71c32c6cb0855c0d8` |
| `runs/superconductivity/mono-lic6/nscf.out` | `42cb7ee778b9d72dbd03ac6aa71441d891ca8ea3fcd8f1f7f48574f204345c25` |
| `runs/superconductivity/mono-lic6/bands.out` | `c44e5f146dd0ffb93d61e69eaefaa71a81f73827edba411ae5621777fbe39647` |
| `runs/superconductivity/mono-lic6/bands.dat.gnu` | `1ed22df4003d707768613ae728a76b57f146cbc20c4428e6c909627a4b7dc598` |
| `runs/superconductivity/mono-lic6/lic6.dos.dat` | `36925ea1894ed42fa476b3acd91fa29f10f468193014a36de93279ea9456b905` |
| `runs/superconductivity/mono-lic6/proj.out` | `3c9c7acbcc8d651c19ad168489aa9f0b2de084213abcb41d71e5470185f08ef1` |
| `runs/superconductivity/mono-phonon/ph.out` | `64de5991781936d4fca7c458d6c787fc8b89bd9e7d6de065e59126f8075ded0d` |
| `runs/superconductivity/mono-phonon/lic6.gamma.dyn` | `e90f5cc7daa3fd34a3428e97856c8ee1c3e57baa7458d18e2b5927854958718b` |
| `results/superconductivity/tc_comparison.csv` | `74ab3aa45257ce39b18c7c79b60b7f91700da2962cf55f40cead362912424965` |
| `scripts/calculate_tc.py` | `c5b80d9bcf030a1c6436ae98a7af2ec76e2c6dd194f927da9f2b33dc47d3c58d` |
| `scripts/prepare_lic6.py` | `22be6c8c3118620da504a8b506a451bff49fe9693cb764096fa7215591b926d1` |
| `runs/superconductivity/manifest.json` (stale record) | `70b449150f6975dab1000fe0b73a03507f02142796dd4e9edc2f9f549956f6ae` |
