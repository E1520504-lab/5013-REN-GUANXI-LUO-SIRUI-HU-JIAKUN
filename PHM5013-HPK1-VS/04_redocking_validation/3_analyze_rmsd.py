#!/usr/bin/env python3
"""
Compute symmetry-corrected heavy-atom RMSD between redocked sunitinib
poses and the crystallographic reference.

Symmetry correction is essential because sunitinib has chemically
equivalent atoms in its pyrrole and indolinone rings; an order-
preserving RMSD calculation gives values formally above the 2 A
threshold even for visually correct poses.

Reference: RDKit AllChem.GetBestRMS, which considers all valid
atom-mapping permutations.

Usage:
    python 3_analyze_rmsd.py
"""

import csv
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import AllChem


CRYSTAL_SDF = "B49_crystal.sdf"
REDOCK_BASE = Path("redock_interactive")
SUMMARY_CSV = "results/redocking_summary.csv"


def load_crystal(path: str) -> Chem.Mol:
    """Load crystallographic reference with bond orders from RCSB."""
    mol = Chem.MolFromMolFile(path, removeHs=True)
    if mol is None:
        raise RuntimeError(f"Failed to load {path}")
    return mol


def load_redocked_top1(pdbqt_path: Path) -> Chem.Mol:
    """Extract top-1 pose from a Vina PDBQT output and convert to RDKit Mol."""
    # Read PDBQT, extract first MODEL block (top-1 pose)
    with open(pdbqt_path) as f:
        lines = []
        in_model = False
        for line in f:
            if line.startswith("MODEL"):
                in_model = True
                continue
            if line.startswith("ENDMDL"):
                break
            if in_model:
                lines.append(line)
    pdb_text = "".join(lines)
    mol = Chem.MolFromPDBBlock(pdb_text, removeHs=True)
    return mol


def parse_top1_score(log_path: Path) -> float:
    """Parse top-1 Vina affinity (kcal/mol) from a .log file."""
    with open(log_path) as f:
        for line in f:
            if line.lstrip().startswith("1 "):  # mode 1 row in Vina log
                return float(line.split()[1])
    return float("nan")


def main():
    crystal = load_crystal(CRYSTAL_SDF)

    rows = []
    rmsds = []
    scores = []

    for rep_dir in sorted(REDOCK_BASE.glob("rep_*")):
        seed = rep_dir.name.split("_")[1]
        out_pdbqt = rep_dir / "redock_out.pdbqt"
        log = rep_dir / "redock.log"
        if not (out_pdbqt.exists() and log.exists()):
            continue
        score = parse_top1_score(log)
        try:
            redocked = load_redocked_top1(out_pdbqt)
            # GetBestRMS handles symmetry-equivalent atom mappings
            rmsd = AllChem.GetBestRMS(redocked, crystal)
        except Exception as e:
            print(f"  rep_{seed}: RMSD failed ({e})")
            continue
        rows.append({"seed": seed, "top1_kcal_mol": score, "rmsd_A": rmsd})
        rmsds.append(rmsd)
        scores.append(score)
        print(f"  rep_{seed}: score = {score:.3f} kcal/mol, RMSD = {rmsd:.3f} A")

    Path("results").mkdir(exist_ok=True)
    with open(SUMMARY_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["seed", "top1_kcal_mol", "rmsd_A"])
        w.writeheader()
        w.writerows(rows)

    if rmsds:
        import statistics

        print(
            f"\nMean Vina top-1 score: "
            f"{statistics.mean(scores):.3f} +/- {statistics.stdev(scores):.3f} kcal/mol"
        )
        print(
            f"Mean symmetry-corrected RMSD: "
            f"{statistics.mean(rmsds):.3f} +/- {statistics.stdev(rmsds):.3f} A"
        )
        n_pass = sum(1 for r in rmsds if r < 2.0)
        print(f"Replicates with RMSD < 2.0 A: {n_pass}/{len(rmsds)}")


if __name__ == "__main__":
    main()
