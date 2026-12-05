# Drawing a partial bond on an opened XYZ removes its 3D model

ReShiki 0.17.1-nightly.20261205.47468012015.1 (macOS arm64). Scratch tab, same file as ../xyz-complex-frequencies-fragments.

- `ts.xyz` – 6-atom SN2 saddle
- `06-defect-ts-xyz-fragment-rejection.png` – before: the opened XYZ shown as a 3D model, xTB card "CH3BrCl (6 atoms)"
- `06-defect-xyz-bond-edit-drops-model.png` – after: right-click → Show as → 2D and 3D, bond tool **Partial (double dashed)**
  dragged from C to Cl, back to Select. The 3D view is gone, the card reads "6 atoms drawn" and
  "Electrons are checked once the 3D model is made"
