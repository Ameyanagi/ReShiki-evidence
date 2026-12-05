# apply "set" advertises bond style "dashed", then rejects it on a single bond

ReShiki 0.17.1-nightly.20261205.47468012015.1 (macOS arm64), MCP.

- `single.rsk` – Cl–C single bond composed from a sketch
- `log.txt` – `apply` `set {kind: bond, style: "dashed"}` on that bond → `invalid_arguments` "Unsupported bond appearance for this order";
  importing the same .rsk with `display: "dashed"` on the order-1 bond → "Could not open document: Unsupported bond appearance for this order"
- `apply-set-schema.json` – the bond branch of `apply`'s `set` schema: `order` 1–3, `style` enum includes "dashed" with no per-order note
