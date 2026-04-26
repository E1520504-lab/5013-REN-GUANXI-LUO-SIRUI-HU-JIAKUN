#!/usr/bin/env python3
"""
Generate the manuscript RMSD-grid figure: 4 systems x 3 replicates,
with protein backbone and ligand heavy-atom RMSD per panel.

Usage:
    python fig_rmsd_grid.py \\
        --md-base ../05_md_simulation/runs \\
        --out fig_rmsd_grid.png

The script expects per-replicate cpptraj output files
`rmsd_protein.dat` and `rmsd_ligand.dat` in each system/replicate
directory. Frame index is converted to ns assuming 10 ps/frame.
"""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

SYSTEMS = [
    ("Reference (compound 1)", ["template", "template_rep2", "template_rep3"]),
    ("711 (CompoundB)",        ["711", "711_rep2", "711_rep3"]),
    ("729 (CompoundC)",        ["729", "729_rep2", "729_rep3"]),
    ("714 (CompoundA)",        ["0714"]),
]

PS_PER_FRAME = 10  # cpptraj writes every 10 ps


def load_rmsd(path: Path) -> tuple[np.ndarray, np.ndarray]:
    arr = np.loadtxt(path, comments="#")
    frames = arr[:, 0]
    rmsd = arr[:, 1]
    time_ns = frames * PS_PER_FRAME / 1000.0
    return time_ns, rmsd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--md-base", required=True,
                    help="Directory containing md_<replicate> subfolders")
    ap.add_argument("--out", default="fig_rmsd_grid.png")
    args = ap.parse_args()

    base = Path(args.md_base)

    fig, axes = plt.subplots(4, 3, figsize=(11, 10), sharex=True, sharey=True)

    for i, (system_label, replicates) in enumerate(SYSTEMS):
        for j in range(3):
            ax = axes[i, j]
            if j >= len(replicates):
                ax.axis("off")
                continue
            rep = replicates[j]
            rep_dir = base / f"md_{rep}"
            try:
                t_p, rmsd_p = load_rmsd(rep_dir / "rmsd_protein.dat")
                t_l, rmsd_l = load_rmsd(rep_dir / "rmsd_ligand.dat")
            except FileNotFoundError:
                ax.text(0.5, 0.5, "data missing",
                        ha="center", va="center", transform=ax.transAxes)
                continue

            ax.plot(t_p, rmsd_p, label="Protein bb", lw=1.0, color="#444")
            ax.plot(t_l, rmsd_l, label="Ligand", lw=1.0, color="#c0392b")
            ax.axvspan(50, 100, alpha=0.08, color="gray")
            ax.axvline(50, color="gray", lw=0.5, ls="--")

            if j == 0:
                ax.set_ylabel(f"{system_label}\nRMSD (Å)", fontsize=9)
            if i == 3:
                ax.set_xlabel("Time (ns)", fontsize=9)
            ax.set_title(f"rep {j+1}", fontsize=8)
            ax.set_xlim(0, 100)
            ax.set_ylim(0, 4.5)
            ax.tick_params(labelsize=7)
            if i == 0 and j == 2:
                ax.legend(loc="upper right", fontsize=7, frameon=False)

    fig.suptitle(
        "Ligand and protein backbone RMSD over 100 ns "
        "(shaded: last 50% used for mean/SD)",
        fontsize=11,
    )
    fig.tight_layout(rect=[0, 0, 1, 0.97])
    fig.savefig(args.out, dpi=200)
    print(f"Saved {args.out}")


if __name__ == "__main__":
    main()
