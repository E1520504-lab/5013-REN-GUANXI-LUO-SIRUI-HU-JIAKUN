#!/usr/bin/env python3
"""
Compute per-residue contact occupancies from cpptraj nativecontacts output.

For each replicate and each pocket residue, calculates the fraction of
frames in which the ligand has at least one heavy atom within 8 A of
the residue side chain.

Outputs:
    results/per_residue_contacts.csv    (4 systems x 6 residues)
"""

import csv
import statistics
from pathlib import Path

import numpy as np


POCKET_RESIDUES = {
    339: "LEU339",
    340: "ILE340",
    441: "LEU441",
    442: "ALA442",
    445: "LEU445",
    463: "LEU463",
}

SYSTEMS = {
    "Reference": ["template", "template_rep2", "template_rep3"],
    "711_CompoundB": ["711", "711_rep2", "711_rep3"],
    "729_CompoundC": ["729", "729_rep2", "729_rep3"],
    "714_CompoundA": ["0714"],
}


def occupancy(path: Path) -> float:
    """Fraction of frames where at least one ligand-residue heavy-atom pair is < 8 A."""
    arr = np.loadtxt(path, comments="#", usecols=1)
    return float(np.mean(arr > 0) * 100)


def main():
    rows = []
    for system, replicates in SYSTEMS.items():
        per_residue = {res_name: [] for res_name in POCKET_RESIDUES.values()}
        for rep in replicates:
            rep_dir = Path(f"md_{rep}")
            if not rep_dir.exists():
                continue
            for res_id, res_name in POCKET_RESIDUES.items():
                p = rep_dir / f"contacts_{res_id}.dat"
                if not p.exists():
                    continue
                per_residue[res_name].append(occupancy(p))
        n = len(replicates)
        row = {"system": system, "n_replicates": n}
        for res_name, vals in per_residue.items():
            if vals:
                row[f"{res_name}_pct"] = round(statistics.mean(vals), 1)
            else:
                row[f"{res_name}_pct"] = None
        rows.append(row)

    Path("results").mkdir(exist_ok=True)
    with open("results/per_residue_contacts.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("Wrote results/per_residue_contacts.csv")


if __name__ == "__main__":
    main()
