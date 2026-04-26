#!/bin/bash
# Prepare receptor for sunitinib redocking validation.
# Uses Meeko's mk_prepare_receptor.py with --allow_bad_res to skip
# the 13 N- and C-terminal residues with disorder; all skipped
# residues are >15 A from the sunitinib pocket, so this does not
# affect the redocking calculation.

set -euo pipefail

INPUT="6NG0_chainA.pdb"            # chain A only, post-PyMOL clean
OUTPUT="receptor.pdbqt"

mk_prepare_receptor.py \
    --read_pdb "$INPUT" \
    -o "$OUTPUT" \
    --allow_bad_res \
    -p   # default pH 7.4 protonation

echo "Output: $OUTPUT"
