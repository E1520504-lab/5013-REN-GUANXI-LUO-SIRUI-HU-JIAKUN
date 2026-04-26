#!/bin/bash
#PBS -q batch_gpu
#PBS -l select=1:ncpus=8:ngpus=1:mem=32GB
#PBS -l walltime=24:00:00
#PBS -N hpk1_md_prod
#PBS -j oe
#
# Submit one production segment (50 ns) as a PBS job. The full
# 100-ns trajectory is built from two consecutive 50-ns segments,
# each restarting from the previous segment's restart file.
#
# Usage:
#   qsub -v SEGMENT=1 pbs_template.sh
#   qsub -v SEGMENT=2 pbs_template.sh    # after segment 1 completes

set -euo pipefail
cd "$PBS_O_WORKDIR"
module load amber/24

SEGMENT="${SEGMENT:-1}"

if [ "$SEGMENT" = "1" ]; then
    INPUT_RST="equil.rst7"
else
    INPUT_RST="prod1.rst7"
fi

OUT_BASE="prod${SEGMENT}"

pmemd.cuda -O \
    -i  prod.in \
    -p  complex.prmtop \
    -c  "$INPUT_RST" \
    -ref "$INPUT_RST" \
    -o  "${OUT_BASE}.out" \
    -r  "${OUT_BASE}.rst7" \
    -x  "${OUT_BASE}.nc"

echo "Production segment $SEGMENT complete."
