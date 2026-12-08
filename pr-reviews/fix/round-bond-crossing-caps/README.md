# Rounded bond crossings

Matched offscreen captures of propane, a ring with alternating bonds, and an isolated double bond. Each example has a separate bond crossing in front. The app used 640% zoom, tiny-skia, and a 1280 × 820 viewport on macOS arm64. The PNGs focus on the crossings. The matching SVG files contain the full drawings from the vector export scene. The RSK files reproduce the same crossings.

The before build is `03ee6ab4a`. The after build is `3a6873fe5`, which was followed by a Clippy-only change to how the first outline point is read.

## Warm drag

The native drag audit moved one propane atom away from the crossing and redrew the connected bond at each step at 100% zoom. The audit measures pointer update and canvas draw in release mode on macOS arm64 with tiny-skia. Each run has 60 warm samples.

| | Before | After |
| --- | ---: | ---: |
| Median | 0.024 ms | 0.038 ms |
| p95 | 0.025 ms | 0.039 ms |
