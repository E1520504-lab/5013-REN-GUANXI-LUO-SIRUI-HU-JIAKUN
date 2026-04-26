# Module 07 — MM-GBSA Binding Free Energy Estimation

Manuscript reference: Methods 2.7, Results 3.7.

## Why custom workflow?

AMBER 24's `MMPBSA.py` consistently exited with a segmentation fault
on the truncated-octahedron trajectories generated in module 05 — a
documented issue in this AMBER release. We therefore implemented an
equivalent calculation manually using `sander` for single-point
energies. The custom workflow is equivalent in physics to the
standard `MMPBSA.py` GB workflow but avoids the crash.

## Workflow

```
prep:
  parmed_strip_water.py     — generate nobox topology (complex/protein/ligand)
  cpptraj_rebox.in          — rewrite trajectory with 200 A orthorhombic box
                              (avoids sander integer overflow on trunc-oct)

per-frame energy:
  sander_singlepoint.in     — GB single-point with igb=2, salt=0.15 M
  run_mmgbsa.sh             — orchestrates the per-system calculation

post-processing:
  extract_dG.py             — compute dG_bind per frame, average ensemble
```

## Energy decomposition

Reported `dE_bind` per frame is the sum of:

```
dE_bind = E_complex - E_protein - E_ligand
        = (vdW + EEL + EGB + 1-4 scaled) for each
```

Components reported in the output but **not summed in dE_bind** (left
to user inspection):

```
- E_internal (bonds, angles, dihedrals) — cancel between bound and apo
- ESURF / SASA term — not computed (omitted; see limitations)
- T*S configurational entropy — not computed
```

## sander parameters

| Setting | Value |
|---|---|
| `imin` | 5 (single-point energy) |
| `igb` | 2 (Onufriev-Bashford-Case GB model) |
| `saltcon` | 0.15 M |
| `cut` | 999 A (no cutoff in solute-only system) |
| `rgbmax` | 25 A (Born radii cutoff) |

## Sampling

100 frames evenly spaced over each 100-ns concatenated trajectory.

## Outputs

- `results/mmgbsa_summary.csv`

## Limitations of this estimate

Reported `dE_bind` values are **not estimates of absolute binding
affinity**:

- Configurational-entropy contribution (`-T*S`, typically from
  normal-mode analysis) is not included.
- Nonpolar SASA solvation (`G_SA`) is not included.
- These omissions systematically bias `dE_bind` toward more negative
  values than the true `dG_bind` would be.
- 100-frame ensembles are at the lower end of typical MM-GBSA
  sampling and provide limited statistical power.

The ranking among the four compounds in this study is internally
self-consistent and concordant with two other independent metrics
(ligand RMSD flatness and interaction persistence), supporting its
use as a relative ranking metric. **Do not** compare these `dE_bind`
values against published experimental affinities or against
MM-GBSA values from other studies.

## Headline numbers (results)

| System | dE_bind (kcal/mol) | Replicates |
|---|---|---|
| **729 (CompoundC)** | **-29.4 +/- 4.4** | 3 |
| 711 (CompoundB) | -23.4 +/- 4.1 | 3 |
| Reference (compound 1) | -17.4 +/- 7.1 | 3 |
| 714 (CompoundA) | -14.3 +/- 2.9 | 1 |

Ranking: **729 > 711 > Reference > 714** — identical to the ranking
from interaction-persistence analysis (module 06), providing
internal cross-validation.
