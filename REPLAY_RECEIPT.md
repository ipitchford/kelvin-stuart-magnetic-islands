# Release replay

The frozen candidate package (42 files plus its `SHA256SUMS`) was replayed once, from a fresh extraction of a ZIP of
those files, before the release was assembled. `verify.sh` copies the scripts to a new work folder and writes only
there; the work folder was outside the extraction, and the replay never ran in the repository tree.

The released files differ from the replayed bytes only as follows. In `README.md` the contents table and in
`AI_INDEX.md` the file table name the added records. Added: this receipt, `RESEARCH_GATES.json`, `requirements.txt`,
`CITATION.cff`, `.zenodo.json` and `.github/workflows/verify.yml`. At publication a short "Data and code availability"
paragraph giving the version, the DOI and the address of the GitHub repository was added before the references of
`paper/ks-mhd-islands.tex`, and `paper/ks-mhd-islands.pdf` was rebuilt from that source with `pdflatex -halt-on-error`
(13 pages, no warnings); `README.md` gained the DOI in its citation section, and `AI_INDEX.md`, `CLAIM_BINDING.md`,
`CITATION.cff` and `.zenodo.json` the DOI. `SHA256SUMS` was regenerated and lists every file except itself. No
program, run list or reference output changed: `identities/*.py`, `float/*.py`, `verify.sh`, `verify_runs.txt`,
`verify_compare.py`, `identities/expected/` and `float/expected/` are byte-identical to the replayed files.

- Replayed ZIP (43 files): SHA-256 `b93bfc2ddb66e6fd030a7d94c63643957aa005eac13d5428109fa83dc7b9c419`.
- Started 2026-12-24T14:43:47Z; ended 2026-12-24T14:44:46Z (UTC).
- Machine: Apple M2 8 cores, 16 GB, macOS 27.3; 1-minute load average 18.96 at the start (other jobs were running).
- Interpreter: `python --version` printed `Python 3.13.5` (CPython); python-flint 0.9.0 (FLINT 3.6.0), SymPy 1.14.0,
  mpmath 1.3.0, NumPy 2.4.4, SciPy 1.17.1.
- Threads: `verify.sh` sets the OpenMP, OpenBLAS, MKL, vecLib, NumExpr and FLINT thread counts to 1 and runs at most
  two scripts at a time, each as `python -I -O`.
- Command: `VERIFY_WORKDIR=<new folder outside the extraction> PYTHON=<that interpreter> ./verify.sh full`.

## Results

1. `SHA256SUMS` matched all 42 listed files before the run, and its own SHA-256 was that of the frozen candidate
   (`25084a3b4f82b00fe3f46a20d081e53a29b1ec65a2eb04b2631958c5cccffcfb`).
2. `./verify.sh full` exited 0 and printed `OVERALL verify: PASS (23 of 23 runs match)`. Its comparator self-test
   printed `OVERALL selftest: PASS (19 cases)` first. The 23 runs took 58 s by its own clock, and the whole command
   59.2 s of wall time. Each run exited 0 and its output matched the reference under the rules of `verify_compare.py`.
   A separate comparison found every output byte-identical to its reference (the outputs carry no timing lines), and
   standard error was empty for all 23 runs. The largest resident set of any run reported by `/usr/bin/time -l` was
   2.65 GB (a floating-point run).
3. None of the 5 Python files of the package contains an `assert` statement, so no check can be disabled by
   `python -O` (`verify.sh` also refuses any).
4. The run changed no file of the extraction and wrote none there: the hashes of all 43 extracted files were identical
   before and after it.

## Other runs

- Research CI on GitHub (`.github/workflows/verify.yml`: ubuntu-24.04, Python 3.13, the versions of `requirements.txt`
  installed from PyPI) checks `SHA256SUMS` and runs `./verify.sh quick` on an export of the committed tree at every
  push to main. Timings are not compared.
- Before the first push the three steps of the workflow ran in python:3.13-slim containers (CPython 3.13.18) on
  linux/arm64 and, emulated, on linux/amd64, on the committed tree before the DOI was inserted (the insertion changed
  no program, run list or reference output). On both, `sha256sum -c` reported 48 files OK, `./verify.sh quick` printed
  `OVERALL verify: PASS (5 of 5 runs match)`, and every output was byte-identical to its reference.
- `ENVIRONMENT.md` and `REPORT.md` give the reference versions and the producer's earlier timings.

This is a replay by the producer, not an independent reproduction.
