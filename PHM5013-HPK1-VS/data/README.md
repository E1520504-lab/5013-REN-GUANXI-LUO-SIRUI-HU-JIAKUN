# Data — files referenced from the analysis modules

## Files included

```
data/
├── 6NG0_chainA.pdb              # placeholder; actual file from Vanda
├── compound1_query.sdf          # ROCS pharmacophore template
├── selected_hits/
│   ├── reference.sdf            # compound 1 docked pose
│   ├── compoundA_714.sdf
│   ├── compoundB_711.sdf
│   └── compoundC_729.sdf
└── representative_frames/
    ├── sunitinib_crystal.pdb
    ├── sunitinib_redocked_rep1.pdb
    ├── 729_md_frame_500.pdb     # representative MD pose, 729 rep1
    ├── 711_md_frame_500.pdb
    └── reference_md_frame_500.pdb
```

## What this directory is for

These are the small reference structures needed by the figure scripts
in `08_figures/` and the documentation. They are committed to the
repository so that figures can be regenerated without access to the
HPC `/scratch` filesystem.

Larger files (full trajectories, all per-replicate output files) are
**not** included; see each module's README for instructions on
regenerating them from the original Vina/AMBER inputs.

## Format conventions

- **SDF files**: contain explicit hydrogens, single conformer
- **PDB files**: contain ligand only (no receptor) unless noted
- **Coordinates** are in the original 6NG0 reference frame so that
  files in this directory are mutually superposable

## Provenance

When committing real data files in place of these placeholders, please
include in this README a brief note on:

1. The original Vanda `/scratch` path of each file
2. The MD frame number (for `*_frame_*.pdb` files)
3. The compound's internal ID (e.g., `0_729_22_0`) and Vina pose number
