# Linked MO contact frame in the dist-like profile

Same [fixture, press point and replay](README.md) as the original debug comparison. The before revision is `6abdae6718bc9b9f6c10763999eee0d0be226c3a` and the after revision is `3a3baa6f50211ec341a34f1cdd7ce93c2d04a422`. Each pair uses fresh processes and the order alternates between pairs. The test uses tiny-skia on macOS arm64 and measures the cursor event and synchronous canvas draw without final presentation. The `dist` test build uses thin LTO and one codegen unit, matching the macOS release optimization settings.

The counts below apply to every pair. The [full replay CSV](release-replay.csv) includes every warm move, including the natural-size control.

| Pair | Run order | Before (ms) | After (ms) |
| --- | --- | --- | --- |
| 1 | Before, after | 24.434 | 23.430 |
| 2 | After, before | 23.546 | 23.467 |
| 3 | Before, after | 23.489 | 23.213 |
| 4 | After, before | 23.436 | 23.443 |
| 5 | Before, after | 23.282 | 23.417 |
| Median |  | 23.489 | 23.430 |

| Frame | Move 63 median before → after (ms) | Full-scene draws before → after | MO layout builds before → after |
| --- | ---: | ---: | ---: |
| Natural | 0.013 → 0.013 | 0 → 0 | 0 → 0 |
| Grouped-sized | 23.489 → 23.430 | 1 → 1 | 1 → 0 |

Each Grouped-sized run rasterizes two model tiles at contact, before and after. The 23.430 ms after median is above the 16 ms warm-drag target.

## Debug repaint profile

The table gives medians from five instrumented runs of move 63 on the Grouped-sized frame after the fix. The timings for indented rows are included in their parent rows. Medians are computed separately for each phase. The instrumentation adds timers and counts SVG elements, so the totals are approximate and should be read alongside the uninstrumented debug numbers.

The ordered draw regenerates two raster tiles at 2×. The larger tile is 184 × 477 px. Its SVG has 279 path elements and 42 radial-gradient definitions, about 1.1 MB in all. The other tile is 101 × 9 px. The 2D timing covers preparing paths and painting them to the canvas frame. Rasterizing the 3D tile paths and gradients happens in the separate resvg stage.

[Per-replay spans](debug-profile.csv) · [Tile sizes and contents](debug-tiles.csv)

| Debug stage | Median (ms) |
| --- | --- |
| Whole contact move | 283.963 |
| Cursor event | 0.000 |
| Ordered scene construction | 21.497 |
| ↳ Rebuild the two linked frontier pictures as primitives | 20.787 |
| ↳ Other scene construction | 0.700 |
| Ordered primitive painting | 262.164 |
| ↳ 3D tile preparation and painting | 261.725 |
| 　↳ Hash and bound the model primitives | 10.457 |
| 　↳ Plan the tiles | 0.030 |
| 　↳ Copy tile primitives | 0.587 |
| 　↳ Serialize the tile SVG | 26.984 |
| 　↳ Parse the tile SVG | 85.294 |
| 　↳ Rasterize two tiles with resvg/tiny-skia | 129.915 |
| 　↳ Convert tile pixels to straight-alpha RGBA | 5.955 |
| 　↳ Other tile work | 2.525 |
| ↳ Text outlines and paint | 0.302 |
| ↳ 2D path preparation and paint | 0.131 |
| ↳ Halos | 0.000 |
| ↳ Other paint | 0.025 |
| Other canvas work and overlays | 0.421 |
