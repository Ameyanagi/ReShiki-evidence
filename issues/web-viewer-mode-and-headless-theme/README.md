# ReShiki embedding: evidence for two feature requests

Packages: `@ameyanagi/reshiki` 0.17.1 and `@ameyanagi/reshiki-headless` 0.17.1
(npm `latest`, 2026-12-05). Browser: Chrome for Testing (Playwright
chromium-1248), macOS arm64.

## 1. The editor has no read-only viewer mode

Goal: show a `.rsk` drawing inline in a textbook page (a figure about
786 × 260 px), several per page, with zoom and pan and no editing.

- `editor-inline.html`: `mount(element, { data, format: "rsk" })` into a
  786 × 260 px box. Serve it from the unpacked package root, next to `src/`
  and `dist/`, with `scheme.rsk` beside it.
- `editor-inline-786x260.png`: the result. The whole desktop window is drawn
  (toolbar, style bar, tool palette, inspector, status bar); the drawing gets
  a strip about 360 × 70 px at 45 %.

What blocks this use, from `src/editor.d.ts` and the README:

- `MountOptions` has no read-only, hide-interface, theme or fit option.
- The README asks for at least 1040 × 680 px.
- One editor per page (`mount` rejects a second time); more need iframes.
- The download is 31.5 MB of WebAssembly (12.1 MB gzipped), with a 30.8 MB
  worker loaded on first export or naming.

Request: a viewer mode, for example `mount(element, { readOnly: true,
chrome: false, theme })` or a `<reshiki-view src>` element: canvas only, fit
to the element, zoom and pan, no editing, several per page.

Seen once and not looked into: with `--use-angle=swiftshader` (no WebGPU
adapter, console warning "No available adapters.") the editor mounted without
an error and its canvas stayed blank in the screenshot. With
`--use-angle=metal --enable-unsafe-webgpu` it drew.

## 2. The headless package cannot draw for a dark page

`renderSvg(data, "rsk")` returns black (`#000000`) fills and strokes on a
transparent surround. `SvgOptions` has only `svgText`. There is no option for
a foreground colour, `currentColor` or a theme, so the site rewrites the
`fill` and `stroke` attributes itself (`site/assets/reshiki/embed.js`,
`darkColor`).

Request: a `renderSvg` option such as `{ theme: "dark" }` or
`{ foreground: "currentColor" }`, using the editor's own dark-theme colours.

`embed-shots/` shows the workaround in use: `light.png`, `dark.png`,
`light-zoomed.png`, `light-toggled-dark.png`, `narrow.png` (390 px) and
`fallback.png` (WebAssembly blocked, `<img>` shown).
