#!/usr/bin/env python3
"""
Filter a compound library by QED (quantitative estimate of drug-likeness).

QED reference:
    Bickerton et al. (2012) "Quantifying the chemical beauty of drugs."
    Nat. Chem. 4, 90-98. DOI: 10.1038/nchem.1243

Usage:
    python qed_filter.py \\
        --input Enamine_HTS.smi.gz \\
        --output enamine_qed.smi \\
        --threshold 0.5
"""

import argparse
import gzip
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import QED


def open_input(path: Path):
    if str(path).endswith(".gz"):
        return gzip.open(path, "rt")
    return open(path, "r")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="Input .smi or .smi.gz")
    ap.add_argument("--output", required=True, help="Output .smi (filtered)")
    ap.add_argument(
        "--threshold",
        type=float,
        default=0.5,
        help="Minimum QED score (default: 0.5)",
    )
    ap.add_argument(
        "--report-every",
        type=int,
        default=100_000,
        help="Progress reporting interval",
    )
    args = ap.parse_args()

    n_total = 0
    n_kept = 0

    with open_input(Path(args.input)) as fin, open(args.output, "w") as fout:
        for line in fin:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            n_total += 1
            parts = line.split()
            smi = parts[0]
            cid = parts[1] if len(parts) > 1 else f"mol_{n_total}"
            mol = Chem.MolFromSmiles(smi)
            if mol is None:
                continue
            try:
                q = QED.qed(mol)
            except Exception:
                continue
            if q >= args.threshold:
                fout.write(f"{smi}\t{cid}\t{q:.4f}\n")
                n_kept += 1
            if n_total % args.report_every == 0:
                pct = (n_kept / n_total) * 100 if n_total else 0
                print(
                    f"  processed {n_total:>10}  kept {n_kept:>10}  "
                    f"({pct:5.2f} % retention)"
                )

    pct = (n_kept / n_total) * 100 if n_total else 0
    print(f"\nDone. Total {n_total} -> kept {n_kept} ({pct:.2f} %).")


if __name__ == "__main__":
    main()
