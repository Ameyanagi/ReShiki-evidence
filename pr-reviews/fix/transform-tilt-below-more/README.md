# Transform tilt controls

[Issue #1650](https://github.com/Ameyanagi/ReShiki/issues/1650) was reported by @Rhodium-Complex. Before was captured on main at `453d80319`. After uses the corrected panel order.

The offscreen captures show a selected two-atom bond in **Properties → Transform**, with **Reference bond and edge** open to match the reported setup. All runs used isolated app data on macOS arm64. Crops show the same sidebar region in each comparison. More and Apply share a row when the controls are collapsed. With More expanded, Tilt X / Tilt Y follow More and the right-aligned Apply button comes last.

| Viewport | Theme | Before expanded | After expanded | After collapsed |
| --- | --- | --- | --- | --- |
| 1280 × 820 | Light | ![Tilt fields above More](before-expanded-1280-light.png) | ![Tilt fields below More and Apply below the fields](after-expanded-1280-light.png) | ![More and Apply on the same row](after-collapsed-1280-light.png) |
| 1280 × 820 | Dark | ![Tilt fields above More](before-expanded-1280-dark.png) | ![Tilt fields below More and Apply below the fields](after-expanded-1280-dark.png) | ![More and Apply on the same row](after-collapsed-1280-dark.png) |
| 1024 × 700 | Light | ![Tilt fields above More](before-expanded-1024-light.png) | ![Tilt fields below More and Apply below the fields](after-expanded-1024-light.png) | ![More and Apply on the same row](after-collapsed-1024-light.png) |
| 1024 × 700 | Dark | ![Tilt fields above More](before-expanded-1024-dark.png) | ![Tilt fields below More and Apply below the fields](after-expanded-1024-dark.png) | ![More and Apply on the same row](after-collapsed-1024-dark.png) |
