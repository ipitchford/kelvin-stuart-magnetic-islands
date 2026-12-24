# Claim binding

Each claim of the paper (`paper/ks-mhd-islands.pdf`) that a program in this package checks, with the
run that checks it (`verify_runs.txt`) and the lines of its reference output that carry the decision.
Reference outputs are in `<folder>/expected/<run>.out`.

Version 0.1.0-candidate, doi:10.5281/zenodo.25605511 (all versions: doi:10.5281/zenodo.25605510); repository https://github.com/ipitchford/kelvin-stuart-magnetic-islands.

Two kinds of run are distinguished.

- **cert**: exact (SymPy) or ball-arithmetic (Arb, through python-flint) decisions. Every decision
  prints PASS or FAIL; a failed decision makes the exit status nonzero; a run passes only if it prints
  no line starting with FAIL and ends with `OVERALL ... PASS`. Each cert script contains negative
  controls (mutated identities or untrue inequalities) that must not be certified.
- **float**: floating-point illustrations. They are evidence, not proof, and no step of the paper
  depends on them.

The proofs of Theorems A and C and of Corollary B are analytic and use no computation beyond elementary
bounds. The cert runs check the identities and constants that those proofs use, as independent checks
of the written derivations.

## Identities (exact symbolic arithmetic)

| Claim (paper) | Run (kind) | Output lines |
|---|---|---|
| (F1), (2.1): `−Δφ_ε = g(φ_ε)` with `g(s) = −e^{−2s}`, `g'(φ_ε) = 2(1 − ε²)/C_ε²` | `symcheck` (cert) | item `1.` |
| (F2): `B_ε = ∇^⊥φ_ε`, `div B_ε = 0`, `D_εφ_ε = 0` | `symcheck` (cert) | item `2.` |
| (2.2): `D_ε y = ετ_ε`, `τ_ε = −∂_xφ_ε/ε` | `symcheck` (cert) | item `3.` |
| (F3): `Ã_ετ_ε = 0` | `symcheck` (cert) | item `4.` |
| (F4): `u = C_ε − (1 + ε) = 2 sinh²(y/2) − 2ε sin²(x/2)`, `D_ε u = 0`, values at the X- and O-points | `symcheck` (cert) | item `5.` |
| (F4): the separatrix `y = 2 arsinh(√ε sin(x/2))` lies on `u = 0` | `symcheck` (cert) | item `6.` |
| (F5): `Y(x, c) = 2 arsinh √(c/2 + ε sin²(x/2))` solves `u(x, Y) = c`, and level sets have slope `B_2/B_1` | `symcheck` (cert) | item `7.` |
| (F5): `D_ε` acts as `B_1∂_x` in the coordinates `(x, c)`: `D_ε x = B_1` and `D_ε u = 0`, and then the chain rule for the first-order operator `D_ε` (item 8 also evaluates one sample `F` as a consistency check; the chain rule itself is not a computation) | `symcheck` (cert) | item `8.` |
| (2.3): `G(c) = 2 arsinh √(c/2) = arccosh(1 + c)`, `G'(c) = 1/√(c(c + 2))`, `η(0, y) = sgn(y) G(2 sinh²(y/2)) = y` for `y > 0` and for `y < 0` | `symcheck` (cert) | item `9.` |
| (2.4): `∇η = sgn(y) ∇u/√(u(u + 2))` on `O = {u > 0}`: both components, on `O_+` (`η = G(u)`) and on `O_−` (`η = −G(u)`), by differentiating `±G(U)` for an undefined function `U > 0` | `symcheck` (cert) | item `10.` |
| Lemma 5.3(c), (d): `|∇u|² = ε² sin²x + sinh²y` and the formula for `u(u + 2)` | `symcheck` (cert) | item `11.` |
| Lemma 4.1: `∂_xτ_ε(0, y) = 1/(cosh y + ε)` and the jump factor `2i sin(πα)` | `symcheck` (cert) | item `12.` |
| Section 5: the formula for `D_εA`, `A = 1 − χ(y)ζ(x/y)` | `symcheck` (cert) | item `13.` |
| (6.2): `b` is `C¹` with support `K`, and `∫|∇b|² = 15π²/32`; Section 6: `∫_1^3 sin²(π(y − 1)/2) dy = 1` | `symcheck` (cert) | item `14.` and the line `int |grad b|^2 = 15/32 * pi^2` |
| Proof of Theorem A: the optimal `t` and the value `−(128/(15π²)) k² sin²(πα)` | `symcheck` (cert) | item `15.` |
| Lemma 8.2: `h = tanh y` solves `h'' = −2 sech²y h`, and the identity behind the half-line inequality | `symcheck` (cert) | item `16.` |
| Section 8 and Remark 8.4: the data at `ε = 0`; LLZ (3.40) at `ε = 0` is `cos(x/2) sech^{1/2} y`, the `D_0`-image of `2 sin(x/2) sech^{1/2}y/tanh y` | `symcheck` (cert) | item `17.` |
| Controls: six mutated identities are not certified (among them the opposite sign of `η` on `O_−`, in items 9 and 10) | `symcheck` (cert) | items `N1.`–`N6.`; `23 of 23 checks pass`; `OVERALL symcheck: PASS` |

## Numerical constants (ball arithmetic, 128 bits)

| Claim (paper) | Run (kind) | Output lines |
|---|---|---|
| (6.1): `u ≥ u_K = 2 sinh²(1/2) − 2 sin²(1/4) > 0.42` on `K`, so the bump lies outside the islands | `constants` (cert) | `K1 u_K = [0.4206631967... +/- ...]`, `K1 u_K > 0.42 ... PASS` |
| Lemma 5.3(b): `2 sinh²(1/4) > 1/16 ≥ δ_0` | `constants` (cert) | `K2` lines |
| Lemma 5.3(d): `2 sinh²(1) − 2 > 1/16` | `constants` (cert) | `K3` lines |
| Lemma 5.3(c) and Proposition 5.1: `cosh 1 − 1 < 1`, `sinh 1 < 1.2`, `1.2√2 < 1.7` | `constants` (cert) | three `K4` lines |
| (2.1): `e² > 4`, which gives `g'_ε ≤ 32 e^{−2|y|}` for `|y| ≥ 2` | `constants` (cert) | `K5` line |
| Lemma 6.1: `B_{ε,1} ≥ sinh 1/(cosh 3 + 1) > 0.1` on `K` | `constants` (cert) | `K6` lines |
| Theorem A: `k_1 = ∫_1^3 sin²(π(y − 1)/2)/(cosh y + 1) dy ∈ [0.21477025, 0.21477026]`, so `k_1 > 0.2` | `constants` (cert) | `K7 k_1 = [0.2147702589... +/- ...]`, `K7 k_1 > 0.2 ... PASS` |
| (6.3): `(128/(15π²)) k_1² > 0.034` | `constants` (cert) | `K8` lines |
| (6.2), a numerical cross-check of item 14 of `symcheck` (which proves the equality): `|∫|∇b|² − 15π²/32| < 1e−25`, rigorously, from one-dimensional integrals | `constants` (cert) | `K9` lines |
| Section 6, elementary alternative: `(cosh 3 + 1)^{−1} > 0.09` and `(128/(15π²)) 0.09² > 0.0070`; and `|∫_1^3 sin²(π(y − 1)/2) dy − 1| < 1e−20`, a numerical cross-check of the exact value proved in item 14 of `symcheck` | `constants` (cert) | five `K10` lines |
| The six quadratures (`K7`, `K9`, `K10`) are real integrals: their imaginary parts contain 0 and are below `1e−20` | `constants` (cert) | `K11` line |
| Controls: `k_1 > 0.215` and `u_K > 0.421` are not certified; a quadrature with imaginary part `1e−30 x` fails the test of `K11` | `constants` (cert) | `N1`, `N2`, `N3`; `18 of 18 decisions pass`; `OVERALL constants: PASS` |

## Floating-point illustrations (not part of any proof)

| Claim (paper) | Run (kind) | Output lines |
|---|---|---|
| Lemma 4.1: `Q_ε[F_α] = 0` | `f_*` (float) | `(1) ... |Q[F1]| = |E - M| < 1e-8: True` |
| Section 5 (consistency): `τ_ε = D_ε(y/ε)` integrates to 0 over the closed field lines inside the islands | `f_*` (float) | four `(2) closed field line at level C ... True` lines |
| (6.1): the bump lies outside the islands | `f_*` (float) | `min u on supp b = ...` |
| (4.2) for the bump: `Q_ε(F_α, H) = −2 sin(πα) k_ε` | `f_*` (float) | `(3) ... |difference| < 1e-6: True` |
| (6.3): `Q_ε[F_α + tH] < 0` | `f_*` (float) | `(4) t* = ...: Q[F1 + t* H] = ... negative: True` |
| Proposition 5.1 and Lemma 5.3: `D_εΨ_δ = F_α + e_δ` at random points; `e_δ = 0` at every sampled point with `|p| > r_δ` (random points of the cell, of the disc and of the layer `0 < u < 2δ` along the whole separatrix, and a grid of `[−π, π] × [−2, 2]`), and `e_δ ≠ 0` at some sampled point; `Ψ_δ = 0` on the seam; Bloch matching at `x = ±π`; the values `‖∇e_δ‖²/δ` are printed as observed values, without a test | `f_*` (float) | four lines `(5) delta = delta_0/1: ...`, `(5) delta = delta_0/3: ...`, `(5) delta = delta_0/10: ...`, `(5) delta = delta_0/30: ...` |
| Lemma 6.1: `D_εΨ_H = H` | `f_*` (float) | five lines `(6) at (0.10, 1.50): ...` to `(6) at (0.20, 0.90): ...` |
| Lemma 8.2: the half-line Dirichlet problem for `−∂_y² − 2 sech²y` has positive lowest eigenvalue, the whole line has `−1` | `harris` (float) | three `(H1)` lines |
| Remark 8.4: the energy of LLZ (3.40) at `ε = 0` on `Ω_2` is `−5π²/4`, as in LLZ (3.41), while its trace on `y = 0` is `cos(x/2)` | `harris` (float) | `(H2)` line |

The float runs `f_eXXX_aYYY` are `float_check.py` at `ε = XXX/100` and `α = 1/3, √2 − 1, 1/2, 2/3`
(`a033`, `a041`, `a050`, `a067`). Quick mode runs `f_e050_a033` and `f_e095_a050`; full mode runs all 20.
