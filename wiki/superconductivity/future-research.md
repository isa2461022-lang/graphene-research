# Future Research

Буцах: [[index]]

Холбоотой: [[research-results]]

## Status boundary

These are proposed follow-ups, not completed calculations. **Not Calculated:** a local EPC/α²F(ω), λ, ωlog, independently predicted Tc, phonon dispersions, and a controlled bulk-versus-monolayer confinement study. The current evidence and its caveats are summarized in [[research-results]]. Do not promote a planned item to a result until input provenance, convergence, and output evidence are recorded.

## Evidence-led follow-ups

1. **Resolve geometry and provenance before interpreting reproduction.** `scripts/prepare_lic6.py` calls its lattice/height values placeholders. Verify the intended structure against the DOI paper and the QE-SSP reference, then retain an as-run manifest that matches the actual inputs (the existing manifest is stale: it records 60 Ry and no bands path, whereas current inputs use 65 Ry and bands outputs exist). Do not silently overwrite historical provenance.
2. **Audit electronic convergence.** Preserve and investigate `c_bands` eigenvalue non-convergence notices in existing logs, floating-point flags, and differences between SCF and DOS Fermi references before making quantitative comparisons. The reviewed jobs report `JOB DONE.`, but completion does not erase those warnings.
3. **Validate the monolayer Γ phonons.** The existing calculation has 21 positive modes but no near-zero acoustic modes at Γ. Check structure, acoustic sum rule, and convergence before treating the spectrum as physical. **Not Calculated:** a full dispersion or bulk/pristine phonon comparison.
4. **Calculate EPC only after approved, validated inputs.** Produce and preserve documented q/k meshes and convergence evidence for phonon perturbations and α²F(ω), then obtain λ and ωlog from that calculation. Until then the values λ=0.33/0.61 and ωlog=715.7/277.8 cm⁻¹ remain paper-attributed inputs, not local results.
5. **Reassess Tc with traceable inputs.** Apply and identify the chosen Allen–Dynes variant, μ*, unit conversion, and any f1/f2 corrections. The present scripts use μ*=0.115 and literature λ/ωlog; their Tc values are arithmetic only. **Not Calculated:** Tc from local EPC data.
6. **Test confinement as a controlled comparison.** Vary vacuum/c-axis spacing while holding in-plane geometry and other settings fixed, and verify state character with spatial wavefunctions or charge density. Present bulk/monolayer DOS differences alone do not isolate confinement or prove an interlayer state.
7. **Map hypotheses explicitly.** H1–H3 were not defined in the supplied task or found in the repository. Record their exact falsifiable wording before evaluating them; until then each is **Not Evaluated**.

## Failure and uncertainty record

No fatal/aborted marker was found in the inspected target runs; the QE jobs end with `JOB DONE.` This is not evidence that all convergence criteria or physical checks passed. Retain the existing warnings: eigenvalue non-convergence in selected band/NSCF runs, IEEE floating-point flags, and the Γ acoustic-mode inconsistency. The monolayer phonon result is incomplete for a validated spectrum; no failed calculation should be rewritten as a successful result, and no missing result should be inferred from the literature.

Primary reference: Profeta, Calandra & Mauri (2012), DOI [10.1038/nphys2181](https://doi.org/10.1038/nphys2181), especially Fig. 2 (bands), Fig. 3 (interlayer-state wavefunction), Fig. 4 (dynamical properties), and Fig. 5 (Eliashberg function). Paper figures are not local calculation outputs.
