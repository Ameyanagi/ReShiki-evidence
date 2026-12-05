# ts --alpb evidence (#1580 item 3)

SN2 Cl⁻ + CH₃Br from `issues/headless-reaction-path-analysis/reactant.xyz`, debug build on macOS arm64.

- `commands-after.txt`: GFN2-xTB in ALPB water, g-xTB refinement `--from` that run (keeps water), and the gas-phase GFN2-xTB run for comparison.
- `errors-after.txt`: an unlisted solvent, `--gbsa`, and a refinement whose `--alpb` disagrees with the source.
- `report-*.json`: the three `report.json` files; `settings.solvent` records the solvent.

Before (0.17.1 nightly): `reshiki: unknown option --alpb` (see `issues/headless-reaction-path-analysis/commands.txt`).
