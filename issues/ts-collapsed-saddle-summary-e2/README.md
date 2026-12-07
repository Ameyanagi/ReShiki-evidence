# Failed saddle refinement prints a nonsense TS summary (E2: HO⁻ + CH₃CH₂Br, g-xTB, gas phase)

- `reactant.xyz`, `product.xyz` – atom-mapped endpoints (1 Cα, 2 Cβ, 3 Br, 4 Hβ, 5 O, 6 H(O)). In the gas phase this E2 has no barrier: the converged NEB path runs downhill from the reactant (highest path energy = the reactant, −2729.0569 Eh).
- `commands.txt` – `reshiki --cli ts --method gxtb --reactant reactant.xyz --product product.xyz --charge -1 --workers 2` and its output. Exit 1.
- `gxtb-ends15/ts.xyz` – the written "TS": O5–H6 is 0.164 Å, energy −2668.95 Eh, 60 Eh (≈38,000 kcal/mol) above both endpoints and every path image. The saddle step count is 0.
- The summary still prints this geometry as the TS: `Imaginary 7 · -281846.5 cm-1` (report.json lists −281846, −280503, −10661 … and +651590 cm⁻¹). The first error line is `Barrier unverified because frequencies used SCF retry settings`; the real cause (`saddle refinement did not converge (energy ceiling exhausted)`) comes second.
- Earlier, related: #1581 (SCF failure aborting the NEB for this same reaction, fixed).
