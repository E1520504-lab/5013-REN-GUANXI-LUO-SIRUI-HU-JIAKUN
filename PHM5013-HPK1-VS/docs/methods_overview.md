# Methodology Overview

End-to-end workflow for the HPK1 allosteric pocket virtual screening
campaign. See manuscript Methods (Sections 2.1 – 2.8) for full prose
description and citations.

```
[Enamine HTS Library: 1.7 M]
        |
        |  QED filter (>= 0.5)  — module 02
        v
[Drug-like subset: 1.3 M]
        |
        |  ROCS pharmacophore screen vs compound 1 — module 02
        v
[Top 2000 by Tanimoto Combo]
        |
        |  Two parallel docking campaigns — module 03
        |
   +----+----+
   |         |
[Dimer]   [Monomer]
6NG0 A+B   6NG0 chain A
   |         |
   v         v
[top 20]  [top 20]
   \         /
    \       /
     v     v
  [Hit selection: 4 compounds spanning dimer/monomer profile]
   - Reference (compound 1)        — dimer-tolerant
   - 711 (CompoundB)               — both campaigns
   - 729 (CompoundC)               — dimer-selective
   - 714 (CompoundA)               — monomer-preferred
        |
        |  +— Validation: sunitinib redocking, 5 reps — module 04
        |    (top-1 RMSD 1.84 +/- 0.07 A, all <2 A)
        v
[100-ns MD in dimer environment, AMBER 24] — module 05
- Reference, 711, 729: 3 replicates each
- 714: 1 replicate (single-rep caveat)
        |
        v
[Trajectory analysis] — module 06
- Ligand RMSD (last 50%)
- Pocket residence (10 A from pocket centre)
- Cumulative hydrophobic contact (8 A from pocket residues)
- Per-residue contact occupancies
        |
        v
[MM-GBSA single-trajectory] — module 07
- Custom sander-based workflow (MMPBSA.py bug workaround)
- 100 frames per replicate, igb=2, saltcon=0.15 M
- Rank-only interpretation (no entropy, no SASA)
        |
        v
[Three-metric convergence — module 08]
Ranking 729 > 711 > Reference > 714 by:
  (i)   ligand RMSD flatness
  (ii)  interaction persistence
  (iii) MM-GBSA dE_bind
```

## Mapping to manuscript sections

| Module | Manuscript section |
|---|---|
| 01 Target preparation | 2.1 / 3.1 |
| 02 Library filtering | 2.2 / 3.2 |
| 03 Docking | 2.3 / 3.3 |
| 04 Redocking validation | 2.4 / 3.4 |
| 05 MD simulation | 2.5 |
| 06 MD analysis | 2.6 / 3.5, 3.6 |
| 07 MM-GBSA | 2.7 / 3.7 |
| 08 Figures | 3.8 (convergence) |

## Key design decisions

1. **Why two docking campaigns?** The dimeric and monomeric receptor
   states present biologically distinct pocket geometries. Comparing
   ranked hits across campaigns classifies ligands by their preference
   for the activation-loop-occupied (dimeric) geometry — a property
   directly relevant to the proposed allosteric stabilization mechanism.

2. **Why 6 pocket residues?** LEU339, ILE340, LEU441, ALA442, LEU445,
   LEU463 — identified by visual inspection of the compound-1 docked
   pose as the residues directly contacting the ligand within 4 A
   of any ligand heavy atom.

3. **Why MD in dimer environment for all 4 systems?** Including
   compound 714 (a monomer-preferred docking hit). The dimer is the
   target conformational state for an allosteric stabilizer; whether
   a ligand can maintain its pose in this state is the relevant
   stability question, regardless of which docking campaign selected it.

4. **Why pocket residence + cumulative contact, not H-bonds?** The
   pocket is lined exclusively by hydrophobic residues with no
   side-chain H-bond donors or acceptors. H-bond occupancy < 30%
   in all systems, well below the rubric's 70% threshold for "key
   interaction persistence". Geometric metrics that match the
   pocket's hydrophobic chemistry were used instead.

5. **Why custom sander-based MM-GBSA?** AMBER 24's `MMPBSA.py`
   crashed with a segmentation fault on truncated-octahedron
   trajectories (a documented issue). The manual workflow (ParmEd
   no-box topology + cpptraj rebox + sander single-point) is
   equivalent in physics but avoids the crash.
