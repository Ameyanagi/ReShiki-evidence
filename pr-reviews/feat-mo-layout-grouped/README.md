# MO diagram layout, grouped-review

The source is the [1-ethylcyclopentene teaching drawing](https://education.reshiki.com/data/species/4529525c308f/mo.rsk).
Before uses `78d5c3686`. After uses `98891d3e8ab045de3db6a098758e89e801de9fc7`. The app captures use the production app with the tiny-skia offscreen renderer, Fit in each window, and fresh application data on macOS arm64. The SVGs come from the app's SVG export path. The PNG copies of the SVGs use a 360 px comparison width at 2×.

## Warm drag

The native pointer-drag audit ran on macOS arm64 with tiny-skia and debug builds. Each workload has 60 warm frames. The linked MO cases cover dragging the placed plot and dragging its source atom.

| Workload | Median before → after (ms) | p95 before → after (ms) | Warm MO layout builds before → after |
| --- | ---: | ---: | ---: |
| MO/Whole | 0.166 → 0.164 | 0.175 → 0.168 | 0 → 0 |
| LinkedMO/Whole | 0.169 → 0.168 | 0.174 → 0.181 | 0 → 0 |
| LinkedMO/SourceAtom | 1.732 → 1.895 | 1.874 → 1.988 | 0 → 0 |

The LinkedMO/Whole clear-space runs used the same starting separation in both styles. The linked diagram starts farther from the source artwork so the sweep stays clear of contact.

## Crowded frontiers

The synthetic diagram in `review/crowded-frontiers` exercises close occupied and virtual clusters alongside the HOMO and LUMO. Both frontier labels clear the neighboring bars.

## Full-scene fallback in the earlier audit

Earlier head, move 63: 456.984 ms, 1 layout builds, 1 full-scene draws.

Revised head at the original plot position, move 63: 661.037 ms, 1 layout builds, 1 full-scene draws.
