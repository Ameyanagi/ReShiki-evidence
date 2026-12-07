# `ts` keeps going after the reactant relaxes into the product (ozone + ethylene, GFN2-xTB)

- `reactant.xyz` – ethylene + ozone, end oxygens 2.93 Å above the two carbons (atoms 1–2 C, 3–5 O).
- `commands.txt` – `reshiki --cli ts --reactant reactant.xyz --form 1-3 --form 2-5 --workers 2` and its full output. Exit 1.
- `gfn2-form15/` – the run's `--out-dir`. In `reactant.xyz` and `product.xyz` both C–O bonds to be formed are already 1.41 Å: endpoint relaxation turned the complex into the molozonide. The two endpoints differ by at most 0.0002 Å per atom and 0.02 µEh.
- The run still interpolates a 15-image band between two identical structures, runs NEB (5 iterations), "refines" a saddle in 0 steps, prints `Barrier forward 0.00 kcal/mol · reverse -0.00 kcal/mol`, and only then fails with `expected one imaginary frequency below -50 cm-1, found 0`.
