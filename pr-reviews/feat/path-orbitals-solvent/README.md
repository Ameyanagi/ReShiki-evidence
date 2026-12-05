# feat/path-orbitals-solvent

SN2 Cl- + CH3Br, GFN2-xTB, ALPB water, debug build on macOS arm64.

- `ts-water.txt`: `ts --alpb water` run; `gfn2-water/irc-path.json` now has `settings.solvent`.
- `before/irc-path.json`: the same file without `settings.solvent`, which is what the #1615 head wrote (it set `solvent: None`; nothing else differs).
- `path-orbitals-water.txt`, `gfn2-water-orbitals.json`: path-orbitals on the solvated sidecar.
- `before-orbitals.json`: path-orbitals on the sidecar without the solvent (gas-phase orbitals on a water path).
- `compare.txt`: TS-frame HOMO/LUMO and the HOMO shift over all frames.
