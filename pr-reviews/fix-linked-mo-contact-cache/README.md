# Linked MO diagram contact replay

This is the `LinkedMO/Whole` audit from [#1697](https://github.com/Ameyanagi/ReShiki/issues/1697). The base is `6abdae6718bc9b9f6c10763999eee0d0be226c3a` and the fix is `3a3baa6f50211ec341a34f1cdd7ce93c2d04a422`.

## Move 63

Five alternating before/after pairs ran in fresh test processes on macOS arm64 with tiny-skia. The test profile was unoptimized and used no debug symbols, matching the issue measurements. Counts are per run. In these traces the counts on move 63 also equal the totals across the 60 warm moves.

| Frame | Move 63 median before → after (ms) | Full-scene draws before → after | MO layout builds before → after |
| --- | ---: | ---: | ---: |
| Natural | 0.116 → 0.116 | 0 → 0 | 0 → 0 |
| Grouped-sized | 281.257 → 280.686 | 1 → 1 | 1 → 0 |

The Grouped-sized frame preserves the ordered full-scene draw at contact and reuses the layout built during the retained draw. Wall-clock timing is similar in both runs. The Grouped-sized before times range from 280.748 to 281.653 ms. The after times range from 279.330 to 281.928 ms. [All 60 warm moves per replay](drag-replay.csv)

## Reproduce

The replay loads the linked aspirin diagram and both frontier pictures from `tests/fixtures/canvas-performance/placed-figures.rsk`. Both cases use its saved layout with six dense levels. The second case sets its frame to 796.3091 × 522.0834 world units. The origin is `(-980, -440)` and the press probe is `(-581.84546, -178.95831)`. Zoom is 1× and smart guides are on. Move 63 sends a cursor offset of `(+58.62, +9.00)` px.

On a scratch checkout of either revision, start with the base version of the drag audit source, append the [replay test](motion-replay.rs), and run the test. Apply the load gate before building.

```sh
git restore --source=6abdae6718bc9b9f6c10763999eee0d0be226c3a -- src/canvas/performance/drag_audit.rs
cat /path/to/motion-replay.rs >> src/canvas/performance/drag_audit.rs
CARGO_BUILD_JOBS=3 CARGO_INCREMENTAL=0 CARGO_PROFILE_DEV_DEBUG=0 CARGO_PROFILE_TEST_DEBUG=0 \
  cargo test --locked --bin reshiki linked_mo_contact_reuses_the_retained_layout -- --nocapture
```

The base emits the timings before failing with one MO layout rebuild. The fix emits the timings and passes. The permanent regression test uses a clear move and a deeper contact move to test the same two rendering paths with room for platform font differences.
