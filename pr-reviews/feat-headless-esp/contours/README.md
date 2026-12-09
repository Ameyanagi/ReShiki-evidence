# Smoother ESP contours

The [original benzene and anisole outputs](../README.md) and the new PNGs use the same g-xTB cubes from [#1704 at 4a5f44c68](https://github.com/Ameyanagi/ReShiki/commit/4a5f44c681b210a042ac8b4dfd1876f6f4ce5bcc). Both use iso 0.002 bohr⁻³ and a fixed ±0.05 Eₕ/e range. The PNGs rasterize the returned SVGs on white at 800 px on the long side with resvg.

| Molecule | SVG bytes before | SVG bytes after | Visible colours before | Visible colours after |
| --- | ---: | ---: | ---: | ---: |
| Benzene | 152,010 | 239,463 | 15 | 43 |
| Anisole | 151,244 | 317,131 | 29 | 84 |

The optional meshes are byte-identical to the original published JSON. Both have 10,002 vertices and 20,000 faces. Benzene is 795,098 JSON bytes and anisole is 795,992 JSON bytes.

## Experiments

[Variant measurements](variants.csv) use the same native release renderer for all variants. The reported colour jump is the p95 of nonzero adjacent-pixel changes, taking the largest RGB-channel change per pixel pair within the surface interior. This tracks the visibility of the colour steps.

- A 4× model and reducing the tone fit error from 0.75 to 0.18 drawing units each left the colour jump at 11 on both maps and increased SVG size. The 4× model also left the detached anisole rim stroke visible.
- Up to 127 levels were tried. The jump fell from 11 at 33 levels to 6 at 65, 4 at 97 and 3 at 127. The 97-level variant reduced the large jumps and used less space than the 127-level variant.
- The shade cuts already interpolate vertex values within each triangle. The detached dash came from a separate rim path. Reusing the fitted fill boundary and allowing an outline fit error of 0.25 drawing units yields three closed contour paths for benzene and one for anisole, down from 226 and 81 rim fragments.

## Desktop

The offscreen desktop canvas captures use tiny-skia at 800 × 800. The same placed model is exported through the desktop picture-export pipeline and rasterized at 800 px on the long side. The detached dash and the colour steps were visible in both paths before the change. Both paths use the shared fitted outline and finer colour steps after the change.

| Molecule | Canvas before | Canvas after | Desktop SVG before | Desktop SVG after |
| --- | --- | --- | --- | --- |
| Benzene | [PNG](desktop-before/benzene.canvas.png) | [PNG](desktop-after/benzene.canvas.png) | [PNG](desktop-before/benzene.desktop.png) | [PNG](desktop-after/benzene.desktop.png) |
| Anisole | [PNG](desktop-before/anisole.canvas.png) | [PNG](desktop-after/anisole.canvas.png) | [PNG](desktop-before/anisole.desktop.png) | [PNG](desktop-after/anisole.desktop.png) |

The drag audit measured real pointer presses and subsequent frame moves of the placed 3D view alongside the drawing. It used the tiny-skia canvas, zoom 1, optimized renderer libraries, and the same unoptimized native test harness for both variants. Three alternating before/after pairs each sampled five gestures per molecule with 60 warm frames per gesture.

| Molecule | First move median before → after | Warm move p95 before → after |
| --- | ---: | ---: |
| Benzene | 0.588 → 0.942 ms | 0.0154 → 0.0155 ms |
| Anisole | 0.660 → 1.242 ms | 0.0173 → 0.0173 ms |

[Drag measurements](drag.csv). Small barbs in the fitted surface boundary can still be visible at 800 px.
