# Selected hits — placeholder

The 4 selected ligands' SDF files (post-docking, including hydrogens
and partial charges as used in MD parameterisation) should be placed
in this directory under the names below:

- `reference.sdf` — compound 1 from Wang et al. 2021
- `compoundA_714.sdf` — internal ID 714 (monomer-preferred hit)
- `compoundB_711.sdf` — internal ID 711 (conformation-tolerant hit)
- `compoundC_729.sdf` — internal ID 729 (dimer-selective hit)

Each file should contain a single conformer (the Vina top-1 docked
pose used as the MD starting structure), with explicit hydrogens
added at pH 7.4 and AM1-BCC partial charges precomputed by
`antechamber`.

## Vina pose IDs (cross-reference to module 03 output)

| File | Internal ID | Vina pose | Source campaign |
|---|---|---|---|
| reference.sdf | untitled-query-1_0 | top-1 pose | dimer (rank 10) |
| compoundA_714.sdf | 0_714_4_0 | top-1 pose | monomer (rank 2) |
| compoundB_711.sdf | 0_711_8_0 | top-1 pose | dimer (rank 2) |
| compoundC_729.sdf | 0_729_22_0 | top-1 pose | dimer (rank 1) |
