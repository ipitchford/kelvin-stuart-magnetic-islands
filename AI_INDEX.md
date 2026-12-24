# Guide to the verification package

This package accompanies the paper *Multi-periodic and modulational instability of Kelvin–Stuart
magnetic islands, and spectral stability of the Harris sheet* (`paper/ks-mhd-islands.pdf`, 13 pages).
The paper concerns Liao, Lin and Zhu, *On the stability and instability of Kelvin–Stuart cat's-eye
flows*, Invent. Math. 245 (2026) 1215–1376, doi 10.1007/s00222-026-01426-4; arXiv 2304.00264v4 (cited
as LLZ), Section 7 (planar ideal MHD). LLZ state coalescence instability of the Kelvin–Stuart magnetic
islands under double-periodic perturbations for `0 ≤ ε < 1` (their Theorem 1.5(1)) and leave the
`2mπ`-periodic problem for odd `m > 1` open (their Remark 7.1). The paper proves instability under
every modulational perturbation (`α ∉ Z`) and every `2mπ`-periodic perturbation (`m ≥ 2`) for
`0 < ε < 1`, without computation, and proves that the Harris sheet (`ε = 0`) is spectrally stable under
all of them.

Assurance: the work is AI-assisted. It has been checked internally, including two rounds of AI-assisted
adversarial review of the proofs and the code; it has not been refereed by a journal and is not formally
verified in a proof assistant.

Version 0.1.0-candidate, doi:[10.5281/zenodo.25605511](https://doi.org/10.5281/zenodo.25605511) (all versions: doi:[10.5281/zenodo.25605510](https://doi.org/10.5281/zenodo.25605510)); repository https://github.com/ipitchford/kelvin-stuart-magnetic-islands; author: Anonymous (Evidence Press).

Start with [README.md](README.md) (summary and replay), then [REPORT.md](REPORT.md) (claims, checked
values, run times, review history, limitations), [CLAIM_BINDING.md](CLAIM_BINDING.md) (which output
line checks which claim) and [PRIOR_ART_SEARCH.md](PRIOR_ART_SEARCH.md) (literature search).

## Names of the results

| Paper | Content | Computation |
|---|---|---|
| Theorem A | instability in every Bloch sector `α ∉ Z`, `0 < ε < 1` | none (identities and constants checked in `identities/`) |
| Corollary B | at least `m − 1` real unstable eigenfunctions for period `2mπ`, `m ≥ 2`; `n^− ≥ m − 1` in the notation of LLZ; answers LLZ Remark 7.1 | none |
| Theorem C | `ε = 0`: zero trace of the closure of the range, positivity of the energy form, spectral stability for every Bloch sector and period | none |
| Lemma 3.1 | hypotheses (G1)–(G4) of the index theorem in Bloch spaces, `0 ≤ ε < 1`, `α ∉ Z` | none |
| Lemma 4.1 | the twisted translation mode `F_α`: `Q_ε[F_α] = 0` and its bilinear form | none |
| Proposition 5.1, Lemmas 5.2–5.3 | `F_α` lies in the closure of the range (explicit potentials `Ψ_δ`) | none |
| Remark 5.4 | `F_α` is not in the range | none |
| Lemma 6.1 | the bump `H` lies in the range | none |
| Lemma 8.1 | `ε = 0`: zero trace of the closure of the range, in `X_α` and in `W̃_{0,m}` | none |
| Lemma 8.2 | half-line inequality for `−∂_y² − 2 sech² y` with zero trace | none |
| Remark 8.4 | LLZ (3.40) at `ε = 0` is not in the closure of the range | none |
| Section 9 | which steps of LLZ's proof of Theorem 1.5(1) are replaced, and by what | none |
| Section 10 | the list of checks performed by the programs | `identities/`, `float/` |

## Files

| File | Role |
|---|---|
| `paper/ks-mhd-islands.tex`, `paper/ks-mhd-islands.pdf` | the paper |
| `identities/symcheck.py` | SymPy: 17 groups of identities and 6 negative controls (cert) |
| `identities/constants.py` | Arb (python-flint), 128 bits: the numerical constants, with 3 negative controls (cert) |
| `float/float_check.py` | floating-point illustration of Sections 4–6 at one `(ε, α)` (float) |
| `float/harris_check.py` | floating-point illustration of Section 8 (float) |
| `identities/expected/`, `float/expected/` | reference outputs |
| `verify.sh`, `verify_runs.txt`, `verify_compare.py` | replay and semantic comparison (with a self-test of the comparison rules) |
| `README.md`, `REPORT.md`, `CLAIM_BINDING.md`, `ENVIRONMENT.md`, `PRIOR_ART_SEARCH.md`, `PRIOR_ART_QUERY_LOG.tsv` | documentation |
| `LICENSE-TEXT` (CC0-1.0), `LICENSE-CODE` (MIT), `licences/OFL-1.1.txt` (fonts) | licences |
| `REPLAY_RECEIPT.md` | the release replay of the frozen package and how the released files differ from the replayed ones |
| `RESEARCH_GATES.json` | dated literature searches (with the re-screen before release), sources read, limitations and the review record (machine-readable) |
| `requirements.txt` | pinned versions of python-flint, SymPy, mpmath, NumPy and SciPy |
| `CITATION.cff`, `.zenodo.json` | citation and archive metadata |
| `.github/workflows/verify.yml` | research CI: checks `SHA256SUMS` and runs `./verify.sh quick` on Linux |
| `SHA256SUMS` | checksums |

## Replay

```
PYTHON=/path/to/python ./verify.sh quick    # symcheck, constants, harris and two float_check runs
PYTHON=/path/to/python ./verify.sh full     # the same with all 20 float_check runs
```

Exit status 0 means every run matched its reference output (`OVERALL verify: PASS`).
