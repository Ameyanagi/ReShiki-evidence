# A TS search with collapsed endpoints

Both runs use GFN2-xTB on macOS arm64 and the same
[ethylene and ozone input](https://github.com/Ameyanagi/ReShiki-evidence/blob/c307a0c4ed876e88cc584c8adb44585a773fcf41/issues/ts-search-reactant-relaxes-into-product/reactant.xyz).
The before build is `8f769d2e6`. The after build is `f28ab15d9`.

```sh
reshiki --cli ts --reactant reactant.xyz --form 1-3 --form 2-5 --workers 2 --out-dir out
```

[Before](before.txt), the search ran through frequency analysis and printed a
0.00 kcal/mol forward barrier. [After](after.txt), it stops during endpoint
preparation, names the two bonds formed by reactant relaxation (1–3 and 2–5), and suggests `--keep-endpoints`
or a different starting complex. It writes the two relaxed endpoints for
inspection. Both commands exited with status 1.
