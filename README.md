# Multi-periodic and modulational instability of Kelvin–Stuart magnetic islands, and spectral stability of the Harris sheet

Release name: `kelvin-stuart-magnetic-islands`

The Kelvin–Stuart (Fadeev) magnetic islands, with magnetic potentials
`φ_ε = ln[(cosh y + ε cos x)/√(1 − ε²)]`, `0 ≤ ε < 1`, are static equilibria (`ω = 0`) of planar
incompressible ideal magnetohydrodynamics; at `ε = 0` the family reduces to the Harris current sheet.
Liao, Lin and Zhu (*On the stability and instability of Kelvin–Stuart cat's-eye flows*, Invent. Math.
245 (2026) 1215–1376, doi 10.1007/s00222-026-01426-4; arXiv 2304.00264v4; cited as LLZ) developed a
separable Hamiltonian framework for the linear stability of this family, stated coalescence
instability (linear instability under double-periodic perturbations) for `0 ≤ ε < 1` (their Theorem
1.5(1)), and left open whether the islands are unstable under `2mπ`-periodic perturbations for odd
`m > 1`, the triple-periodic case included (their Remark 7.1).

This package answers that question. For every `ε ∈ (0, 1)` the islands are linearly unstable under
modulational perturbations with every Bloch number `α ∉ Z`, and hence under `2mπ`-periodic
perturbations for every `m ≥ 2`, odd or even, with at least `m − 1` independent unstable modes. The
negative direction is explicit: the translation mode of the islands, twisted by the Bloch phase across
the line through the X-points, plus a small bump outside the islands. The twisted mode is not in the
range of the field-line transport operator, but it lies in the closure of that range, which is what
the index theorem of Lin and Zeng requires; the paper proves this with explicit approximate potentials.
The same argument gives a proof of LLZ Theorem 1.5(1) for `0 < ε < 1` that does not use the test
function (3.40), the identity (3.41), Lemma 3.10 or Corollaries 3.5–3.6 of LLZ. At `ε = 0` every
element of the closure of the range vanishes on the null line `y = 0`, the energy form is nonnegative
there, and the Harris sheet is spectrally stable under all multi-periodic and modulational
perturbations; so the instability of LLZ Theorem 1.5(1) holds exactly for `0 < ε < 1`.

The proofs are analytic. The programs in this package check the identities and numerical constants
that the proofs use (exact symbolic and ball arithmetic) and give floating-point illustrations that no
proof depends on. The framework (the separable Hamiltonian structure, the index theorem, the reduction
to a negative direction of the energy form on the range of the transport operator) is that of LLZ.

The work is AI-assisted. It has been checked internally, including two rounds of AI-assisted
adversarial review of the proofs and the code (see `REPORT.md`); it has not been refereed by a journal
and is not formally verified in a proof assistant.

## Results

Notation of the paper: `C_ε = cosh y + ε cos x`, `g'_ε = 2(1 − ε²)/C_ε²`, `Ã_ε = −Δ − g'_ε`,
`D_ε f = −{φ_ε, f} = B_ε · ∇f` with `B_ε = (sinh y, ε sin x)/C_ε`. A function is `α`-Bloch if
`f(x + 2π, y) = e^{2πiα} f(x, y)`.

- **Theorem A.** Let `0 < ε < 1` and `α ∈ R \ Z`. The linearisation of planar ideal MHD at `(0, φ_ε)`
  has a solution `e^{λt}(φ_*, ω_*)` with `λ > 0` and `(φ_*, ω_*) ≠ 0` `α`-Bloch of finite energy. The
  energy form satisfies `Q_ε[F_α + tH] ≤ −(128/(15π²)) k_1² sin²(πα) < −0.034 sin²(πα)` for the
  twisted mode `F_α = e^{iπα sgn x} sin x/C_ε` and the bump `H` of Section 6.
- **Corollary B.** Let `0 < ε < 1` and `m ≥ 2`. The linearisation on `T_{2mπ} × R` has at least
  `m − 1` linearly independent real eigenfunctions of finite energy with positive eigenvalues, each
  satisfying the constraints of the energy spaces of LLZ, and `n^−(Ã_{ε,m}|_{R(D_{ε,m})}) ≥ m − 1` in
  the notation of LLZ. For odd `m` this answers LLZ Remark 7.1; for `m = 2` it is LLZ Theorem 1.5(1)
  for `0 < ε < 1`, by a different test direction.
- **Theorem C.** Let `ε = 0`. In every Bloch sector `α ∉ Z` and in every `2mπ`-periodic energy space
  of LLZ, every element of the closure of the range of the transport operator vanishes on `y = 0`; the
  energy form is positive definite on that closure in the Bloch sectors and nonnegative on the range in
  the periodic spaces; the `α`-Bloch linearisation is spectrally stable with solutions growing at most
  like `1 + |t|³`; and the Harris sheet is spectrally stable under `2mπ`-periodic perturbations for
  every `m ≥ 1` (in the co-periodic sector, which every period contains, this is LLZ Theorem 1.5(2)).
  The test function (3.40) of LLZ
  at `ε = 0` is `cos(x/2) sech^{1/2} y`, which does not vanish on `y = 0` and so is not in the closure
  of the range (Remark 8.4).

What is used from LLZ: the linearised equations (7.2), their separable Hamiltonian form (7.3) and
(7.6), and the index theorem of Lin and Zeng as stated in LLZ Lemma 3.1 (Lin–Zeng, CPAM 75 (2022),
Theorem 2.1 with Remark 2.2), whose hypotheses the paper verifies in Bloch spaces (Lemma 3.1 of the
paper); for the co-periodic sector at `ε = 0` only, LLZ Theorem 1.5(2). None of the spectral results of
LLZ §2–§3 is used.

## Checking the results

Requirements: bash, Python 3.9 or later with python-flint 0.9.0 (Arb ball arithmetic), SymPy, NumPy and
SciPy. The reference versions are listed in `ENVIRONMENT.md`.

```
PYTHON=/path/to/python ./verify.sh quick    # 5 runs: under a minute on the reference machine
PYTHON=/path/to/python ./verify.sh full     # 23 runs: one to two minutes
```

Both modes replay the symbolic identity checks (`identities/symcheck.py`), the ball-arithmetic
constants (`identities/constants.py`) and the floating-point illustration at `ε = 0`
(`float/harris_check.py`). The floating-point illustration of Sections 4–6 (`float/float_check.py`)
runs at two `(ε, α)` pairs in quick mode and at all 20 pairs `ε ∈ {0.05, 0.3, 0.5, 0.8, 0.95}`,
`α ∈ {1/3, √2 − 1, 1/2, 2/3}` in full mode.

`verify.sh` copies the scripts to a new work folder (`VERIFY_WORKDIR`, or a fresh temporary folder),
runs them single-threaded, at most two at a time, as `python -I -O` (so no check can depend on
`assert`; it refuses any script that contains an `assert` statement), and compares the results with the
reference outputs in `identities/expected/` and `float/expected/`. The comparison (`verify_compare.py`)
is semantic, and it never accepts a changed verdict:

- exit statuses must match (0 for every run in this package);
- a certificate run (kind `cert` in `verify_runs.txt`) must print no line starting with FAIL, and its
  last verdict line must be `OVERALL ... PASS`;
- the output must have the same lines as the reference, in the same order, once every number is
  masked, so every verdict (`PASS`, `True`), label and key is identical; lines starting with TIME are
  ignored;
- ball enclosures `[c +/- r]` must intersect the reference balls, and their radii may exceed the
  reference radii at most tenfold;
- in the floating-point runs (kind `float`), which are not part of any proof, a decimal printed
  immediately after `= ` is a computed value and may differ from the reference by one unit in the last
  printed digit or by a relative 1e−3; the scripts never print a parameter or a threshold after `= `,
  and quantities at the level of rounding noise (residuals, differences of nearly equal numbers) are
  printed only as the outcome of a comparison with a stated threshold (`True`);
- every other number (integers, fractions `p/q`, decimals in labels, thresholds, parameters and
  inequalities, and every number outside a ball in a certificate run) must be textually identical, so
  that, for example, `k_1 > 0.1` in place of `k_1 > 0.2` is a mismatch;
- a number that does not parse (such as `nan`) never matches.

Before the runs, `verify_compare.py --selftest` checks these rules on 19 synthetic cases (among them a
weakened threshold, a changed parameter, a changed verdict, a widened ball and a disjoint ball, none of
which may match); `verify.sh` stops with exit status 2 if the self-test fails.

It exits 0 when every run matches, 1 on any mismatch and 2 if the setup fails. Nothing in the package is
modified or deleted.

## Contents

| Path | What it is |
|---|---|
| `paper/` | The paper: LaTeX source (bibliography embedded) and the PDF (13 pages) |
| `REPORT.md` | The claims, checked values, run times, the review history, the prior-art record in brief, and limitations |
| `CLAIM_BINDING.md` | Each claim of the paper that a program checks, with the run and the output lines that check it |
| `PRIOR_ART_SEARCH.md`, `PRIOR_ART_QUERY_LOG.tsv` | Record of the literature search: sources, queries, times, counts and the works read |
| `identities/` | `symcheck.py` (SymPy: the identities of Sections 2–8) and `constants.py` (Arb: the numerical constants of Sections 2, 5 and 6), each with negative controls |
| `float/` | Floating-point illustrations, not part of any proof: `float_check.py` (Sections 4–6) and `harris_check.py` (Section 8) |
| `*/expected/` | Reference outputs, one file per run |
| `verify.sh`, `verify_runs.txt`, `verify_compare.py` | Replay and comparison |
| `ENVIRONMENT.md` | Reference software versions, machine and timings |
| `AI_INDEX.md` | Guide: names of the results, files, claims and replay commands |
| `LICENSE-TEXT`, `LICENSE-CODE`, `licences/` | Licences |
| `REPLAY_RECEIPT.md` | The release replay of the frozen package (`verify.sh full` on a fresh extraction) and how the released files differ from the replayed ones |
| `RESEARCH_GATES.json` | The dated literature searches (with the re-screen before release), the sources read, the limitations and the review record, in machine-readable form |
| `requirements.txt` | The pinned versions of python-flint, SymPy, mpmath, NumPy and SciPy |
| `CITATION.cff`, `.zenodo.json` | Citation and archive metadata |
| `.github/workflows/verify.yml` | Research CI: checks `SHA256SUMS` and runs `./verify.sh quick` on Linux |
| `SHA256SUMS` | SHA-256 checksums of every other file |

## Licences

Everything in this package except the programs and the licence texts is dedicated to the public domain
under CC0-1.0 (`LICENSE-TEXT`): the paper, the documentation, the reference outputs and the metadata
files. The programs (the `.py` files and `verify.sh`) are released under the MIT licence
(`LICENSE-CODE`). The fonts embedded in the PDF keep their own licences: they are the Type 1 Computer
Modern fonts and the AMS symbol font MSBM10, which the American Mathematical Society distributes under
the SIL Open Font License 1.1 (`licences/OFL-1.1.txt`). Cited works keep their own rights; the paper of
LLZ is not included.

## Citation

Anonymous (2026). *Multi-periodic and modulational instability of Kelvin–Stuart magnetic islands, and
spectral stability of the Harris sheet.* Evidence Press, with the verification package
`kelvin-stuart-magnetic-islands`, version 0.1.0-candidate (unrefereed). Zenodo. doi:[10.5281/zenodo.25605511](https://doi.org/10.5281/zenodo.25605511) (all versions: doi:[10.5281/zenodo.25605510](https://doi.org/10.5281/zenodo.25605510)).
Repository: https://github.com/ipitchford/kelvin-stuart-magnetic-islands.

Companion paper (Euler setting): Anonymous (2026). *An explicit negative direction for Kelvin–Stuart
vortex rows, and complete proofs of their multi-periodic and modulational instability.* Evidence
Press, doi 10.5281/zenodo.25600802.
