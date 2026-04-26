# Representative frames — placeholder

This directory should contain small PDB files used by the figure
scripts in `08_figures/`. These are not produced automatically by
the analysis modules; they are extracted manually from the
trajectories with the following procedure.

## Extracting frames from MD trajectories

In cpptraj:

```
parm complex.prmtop
trajin prod_combined.nc
trajout 729_md_frame_500.pdb pdb onlyframes 5000
go
quit
```

For redocking poses (PDBQT -> PDB):

```bash
# Convert the top-1 redocked sunitinib pose to PDB
obabel redock_out.pdbqt -O sunitinib_redocked_rep1.pdb -m -p 7.4
```

For the crystal sunitinib pose:

```bash
# Extract HETATM B49 from the original 6NG0
grep "HETATM.*B49" 6NG0.pdb > sunitinib_crystal.pdb
```

## Files expected in this directory

| File | Description |
|---|---|
| `sunitinib_crystal.pdb` | B49 HETATM block extracted from 6NG0 |
| `sunitinib_redocked_rep1.pdb` | Top-1 redocked pose, replicate 1 |
| `729_md_frame_500.pdb` | 729 MD trajectory at 50 ns (rep1) |
| `711_md_frame_500.pdb` | 711 MD trajectory at 50 ns (rep1) |
| `reference_md_frame_500.pdb` | Reference MD trajectory at 50 ns (rep1) |

These should each be small files (a few KB) and are safe to commit.
