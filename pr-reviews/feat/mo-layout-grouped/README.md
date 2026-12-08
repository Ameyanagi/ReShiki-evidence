# MO diagram layout, grouped-review

The source is the [1-ethylcyclopentene teaching drawing](https://education.reshiki.com/data/species/4529525c308f/mo.rsk).
Before uses `259475adeab9a1302605850acc32d12e9667cea9`. After uses `3a2558493dc09e37a1e1cac000a7fe9cfd33c5ea`. The app captures use the production app with the tiny-skia offscreen renderer, Fit in each window, and fresh application data on macOS arm64. The SVGs come from the app's SVG export path. The PNG copies of the SVGs use a 360 px comparison width at 2×.

## Warm drag

The native pointer-drag audit ran on macOS arm64 with tiny-skia and debug builds. Each workload has 60 warm frames. The linked MO cases cover dragging the placed plot and dragging its source atom.

| Workload | Median before → after (ms) | p95 before → after (ms) | Warm MO layout builds before → after |
| --- | ---: | ---: | ---: |
| MO/Whole | 0.129 → 0.116 | 0.134 → 0.119 | 0 → 0 |
| LinkedMO/Whole | 0.138 → 0.123 | 0.141 → 0.125 | 0 → 1 |
| LinkedMO/SourceAtom | 1.524 → 1.459 | 1.543 → 1.490 | 0 → 0 |
