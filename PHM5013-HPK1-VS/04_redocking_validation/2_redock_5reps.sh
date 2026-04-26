#!/bin/bash
# Five independent sunitinib redocks with distinct random seeds.
# Box centred on the crystallographic ligand pose; box dimensions
# match the main screening campaign for consistency.

set -euo pipefail

RECEPTOR="receptor.pdbqt"
LIGAND="B49_crystal.pdbqt"   # sunitinib with bond orders from RCSB ideal mol
SEEDS=(1042 2042 3042 4042 5042)

# Compute box centre from crystal ligand heavy-atom centroid
read CX CY CZ <<<$(python -c "
from rdkit import Chem
from rdkit.Chem import AllChem
mol = Chem.MolFromMolFile('B49_crystal.sdf', removeHs=False)
conf = mol.GetConformer()
n = mol.GetNumHeavyAtoms()
cx = sum(conf.GetAtomPosition(i).x for i in range(mol.GetNumAtoms())
         if mol.GetAtomWithIdx(i).GetAtomicNum() != 1) / n
cy = sum(conf.GetAtomPosition(i).y for i in range(mol.GetNumAtoms())
         if mol.GetAtomWithIdx(i).GetAtomicNum() != 1) / n
cz = sum(conf.GetAtomPosition(i).z for i in range(mol.GetNumAtoms())
         if mol.GetAtomWithIdx(i).GetAtomicNum() != 1) / n
print(f'{cx:.3f} {cy:.3f} {cz:.3f}')
")

mkdir -p redock_interactive

for SEED in "${SEEDS[@]}"; do
    REP_DIR="redock_interactive/rep_$(echo $SEED | head -c 1)"
    mkdir -p "$REP_DIR"

    vina \
        --receptor "$RECEPTOR" \
        --ligand "$LIGAND" \
        --center_x "$CX" --center_y "$CY" --center_z "$CZ" \
        --size_x 24.2 --size_y 24.2 --size_z 24.2 \
        --seed "$SEED" \
        --exhaustiveness 32 \
        --num_modes 20 \
        --energy_range 4 \
        --out "$REP_DIR/redock_out.pdbqt" \
        --log "$REP_DIR/redock.log"

    echo "Replicate seed $SEED done."
done
