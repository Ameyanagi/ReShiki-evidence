# Fixed-scale headless electrostatic potential maps

Both surfaces use an electron-density isovalue of 0.002 bohr⁻³ and the same visible scale of ±0.05 Eₕ/e. The mesh records model-space positions in ångströms and the raw ESP in Eₕ/e.

The benzene coordinates come from the [teaching-site geometry](https://github.com/Ameyanagi/reshiki4education/blob/16f7dca65defde21232320fc4b0aa77e97097a3c/site/public/data/benzene/structure.xyz), licensed [MIT OR Apache-2.0](https://github.com/Ameyanagi/reshiki4education/blob/16f7dca65defde21232320fc4b0aa77e97097a3c/LICENSE). The [anisole coordinates](anisole.xyz) are an explicit-hydrogen MMFF-relaxed conformer of `COc1ccccc1` generated with RDKit seed 1700.

## Reproduce

On macOS arm64, build the companion CLI at [the PR #1704 revision](https://github.com/Ameyanagi/ReShiki/commit/4a5f44c681b210a042ac8b4dfd1876f6f4ce5bcc) with the `xtb` feature. Generate each pair at that command's default 0.25-bohr cube step and with gas-phase g-xTB.

```sh
reshiki --cli calc --method gxtb --task orbitals --cube benzene --esp --threads 3 benzene.xyz
reshiki --cli calc --method gxtb --task orbitals --cube anisole --esp --threads 3 anisole.xyz
```

Pass each directory's `density.cube` and `esp.cube` bytes to `renderEsp(density, esp, { mesh: true })` in the branch's Wasm package. The SVGs here are the returned SVG strings. The PNGs rasterize those SVGs on white at 800 px on the long side. Mesh size is the UTF-8 size of `JSON.stringify(mesh)`.

## Output

| Molecule | Density and ESP lattice | Vertices | Faces | Mesh JSON bytes | Raw vertex ESP (Eₕ/e) |
| --- | --- | ---: | ---: | ---: | --- |
| Benzene | 84 × 81 × 60 | 10,002 | 20,000 | 795,098 | −0.01828 to +0.02471 |
| Anisole | 99 × 82 × 69 | 10,002 | 20,000 | 795,992 | −0.05803 to +0.03972 |

Anisole's negative extrema exceed the shared ramp. That region uses the end colour, while the mesh retains values below −0.05 Eₕ/e.
