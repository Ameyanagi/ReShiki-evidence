# App TS search and "Orbitals along the path" refuse 2→2 reactions (SN2 Cl⁻ + CH₃Br)

ReShiki 0.17.1-nightly.20261205.47468012015.1 (macOS arm64), g-xTB, gas phase.

- `input-scheme.rsk` – the drawn scheme Cl⁻ + CH₃Br → CH₃Cl + Br⁻ (one reaction arrow, "SN2" above it)
- `06-defect-arrow-2-to-2-barrier.png` – Predict → xTB card on the arrow: "Barrier not available: Transition-state search handles 1→1, 1→2 and 2→1 reactions"
- `06-defect-review-2-to-2-disabled.png` – review sheet: atom map shown, **Orbitals along the path** and **Run transition-state search · g-xTB** disabled
- `reactant.xyz`, `ts.xyz`, `product.xyz` – the same reaction from `reshiki --cli ts` as a 6-atom complex (charge −1), g-xTB refined:
  forward barrier 7.94 kcal/mol, one imaginary mode −410.6 cm⁻¹, IRC connects. Commands and report:
  [../headless-reaction-path-analysis](../headless-reaction-path-analysis)
