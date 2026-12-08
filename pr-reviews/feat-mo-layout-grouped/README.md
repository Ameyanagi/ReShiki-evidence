# MO diagram layout, grouped

The source is the [1-ethylcyclopentene teaching drawing](https://education.reshiki.com/data/species/4529525c308f/mo.rsk).
Before uses `bdfc80186e2d57b24afc802e418ac89e6383ed85`. After uses `f04a4eaaf09662d1d1f144743bd8da6f5996f1d8`. The app captures use the production app with the tiny-skia offscreen renderer, Fit in each window, and fresh application data on macOS arm64. The SVGs come from the app's SVG export path. The PNG copies of the SVGs use a 360 px comparison width at 2×.

## Warm drag

The native pointer-drag audit ran on macOS arm64 with tiny-skia and debug builds. Each workload has 60 warm frames. The linked MO cases cover dragging the placed plot and dragging its source atom. Both timing runs use the same grouped-capable build with Aligned or Grouped selected, and dense levels in both the occupied and virtual bands. The Aligned SVG and CDXML match the preceding PR byte for byte.

| Workload | Median before → after (ms) | p95 before → after (ms) | Warm MO layout builds before → after |
| --- | ---: | ---: | ---: |
| MO/Whole | 0.116 → 0.117 | 0.117 → 0.119 | 0 → 0 |
| LinkedMO/Whole | 0.121 → 0.124 | 0.124 → 0.132 | 0 → 1 |
| LinkedMO/SourceAtom | 1.321 → 1.340 | 1.405 → 1.386 | 0 → 0 |
