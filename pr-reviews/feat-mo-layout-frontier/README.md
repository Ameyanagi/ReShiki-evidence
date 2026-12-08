# MO diagram layout, frontier

The source is the [1-ethylcyclopentene teaching drawing](https://education.reshiki.com/data/species/4529525c308f/mo.rsk).
Before uses `f04a4eaaf09662d1d1f144743bd8da6f5996f1d8`. After uses `f02fea69b55a5157a50a28cd7043622bb25a1b6b`. The app captures use the production app with the tiny-skia offscreen renderer, Fit in each window, and fresh application data on macOS arm64. The SVGs come from the app's SVG export path. The PNG copies of the SVGs use a 360 px comparison width at 2×.

[Properties and orbital keyboard controls](after/orbital-levels-properties.png). The selected level's exact value appears in the status line.

## Warm drag

The native pointer-drag audit ran on macOS arm64 with tiny-skia and debug builds. Each workload has 60 warm frames. The linked MO cases cover dragging the placed plot and dragging its source atom. Both timings use the same build with Grouped or Frontier labels selected and dense levels on the occupied and virtual sides. The Grouped SVG, CDXML and on-canvas pixels match the preceding PR.

| Workload | Median before → after (ms) | p95 before → after (ms) | Warm MO layout builds before → after |
| --- | ---: | ---: | ---: |
| MO/Whole | 0.164 → 0.164 | 0.169 → 0.169 | 0 → 0 |
| LinkedMO/Whole | 0.186 → 0.168 | 0.192 → 0.172 | 1 → 0 |
| LinkedMO/SourceAtom | 1.860 → 1.855 | 2.034 → 1.912 | 0 → 0 |
