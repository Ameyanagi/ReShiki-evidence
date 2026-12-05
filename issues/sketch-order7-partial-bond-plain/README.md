# Sketch bond order 7 (partial) with display "plain" renders as an ordinary double bond

ReShiki 0.17.1-nightly.20261205.47468012015.1 (macOS arm64), MCP (`reshiki --mcp`), tool `compose` with `proposal.sketch`.

- `proposal.json` – the proposal: left bond C0–C1 order 7 display plain, right bond C2–C3 order 2 display plain
- `order7-plain-vs-double.png` / `.rsk` – `file_save` output: both bonds are two solid lines
- `schema-bonds.json` – `proposal.sketch.bonds` from `reshiki --cli schema proposal`: order "7 partial"; display "orders 5 and 7 plain/dashed"

In the saved .rsk the left bond is `order: 7, display: "plain"` with no `secondary_display`. The app's
"Partial (solid / dashed)" bond is `order 7, display plain, secondary_display dashed`, which the sketch cannot express.
