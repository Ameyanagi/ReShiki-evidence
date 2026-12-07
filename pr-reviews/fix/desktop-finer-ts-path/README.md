# Finer transition-state retry

ReShiki issue [#1657](https://github.com/Ameyanagi/ReShiki/issues/1657).
Captured in the desktop app on macOS arm64 at 1280 × 820 content pixels and 141% drawing zoom. Each build had a separate temporary data directory and an isolated update API, and was launched with `open -n`.

| Run | Saved band | Result |
| --- | --- | --- |
| Baseline, fresh search | 15 images | Verified, 3.04 kcal/mol |
| Supplied CLI failure attached to the desktop drawing | 15 images | Saddle refinement ran out of recovery Hessians |
| Baseline, finer retry | 20 images | Verified, 3.04 kcal/mol |
| Fix, finer retry | 21 images | Verified, 3.04 kcal/mol |

The baseline was built at `4883b50c6` and the fix at `ed52ac8c8`. The runs used the dimethylborane + ethene structures from the [hydroboration report](https://github.com/Ameyanagi/ReShiki-evidence/tree/c307a0c4ed876e88cc584c8adb44585a773fcf41/issues/ts-neb-images-hydroboration) with the same intended bond changes and GFN2-xTB in the gas phase. The desktop search starts from the single-molecule side. The fresh desktop run verified at 15 images, so the before/after retries both start from the recorded CLI failure attached to that same drawing. Each retry is a new calculation in the desktop app.

To reproduce, open [the drawing with the recorded failure](hydroboration-recorded-15.rsk), select the arrow, and open **Predict → xTB**. Choose **Try again with a finer path** and confirm **Run: form B1–C5, H2–C6, break B1–H2**. After the calculation finishes, open **Log** and read the **Retry** line.

| Interface | Baseline | Fix |
| --- | --- | --- |
| Light | ![Baseline Log shows a new search with 20 path points](baseline-retry-log-light.jpg) | ![Updated Log shows a new search with 21 path points](fixed-retry-log-light.jpg) |
| Dark | ![Baseline Log shows a new search with 20 path points in dark mode](baseline-retry-log-dark.jpg) | ![Updated Log shows a new search with 21 path points in dark mode](fixed-retry-log-dark.jpg) |

[Starting drawing](hydroboration.rsk) · [Recorded failure in the app](recorded-failure-15-light.jpg) · [Fresh desktop run](baseline-default-15-converged-light.jpg) · [Results extracted from saved drawings](results.json)
