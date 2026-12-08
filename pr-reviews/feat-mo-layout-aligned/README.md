# MO diagram layout, aligned-review

The source is the [1-ethylcyclopentene teaching drawing](https://education.reshiki.com/data/species/4529525c308f/mo.rsk).
Before uses `5e704d622`. After uses `627555e55b2d7a9e33fb45217b8a00f4bb24a162`. The app captures use the production app with the tiny-skia offscreen renderer, Fit in each window, and fresh application data on macOS arm64. The SVGs come from the app's SVG export path. The PNG copies of the SVGs use a 360 px comparison width at 2×.

## Warm drag

The native pointer-drag audit ran on macOS arm64 with tiny-skia and debug builds. Each workload has 60 warm frames. The linked MO cases cover dragging the placed plot and dragging its source atom.

| Workload | Median before → after (ms) | p95 before → after (ms) | Warm MO layout builds before → after |
| --- | ---: | ---: | ---: |
| MO/Whole | 0.118 → 0.131 | 0.121 → 0.162 | 0 → 0 |
| LinkedMO/Whole | 0.118 → 485.355 | 0.126 → 583.471 | 0 → 0 |
| LinkedMO/SourceAtom | 1.335 → 1.492 | 1.376 → 1.766 | 0 → 0 |

## Crowded labels and arrows

The synthetic drawings under `review/` exercise a cluster of occupied levels beside a tight frontier gap and four electrons on two exactly degenerate bars. The screenshots and SVGs use the same app renderer and export as the example.
