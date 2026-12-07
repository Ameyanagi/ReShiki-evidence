# Invalid transition-state refinement

ReShiki [issue #1647](https://github.com/Ameyanagi/ReShiki/issues/1647). Both comparisons ran on macOS arm64 with the [reported E2 inputs](https://github.com/Ameyanagi/ReShiki-evidence/tree/c307a0c4ed876e88cc584c8adb44585a773fcf41/issues/ts-collapsed-saddle-summary-e2) and isolated app data.

## Reported gas-phase search

```sh
reshiki --cli ts --method gxtb --reactant reactant.xyz --product product.xyz --charge -1 --workers 2 --out-dir results
```

The build before #1654 reproduced the issue. It wrote a `ts.xyz` with a 0.1642 Å O–H separation and an energy 60.11 Eh above the reactant. It printed the SCF retry note before the saddle failure. [Output](e2-before/stdout.txt) · [Diagnostics](e2-before/stderr.txt) · [Geometry](e2-before/ts.xyz)

Current main already stops the converged downhill band before refinement because of #1654. The updated build preserves that behavior and writes the endpoints, band and failed report. [Current main](e2-current-main/stderr.txt) · [Updated build](e2-after/stderr.txt) · [Updated files](e2-after/outputs.txt)

## Explicit refinement of the same E2 geometry

```sh
reshiki --cli ts --refine gxtb --ts e2-before/ts.xyz --reactant reactant.xyz --product product.xyz --charge -1 --out-dir results
```

Both builds ran the refinement from the same saved geometry and reached the accepted-step limit. The resulting O–H separation was 0.8214 Å in both, so the final geometry was still usable for inspection. Both commands exited 1.

| Output | Current main | Updated build |
| --- | --- | --- |
| Headline | Transition state · g-xTB | Unverified candidate · g-xTB |
| Structure | `ts.xyz` | `candidate.xyz` |
| Hessian | `ts.hess` | `candidate.hess` |
| IRC file | TS frame despite skipped IRC | Omitted |
| JSON structure and energy | `structures.ts`, `energies.ts` | `structures.candidate`, `energies.candidate` |

[Before stdout](e2-direct-before/stdout.txt) · [Before files](e2-direct-before/outputs.txt) · [After stdout](e2-direct-after/stdout.txt) · [After files](e2-direct-after/outputs.txt) · [After report](e2-direct-after/report.json) · [Candidate](e2-direct-after/candidate.xyz)

`export-input --program orca --job ts --hessian candidate.hess` carries the candidate Hessian into an [ORCA OptTS input](e2-direct-after/opt-ts.inp) with `InHess Read`.

The optimizer regression replays both a 0.164 Å separation and a trial 60 Eh above the evaluated band after ceiling exhaustion. Both stop before frequency analysis, as does a 0.4 Å pair when refinement exhausts its radius. A midpoint 12 kcal/mol above the band is retained as an unverified candidate. The CLI regressions check that the highest interior NEB image is retained after geometry rejection and that the saddle or IRC failure appears ahead of SCF retry context.

## Retry context after a hard failure

With identical E2 endpoints and an initial SCF limit of one iteration, the command reports the collapsed endpoints first. The 1000 K retry note follows, and the JSON failure reason contains the endpoint error. [Diagnostics](heated-failure/stderr.txt) · [Report](heated-failure/report.json)

## Desktop

The offscreen Predict card replays the rejected-geometry event on a mapped fixture. It displays the separation and a next step, and the test confirms the failure creates no saved transition state. The capture is 1280 × 820 in each mode.

| Light | Dark |
| --- | --- |
| ![Predict card reports the geometry failure with no transition state](invalid-saddle-light.png) | ![Predict card reports the geometry failure in dark mode](invalid-saddle-dark.png) |
