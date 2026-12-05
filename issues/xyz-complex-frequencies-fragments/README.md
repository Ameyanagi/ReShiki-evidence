# Frequencies on an opened multi-fragment XYZ fail with "The 3D model holds more than this molecule"

ReShiki 0.17.1-nightly.20261205.47468012015.1 (macOS arm64).

- `ts.xyz` – SN2 saddle Cl···CH₃···Br (6 atoms, charge −1; Cl has no bond in the perceived structure), from `reshiki --cli ts`
- `06-defect-ts-xyz-fragment-rejection.png` – after **Run**: the card reads "g-xTB · CH3BrCl (6 atoms)", "62 electrons · multiplicity 1",
  then "The 3D model holds more than this molecule"; status bar "xTB calculation failed: The 3D model holds more than this molecule"

Steps: File → Open `ts.xyz`; select the 3D model; Predict → xTB → Frequencies, g-xTB, Gas phase, charge −1, unpaired 0; Run.
