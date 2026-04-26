# Module 01 — Target Structure Preparation

Manuscript reference: Methods 2.1, Results 3.1.

## Inputs

- `6NG0.pdb` (RCSB) — HPK1 kinase domain inactive-state crystal,
  T165E/S171E phosphomimetic, domain-swapped homodimer.

## Steps

### 1. Strip waters and co-crystallised ligand (PyMOL)

```bash
# In PyMOL:
load 6NG0.pdb
remove resn HOH
remove resn B49        # sunitinib
save 6NG0_clean.pdb
```

### 2. Generate two parallel receptor preparations

```bash
# Dimer receptor (chains A + B)
cp 6NG0_clean.pdb 6NG0_dimer.pdb

# Monomer receptor (chain A only)
# In PyMOL:
load 6NG0_clean.pdb
remove chain B
save 6NG0_monomer.pdb
```

### 3. Add hydrogens + Gasteiger charges + PDBQT (AutoDockTools)

See `prepare_receptor.sh`.

### 4. Localise the allosteric pocket (blind dock compound 1)

See `blind_dock_compound1.sh`. Compound 1 docks into the C-lobe
hydrophobic groove with Vina score -8.64 kcal/mol; the geometric
centre of this docked pose,
**(-45.13, -54.11, -43.52) Å**, is used as the box centre for all
subsequent screening.

## Outputs

- `6NG0_dimer.pdbqt` — main dimer docking receptor
- `6NG0_monomer.pdbqt` — main monomer docking receptor
- Pocket centre coordinates (above)
- `pocket_residues.txt` — six pocket-lining residues identified by
  visual inspection of the docked compound-1 pose

## Notes on missing residues

The deposited 6NG0 coordinates contain unresolved residues:

- N-terminal: residues -1, 0, 1–5 (chain A); residues -1, 0, 1–6
  (chain B)
- P-loop: residues 26–28 (chain A); 26–29 (chain B); residue 50 in
  chain B
- Activation loop: residues 161–165 (chain A) — note this includes
  the T165E phosphomimetic site, whose disorder reflects the
  inherent flexibility of the inactive activation loop
- C-terminal: residues 303–307 (chain A); various in chain B

Loop reconstruction was **not performed**. The docking calculation
used the deposited atomic coordinates as is. The missing P-loop
residues lie within the orthosteric ATP-binding site (~38 Å from
the targeted allosteric pocket centre) and do not affect ligand
sampling at the allosteric site. The successful sunitinib redocking
validation (module 04) supports the adequacy of the receptor model
in the orthosteric pocket; pose accuracy at the allosteric site
cannot be directly experimentally validated.
