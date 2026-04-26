#!/bin/bash
# Prepare HPK1 receptor for AutoDock Vina (PDBQT format)
#
# Tools: AutoDockTools (MGLTools 1.5.6+) `prepare_receptor4.py`
# Equivalent modern tool: Meeko `mk_prepare_receptor.py`
#
# Usage:
#   ./prepare_receptor.sh 6NG0_clean.pdb 6NG0_dimer.pdbqt
#
# Or for the monomer:
#   ./prepare_receptor.sh 6NG0_monomer.pdb 6NG0_monomer.pdbqt

set -euo pipefail

INPUT_PDB="${1:-6NG0_clean.pdb}"
OUTPUT_PDBQT="${2:-${INPUT_PDB%.pdb}.pdbqt}"

# AutoDockTools approach (used in this project):
prepare_receptor4.py \
  -r "$INPUT_PDB" \
  -o "$OUTPUT_PDBQT" \
  -A hydrogens     `# add polar hydrogens` \
  -U nphs_lps      `# remove non-polar H, lone pairs` \
  -e               `# delete every nonstandard residue not in dict`

echo "Output written to $OUTPUT_PDBQT"

# Modern equivalent with Meeko:
#
# mk_prepare_receptor.py \
#   --read_pdb "$INPUT_PDB" \
#   -o "$OUTPUT_PDBQT" \
#   -p             `# pH 7.4 (default)` \
#   --allow_bad_res
