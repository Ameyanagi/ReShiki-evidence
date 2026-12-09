# MO diagram layout, frontier-review

The source is the [1-ethylcyclopentene teaching drawing](https://education.reshiki.com/data/species/4529525c308f/mo.rsk).
Before uses `98891d3e8ab045de3db6a098758e89e801de9fc7`. After uses `ccd0004c69fb836a1c5cd9fabefd0623b20d6fae`. The app captures use the production app with the tiny-skia offscreen renderer, Fit in each window, and fresh application data on macOS arm64. The SVGs come from the app's SVG export path. The PNG copies of the SVGs use a 360 px comparison width at 2×.

## Warm drag

The native pointer-drag audit ran on macOS arm64 with tiny-skia and debug builds. Each workload has 60 warm frames. The linked MO cases cover dragging the placed plot and dragging its source atom.

| Workload | Median before → after (ms) | p95 before → after (ms) | Warm MO layout builds before → after |
| --- | ---: | ---: | ---: |
| MO/Whole | 0.126 → 0.117 | 0.128 → 0.131 | 0 → 0 |
| LinkedMO/Whole | 0.132 → 0.118 | 0.135 → 0.121 | 0 → 0 |
| LinkedMO/SourceAtom | 1.724 → 1.325 | 1.874 → 1.500 | 0 → 0 |

The LinkedMO/Whole clear-space runs used the same starting separation in both styles. The linked diagram starts farther from the source artwork so the sweep stays clear of contact.
