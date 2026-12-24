# REPORT: instability of the Kelvin–Stuart magnetic islands under every multi-periodic and modulational perturbation, and spectral stability of the Harris sheet

Paper: `paper/ks-mhd-islands.pdf` (13 pages; source `paper/ks-mhd-islands.tex`). Author: Anonymous.
Date: 24 December 2026.

The paper concerns the linear stability of the Kelvin–Stuart (Fadeev) magnetic islands
`φ_ε = ln[(cosh y + ε cos x)/√(1 − ε²)]`, `0 ≤ ε < 1`, as static equilibria (`ω = 0`) of planar
incompressible ideal MHD, in the framework of Liao, Lin and Zhu, *On the stability and instability of
Kelvin–Stuart cat's-eye flows*, Invent. Math. 245 (2026) 1215–1376, doi 10.1007/s00222-026-01426-4;
arXiv 2304.00264v4 (LLZ). LLZ state coalescence instability (double-periodic) for `0 ≤ ε < 1` (Theorem
1.5(1)) and leave open the `2mπ`-periodic problem for odd `m > 1` (Remark 7.1).

## 1. Claims, exactly as established

**Theorem A.** Let `0 < ε < 1` and `α ∈ R \ Z`. The linearisation of planar ideal MHD at `(0, φ_ε)`
has a solution `e^{λt}(φ_*, ω_*)` with `λ > 0` and `(φ_*, ω_*) ≠ 0` `α`-Bloch of finite energy.

Proof structure: the index theorem of Lin and Zeng in the form of LLZ Lemma 3.1, whose hypotheses
(G1)–(G4) are verified in the Bloch space `X_α` for every `ε ∈ [0, 1)` and `α ∉ Z` (Lemma 3.1 of the
paper), reduces the claim to a negative direction of `Q_ε[f] = ∫_S |∇f|² − g'_ε|f|²` on the closure of
the range of `D_ε = B_ε·∇`. The direction is `F_α + tH`:

- `F_α = e^{iπα sgn x} τ_ε` on the cell `|x| < π`, with `τ_ε = sin x/C_ε` the translation mode; `Q_ε[F_α] = 0` and
  `Q_ε(F_α, G) = −2i sin(πα) ∫ conj(G(0, y))/(cosh y + ε) dy` (Lemma 4.1);
- `F_α` lies in the closure of the range (Proposition 5.1: potentials `Ψ_δ` with
  `D_εΨ_δ = F_α + e_δ`, `‖e_δ‖²_α ≤ 4πK_ε²δ/(1 − ε)`), but not in the range (Remark 5.4: the only
  Bloch-compatible potential has logarithmically divergent energy at the separatrix);
- the bump `H = i b`, `b = cos²(πx) sin²(π(y − 1)/2)` on `K = [−1/2, 1/2] × [1, 3]`, lies in the range
  (Lemma 6.1);
- `Q_ε[F_α + tH] ≤ −(128/(15π²)) k_1² sin²(πα) < −0.034 sin²(πα)` with
  `k_1 = ∫_1^3 sin²(π(y − 1)/2)/(cosh y + 1) dy ∈ [0.21477025, 0.21477026]`; only `k_1 > 0` is needed,
  and the elementary bound `k_1 > 0.09` gives `−0.0070 sin²(πα)`.

**Corollary B.** Let `0 < ε < 1` and `m ≥ 2`. The linearisation on `Ω_m = T_{2mπ} × R` has at least
`m − 1` linearly independent real eigenfunctions of finite energy with positive eigenvalues, each
satisfying the constraints of the energy spaces `W̃_{ε,m}`, `X̃_{ε,m}` of LLZ, and
`n^−(Ã_{ε,m}|_{R(D_{ε,m})}) ≥ m − 1`. For odd `m` this answers LLZ Remark 7.1. For `m = 2` it is LLZ
Theorem 1.5(1) for `0 < ε < 1`, proved without LLZ (3.40), (3.41), Lemma 3.10 and Corollaries 3.5–3.6.

**Theorem C.** Let `ε = 0`. For every `α ∉ Z`, every element of the closure of the range of the
transport operator in `X_α` vanishes on `y = 0`, the energy form is positive definite on that closure
(`Q_0[f] ≥ d_α² ∫_S |f|²`, `d_α = dist(α, Z)`), and the `α`-Bloch linearisation is spectrally stable,
with solutions growing at most like `1 + |t|³`. The Harris sheet is spectrally stable under
`2mπ`-periodic perturbations for every `m ≥ 1`, and `n^−(Ã_{0,m}|_{R(D_{0,m})}) = 0`; the closure of
`R(D_{0,m})` in `W̃_{0,m}` also has zero trace on `y = 0` (Lemma 8.1). The test function LLZ (3.40) at
`ε = 0` is `cos(x/2) sech^{1/2} y`; its trace on `y = 0` is `cos(x/2) ≠ 0`, so it is not in the closure
of `R(D_{0,2})` (Remark 8.4). With LLZ's criterion (7.7), the endpoint `ε = 0` of LLZ Theorem 1.5(1) is
therefore spectrally stable under double-periodic perturbations, and the instability of that theorem
holds exactly for `0 < ε < 1`.

**What is not claimed.** The exact number of unstable modes for `m ≥ 2` (only the lower bound
`m − 1`); growth rates; nonlinear instability; any statement for perturbations outside the energy
spaces described in Section 2 of the paper. Whether the counts that LLZ derive from (3.41) and
Corollaries 3.5–3.6 hold for `ε > 0` is not decided here (Section 9).

## 2. Checked numbers

### Identities (`identities/symcheck.py`, SymPy, exact)

23 of 23 checks pass: 17 groups of identities (the equilibrium and its linearisation, the field-line
coordinates, `η` and its gradient on both sides of the null line, the formula for `D_εA`,
`∫|∇b|² = 15π²/32` and `∫_1^3 sin²(π(y − 1)/2) dy = 1`, the optimisation in Theorem A, the half-line
identity, and the data at `ε = 0`), and 6 negative controls. The item-by-item list is in
`CLAIM_BINDING.md`.

### Constants (`identities/constants.py`, Arb, 128 bits)

| Quantity | Enclosure | Decision |
|---|---|---|
| `u_K = 2 sinh²(1/2) − 2 sin²(1/4)` | `[0.42066319670561649459 +/- 4.19e-21]` | `> 0.42` |
| `2 sinh²(1/4)` | `[0.12762596520638078523 +/- 3.78e-21]` | `> 1/16` |
| `2 sinh²(1) − 2` | `[0.76219569108363145956 +/- 2.22e-21]` | `> 1/16` |
| `sinh 1/(cosh 3 + 1)` | `[0.10618332888121559324 +/- 9.15e-22]` | `> 0.1` |
| `k_1` (acb.integral, relative tolerance 1e−30) | `[0.21477025895743503836 +/- 3.29e-21]` | `> 0.2` |
| `(128/(15π²)) k_1²` | `[0.039881110860105137918 +/- 4.93e-22]` | `> 0.034` |
| `∫|∇b|²` from one-dimensional integrals | `[4.6263770630106368526 +/- 2.14e-20]`, minus `15π²/32`: `[+/- 1.68e-36]` | within `1e−25` of `15π²/32` (a cross-check; the equality is proved symbolically) |
| `(128/(15π²)) 0.09²` | `[0.0070033202133583867622 +/- 9.50e-25]` | `> 0.0070` |

and `cosh 1 − 1 < 1`, `sinh 1 < 1.2`, `1.2√2 < 1.7`, `e² > 4`, `(cosh 3 + 1)^{−1} > 0.09`;
`∫_1^3 sin²(π(y − 1)/2) dy` within `1e−20` of 1 (a cross-check of the exact value); the imaginary parts
of the six quadratures contain 0 and are below `1e−20`. Negative controls: `k_1 > 0.215` and
`u_K > 0.421` are not certified, and a quadrature with imaginary part `1e−30 x` fails the test on
imaginary parts. 18 of 18 decisions pass.

### Floating-point illustrations (`float/`; not part of any proof)

`float_check.py` at 20 pairs `(ε, α)`, `ε ∈ {0.05, 0.3, 0.5, 0.8, 0.95}`,
`α ∈ {1/3, √2 − 1, 1/2, 2/3}`: `|Q_ε[F_α]| < 1e−8`; the integrals of `τ_ε` over four closed field
lines `< 1e−6`; `Q_ε(F_α, H)` by area quadrature agrees with formula (4.2) to `1e−6`;
`Q_ε[F_α + t*H]` between `−0.0666` (`ε = 0.05`, `α = 1/2`) and `−0.0306` (`ε = 0.95`, `α = 1/3`), always
below the bound `−4 sin²(πα) k_ε²/E_b` up to the term `t*² ∫ g'b²`; for `δ = δ_0/n`, `n = 1, 3, 10, 30`,
`D_εΨ_δ − F_α − e_δ` below `1e−4` at 60 000 random points (directional central differences along
`B_ε`); `e_δ = 0` at every sampled point outside the disc of radius `r_δ` (random points of the cell,
of the disc and of the layer `0 < u < 2δ` along the whole separatrix, and a grid of
`[−π, π] × [−2, 2]`) and `e_δ ≠ 0` at some sampled point; the observed values of `‖∇e_δ‖²/δ`, printed
without a test, are constant to within 4% in `δ` at each `ε`; `Ψ_δ = 0` on the seam and Bloch matching
at `x = ±π`; `D_εΨ_H = H` at five points. `harris_check.py` (`ε = 0`): the
lowest Dirichlet eigenvalue of `−∂_y² − 2 sech²y` is `−1.00000` on `(−L, L)` and positive on `(0, L)`
(`0.0304`, `0.0068`, `0.0016` for `L = 10, 20, 40`); the energy of LLZ (3.40) at `ε = 0` on `Ω_2` is
`−12.337006 = −5π²/4`, as in LLZ (3.41), and its trace on `y = 0` has maximum modulus 1.

## 3. What is rigorous and what is cited

- **Proved in the paper:** Lemmas 2.1, 3.1, 4.1, 5.2, 5.3, 6.1, 8.1, 8.2, Proposition 5.1, Remark 5.4,
  Theorem A, Corollary B, Theorem C. All analytic; the constants are checked in ball arithmetic and the
  identities in exact arithmetic.
- **Cited, trusted:** the index theorem of Lin and Zeng (Comm. Pure Appl. Math. 75 (2022), Theorem 2.1,
  with (G4) in the finite-kernel form of their Remark 2.2), as stated in LLZ Lemma 3.1; the linearised
  equations LLZ (7.2) and their Hamiltonian form LLZ (7.3), (7.6); LLZ Theorem 1.5(2) (co-periodic
  spectral stability), used only for the co-periodic sector at `ε = 0` in Theorem C; standard results
  (Rellich compactness, trace theorems, Kato's closed-range results, Parseval).
- **Not used:** the spectral results of LLZ §2–§3, in particular Theorem 3.4(2), Corollaries 3.5–3.6,
  Lemma 3.10 and (3.40)–(3.41). The companion paper (Anonymous 2026, doi 10.5281/zenodo.25600802,
  Section 5) shows, in the Euler setting, that (3.40) is not in `H¹_loc` for `ε > 0` and that the
  `ε`-independent spectra of LLZ Theorem 3.4(2) do not hold for `ε > 0`.

## 4. Run times

On the reference machine (Apple M2, macOS 27.3, CPython 3.13.5), single-threaded, two runs at a time,
in the final replay of the frozen bytes (from a byte-identical copy, while other jobs kept the 1-minute
load average near 7): `./verify.sh quick` 42 s wall, 5 of 5 runs match; `./verify.sh full` 72 s wall,
23 of 23 runs match. The longest run is `symcheck` (33 s under that load, about 21 s on an idle
machine). Each float run needs about 2.1 GB of resident memory (peak footprint 2.6 GB). Details are in
`ENVIRONMENT.md`.

## 5. Replay

```
PYTHON=/path/to/python ./verify.sh quick
PYTHON=/path/to/python ./verify.sh full
```

See `README.md` for the comparison rules. Each script can also be run alone, for example
`python -I -O identities/constants.py` from inside `identities/`.

## 6. Review history

Two rounds of AI-assisted adversarial review were run: round 1 on the draft paper; round 2 on the
paper (identical to the paper in this package except for the list of checks in Section 10) and on the
code and its documentation as they stood before the round-2 changes listed below. The reviewer was asked for findings, ranked by severity, with
LLZ excerpts supplied for every cited statement. Prompts, responses and their checksums are kept
privately.

**Round 1 (draft of 24 December 2026, 13:37 UTC).** No critical or major findings; five minor
findings, all addressed:

1. Proof of Proposition 5.1: the support of `e_δ` minus the origin need not have two components.
   Addressed: the proof now uses only that the support lies in `{|y|/2 ≤ |x| ≤ |y|}`, which meets the
   seam `x = 0` only at the origin, so the phase is constant on each connected component.
2. Remark 5.4: the divergence `‖Ψ_δ‖_α → ∞` was stated without proof. Addressed: a weak-compactness
   argument now derives it from `F_α ∉ R(B)`.
3. Theorem A: `k_1 > 0.2` was delegated to the accompanying files. Addressed: the paper now notes that
   only `k_1 > 0` is needed, gives the elementary bound `k_1 ≥ (cosh 3 + 1)^{−1} > 0.09` (which yields
   the constant `0.0070`), and states the ball-arithmetic enclosure.
4. Corollary B: the count of real eigenfunctions passed through a basis of eigenspaces. Addressed: the
   count is now by explicit conjugate pairs, one eigenvector per sector, with the self-conjugate sector
   `j = m/2` for even `m`.
5. Theorem C and the abstract: the zero-trace property of the closure was proved only in Bloch sectors
   `α ∉ Z`. Addressed: Lemma 8.1 now also proves continuity of the trace on the periodic spaces
   `W̃_{0,m}` with the homogeneous norm (using the constraint `∬ g'_0 f = 0`), so the closure of
   `R(D_{0,m})` has zero trace as well.

**Round 2 (paper, code and documentation, 24 December 2026, 13:58 UTC).** No findings on the
mathematics of the paper. Five major findings and one minor finding on the programs and their
documentation, all addressed:

1. `CLAIM_BINDING.md` stated `∇η = ∇u/√(u(u + 2))` without the factor `sgn(y)` that the paper has, and
   `symcheck.py` checked only the denominator identity and `η(0, y) = y` for `y > 0`. Addressed: the
   binding has the factor `sgn(y)`; item 9 checks `η(0, y) = y` for `y > 0` and for `y < 0`; item 10
   differentiates `±G(U)` on `O_+` and on `O_−` (both components); two new negative controls (N5, N6),
   with the opposite sign on `O_−`, must fail.
2. Item 8 was described as a check of the general chain rule but evaluated one sample function.
   Addressed: item 8 checks `D_ε x = B_1` and `D_ε u = 0`, which is the content of (F5); the binding
   states that the chain rule itself is not a computation and that the sample is a consistency check.
3. K9 and one K10 decision were described as exact equalities but prove numerical agreement only.
   Addressed: they are described as rigorous numerical cross-checks; the exact value
   `∫_1^3 sin²(π(y − 1)/2) dy = 1` is now proved symbolically (item 14), as `∫|∇b|² = 15π²/32` already
   was.
4. The test of the support of `e_δ` sampled only the square it was testing, so it could not detect
   support outside the disc; the boundedness of `‖∇e_δ‖²/δ` was printed as if tested. Addressed: `e_δ`
   is now required to vanish at every sampled point with `|p| > r_δ` (random points of the whole cell,
   of the disc and of the layer `0 < u < 2δ` along the whole separatrix, and a grid of
   `[−π, π] × [−2, 2]`), with a positive control (`e_δ ≠ 0` at some sampled point); the energy ratios are
   printed as observed values without a test.
5. The comparison accepted changed constants in labels and thresholds (`k_1 > 0.1` in place of
   `k_1 > 0.2` would have matched). Addressed: `verify_compare.py` now requires every number to be
   textually identical except ball enclosures (which must intersect, with radius at most ten times the
   reference radius) and, in the floating-point runs, decimals printed immediately after `= `
   (computed values); the floating-point scripts never print a parameter or a threshold after `= `; a
   self-test of 19 synthetic cases runs at the start of `verify.sh`.
6. (Minor) K7 and K8 used the real part of a complex quadrature without checking the imaginary part.
   Addressed: decision K11 requires the imaginary parts of all six quadratures to contain 0 and to be
   below `1e−20`, with a negative control (N3).

Found while making these changes: `harris_check.py` printed the maximum modulus of the trace of LLZ
(3.40) at `ε = 0` as a constant; it now computes it on a grid. The paper changed after round 2 only in
Section 10 (the list of checks, to match the programs). The changes made in response to round 2 were
not reviewed again; they are exercised by the negative controls and self-test cases listed above and
by the final replay (Section 4).

## 7. Prior art

Search of 24 December 2026, 12:27–12:54 UTC (`PRIOR_ART_SEARCH.md`): works citing LLZ (OpenAlex list
and Semantic Scholar, full texts read), arXiv API queries (including the December 2026 listings of
math.AP, math-ph and physics.plasm-ph), Hexagon, GitHub, Crossref and web search. Nothing was found
that settles LLZ Remark 7.1, proves instability of the islands for odd periods or for modulational
perturbations, or treats the spectral stability of the Harris sheet in the energy spaces of LLZ. The
OpenAlex topic searches could not be run (HTTP 429); partial substitutes are listed in the record.

## 8. Doubts and limits

- The index theorem is used as a trusted input; the paper verifies its hypotheses (G1)–(G4) in the
  Bloch spaces but does not reprove it.
- In Corollary B the eigenfunctions are obtained in Bloch sectors and assembled; their membership in
  the energy spaces of LLZ is checked against the definitions of LLZ §7 as restated in the paper.
- The co-periodic sector at `ε = 0` rests on LLZ Theorem 1.5(2); Remark 8.3 of the paper gives an
  independent energy argument that excludes exponentially growing eigenmodes there.
- The constants are not optimised; the floating-point illustrations have no rigorous control of rounding
  or discretisation, and no proof uses them.
- The work is not formally verified in a proof assistant and has not been refereed by a journal.
