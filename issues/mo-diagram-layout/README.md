# MO diagram layout options

The 1-ethylcyclopentene teaching example shows seven g-xTB levels from −10.90 to 7.78 eV, with a 10.54 eV HOMO–LUMO gap. The mockups use the stored energies and occupations from the version-50 drawing. They show how the figure reads at 360 px wide. Each PNG has two pixels per CSS pixel. [Issue #1683](https://github.com/Ameyanagi/ReShiki/issues/1683) · [Published SVG](https://education.reshiki.com/data/species/4529525c308f/mo.svg) · [Source drawing](https://education.reshiki.com/data/species/4529525c308f/mo.rsk)

| Layout | Figure |
| --- | --- |
| Published, at a common 360 px width | ![The published diagram with staggered bars and long leaders](current-360px-2x.png) |
| A. Aligned bars and nearby labels | ![One column at the measured energies, with short straight leaders](option-a-aligned-2x.png) |
| B. Side-by-side groups | ![Two narrow bands with separate levels at their measured energies](option-b-clusters-2x.png) |
| C. Frontier labels, with details on demand | ![The clustered figure with only HOMO and LUMO labels](option-c-frontier-2x.png) |

The published SVG also has a [2× raster at its declared size](current-2x.png), 433 × 231 px. The alternatives are mockups. The [C hover state](option-c-frontier-hover-2x.png) illustrates the details a student could reveal for an individual level.

## Recommendation

Start with A. A tight −12 to 8 eV axis, short leaders and a nearby gap bracket solve most of the readability problem. The arrows shrink to the available space. In the densest stack, the pair symbols move next to the labels so each level still shows its occupation. The figure remains readable in static exports.

| Option | Estimated work | Saved diagrams | Risk and drag caching |
| --- | --- | --- | --- |
| A | 1 PR | Keep existing figures on their saved layout. New or explicitly restyled figures use this layout. Refit explicitly restyled frames around the existing origin to preserve text size and the affine transform. Reserve the next free file version for the new saved layout. | Medium. Check labels in narrow and rotated frames, close hit targets, and α/β columns with pictures. Geometry stays plot-local. The layout setting becomes part of the existing cache key. |
| B | A + 1 PR | Make the extra grouping opt-in. Existing layouts and all stored energies, occupations and orbital IDs are preserved. | Medium–high. The mock uses a 0.55 eV maximum span for nearby levels of the same occupancy class. The bands retain exact bar heights and separate frontier endpoints. Multi-spin columns and wide groups need more checks. Group geometry is computed with the cached local layout. |
| C | B + 1 PR | Make frontier-only labels opt-in. The option changes static figures and exports when selected. | High for accessibility and static exports. A static reader loses most identities and values. Interactive versions need keyboard and pointer access to each level. Keep the tooltip or selection overlay out of the plot layout cache. |

For the accompanying interactive SVG work, keep each bar, its occupation marks, its label if shown, and its hit geometry associated with the same column and orbital index. Derive hit boxes in the shared layout and use the same transform as the ink. In A, resolve overlapping hit regions by nearest energy or a midpoint split. SVG can wrap the same level geometry in `<g class="mo-level" data-…>`. PDF and EMF can consume the geometry as usual.

Validate a chosen layout with this figure, an exact degeneracy, α/β columns with pictures, and a broken-axis case. Compare static exports and measure warm drag p95 and layout rebuild counts before and after implementation.
