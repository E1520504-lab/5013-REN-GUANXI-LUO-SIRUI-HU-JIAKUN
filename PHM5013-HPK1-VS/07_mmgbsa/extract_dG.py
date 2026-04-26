#!/usr/bin/env python3
"""
Combine per-frame complex/protein/ligand energies into dE_bind.

Inputs (one value per line, one line per frame):
    complex_energies.dat
    protein_energies.dat
    ligand_energies.dat

Outputs:
    dG_per_frame.csv     frame, E_complex, E_protein, E_ligand, dE_bind
    dG_summary.txt       mean +/- sd of dE_bind across the ensemble
"""

import csv
import statistics


def load(path):
    with open(path) as f:
        return [float(line.strip()) for line in f if line.strip()]


def main():
    Ec = load("complex_energies.dat")
    Ep = load("protein_energies.dat")
    El = load("ligand_energies.dat")

    n = min(len(Ec), len(Ep), len(El))
    dGs = []
    with open("dG_per_frame.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["frame", "E_complex", "E_protein", "E_ligand", "dE_bind"])
        for i in range(n):
            dG = Ec[i] - Ep[i] - El[i]
            w.writerow([i + 1, Ec[i], Ep[i], El[i], dG])
            dGs.append(dG)

    mean = statistics.mean(dGs)
    sd = statistics.stdev(dGs) if n > 1 else 0.0

    with open("dG_summary.txt", "w") as f:
        f.write(f"n_frames = {n}\n")
        f.write(f"dE_bind_mean = {mean:.3f}\n")
        f.write(f"dE_bind_sd   = {sd:.3f}\n")

    print(f"dE_bind = {mean:.3f} +/- {sd:.3f} kcal/mol  (n={n})")


if __name__ == "__main__":
    main()
