#!/bin/bash
# Generate GAFF parameters and missing-parameter file for a ligand.
# Run once per unique ligand.
#
# Inputs:
#   $1  ligand .pdb file (with hydrogens)
#   $2  net charge (integer)
#
# Outputs:
#   ligand.prepi    — antechamber prep file
#   ligand.frcmod   — supplementary parameters

set -euo pipefail

LIG_PDB="$1"
NET_CHARGE="${2:-0}"
LIG_NAME=$(basename "$LIG_PDB" .pdb)

# 1. Antechamber: assign GAFF atom types + AM1-BCC partial charges
antechamber \
    -i "$LIG_PDB" -fi pdb \
    -o "${LIG_NAME}.prepi" -fo prepi \
    -c bcc \
    -nc "$NET_CHARGE" \
    -at gaff \
    -rn LIG \
    -j 4

# 2. parmchk2: identify and parametrise any missing terms
parmchk2 \
    -i "${LIG_NAME}.prepi" -f prepi \
    -o "${LIG_NAME}.frcmod"

echo "Generated: ${LIG_NAME}.prepi and ${LIG_NAME}.frcmod"
