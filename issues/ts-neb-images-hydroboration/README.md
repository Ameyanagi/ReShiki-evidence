# Hydroboration (Me₂BH + ethylene): `ts` fails on the default 15-image band, succeeds with `--images 21`

- `reactant.xyz`, `product.xyz` – atom-mapped endpoints (1 B, 2 the B–H hydrogen, 5–6 the alkene carbons).
- `commands.txt` – four runs (NEB/Saddle progress lines removed; full logs in `*.log`):

| run | command | result |
|---|---|---|
| `gfn2-bonds15` | `ts --reactant reactant.xyz --form 1-5 --form 2-6 --break 1-2` | exit 1, `recovery Hessian budget exhausted`, 0 imaginary (21.4 cm⁻¹), but prints `Barrier forward 3.23 kcal/mol · reverse 34.50 kcal/mol` |
| `gfn2-bonds21` | same + `--images 21` | exit 0, 1 imaginary (−470 cm⁻¹), IRC connects |
| `gxtb-ends15` | `ts --method gxtb --reactant reactant.xyz --product product.xyz` | exit 1, `followed mode lost`, 0 imaginary, `Barrier unavailable · g-xTB candidate is unverified` |
| `gxtb-ends21` | same + `--images 21` | exit 0, 1 imaginary (−112 cm⁻¹), IRC connects, barrier 1.76 kcal/mol |

All runs use `--workers 2`. Each directory is that run's `--out-dir`.
