# Module 04 — Docking Protocol Validation (Sunitinib Redocking)

Manuscript reference: Methods 2.4, Results 3.4.

## Purpose

Validate that the AutoDock Vina protocol used in the main screening
campaign (module 03) reproduces a known crystallographic binding pose.
The co-crystallised ATP-competitive inhibitor sunitinib (PDB ligand
B49) is redocked into its native pocket in 6NG0 and compared to the
crystal pose by symmetry-corrected heavy-atom RMSD.

## Inputs

- `6NG0_chainA.pdb` — chain A only, sunitinib retained
- `B49_crystal.sdf` — sunitinib extracted from 6NG0, with bond orders
  assigned from the RCSB ideal molecule

## Workflow

```bash
./1_prep_receptor.sh    # generate receptor PDBQT (sunitinib removed)
./2_redock_5reps.sh     # 5 independent Vina redocks
python 3_analyze_rmsd.py  # symmetry-corrected RMSD vs crystal
```

## Box and Vina parameters

The redocking box matches the main screening box dimensions
(24.2 x 24.2 x 24.2 A) but is centred on the geometric centre of
the crystallographic sunitinib pose, so that the orthosteric ATP
pocket is enclosed.

```
Centre:  geometric centre of B49_crystal.sdf heavy atoms
Edges:   24.2 x 24.2 x 24.2 A
exhaustiveness = 32
num_modes = 20
energy_range = 4 kcal/mol
```

## Replicates

Five replicates with distinct random seeds: 1042, 2042, 3042, 4042, 5042.

## RMSD calculation

Pose accuracy is computed as **symmetry-corrected heavy-atom RMSD**
using `rdkit.Chem.AllChem.GetBestRMS`, which considers all chemically
valid atom-mapping permutations. This correction is essential because
sunitinib contains chemically equivalent atoms in its pyrrole and
indolinone rings; an order-preserving RMSD calculation gives values
formally above the 2 A threshold even for visually correct poses
(see manuscript Section 3.4).

Validation success criterion: top-1 heavy-atom RMSD < 2.0 A.

## Outputs

- `results/redocking_summary.csv` — per-replicate top-1 score and
  symmetry-corrected RMSD
- `results/per_pose_rmsd.csv` — RMSD for all 20 modes per replicate

## Headline numbers (results)

| Quantity | Value |
|---|---|
| Vina top-1 score, mean across 5 reps | **-9.83 +/- 0.06 kcal/mol** |
| Symmetry-corrected RMSD, mean across 5 reps | **1.84 +/- 0.07 A** |
| Range | 1.72 - 1.90 A |
| Replicates passing 2 A threshold | **5/5** |
| Centre-of-mass displacement from crystal | < 1 A in all replicates |

The Vina protocol with these parameters reproducibly identifies poses
comparable to crystallographically determined binding modes. Note that
this validation is performed at the orthosteric site (where
crystallographic ground truth was available); pose accuracy at the
allosteric site cannot be directly experimentally validated.
