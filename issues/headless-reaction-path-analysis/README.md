# Headless reaction-path analysis (evidence)

Use case: generating teaching pages for OpenStax *Organic Chemistry* (McMurry 10e) in batch from ReShiki,
starting with SN2 Cl⁻ + CH₃Br (§11.2).

- `reactant.xyz` – input complex (atom 1 C, 2 Br, 6 Cl)
- `commands.txt` – exact commands and output on 0.17.1-nightly.20261205.47468012015.1 (macOS arm64),
  including the missing `ts --alpb` option, missing XYZ output, and the MCP tool list (no scheme/path-orbital tool)
- `report.json` – g-xTB refined `ts` report (works: verified saddle, IRC connects)
