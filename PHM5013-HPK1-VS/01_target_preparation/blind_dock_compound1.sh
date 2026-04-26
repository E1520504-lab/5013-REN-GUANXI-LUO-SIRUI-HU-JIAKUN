#!/bin/bash
# Blind-dock compound 1 (Wang 2021, validated HPK1 inhibitor) into the
# monomeric receptor to localise the allosteric pocket.
#
# A large 80x80x80 A box centred on the protein geometric centre allows
# the ligand to find its preferred site. The geometric centre of the
# top docked pose is then used as the screening box centre.
#
# Result: compound 1 docks into the C-lobe hydrophobic groove with
# Vina score -8.641 kcal/mol; box centre (-45.13, -54.11, -43.52) A.

set -euo pipefail

RECEPTOR="6NG0_monomer.pdbqt"
LIGAND="compound1.pdbqt"
OUT="compound1_blind_dock.pdbqt"
LOG="compound1_blind_dock.log"

# Compute protein geometric centre (CB-atom average) for blind-dock box centre
# (in this project the whole-protein mean was used; values illustrative)
CX=$(awk '/^ATOM/ {sum+=substr($0,32,8); n++} END {printf "%.3f", sum/n}' \
     6NG0_monomer.pdb)
CY=$(awk '/^ATOM/ {sum+=substr($0,40,8); n++} END {printf "%.3f", sum/n}' \
     6NG0_monomer.pdb)
CZ=$(awk '/^ATOM/ {sum+=substr($0,48,8); n++} END {printf "%.3f", sum/n}' \
     6NG0_monomer.pdb)

echo "Protein centre: $CX $CY $CZ"

vina \
  --receptor "$RECEPTOR" \
  --ligand "$LIGAND" \
  --center_x "$CX" --center_y "$CY" --center_z "$CZ" \
  --size_x 80 --size_y 80 --size_z 80 \
  --exhaustiveness 32 \
  --num_modes 20 \
  --energy_range 4 \
  --out "$OUT" \
  --log "$LOG"

# After running, extract the geometric centre of the top-scoring pose:
#   in PyMOL: load $OUT; select pose1, state 1
#   then iterate_state 1, pose1, sum_x = sum_x + x ...
# (procedure used in this project to derive (-45.13, -54.11, -43.52))
