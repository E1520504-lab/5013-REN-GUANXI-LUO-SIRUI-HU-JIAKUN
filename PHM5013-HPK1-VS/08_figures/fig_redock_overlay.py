#!/usr/bin/env python3
"""
Generate the sunitinib redocking overlay figure (manuscript Section 3.4).

Renders crystal and redocked sunitinib poses in the orthosteric ATP
pocket of 6NG0 chain A, with the protein as cartoon and pocket
residues highlighted.

Run via PyMOL:
    pymol -cq fig_redock_overlay.py -- --out fig_redock_overlay.png
"""

# Standard PyMOL run-as-script idiom
from pymol import cmd
import sys


def parse_args():
    out = "fig_redock_overlay.png"
    receptor = "../04_redocking_validation/receptor_chainA.pdb"
    crystal = "../data/representative_frames/sunitinib_crystal.pdb"
    redocked = "../data/representative_frames/sunitinib_redocked_rep1.pdb"
    if "--out" in sys.argv:
        i = sys.argv.index("--out")
        out = sys.argv[i + 1]
    return receptor, crystal, redocked, out


def main():
    receptor, crystal, redocked, out = parse_args()

    cmd.load(receptor, "receptor")
    cmd.load(crystal, "xtal")
    cmd.load(redocked, "redock")

    # Receptor as light cartoon
    cmd.hide("everything", "receptor")
    cmd.show("cartoon", "receptor")
    cmd.color("gray80", "receptor")

    # Crystal pose: yellow sticks
    cmd.hide("everything", "xtal")
    cmd.show("sticks", "xtal")
    cmd.color("yelloworange", "xtal")

    # Redocked pose: cyan sticks
    cmd.hide("everything", "redock")
    cmd.show("sticks", "redock")
    cmd.color("cyan", "redock")

    # Highlight ATP pocket residues by proximity to the crystal pose
    cmd.select("pocket", "byres (receptor within 5.0 of xtal)")
    cmd.show("surface", "pocket")
    cmd.set("transparency", 0.6, "pocket")
    cmd.color("paleyellow", "pocket")

    # Camera
    cmd.orient("xtal")
    cmd.zoom("xtal", buffer=8.0)

    # Render
    cmd.set("ray_shadows", 0)
    cmd.bg_color("white")
    cmd.ray(1600, 1200)
    cmd.png(out, dpi=300)
    print(f"Saved {out}")


main()
