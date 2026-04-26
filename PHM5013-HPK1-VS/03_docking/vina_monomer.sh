#!/bin/bash
# Monomer-receptor docking campaign — 2000 ligands against 6NG0 chain A only
#
# Identical box parameters and Vina settings to vina_dimer.sh; the only
# difference is the receptor file. Comparing the resulting ranked lists
# classifies ligands by their preference for the activation-loop-occupied
# (dimeric) versus solvent-exposed (monomeric) pocket geometry.

set -euo pipefail

RECEPTOR="6NG0_monomer.pdbqt"
LIG_DIR="ligands_pdbqt"
OUT_DIR="results/monomer_runs"
SUMMARY="results/monomer_all_scores.csv"

mkdir -p "$OUT_DIR"
echo "ligand_id,top1_kcal_mol" > "$SUMMARY"

for LIG in "$LIG_DIR"/*.pdbqt; do
    BASE=$(basename "$LIG" .pdbqt)
    OUT="$OUT_DIR/${BASE}_out.pdbqt"
    LOG="$OUT_DIR/${BASE}.log"

    vina \
        --config box_params.txt \
        --receptor "$RECEPTOR" \
        --ligand "$LIG" \
        --out "$OUT" \
        --log "$LOG" \
        > /dev/null 2>&1

    TOP1=$(grep -m1 "REMARK VINA RESULT" "$OUT" | awk '{print $4}')
    echo "${BASE},${TOP1}" >> "$SUMMARY"
done

sort -t, -k2,2g "$SUMMARY" | head -n 21 > results/monomer_top20.csv
echo "Done. Top 20 saved to results/monomer_top20.csv"
