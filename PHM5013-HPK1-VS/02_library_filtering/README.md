# Module 02 — Library Filtering and Pharmacophore Prefiltering

Manuscript reference: Methods 2.2, Results 3.2.

## Inputs

- `Enamine_HTS_2025-12.smi.gz` — Enamine HTS Collection (December 2025
  release; ~1.7 M compounds). **Not committed to repository** (large +
  vendor-licensed). Download from
  https://enamine.net/compound-collections/screening-collection/hts-collection
- `compound1.sdf` — pharmacophore query (Wang et al. 2021)

## Workflow

### Stage 1: QED filter (RDKit)

```bash
python qed_filter.py \
  --input Enamine_HTS_2025-12.smi.gz \
  --output enamine_qed.smi \
  --threshold 0.5
```

Output: 1.3 M compounds with QED >= 0.5.

### Stage 2: ROCS pharmacophore screen (OpenEye)

```bash
# OpenEye ROCS — commercial software
rocs -dbase enamine_qed.sdf \
     -query compound1.sdf \
     -prefix enamine_rocs \
     -besthits 2000 \
     -rankby TanimotoCombo
```

Output: 2000 compounds ranked by Tanimoto Combo score.

**Open-source alternative**: shape-it (Silicos-it) provides
shape-based similarity scoring. Tanimoto Combo combines shape and
electrostatic similarity; for shape-only:

```bash
shape-it -dbase enamine_qed.sdf -ref compound1.sdf -out enamine_shape.sdf
```

## Outputs

- `enamine_qed.smi` (intermediate, large file, not committed)
- `enamine_top2000.sdf` (the 2000 compounds passed to docking; not
  committed due to vendor data licensing)

## Note on the role of pharmacophore filtering

This filter is a **chemotype prior**, not a pocket constraint:
compound 1's native binding pocket requires extra-kinase-domain
residues absent from 6NG0 (see manuscript Section 2.1). The filter
enriches the library for drug-like, kinase-relevant chemistry; the
subsequent structure-based docking (module 03) independently selects
for pocket compatibility against the dimeric and monomeric 6NG0
receptors.
