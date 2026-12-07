# A converged reaction path with an endpoint maximum

Both runs use g-xTB on macOS arm64 with the input geometries in the
[issue evidence](https://github.com/Ameyanagi/ReShiki-evidence/tree/c307a0c4ed876e88cc584c8adb44585a773fcf41/issues/ts-collapsed-saddle-summary-e2).

```sh
reshiki --cli ts --method gxtb --reactant reactant.xyz --product product.xyz --charge -1 --workers 2 --out-dir out
```

[Before](before.txt), the reported nightly refined an interior candidate and
printed frequencies for the collapsed geometry. [After](after.txt), build
`0079d7c65` reports that the climbing image is lower than the adjacent reactant
endpoint and stops
before saddle refinement. The highest of the 15 images in the
[saved path](after/path.xyz) is the first (−2729.05691208 Eh). The
[failure report](after/report.json) records the NEB stage. Both runs exited
with status 1.

The optimizer tests also exercise a submerged maximum
(`[0.04, 0.00, 0.03, 0.00, -0.05]` Eh) and an unconverged band with a
higher endpoint. Both reach the saddle stage.
