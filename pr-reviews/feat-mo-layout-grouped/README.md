# MO diagram layout, grouped-review

The source is the [1-ethylcyclopentene teaching drawing](https://education.reshiki.com/data/species/4529525c308f/mo.rsk).
Before uses `78d5c3686d22327556feb669923b13efbd196303`. After uses `c84b1f71db13b28335c609865ac55f133b23a6ce`. The app captures use the production app with the tiny-skia offscreen renderer, Fit in each window, and fresh application data on macOS arm64. The SVGs come from the app's SVG export path. The PNG copies of the SVGs use a 360 px comparison width at 2×.

## Warm drag

The native pointer-drag audit ran on macOS arm64 with tiny-skia and debug builds. Each workload has 60 warm frames. The linked MO cases cover dragging the placed plot and dragging its source atom.

| Workload | Median before → after (ms) | p95 before → after (ms) | Warm MO layout builds before → after |
| --- | ---: | ---: | ---: |
| MO/Whole | 0.125 → 0.120 | 0.127 → 0.125 | 0 → 0 |
| LinkedMO/Whole | 0.123 → 0.124 | 0.128 → 0.131 | 0 → 0 |
| LinkedMO/SourceAtom | 1.339 → 1.315 | 1.347 → 1.363 | 0 → 0 |

The LinkedMO/Whole clear-space runs used the same starting separation in both styles. The linked diagram starts farther from the source artwork so the sweep stays clear of contact.

## Crowded frontiers

The synthetic diagram in `review/crowded-frontiers` exercises close occupied and virtual clusters alongside the HOMO and LUMO. Both frontier labels clear the neighboring bars.

The synthetic comparisons in `review/degenerate-neighbor` and `review/tight-cluster-labels` show exact degeneracy beside a side label and a set of near-degenerate levels just below the minimum clearance for a grouped label.

## Full-scene fallback during warm drag

At the original position, the last move entered the canvas's padded contact area around the linked source artwork with the wider Grouped frame. Main and Aligned each made 0 full-scene draws over 60 warm moves with their natural frames. Grouped made 1. At the same frame dimensions as Grouped, main and Aligned each made 1 full-scene draw on the same move.

Earlier head, move 63: 456.984 ms, 1 layout builds, 1 full-scene draws.

Revised head at the original plot position, move 63: 449.067 ms, 1 layout builds, 1 full-scene draws.
