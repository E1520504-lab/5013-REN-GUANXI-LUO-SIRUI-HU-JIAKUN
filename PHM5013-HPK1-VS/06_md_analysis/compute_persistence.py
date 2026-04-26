#!/usr/bin/env python3
"""
Compute pocket residence and cumulative hydrophobic contact percentages
from cpptraj output.

Inputs (per replicate, in `cpptraj/` subdirectory):
    pocket_com_dist.dat         frame-by-frame ligand COM <-> pocket centre
    contacts_339.dat ... 463.dat per-residue contact (1 if any heavy-atom pair < 8 A)

Outputs:
    interaction_persistence.csv  (across all replicates of all systems)

Definitions:
    Pocket residence:
        fraction of frames where COM-pocket distance <= 10.0 A.
    Cumulative hydrophobic contact:
        fraction of frames where ligand has at least one heavy-atom-to-CB
        distance < 8 A from any of the 6 pocket residues.
"""

import csv
import statistics
from pathlib import Path

import numpy as np


POCKET_RESIDUES = [339, 340, 441, 442, 445, 463]
COM_THRESHOLD_A = 10.0

SYSTEMS = {
    "Reference": ["template", "template_rep2", "template_rep3"],
    "711_CompoundB": ["711", "711_rep2", "711_rep3"],
    "729_CompoundC": ["729", "729_rep2", "729_rep3"],
    "714_CompoundA": ["0714"],
}


def load_com_dist(path: Path) -> np.ndarray:
    """Return distance time series (skip cpptraj header lines starting with '#')."""
    return np.loadtxt(path, comments="#", usecols=1)


def load_contact(path: Path) -> np.ndarray:
    """Native-contacts output: column 2 is fraction-of-pairs in contact per frame."""
    return np.loadtxt(path, comments="#", usecols=1) > 0


def compute_replicate(rep_dir: Path) -> dict:
    """Compute pocket residence and cumulative contact for a single replicate."""
    com = load_com_dist(rep_dir / "pocket_com_dist.dat")
    pocket_residence = float(np.mean(com <= COM_THRESHOLD_A) * 100)

    contacts_per_residue = []
    for r in POCKET_RESIDUES:
        c = load_contact(rep_dir / f"contacts_{r}.dat")
        contacts_per_residue.append(c)
    # cumulative contact = at least one residue has contact this frame
    cumulative = np.any(np.stack(contacts_per_residue, axis=0), axis=0)
    cumulative_pct = float(np.mean(cumulative) * 100)

    return {
        "pocket_residence_pct": pocket_residence,
        "cumulative_contact_pct": cumulative_pct,
    }


def main():
    rows = []
    for system, replicates in SYSTEMS.items():
        per_rep = []
        for rep_name in replicates:
            rep_dir = Path(f"md_{rep_name}")
            if not rep_dir.exists():
                print(f"  warning: {rep_dir} not found, skipping")
                continue
            per_rep.append(compute_replicate(rep_dir))
        if not per_rep:
            continue

        residences = [p["pocket_residence_pct"] for p in per_rep]
        cumulatives = [p["cumulative_contact_pct"] for p in per_rep]
        n = len(per_rep)
        rows.append({
            "system": system,
            "n_replicates": n,
            "pocket_residence_mean_pct": round(statistics.mean(residences), 1),
            "pocket_residence_sd_pct": round(statistics.stdev(residences) if n > 1 else 0, 1),
            "cumulative_contact_mean_pct": round(statistics.mean(cumulatives), 1),
            "cumulative_contact_sd_pct": round(statistics.stdev(cumulatives) if n > 1 else 0, 1),
        })

    Path("results").mkdir(exist_ok=True)
    with open("results/interaction_persistence.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("Wrote results/interaction_persistence.csv")


if __name__ == "__main__":
    main()
