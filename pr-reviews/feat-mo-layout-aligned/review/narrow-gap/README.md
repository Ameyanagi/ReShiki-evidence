# Short gap label and its neighboring leaders

The synthetic aligned figure uses Georgia, a 4.40 eV gap, and crowded occupied levels. The old layout lets a leader run into the short ΔE label. The updated layout keeps the gap label to the left of the bracket when the row is occupied.

The app and SVG comparisons use `259475ade` before and `78d5c3686d22327556feb669923b13efbd196303` after. The regular teaching figure's light and dark SVG and CDXML exports and canvas pixels also matched the previous head.

## Warm drag

macOS arm64 with tiny-skia. Each workload has 60 warm frames from the native drag audit in a debug build.

| Workload | Warm p95 before → after (ms) | Layout rebuilds before → after |
| --- | ---: | ---: |
| MO/Whole | 0.126 → 0.119 | 0 → 0 |
| LinkedMO/Whole | 0.121 → 0.130 | 0 → 0 |
| LinkedMO/SourceAtom | 1.329 → 1.362 | 0 → 0 |
