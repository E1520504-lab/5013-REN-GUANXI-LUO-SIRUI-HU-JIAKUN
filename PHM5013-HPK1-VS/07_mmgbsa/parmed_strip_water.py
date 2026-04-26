#!/usr/bin/env python3
"""
Generate non-periodic (no-box) topology files for MM-GBSA single-point
calculations using ParmEd. Three files are produced per system:

    complex.nobox.prmtop   complete solute
    protein.nobox.prmtop   solute minus ligand
    ligand.nobox.prmtop    ligand only

Why nobox?  sander in single-point mode (imin=5) expects non-periodic
topologies. The original production topology is fully periodic to
support PME electrostatics; ParmEd is used to strip water + ions and
remove the periodic box flag.

Usage:
    python parmed_strip_water.py complex.prmtop --ligand-mask :LIG
"""

import argparse
from pathlib import Path

import parmed as pmd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prmtop", help="Original solvated topology")
    ap.add_argument("--ligand-mask", default=":LIG",
                    help="Atom-selection mask identifying the ligand")
    ap.add_argument("--output-dir", default=".")
    args = ap.parse_args()

    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)

    # Load and strip water + counterions
    top = pmd.load_file(args.prmtop)
    top.strip(":WAT,Na+,Cl-")

    # Remove periodic box flag for sander single-point
    top.box = None

    # Save complex (protein + ligand)
    top.save(str(out / "complex.nobox.prmtop"), overwrite=True)

    # Protein-only
    protein = pmd.load_file(args.prmtop)
    protein.strip(":WAT,Na+,Cl-")
    protein.strip(args.ligand_mask)
    protein.box = None
    protein.save(str(out / "protein.nobox.prmtop"), overwrite=True)

    # Ligand-only
    ligand = pmd.load_file(args.prmtop)
    ligand.strip(":WAT,Na+,Cl-")
    ligand.strip(f"!{args.ligand_mask}")  # keep only ligand
    ligand.box = None
    ligand.save(str(out / "ligand.nobox.prmtop"), overwrite=True)

    print("Wrote complex/protein/ligand nobox topologies to", out)


if __name__ == "__main__":
    main()
