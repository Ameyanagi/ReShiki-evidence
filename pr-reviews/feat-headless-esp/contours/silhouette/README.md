# Removing sharp reversals from the ESP silhouette

These comparisons use the same benzene and anisole cubes, ±0.05 Eₕ/e scale and 0.002 bohr⁻³ isovalue as [the original 800 px captures](../README.md). The baseline is the [97-band renderer at 0e2312e9d](https://github.com/Ameyanagi/ReShiki/commit/0e2312e9dc9b366674171c3dbf1926e6ac1e8366).

The outline and colour clip already used the same path. Before fitting, the outline built from depth-cut fragments contained 291 sharp reversals on benzene and 82 on anisole. The union of projected front faces, after the existing ball and stick cuts, had zero on both. Since overlapping front faces cover the same pixels, the visibility cuts used for colour do not contribute to the silhouette.

The [extraction measurements](extraction-measurements.jsonl) compare the two paths with and without fitting. Groups 0 and 2 use the old depth-cut boundary with and without fitting. Groups 1 and 3 apply the same comparison to the projected-face boundary. The measurement flattens SVG curves, samples every 0.125 px at the 800 px output scale, and compares the directions 0.5 px on each side. A contiguous region turning at least 100° counts as one reversal.

## Headless SVG at 800 px

| Molecule | Sharp reversals before → after | Maximum turn before → after | SVG bytes before → after |
| --- | ---: | ---: | ---: |
| Benzene | 161 → 0 | 180° → 24.1° | 239,463 → 222,242 |
| Anisole | 36 → 0 | 180° → 51.0° | 317,131 → 311,902 |

The outline and colour clip share the fitted projected contour. Both mesh JSON files are byte-identical to the previous head.

| Molecule | Before | After |
| --- | --- | --- |
| Benzene | [PNG](../after/benzene.png) | [PNG](after/benzene.png) |
| Anisole | [PNG](../after/anisole.png) | [PNG](after/anisole.png) |

## Desktop comparison

Both molecules were captured on the 800 × 800 desktop canvas, and their desktop SVG exports were rasterized at 800 px on the long side.

| Molecule | Canvas before | Canvas after | Desktop export before | Desktop export after |
| --- | --- | --- | --- | --- |
| Benzene | [PNG](desktop-before/benzene.canvas.png) | [PNG](desktop-after/benzene.canvas.png) | [PNG](desktop-before/benzene.desktop.png) | [PNG](desktop-after/benzene.desktop.png) |
| Anisole | [PNG](desktop-before/anisole.canvas.png) | [PNG](desktop-after/anisole.canvas.png) | [PNG](desktop-before/anisole.desktop.png) | [PNG](desktop-after/anisole.desktop.png) |

The [drag audit](drag.csv) used the tiny-skia renderer and the same release renderer libraries and unoptimized app harness as the previous pass. It sampled three alternating before/after pairs, five gestures per pair and molecule, and 60 warm pointer moves per gesture.

| Molecule | First move median before → after | Warm move p95 before → after |
| --- | ---: | ---: |
| Benzene | 0.977 → 0.920 ms | 0.0159 → 0.0168 ms |
| Anisole | 1.263 → 1.233 ms | 0.0198 → 0.0173 ms |
