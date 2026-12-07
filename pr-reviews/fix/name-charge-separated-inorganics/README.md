# Charge-separated ozone and hydrazoic acid

Commands run on macOS arm64 with `reshiki --cli name --smiles SMILES --json` and the input shown below. Each file contains the original stdout or stderr for that invocation.

| Input | Before `8f769d2e6` | After `440c52ea3` |
| --- | --- | --- |
| `[O-][O+]=O` | Exit 1, [empty stdout](before/ozone.json), [error](before/ozone.stderr) | Exit 0, [ozone](after/ozone.json) |
| `[N-]=[N+]=N` | Exit 1, [empty stdout](before/hydrazoic.json), [error](before/hydrazoic.stderr) | Exit 0, [hydrazoic acid](after/hydrazoic.json) |
| `[O]` | Exit 1, [empty stdout](before/unsupported.json), [error](before/unsupported.stderr) | Exit 1, [JSON error](after/unsupported.json), [stderr](after/unsupported.stderr) |

The names are selected from the pinned OPSIN vocabulary and permitted only if parsing reconstructs the exact input graph. The JSON does not claim preferred IUPAC status.
