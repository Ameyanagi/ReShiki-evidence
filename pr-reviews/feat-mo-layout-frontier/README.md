# MO diagram layout, frontier-review

The source is the [1-ethylcyclopentene teaching drawing](https://education.reshiki.com/data/species/4529525c308f/mo.rsk).
Before uses `c84b1f71db13b28335c609865ac55f133b23a6ce`. After uses `6fefb841ef1c8488fdd05440c98e684452076099`. The app captures use the production app with the tiny-skia offscreen renderer, Fit in each window, and fresh application data on macOS arm64. The SVGs come from the app's SVG export path. The PNG copies of the SVGs use a 360 px comparison width at 2×.

## Warm drag

The native pointer-drag audit ran on macOS arm64 with tiny-skia and debug builds. Each workload has 60 warm frames. The linked MO cases cover dragging the placed plot and dragging its source atom.

| Workload | Median before → after (ms) | p95 before → after (ms) | Warm MO layout builds before → after |
| --- | ---: | ---: | ---: |
| MO/Whole | 0.117 → 0.116 | 0.126 → 0.121 | 0 → 0 |
| LinkedMO/Whole | 0.118 → 0.118 | 0.129 → 0.121 | 0 → 0 |
| LinkedMO/SourceAtom | 1.311 → 1.318 | 1.330 → 1.374 | 0 → 0 |

The LinkedMO/Whole clear-space runs used the same starting separation in both styles. The linked diagram starts farther from the source artwork so the sweep stays clear of contact.
