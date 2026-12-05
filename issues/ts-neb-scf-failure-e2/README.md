# `ts` aborts on one SCF non-convergence during NEB (E2: HO⁻ + CH₃CH₂Br)

- `reactant.xyz` – HO⁻ near the β-H of bromoethane, H–C–C–Br anti-periplanar (atoms: 1 Cα, 2 Cβ, 3 Br, 4 Hβ, 5 O, 6 H(O))
- `commands.txt` – four variants (default, `--images 21`, `--method gxtb`, `--keep-endpoints`) on 0.17.1-nightly.20261205; all exit 1 with `SCF failure` during climbing-image NEB, and none writes anything to `--out-dir`
