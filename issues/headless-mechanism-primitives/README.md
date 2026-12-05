# Mechanism primitives missing from the headless sketch / apply API

ReShiki 0.17.1-nightly.20261205.47468012015.1 (macOS arm64), MCP.

- `schema-arrows.json` – `proposal.sketch.arrows` items: `{start, end}` only
- `mechanism.rsk` / `mechanism.png` – the SN2 mechanism as needed for a textbook page: curved electron-pair arrows,
  lone pairs, δ− marks, brackets with ‡, a drawn "C" label. Produced by composing a sketch, saving .rsk, adding
  `arrows[].kind = "curved"` + `cubic`, `atoms[].marks` (lone_pair, partial_negative, charge), `atoms[].display.carbons`
  and a `brackets` graphic to the JSON by hand, then MCP `import` (format `reshiki`). The curved arrows are free
  (not anchored to a lone pair or bond).
