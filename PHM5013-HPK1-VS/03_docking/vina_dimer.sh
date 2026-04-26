#!/bin/bash
# Dimer-receptor docking campaign — 2000 ligands against 6NG0 chains A+B
#
# Each ligand is docked with the same Vina parameters (see box_params.txt).
# Top-1 score and pose are extracted per ligand; summary CSV is built
# from the per-ligand .log files.

set -euo pipefail

RECEPTOR="6NG0_dimer.pdbqt"
LIG_DIR="ligands_pdbqt"           # directory of 2000 prepared ligand PDBQTs
OUT_DIR="results/dimer_runs"
SUMMARY="results/dimer_all_scores.csv"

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

    # Extract top-1 affinity from log (Vina puts mode 1 score after "REMARK VINA RESULT:")
    TOP1=$(grep -m1 "REMARK VINA RESULT" "$OUT" | awk '{print $4}')
    echo "${BASE},${TOP1}" >> "$SUMMARY"
done

# Sort by score (most negative first) and keep top 20
sort -t, -k2,2g "$SUMMARY" | head -n 21 > results/dimer_top20.csv
echo "Done. Top 20 saved to results/dimer_top20.csv"
