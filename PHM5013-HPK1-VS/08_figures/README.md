# Module 08 — Figure Generation

Manuscript reference: all figures in Sections 3.4 - 3.8.

## Figures

### `fig_rmsd_grid.py` — manuscript Figure (RMSD grid)

A 4 x 3 panel figure showing ligand and protein backbone RMSD over
the 100-ns trajectories for each compound and each replicate.

- Rows: Reference, 711, 729, 714 (single column for 714)
- Columns: rep1, rep2, rep3
- Two curves per panel: protein backbone (CA), ligand (heavy atoms)
- Vertical line at 50 ns marks the boundary between production
  segments
- Shaded region from 50 - 100 ns shows the equilibrated half used
  for mean/SD calculation

Inputs:
    `06_md_analysis/results/ligand_rmsd_all.csv`
    raw `rmsd_ligand.dat` and `rmsd_protein.dat` per replicate
    (placed in the per-system directories)

### `fig_redock_overlay.py` — manuscript Figure (sunitinib redock)

Side-by-side or overlay rendering of the crystallographic sunitinib
pose vs. the redocked pose (from the best replicate) in the
orthosteric ATP pocket of 6NG0 chain A.

- Crystal pose: yellow sticks
- Redocked pose: cyan sticks
- Receptor: cartoon, light gray
- Pocket residues highlighted as transparent surface
- Annotation: symmetry-corrected RMSD = 1.84 +/- 0.07 A

Inputs:
    `data/representative_frames/sunitinib_crystal.pdb`
    `data/representative_frames/sunitinib_redocked_rep1.pdb`

This script uses PyMOL Python API (`pymol -cq`).

## Optional / Supporting Information figures

These are not in the main manuscript but are produced by the same
scripts with different flags:

- Per-residue RMSF (chain A and chain B separately)
- Cumulative-contact time series for each replicate
- MM-GBSA dE_bind histograms

See script docstrings for details.
