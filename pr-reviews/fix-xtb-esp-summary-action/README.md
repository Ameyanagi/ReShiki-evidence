# ESP surface in xTB Summary

A fresh gas-phase GFN2-xTB single-point result for `tests/fixtures/xtb/caffeine.xyz`, with bond orders and orbital levels. ReShiki's native tiny-skia renderer captured the client area on macOS arm64 with a fresh data directory. The panel is at its starting scroll position unless the filename ends in `-scrolled`.

| Dock | Before | After |
| --- | --- | --- |
| Right inspector | 1 scroll to reveal the footer and 1 click | 1 click |
| Bottom dock, open | 1 click | 1 click |

The right inspector needed one continuous scroll in both sizes and themes. After the change, the full enabled button was inside the visible region of both docks. The 1024 × 700 bottom captures use an expanded dock on both revisions.

Compare the PNGs at 1280 × 820 (default) or 1024 × 700. Before is `5c66b209859e2a7bbed2ad2f28d3c6e96cf9a868` and after is `0b0ce8648b66e2ac0b32756cd502569a093679f3`.

To reproduce in the desktop app, open the caffeine fixture, run a GFN2-xTB single-point calculation, and open Summary. Compare it first in the right inspector and then with Dock bottom. Repeat with the light and dark appearance settings.
