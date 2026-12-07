# `name` can't name ozone (`[O-][O+]=O`)

- `commands.txt` – `reshiki --cli name` on ozone (both SMILES spellings, plain and `--json`), with controls that do name: acetic acid, nitromethane (same charge-separated `[N+](=O)[O-]` pattern), dioxygen `O=O`, hydrogen peroxide, water. Hydrazoic acid `[N-]=[N+]=N` fails the same way.
- Ozone exits 1 with `openclatura: no supported parent skeleton`; `--json` prints no JSON, only the same error.
