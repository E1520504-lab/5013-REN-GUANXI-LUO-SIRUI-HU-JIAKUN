# Module 06 — MD Trajectory Analysis

Manuscript reference: Methods 2.6, Results 3.5 - 3.6.

## Workflow

```
prod1.nc + prod2.nc           (per replicate)
       |
       v
[cpptraj: concatenate, reimage, RMS-fit on protein CA]
       |
       +-> ligand RMSD          (cpptraj_rmsd.in)        --> rmsd_ligand.dat
       +-> protein RMSD         (cpptraj_rmsd.in)        --> rmsd_protein.dat
       +-> protein RMSF         (cpptraj_rmsf.in)        --> rmsf_protein.dat
       +-> ligand-pocket dists  (cpptraj_interactions.in)--> pocket_distances.dat
       +-> H-bond occupancies   (cpptraj_interactions.in)--> hbonds.dat
       |
       v
[Python aggregation]
       |
       +-> compute_persistence.py  --> pocket residence
       |                            --> cumulative hydrophobic contact
       |
       +-> compute_perresidue.py   --> per-residue contact occupancies
       |
       v
results/
  ├── ligand_rmsd_all.csv
  ├── protein_rmsd_all.csv
  ├── interaction_persistence.csv
  └── per_residue_contacts.csv
```

## Pocket-residence and contact criteria

The targeted pocket is lined exclusively by hydrophobic residues
(LEU339, ILE340, LEU441, ALA442, LEU445, LEU463); none has a
side-chain hydrogen-bond donor or acceptor. Hydrogen-bond occupancy
remained below 30% in all systems and replicates, well below the
70% rubric threshold. Two complementary geometric metrics are used
instead:

| Metric | Definition |
|---|---|
| **Pocket residence** | Fraction of frames where ligand centre of mass is within 10 A of the pocket geometric centre (CA of the 6 pocket residues). |
| **Cumulative hydrophobic contact** | Fraction of frames where the ligand has at least one heavy-atom-to-CB distance < 8 A from any of the 6 pocket residues. |

Per-residue contact occupancies are also computed (fraction of
frames within 8 A of each individual pocket residue).

All metrics are computed per-replicate and averaged across replicates
(n=3 for Reference, 711, 729; n=1 for 714).

## Outputs

| File | Content |
|---|---|
| `results/ligand_rmsd_all.csv` | per-replicate mean ligand RMSD (last 50%) |
| `results/protein_rmsd_all.csv` | per-replicate mean protein backbone RMSD |
| `results/interaction_persistence.csv` | 4 systems x 3 metrics |
| `results/per_residue_contacts.csv` | 4 systems x 6 residues, mean occupancy |
| `results/hbond_summary.csv` | top H-bond pairs and occupancies (SI) |
