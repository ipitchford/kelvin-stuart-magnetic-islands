# Environment

## Reference software

| Component | Version |
|---|---|
| Python | CPython 3.13.5 |
| python-flint | 0.9.0, reporting FLINT 3.6.0 (Arb ball arithmetic is part of FLINT) |
| SymPy | 1.14.0, with mpmath 1.3.0 (pure-Python backend) (`identities/symcheck.py` only) |
| NumPy | 2.4.4 (floating-point illustrations only) |
| SciPy | 1.17.1 (`float/harris_check.py` only) |
| Shell | bash; `verify.sh` starts with `#!/bin/bash` and needs only bash 3.2 features (the reference shell is GNU bash 3.2.57) |
| TeX (paper only) | pdfTeX 1.40.29, TeX Live 2026 (amsart class) |

Which script uses which library:

- `identities/constants.py`: the Python standard library and `flint`.
- `identities/symcheck.py`: SymPy.
- `float/float_check.py`: NumPy; `float/harris_check.py`: NumPy and SciPy.
- `verify.sh` and `verify_compare.py`: bash and the Python standard library (`verify.sh` also imports
  `flint`, NumPy, SciPy, mpmath and SymPy once to record their versions).

A matching environment can be installed with

```
python -m pip install python-flint==0.9.0 sympy==1.14.0 mpmath==1.3.0 numpy==2.4.4 scipy==1.17.1
```

## Reference machine

Apple M2, macOS 27.3 (arm64), 16 GB of memory. All runs single-threaded (`OMP_NUM_THREADS=1`,
`OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1`, `VECLIB_MAXIMUM_THREADS=1`, `NUMEXPR_NUM_THREADS=1`,
`FLINT_NUM_THREADS=1`, set by `verify.sh`), at most two at a time.

## Other platforms

The certificate runs (`symcheck`, `constants`) make exact or ball-arithmetic decisions and should give
the same verdicts on any platform with the listed libraries; ball enclosures are compared by
intersection (with radii at most ten times the reference radii), and every other number in their
outputs must be identical. The floating-point illustrations print their rounding-level quantities only
as threshold outcomes (`True`), with margins of at least an order of magnitude on the reference
machine; their computed values (the decimals printed after `= `) are compared with a relative
tolerance of 1e−3, and their parameters and thresholds exactly.

## Reference timings

Final replay of the frozen bytes (24 December 2026, 14:15–14:17 UTC, from a byte-identical copy of the
package, single-threaded, two runs at a time, while other jobs kept the 1-minute load average near 7):

| Mode | Runs | Wall time | Result |
|---|---|---|---|
| `./verify.sh quick` | 5 | 42 s | `OVERALL verify: PASS (5 of 5 runs match)` |
| `./verify.sh full` | 23 | 72 s (72 s user and 10 s system CPU) | `OVERALL verify: PASS (23 of 23 runs match)` |

The longest run is `symcheck` (33 s under that load, about 21 s on an idle machine). Each
`float_check.py` run needs about 2.1 GB of resident memory (peak footprint 2.6 GB).

## Building the paper

```
cd paper
pdflatex -halt-on-error ks-mhd-islands.tex   # three passes
pdflatex -halt-on-error ks-mhd-islands.tex
pdflatex -halt-on-error ks-mhd-islands.tex
```

The bibliography is embedded in the source; no BibTeX run is needed.
