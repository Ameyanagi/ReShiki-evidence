# Charge-separated ozone and hydrazoic acid

Commands run on macOS arm64 with `reshiki --cli name --smiles SMILES --json` and the input shown below. Each file contains the original stdout or stderr for that invocation.

| Input | Before `8f769d2e6` | After `1e8d117da` |
| --- | --- | --- |
| `[O-][O+]=O` | Exit 1, [empty stdout](before/ozone.json), [error](before/ozone.stderr) | Exit 0, [ozone](after/ozone.json) |
| `[N-]=[N+]=N` | Exit 1, [empty stdout](before/hydrazoic.json), [error](before/hydrazoic.stderr) | Exit 0, [hydrazoic acid](after/hydrazoic.json) |
| `[O]` | Exit 1, [empty stdout](before/unsupported.json), [error](before/unsupported.stderr) | Exit 1, [JSON error](after/unsupported.json), [stderr](after/unsupported.stderr) |

The names are selected from the pinned OPSIN vocabulary and permitted only if parsing reconstructs the exact input graph. The JSON does not claim preferred IUPAC status.

Related structures keep their generated names. [Azide](after/azide.json) and
[nitromethane](after/nitromethane.json) are included as controls.

## Chemical names panel

The captures use the same ozone drawing and structure selection on macOS arm64.
The baseline is main at `bdb3784e4`. The after build shows one ozone result under
**Retained name**, with **Exact structure match** beside its copy and caption actions.

| Viewport | Light before | Light after | Dark before | Dark after |
| --- | --- | --- | --- | --- |
| 1280 × 820 | [PNG](gui/before/ozone-light-1280.png) | [PNG](gui/after/ozone-light-1280.png) | [PNG](gui/before/ozone-dark-1280.png) | [PNG](gui/after/ozone-dark-1280.png) |
| 1024 × 700 | [PNG](gui/before/ozone-light-1024.png) | [PNG](gui/after/ozone-light-1024.png) | [PNG](gui/before/ozone-dark-1024.png) | [PNG](gui/after/ozone-dark-1024.png) |
