# Smoothing the stationary ESP outline and colour bands

The baseline is [3fd906af4](https://github.com/Ameyanagi/ReShiki/commit/3fd906af43c37afe2856f08dbf5a85ea7cfaa8fb). Both renders use the same 0.25-bohr g-xTB cubes from [ReShiki #1704 at 4a5f44c68](https://github.com/Ameyanagi/ReShiki/commit/4a5f44c681b210a042ac8b4dfd1876f6f4ce5bcc), an isovalue of 0.002 bohr⁻³ and a scale of ±0.05 Eₕ/e.

The projected outline and colour edges were already rough before cubic fitting. Increasing the budget from 20,000 to 40,000 triangles or using all 55,420 benzene and 77,036 anisole triangles gave little improvement to the fitted outlines and increased overall band-edge RMS. A smoothing pass over the projected contours before cubic fitting uses a 0.15 Å radius at drawing scale. It keeps small loops and attenuates smoothing at sharp turns. The outline still traces the clip used by the colours. The 0.25 bohr cube step, surface mesh and ESP samples are unchanged. Both mesh JSON files are byte-identical.

The RMS measures the curve's second difference at ±2 px along its arc, sampled every 0.5 px after scaling the SVG's long side to 800 px. The band measurement pools samples from contours of at least 15 px² area and 20 px perimeter, at least 8 px from the silhouette. The maximum outline movement in either direction at that scale was 1.30 px for benzene and 1.86 px for anisole. Each fitted outline is one simple closed contour.

| Render | Benzene outline RMS | Benzene band RMS | Anisole outline RMS | Anisole band RMS |
| --- | ---: | ---: | ---: | ---: |
| 20k, unfitted | 0.249 | 0.300 | 0.203 | 0.350 |
| 20k, fitted (before) | 0.146 | 0.140 | 0.158 | 0.214 |
| 40k, fitted | 0.145 | 0.150 | 0.141 | 0.226 |
| Uncapped, unfitted | 0.257 | 0.369 | 0.231 | 0.450 |
| Uncapped, fitted | 0.143 | 0.141 | 0.131 | 0.245 |
| 20k, smoothed and fitted | 0.042 | 0.118 | 0.054 | 0.197 |

| Molecule | Outline RMS at 800 px | Band-edge RMS at 800 px | SVG bytes |
| --- | ---: | ---: | ---: |
| Benzene | 0.146 → 0.042 px | 0.140 → 0.118 px | 222,242 → 211,722 |
| Anisole | 0.158 → 0.054 px | 0.214 → 0.197 px | 311,902 → 342,972 |

| Headless at 800 px | Before | After |
| --- | --- | --- |
| Benzene | ![Benzene before contour smoothing](../silhouette/after/benzene.png) | ![Benzene after contour smoothing](./headless/benzene.png) |
| Anisole | ![Anisole before contour smoothing](../silhouette/after/anisole.png) | ![Anisole after contour smoothing](./headless/anisole.png) |

| Desktop canvas at 800 × 800 | Before | After |
| --- | --- | --- |
| Benzene | ![Benzene canvas before contour smoothing](../silhouette/desktop-after/benzene.canvas.png) | ![Benzene canvas after contour smoothing](./desktop/benzene.canvas.png) |
| Anisole | ![Anisole canvas before contour smoothing](../silhouette/desktop-after/anisole.canvas.png) | ![Anisole canvas after contour smoothing](./desktop/anisole.canvas.png) |

Desktop SVG exports and their 800 px rasterizations are in [desktop/](desktop/). The earlier desktop exports are in [silhouette/desktop-after/](../silhouette/desktop-after/).

The macOS arm64 audit used the tiny-skia canvas and optimized renderer libraries. It alternated before and after across three pairs. Each process measured one initial stationary paint per molecule with the mesh already built, then five gestures with 60 warm pointer moves each, for 900 moves per molecule and variant. The first drag move is reported separately from the uncached surface paint.

| Molecule | First stationary surface paint median | First drag move median | Warm drag p95 |
| --- | ---: | ---: | ---: |
| Benzene | 54.6 → 56.4 ms | 2.417 → 1.938 ms | 0.0467 → 0.0480 ms |
| Anisole | 45.9 → 46.6 ms | 2.749 → 2.748 ms | 0.0546 → 0.0567 ms |

Raw data is in [detail and smoothing probes](probes.jsonl), [headless output measurements](final.jsonl), [outline movement](extents.jsonl), [first-frame timings](stationary.csv) and [drag timings](drag.csv).
