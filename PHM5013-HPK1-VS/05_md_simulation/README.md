# Module 05 — Molecular Dynamics Simulation

Manuscript reference: Methods 2.5.

## Overview

Each of the four selected ligands is simulated bound to the HPK1
**dimer** (chains A+B of 6NG0) in explicit TIP3P solvent, for 100 ns
of unrestrained NPT production. The dimer environment is used for
all four systems because it represents the target conformational
state for an allosteric stabiliser; a stable binding pose must be
maintained in the dimer for the proposed mechanism (suppression of
trans-autophosphorylation) to be operative.

## Force fields

| Component | Force field |
|---|---|
| Protein | AMBER ff14SB (Maier et al. 2015) |
| Ligand | GAFF (Wang et al. 2004) with AM1-BCC charges (Jakalian et al. 2002) |
| Water | TIP3P (Jorgensen et al. 1983) |
| Counterions | Na+, Cl- (neutralisation only) |

## System assembly

```
prep/
  ├── tleap_complex.in      # tleap input — load ff, build complex
  ├── parmchk2.sh           # supplement missing GAFF parameters
  └── add_ligand_h.sh       # OpenBabel -> antechamber
```

Each prepared complex topology is approximately:
- 568 protein residues
- 1 ligand
- ~33,000 water molecules in a truncated octahedral box
- Na+/Cl- to neutralise; physiological-like ionic strength
- Total ~111,000 atoms

## Simulation protocol

```
protocol/
  ├── min1.in       # 2000 steps, 300 kcal/mol/A^2 restraints on solute
  ├── min2.in       # 5000 steps, unrestrained
  ├── heat.in       # NVT 0->300 K, 100 ps, Langevin gamma=1.0/ps
  ├── equil.in      # NVT equilibration, 100 ps
  └── prod.in       # NPT production, Monte Carlo barostat
```

Production is scheduled as **two consecutive 50-ns segments** on the
PBS queue, with each segment restarting from the final coordinates
and velocities of the preceding stage.

| Setting | Value |
|---|---|
| Ensemble | NPT |
| Temperature | 300 K (Langevin thermostat, gamma = 1.0/ps) |
| Pressure | 1.0 atm (Monte Carlo barostat) |
| Timestep | 2 fs |
| Constraints | SHAKE on bonds to hydrogen |
| Long-range electrostatics | PME, 10 A real-space cutoff |
| Production length | 100 ns per replicate |
| GPU throughput | ~135 ns/day on `pmemd.cuda` |

## Replicates

| System | Ligand | Replicates |
|---|---|---|
| Reference | compound 1 | 3 (rep1, rep2, rep3) |
| 711 (CompoundB) | docked pose | 3 |
| 729 (CompoundC) | docked pose | 3 |
| 714 (CompoundA) | docked pose | **1** |

Independent replicates are produced by varying the Langevin random
seed at the heating stage, generating distinct initial velocity
distributions.

The 714 system is reported in a single replicate. An initial
parameterisation attempt produced an incomplete force-field assignment
because hydrogen atoms were not added to the ligand prior to
`antechamber`; after re-parameterisation with corrected input, one
100-ns trajectory was successfully obtained. Replicates 2 and 3 for
714 were not run within the available timeframe; numerical results
for 714 are reported alongside the triplicate results for the other
systems but are interpreted with appropriate caution regarding
statistical power.

## Total compute

`(3 + 3 + 3 + 1) x 100 ns = 1000 ns ≈ 1 us` of production MD.
`~185 GPU-hours.`
