# Export inspector: picture files always contain the full drawing

ReShiki 0.17.1-nightly.20261205.47468012015.1 (macOS arm64).

- `06-defect-export-files-ignore-selection.png` – energy profile selected; Export inspector says
  "Copy uses the selection · Files above use the full drawing"; the preview shows the whole drawing (scheme, models, profile, MO diagram)
- `06-defect-mo-copy-loses-thumbnails.png` – MO diagram copied alone and pasted into a new tab: levels kept,
  orbital pictures gone, "Not linked: reruns leave it unchanged" (documented in guide/calculation-orbitals)
- `mo-reactant.png` – the standalone MO figure with pictures, made by copying the diagram together with its molecule to
  a new tab, hiding the 3D view, exporting, and undoing
