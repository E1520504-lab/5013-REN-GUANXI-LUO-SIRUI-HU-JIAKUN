# NUS Vanda HPC — Setup notes

This project was executed on the **NUS Vanda HPC cluster**. Specific
queue names and node configurations referenced in this repository:

| Queue | Resources | Used for |
|---|---|---|
| `cpu_serial` | Single-CPU jobs | Docking (Vina), redocking, analysis |
| `batch_cpu` | Multi-CPU CPU nodes | Docking parallel sweeps |
| `batch_gpu` | NVIDIA GPU nodes | MD production (`pmemd.cuda`) |

## Module loads (illustrative)

```bash
# Anaconda + python tooling
module load miniforge

# AMBER 24
module load amber/24
# (provides tleap, antechamber, parmchk2, cpptraj, sander, pmemd, pmemd.cuda)

# Optional: explicit OpenBabel / RDKit
conda activate phm5013-hpk1-vs   # see environment.yml
```

## Storage layout used during the project

```
/scratch/<userid>/
  ├── 6NG0.pdb                 # source structure
  ├── receptor.pdbqt           # main dimer docking receptor
  ├── HPK1_monomer.pdbqt       # main monomer docking receptor
  ├── redock_validation/       # sunitinib redock files
  ├── md_results/
  │   ├── md_template/         # Reference compound 1 system
  │   ├── md_template_rep2/
  │   ├── md_template_rep3/
  │   ├── md_711/  md_711_rep2/  md_711_rep3/
  │   ├── md_729/  md_729_rep2/  md_729_rep3/
  └── md_0714/                 # 714 single replicate (re-parameterised)
```

This `/scratch` layout is system-specific. Files in this Git repository
are renamed and reorganised for clarity; mappings between repository
filenames and the original `/scratch` paths are noted in each module's
README.

## PBS job submission template

```bash
#!/bin/bash
#PBS -q batch_gpu
#PBS -l select=1:ncpus=8:ngpus=1:mem=32GB
#PBS -l walltime=24:00:00
#PBS -N hpk1_md_prod
#PBS -j oe

cd $PBS_O_WORKDIR
module load amber/24

# 50 ns segment 1
pmemd.cuda -O \
  -i prod1.in -p complex.prmtop -c equil.rst7 \
  -o prod1.out -r prod1.rst7 -x prod1.nc \
  -ref equil.rst7

# 50 ns segment 2 (continuing from segment 1)
pmemd.cuda -O \
  -i prod2.in -p complex.prmtop -c prod1.rst7 \
  -o prod2.out -r prod2.rst7 -x prod2.nc \
  -ref equil.rst7
```

A working version of this template is at `05_md_simulation/pbs_template.sh`.
