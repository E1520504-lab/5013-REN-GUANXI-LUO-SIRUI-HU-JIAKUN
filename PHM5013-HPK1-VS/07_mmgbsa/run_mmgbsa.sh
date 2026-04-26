#!/bin/bash
# Run the full custom MM-GBSA pipeline for a single replicate.
#
# Prereqs in current directory (or specified by env vars):
#   complex.prmtop          original solvated topology
#   prod_combined.nc        concatenated 100-ns trajectory (from module 06)
#
# Outputs:
#   complex_energies.dat    per-frame complex single-point energies
#   protein_energies.dat    per-frame protein-only energies
#   ligand_energies.dat     per-frame ligand-only energies
#   dG_per_frame.csv        per-frame dE_bind = E_complex - E_protein - E_ligand

set -euo pipefail

# 1. Generate nobox topologies
python parmed_strip_water.py complex.prmtop --ligand-mask :LIG

# 2. Rebox trajectory (100-frame stride for single-point efficiency)
cpptraj -i cpptraj_rebox.in

# 3. Extract 100 evenly spaced frames into individual restart files
mkdir -p frames
cpptraj <<'EOF'
parm complex.nobox.prmtop
trajin prod_rebox.nc
strip :WAT,Na+,Cl-
trajout frames/frame netcdf nobox onlyframes 1 last 100
EOF

# 4. Single-point energies for complex / protein / ligand
for TOP in complex protein ligand; do
    OUT="${TOP}_energies.dat"
    : > "$OUT"
    for FRAME in frames/frame.*; do
        sander -O \
            -i sander_singlepoint.in \
            -p "${TOP}.nobox.prmtop" \
            -c "$FRAME" \
            -o sander.tmp.out \
            -r sander.tmp.rst \
            -ref "$FRAME"
        # Parse total energy from sander output
        E=$(grep "Etot" sander.tmp.out | head -1 | awk '{print $3}')
        echo "$E" >> "$OUT"
    done
    rm -f sander.tmp.out sander.tmp.rst mdinfo
done

# 5. Combine into per-frame dG and summary
python extract_dG.py
echo "Done. See dG_per_frame.csv and dG_summary.txt."
