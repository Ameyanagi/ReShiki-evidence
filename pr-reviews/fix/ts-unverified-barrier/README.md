# Hydroboration transition-state search

The [reported inputs and nightly output](https://github.com/Ameyanagi/ReShiki-evidence/tree/c307a0c4ed876e88cc584c8adb44585a773fcf41/issues/ts-neb-images-hydroboration) show the initial 15-image GFN2-xTB run printing a 3.23 kcal/mol barrier even though refinement failed. The g-xTB run withheld the barrier. Both searches failed without an image-count hint.

With build `3d719b2ea` on macOS arm64, the same 15-image searches exit 1, report an unverified candidate, set both numeric barriers to null in JSON and include the same `--images 21` hint in stderr and both JSON reason fields. The 21-image controls from build `b10e99c99` both exited 0 with one imaginary mode and connected IRCs.

| Method | Images | Terminal output | JSON report |
| --- | ---: | --- | --- |
| GFN2-xTB | 15 | [Log](gfn2-15.log) | [Report](gfn2-15.json) |
| GFN2-xTB | 21 | [Log](gfn2-21.log) | [Report](gfn2-21.json) |
| g-xTB | 15 | [Log](gxtb-15.log) | [Report](gxtb-15.json) |
| g-xTB | 21 | [Log](gxtb-21.log) | [Report](gxtb-21.json) |

Commands, varying N between 15 and 21.

```sh
reshiki --cli ts --reactant reactant.xyz --form 1-5 --form 2-6 --break 1-2 --workers 2 --images N --out-dir out
reshiki --cli ts --method gxtb --reactant reactant.xyz --product product.xyz --workers 2 --images N --out-dir out
```
