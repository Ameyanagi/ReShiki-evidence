# MO diagram draws levels at the wrong place on its numeric eV axis

ReShiki 0.17.1-nightly.20261205.47468012015.1 (macOS arm64). Native `mo_diagram` graphics rendered with MCP `file_save`, plus the app's own export.

- `gui-export-mo-reactant.png` – made in the app with Predict → xTB → Show results → Orbitals → **Place MO diagram**
  (bromomethane, g-xTB) and Export PNG: HOMO−2 −12.56 eV is drawn at about −18 and LUMO −0.62 eV at about −3
- `gui-object-no-pictures.png` / `.rsk` – the same GUI object (below 2, above 2) with pictures removed, rendered headlessly: identical positions
- `da-ts-below2-above2.png` / `.rsk` – Diels–Alder TS energies, 6 rows: 4.54 at 5, 1.22 at ~1, 0.53 at −3, −9.01 at −7, −9.07 at −11, −10.28 at −15
- `da-ts-below1-above1.png` / `.rsk` – 4 rows: 0.53 at ~−2, −9.01 at ~−7, −9.07 at −10
- `da-ts-below0-above0.png` / `.rsk` – 2 rows: positions correct (control)
- `mo-ts.png` / `.rsk` – below 3, above 2: 7 rows at equal spacing on ticks 10 … −20
