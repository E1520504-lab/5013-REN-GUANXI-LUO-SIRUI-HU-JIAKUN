# Module 03 — Structure-Based Virtual Screening

Manuscript reference: Methods 2.3, Results 3.3.

## Inputs

- `6NG0_dimer.pdbqt` (from module 01) — dimeric receptor
- `6NG0_monomer.pdbqt` (from module 01) — monomeric receptor
- 2000 ROCS-prefiltered ligands as PDBQT (from module 02)

## Box parameters (identical for both campaigns)

```
Centre:  (-45.13, -54.11, -43.52) A
Edges:   24.2 x 24.2 x 24.2 A
```

See `box_params.txt` for the full Vina config block.

## Vina parameters (identical for both campaigns)

| Parameter | Value |
|---|---|
| Scoring function | Vina (default) |
| `exhaustiveness` | 32 |
| `num_modes` | 20 |
| `energy_range` | 4 kcal/mol |

## Workflow

### Two parallel campaigns

```bash
./vina_dimer.sh   # 2000 ligands x dimer receptor
./vina_monomer.sh # 2000 ligands x monomer receptor
```

Each campaign produces a sorted top-N list per receptor. Top-20
from each campaign are summarised in `results/dimer_top20.csv` and
`results/monomer_top20.csv`.

### Hit selection

Top-ranked compounds from each campaign are inspected visually in
PyMOL to filter out poses spanning the dimer interface or extending
into solvent. Four compounds are then selected to span distinct
dimer/monomer scoring profiles:

| Internal ID | Manuscript label | Profile | Dimer | Monomer |
|---|---|---|---|---|
| compound 1 | Reference | Pharmacophore template | -8.99 (#10) | -8.83 (#4) |
| 711 | CompoundB | Conformation-tolerant | -9.19 (#2) | -9.12 (#1) |
| 729 | CompoundC | Dimer-selective | -9.47 (#1) | -8.62 (#15) |
| 714 | CompoundA | Monomer-preferred | n/a (>top 20) | -8.96 (#2) |

(Vina scores in kcal/mol; rank in parentheses.)

## Outputs

- `results/dimer_top20.csv` — top 20 dimer-campaign hits
- `results/monomer_top20.csv` — top 20 monomer-campaign hits
- (Full top-N lists not committed; available on request)
