# Prior-art search: Kelvin–Stuart magnetic islands in planar ideal MHD (LLZ §7, Remark 7.1)

**Date:** 24 December 2026. All times are UTC, read from `date -u` while the work ran. Work began at 12:27:29; the last logged query ran at 12:48:33; this record was written from 12:50:42.
**Folder:** the working folder `prior-art/` of this project. Nothing outside that folder was written or changed. Of its files, only this record and the query log (`PRIOR_ART_QUERY_LOG.tsv`) are part of the package; the downloads, greps and tools listed in §14 are kept privately and are not redistributed.
**Full query log:** `QUERY_LOG.tsv` (in this package: `PRIOR_ART_QUERY_LOG.tsv`) has 110 rows plus a header. Each row gives the UTC time, source, exact query, count and outcome.

## 1. Target and questions

**Target (LLZ).** S. Liao, Z. Lin, H. Zhu, "On the stability and instability of Kelvin–Stuart cat's-eye flows", *Invent. Math.* 245(3) (2026) 1215–1376.
- doi 10.1007/s00222-026-01426-4. Crossref gives the issue date as 2026-05-14 and has no update or relation records (checked 12:34:46).
- arXiv 2304.00264v4; OpenAlex W4362598155.
- Line numbers below refer to the local text of arXiv v4 (read-only, sha256 prefix 3868a38ea6bf29a3).

**What LLZ states:**
- The equilibrium is ω = 0, φ_ε = ln[(cosh y + ε cos x)/√(1−ε²)].
- **Theorem 1.5** (l.329–332): "Let 0 ≤ ϵ < 1". Part (1) gives linear instability for double-periodic perturbations; part (2) gives spectral stability for co-periodic perturbations.
- **Proof of 1.5(1)** (l.6436–6503). The test function ψ̃_ε ∈ W̃_{ε,2} is 'odd' about x = π along each trajectory. It therefore lies in R(D_{ε,2}) by an argument similar to Lemma 3.10. The sign comes from (3.41).
- **Remark 7.1** (l.6505–6510):
  - linear instability under 2mπ-periodic perturbations for odd m > 1 is open;
  - the triple-periodic case is unresolved;
  - the Euler test function does not lie in R(D_{ε,3}).
- **History** (l.234–247):
  - Finn–Kaw predicted a threshold ε0, with stability for ε ∈ [0, ε0].
  - Pritchett–Wu obtained growth rates as ε → 0.
  - Bondeson confirmed instability for small ε.
  - Holm et al. and Tassi [67] proved co-periodic stability on truncated domains.

**Questions:**
- **C1.** Is there a resolution of Remark 7.1? This means instability, linear or nonlinear, of Kelvin–Stuart/Fadeev islands in ideal MHD under 2mπ-periodic perturbations (odd m, or all m ≥ 2) or under modulational (Bloch) perturbations.
- **C2.** Is there any comment, alternative proof or follow-up of Theorem 1.5(1)? Does any source say anything about its ε = 0 (Harris sheet) member?
- **C3.** Is there a citable rigorous or classical source for the ideal-MHD (spectral or energy) stability of the Harris sheet B = (tanh y, 0) in incompressible planar ideal MHD?
- **C4.** Is there prior art for the method? Three parts:
  - a Bloch-twisted translation mode used as an admissible test function in the closure of the range of −{φ, ·};
  - coalescence proofs by an energy or index method;
  - rigorous linear instability of islands or X-point equilibria in ideal MHD, 2015–2026.

## 2. Method and safeguards

- **Downloads.** Each download went into its own new folder under `dl/`. Scripts are in `tools/`: `q.py` (queries, downloads and logging), `tgrep.py`, `excerpt.py` and `scan_arxiv.py`. All Python that read downloads ran as `/opt/homebrew/bin/python3.14 -I`, with paths passed as arguments. Line numbers come from `split('\n')`. PDFs were converted with `pdftotext -enc UTF-8`.
- **Search terms for each citing work.** The mandated terms were: magnetic island, Remark 7.1, Theorem 1.5, coalescence, Harris, odd, triple, MHD, Liao. The spellings Kelvin-Stuart, Kelvin–Stuart and Kelvin Stuart were added. Outputs are in `grep-out/`.
- **API key.** The OpenAlex key was passed only as a request parameter and never printed or written. A scan of the whole folder for the key string, between 12:42:09 and 12:42:37, found no file containing it. A final scan is noted in §13.
- **Untrusted text.** Text in downloads was treated as data. Nothing was deleted. No one was contacted. Nothing was posted or published.
- **Threads and time.** One thread throughout. The time box was 13:40.

## 3. Positive controls

| Control | Time | Expected | Result |
|---|---|---|---|
| arXiv `all:"Kelvin-Stuart"` | 12:33:03 | includes 2304.00264 | **pass**: 3 records, including 2304.00264v4 |
| arXiv December listings without keywords: math.AP / math-ph / physics.plasm-ph | 12:33:58 / 12:34:01 / 12:34:05 | non-empty | **pass**: 1371 / 949 / 168 records (newest dated 23 Dec 2026) |
| Hexagon `q=Euler` | 12:29:09 | non-empty | **pass**: page.total 225, 20 returned |
| Semantic Scholar citations of LLZ (arXiv record) | 12:29:31 | non-empty | **pass**: 7 |
| Crossref record of LLZ | 12:34:46 | resolves | **pass** |
| GitHub `gh search repos "Kelvin-Stuart"` | 12:30:57 | reaches the index | **pass**: 2 repositories |
| OSTI title query for FKR 1963 | 12:45:25 | finds FKR | **pass**: OSTI 4719403 |
| OpenAlex | 12:29:07 | — | **no control possible**: HTTP 429 on the opening request (§8) |

## 4. Source 1: works citing LLZ

### 4.1 Citation lists

| Source | Time | Query | Count | Outcome |
|---|---|---|---|---|
| OpenAlex | 12:29:07 | `works?filter=cites:W4362598155` | — | HTTP 429 (daily budget); OpenAlex stopped for the rest of the run |
| OpenAlex, earlier run (a read-only response saved by the companion project at 08:08 today) | — | same filter | 12 | used as the citer list |
| Semantic Scholar paper_citations | 12:29:31 | arXiv:2304.00264 | 7 | all 7 among the union below |
| Semantic Scholar paper_citations | 12:29:44 | DOI:10.1007/s00222-026-01426-4 | 0 | no citations linked to the journal record |
| Semantic Scholar paper_batch_details | 12:29:44 | 4 ids | 4 | identified the MRI paper (2310.10075), Choi and Drivas–Ginsberg; LLZ citationCount 7 |

The union is **13 citing works**. Twelve were read in full text. The thirteenth is the biographical memoir by D. G. Crowdy, J. D. Gibbon, D. T. Papageorgiou and X. Wu, *John Trevor Stuart*, Biogr. Mem. Fellows R. Soc. (2026), doi 10.1098/rsbm.2025.0022. It was not read in full: the earlier run read its abstract, and the publisher's automated-access check blocked the PDF and was not bypassed.

### 4.2 Per-citer findings from the full text

Line numbers refer to `dl/<folder>/paper.txt`.

| Work | Download (bytes, sha256 prefix, text lines) | What it does with LLZ, especially §7 |
|---|---|---|
| **E. Tassi**, "Linear stability of equilibria with magnetic island chains according to a reduced four-field model and to Hall incompressible magnetohydrodynamics", *Phys. Plasmas* 32(9) 092115 (2025), doi 10.1063/5.0283962. Text is HAL hal-05294935. | `hal-tassi-pdf`: 649,900; 88abc22d65dc1d23; 2294 | **The only citer about MHD islands.** <br>• l.61–65: the equilibrium is A = −log(a cosh y + √(a²−1) cos x), a > 1, and a = 1 is the Harris sheet. <br>• l.87–88: cites LLZ [35] as a rigorous proof of coalescence instability in an unbounded domain. <br>• Its own results are energy–Casimir sufficient conditions for linear stability on a bounded domain D_n of width 2πn and height 2l (l.814), proved with the Poincaré inequality. Fewer and smaller islands favour stability (l.1126–1127, l.1655–1661). <br>• l.1662–1675: says that LLZ shows two-island equilibria are linearly unstable for any a > 1 on T × R. It credits Pellat [44] with the stabilising role of a finite domain. <br>• Nothing on odd periods, Remark 7.1 or a = 1 instability. A hit flagged at l.2162 by an earlier search belongs to reference [14] (Fitzpatrick–Porcelli 2004) and is unrelated to LLZ. |
| H. Choi, "Linear and nonlinear instability in two-dimensional inertial magnetohydrodynamics", arXiv 2609.14366 | `cite-choi-inertial-mhd`: 363,443; c11d48ab3ccbad0b; 2055 | l.62–66 describe LLZ's magnetic-island result as linear instability for perturbations with twice the equilibrium period, a rigorous linear form of coalescence instability. Its own subject is inertial MHD on T² with sinusoidal shear equilibria, where the negative index is computed from a Fourier symbol (l.116, l.1241–1245). Nothing on odd periods. |
| R. M. Chen, T. Dai, Z. Lin, D. Wang, "On the stability and instability of a family of β-plane steady flows", arXiv 2612.34232 (21 Dec 2026) | `cite-chen-dai-lin-wang`: 1,090,701; f417129de0aff599; 1522 | l.105–111 summarise LLZ's multi-periodic and modulational argument for **Euler**: separable Hamiltonian structure, nonnegativity on the odd-parity subspace, and an even–odd decomposition. It applies the same structure to β-plane flows. No MHD content. |
| T. D. Drivas, D. Ginsberg, "Islands in stable fluid equilibria", *Proc. AMS* (2024), arXiv 2305.11150 | `cite-drivas-ginsberg`: 722,695; 5145ed4c2bac3ed0; 538 | l.66–68 cite LLZ [10] and Holm et al. [8] for nonlinear stability of the Kelvin–Stuart vortex. Magnetic islands appear only as context. |
| Z. Lin, Y. Wang, W. Wu, "Dynamical magneto-rotational instability", arXiv 2310.10075v5 | `cite-lin-wang-wu-mri`: 603,136; f6acd0a5150ae804; 8278 | l.306–308 cite LLZ for Euler flows with hyperbolic stagnation points. The "triple" hit (l.1266) and a "Bloch" hit (l.8227, Knobloch) are unrelated. |
| R. Feola, L. Franzoi, R. Montalto, C. Peña, "Long-wave instability of periodic shear flows with constant magnetic field for the 2D resistive MHD equations", *Stud. Appl. Math.* (2026), doi 10.1111/sapm.70325, arXiv 2607.25836 | `cite-feola-franzoi-montalto-pena`: 493,139; 9d40249c4964bc4b; 5149 | l.186 lists LLZ [34] among instability results near 2D Euler steady states. Its own model is resistive MHD with a constant field. |
| G. Cao-Labora, M. Colombo, M. Dolce, P. Ventura, "Instability of two-dimensional Taylor–Green vortices", arXiv 2601.23040 | `cite-cao-labora-colombo-dolce-ventura`: 778,125; 3477a3cb26f55d16; 2566 | l.48 and ref. [53] (l.2502) cite LLZ for Euler. The "Theorem 1.5" hits are its own theorem. |
| M. Colombo, M. Dolce, R. Montalto, P. Ventura, "Long-wave instability of periodic shear flows for the 2D Navier–Stokes equations", arXiv 2509.18070 | `cite-colombo-dolce-montalto-ventura`: 700,139; db5d2b5d37473cd7; 3897 | l.189 cites LLZ [40] for cat's-eye-type flows (Euler). |
| Z. Li, P. Song, T. Zhou, "On the stability of Lamb–Chaplygin dipole for the 2D Euler equation", arXiv 2605.01491 | `cite-li-song-zhou`: 980,490; d3d64cb2e28097c8; 3082 | l.298, l.317, l.485 cite LLZ for Kelvin–Stuart vortices (Euler). |
| G. Wang, "Stability of a class of exact solutions of the incompressible Euler equation in a disk", *J. Funct. Anal.* (2025), arXiv 2408.15598 | `cite-wang-disk`: 224,435; dbf56fce3a4168b8; 1561 | Reference list only (l.1531). |
| S. Ren, Z. Zhang, "Linear inviscid damping in the presence of an embedding eigenvalue", *Comm. Math. Phys.* (2025), arXiv 2402.18229 | `cite-ren-zhang`: 720,469; 5be21c6709b9e1cf; 7709 | Reference [14] (l.7660). Its "Theorem 1.5" hits (l.2410, l.2633) refer to another paper's theorem on the Euler tanh shear flow. |
| Á. Castro, D. Lear, "Time periodic solutions for the 2D Euler equation near Taylor–Couette flow", *Calc. Var.* (2024), arXiv 2311.06885 | `cite-castro-lear`: 755,675; f24488fa29f52b46; 10058 | Its "Remark 7.1" (l.6389) is its own remark. LLZ is ref. [70] (l.10020). |

Also downloaded but **not a citer**: L. Pizzocchero, E. Tassi, "A global stability result for incompressible magnetohydrodynamics", arXiv 2602.06933 (`cite-pizzocchero-tassi`: 397,665; 2b79d83c39a3044d; 1641). It treats viscous–resistive global stability and does not cite LLZ.

### 4.3 Hit counts for the search terms

| Work | magnetic island | Remark 7.1 | Theorem 1.5 | coalescence | Harris | odd | triple | MHD | Liao |
|---|---|---|---|---|---|---|---|---|---|
| Tassi (2025) | 30 | 0 | 0 | 14 | 2 | 0 | 0 | 41 | 1 |
| Choi | 2 | 0 | 0 | 1 | 0 | 5 | 0 | 4 | 2 |
| Chen–Dai–Lin–Wang | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 2 |
| Drivas–Ginsberg | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| Lin–Wang–Wu | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 84 | 1 |
| Feola et al. | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 1 |
| Cao-Labora et al. | 0 | 0 | 26 | 0 | 0 | 78 | 0 | 0 | 0 (small-caps "L IAO", l.2502) |
| Colombo et al. | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Li–Song–Zhou | 0 | 0 | 0 | 0 | 0 | 26 | 0 | 0 | 1 |
| Wang | 0 | 0 | 11 | 0 | 0 | 0 | 0 | 0 | 1 |
| Ren–Zhang | 0 | 0 | 2 | 0 | 0 | 10 | 0 | 0 | 1 |
| Castro–Lear | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

In every case the hits for "odd", "Theorem 1.5" and "Remark 7.1" concern each paper's own symmetry classes, theorems or remarks (checked line by line in `grep-out/`). None concerns LLZ §7.

## 5. Source 2: arXiv API

The API is `https://export.arxiv.org/api/query`, with redirects followed and requests at least 3.1 s apart. Raw responses are in `dl/arxiv-q01-tassi`, `dl/arxiv-q02…q34` and `dl/arxiv-ids-01`. Screening notes are in `grep-out/arxiv-run.txt` and `arxiv-run2.txt`. Titles were screened and abstracts were term-flagged by `tools/scan_arxiv.py`.

| Time | Query | Total | Outcome |
|---|---|---|---|
| 12:29:48 | `au:Tassi AND submittedDate:[202301010000 TO 202612242359]` | 26 | Tassi's recent work, including Pizzocchero–Tassi 2602.06933 (viscous–resistive; not a citer) |
| 12:33:03 | `all:"Kelvin-Stuart"` | 3 | control: LLZ, Sharma–McKeon 1301.7580, Dauxois–Fauve–Tuckerman patt-sol/9510003 |
| 12:33:06 | `ti:"Kelvin-Stuart"` | 1 | LLZ |
| 12:33:10 | `abs:"magnetic island" AND (abs:instability OR abs:coalescence)` | 113 | newest 60 screened: physics and numerics; none rigorous on odd periods |
| 12:33:13 | `abs:"magnetic islands" AND (abs:instability OR abs:coalescence)` | 113 | same set |
| 12:33:17 | `abs:"Stuart vortices" AND (abs:MHD OR abs:magnetohydrodynamic OR abs:magnetic)` | 1 | LLZ |
| 12:33:21 | `abs:"coalescence instability"` | 13 | LLZ is the only math.AP item; the others are solar, partially ionised or simulation studies (e.g. 2102.01630, 2102.01312, 2205.11091) |
| 12:33:24 | `abs:"Harris sheet" AND (abs:ideal OR abs:stability)` | 5 | physics: gyrofluid reconnection (2603.06234), plasmoid statistics (2309.03267), Vlasov–Maxwell equilibria (1710.01348, 0911.0081), and Throumoulopoulos–Tasso–Poulipoulis 0901.2522 |
| 12:33:28 | `abs:"Harris current sheet" AND (abs:ideal OR abs:stability)` | 10 | tearing and reconnection physics, including Pucci et al. 1801.08412 ("ideal" tearing) and Pratschke 2410.23309 |
| 12:33:31 | `abs:"current sheet" AND abs:"ideal MHD" AND abs:stability` | 2 | 1711.09042, 1608.04939 (physics) |
| 12:33:35 | `abs:"cat\x27s eye" AND abs:magnetic` | 0 | **void**: the apostrophe was sent as the literal text `\x27` (see `dl/arxiv-q11/request.txt`) |
| 12:33:38 | `abs:"cat\x27s-eye" AND abs:magnetic` | 0 | **void**, for the same reason |
| 12:33:42 | `abs:"cats eye" AND abs:magnetic` | 8 | replaces the two void queries: LLZ, Granier–Tassi 2004.03243, Throumoulopoulos et al. 0901.2522 and 0909.1745, MHD Kelvin–Helmholtz studies, plus jet (2501.04090) and reconnection-layer (2209.04492) simulations |
| 12:33:45 | `cat:math.AP AND submittedDate:[202612010000 TO 202612242359] AND (all:MHD OR all:magnetohydrodynamic OR all:magnetohydrodynamics OR all:"magnetic island" OR all:"magnetic islands" OR all:"current sheet" OR all:Harris OR all:"Kelvin-Stuart" OR all:coalescence OR all:reconnection)` | 20 | December math.AP: Couette-type MHD stability (2612.28194, 2612.25969, 2612.27799), Masmoudi–Zhao 2612.10426, free-boundary and well-posedness papers. Nothing on islands, Harris or coalescence instability |
| 12:33:50 | same keywords, `cat:math-ph` | 11 | coalescing particles and point interactions; nothing relevant |
| 12:33:54 | same keywords, `cat:physics.plasm-ph` | 26 | tokamak, turbulence and current-sheet modelling; nothing on island coalescence or odd periods |
| 12:33:58 / 12:34:01 / 12:34:05 | December listings without keywords (math.AP / math-ph / physics.plasm-ph) | 1371 / 949 / 168 | controls |
| 12:34:09 | `abs:tearing AND (cat:math.AP OR cat:math-ph OR cat:math.DS)` | 25 | relevant: Choi 2609.14366; Yoshida–Morrison 1303.0887 (read in full, §10) |
| 12:34:12 | `abs:"magnetic island" AND (cat:math.AP OR cat:math-ph OR cat:math.DS)` | 9 | LLZ; Zhai–Zhang–Zhao 1809.08544 (read in full, §11); the rest are physics or toroidal-geometry items |
| 12:34:16 | `au:"Lin, Zhiwu" AND (abs:MHD OR abs:magnetohydrodynamic OR abs:magnetic OR abs:plasma)` | 7 | 2608.05994 (steady MHD in a disk), 2310.10075 (MRI), LLZ, 2107.12441 and physics/0702023 (Vlasov–Maxwell), 2005.00973 (Lin–Zeng separable Hamiltonian PDEs), 1605.01463 (BGK). No other ideal-MHD island result |
| 12:34:19 | `abs:"index theorem" AND (abs:MHD OR abs:magnetohydrodynamic OR abs:"magnetic field")` | 27 | topology and index theory; unrelated |
| 12:34:23 | `all:Fadeev AND all:magnetic AND all:equilibrium` | 1 | Mahapatra et al. 2102.01312: viscoresistive reduced-MHD simulations of coalescence of the Fadeev equilibrium with in-plane shear flow (abstract read). Numerical, pairwise coalescence; nothing on odd periods |
| 12:34:27 | `abs:"X-point" AND abs:"ideal MHD" AND abs:instability` | 0 | — |
| 12:34:30 | `abs:"modulational instability" AND (abs:MHD OR abs:magnetohydrodynamic)` | 5 | wave and plasma physics; none on islands |
| 12:36:10 | `id_list` with 8 ids | 8 | abstracts read; see below |
| 12:36:33 | `(au:"Zhu, Hao" OR au:"Liao, Shasha") AND (abs:MHD OR abs:magnetohydrodynamic OR abs:magnetic OR abs:plasma)` | 7 | only LLZ is relevant |
| 12:36:37 | `abs:"sheared magnetic field" AND (cat:math.AP OR cat:math-ph)` | 2 | 2612.10426 (Masmoudi–Zhao); 2606.29160 (viscous, non-resistive) |
| 12:36:40 | `abs:"magnetic shear" AND (cat:math.AP OR cat:math-ph) AND (abs:stability OR abs:instability)` | 4 | none on the Harris sheet in ideal MHD |
| 12:36:44 | `abs:"current sheet" AND (cat:math.AP OR cat:math-ph)` | 9 | MHD equilibria (2108.05977, 2104.08149), plasmoid-instability theory (1608.04692), and solar and heliospheric modelling; none on Harris-sheet ideal stability |
| 12:36:47 | `abs:magnetostatic AND abs:instability AND (cat:math.AP OR cat:math-ph)` | 2 | LLZ, and an unrelated magnetoelastic paper (2505.10660) |
| 12:36:51 | `abs:"Grad-Shafranov" AND (abs:instability OR abs:stability) AND (cat:math.AP OR cat:math-ph)` | 1 | 1410.1793, energy–Casimir stability of hybrid Vlasov–MHD models; not islands |
| 12:36:54 | `abs:"island coalescence" OR ti:"island coalescence"` | 37 | plasma numerics and physics (e.g. 2212.07980, 2207.14365, 2102.01312, 1511.00741), plus unrelated thin-film growth items |
| 12:36:58 | `abs:"ideal MHD" AND abs:"linear instability" AND (cat:math.AP OR cat:math-ph)` | 0 | — |
| 12:48:33 | PDF of 1303.0887 | — | downloaded for §10 |

**Abstracts read through `id_list`** (12:36:10):

| arXiv | Title | Authors | Published as |
|---|---|---|---|
| 0901.2522 | Magnetohydrodynamic "cat eyes" and stabilizing effects of plasma flow | Throumoulopoulos, Tasso, Poulipoulis | *J. Phys. A* 42 (2009) 335501, doi 10.1088/1751-8113/42/33/335501 |
| 2004.03243 | Linear stability of magnetic vortex chains in a plasma in the presence of equilibrium electron temperature anisotropy | Granier, Tassi | doi 10.1088/1751-8121/aba466 |
| 1809.08544 | Long time behavior of Alfvén waves in a flowing plasma: generation of the magnetic island | Zhai, Zhang, Zhao | *ARMA* 242(3) (2021) 1317–1394, doi 10.1007/s00205-021-01706-8 |
| 1503.04793 | Spontaneous decay of periodic magnetostatic equilibria | East, Zrake, Yuan, Blandford | *PRL* 115, 095002 (2015), doi 10.1103/PhysRevLett.115.095002 |
| 2201.01135 | On the Sweet–Parker model … (incompressible visco-resistive reconnection) | Baty | — |
| 1801.08412 | Onset of fast "ideal" tearing in thin current sheets | Pucci, Velli, Tenerani, Del Sarto | doi 10.1063/1.5022988 |
| 2612.10426 | Enhanced dissipation of the sheared magnetic field for the two-dimensional MHD equations | Masmoudi, Zhao | — |
| 2608.05994 | Prandtl–Batchelor and flux-expulsion selection for steady MHD flows in a disk | Gao, Lin, Zhao | — |

## 6. Source 3: Hexagon (`https://hexagonmath.org/api/v1/works?q=…`)

| Time | Query | Total | Outcome |
|---|---|---|---|
| 12:29:09 | Euler (control) | 225 | 20 returned |
| 12:30:28 | magnetic island | 0 | — |
| 12:30:29 | coalescence | 4 | random walks, Collatz and Smale items; unrelated |
| 12:30:31 | Harris sheet | 0 | — |
| 12:30:32 | Kelvin-Stuart | 0 | — |
| 12:30:33 | MHD | 3 | 2612.06942 and 2612.06443 (free-boundary ideal MHD); 2612.05902 (viscous non-resistive MHD); unrelated |
| 12:30:35 | magnetohydrodynamic | 2 | 2612.06942, 2612.06443; unrelated |
| 12:30:36 | current sheet | 0 | — |
| 12:30:38 | tearing | 1 | 2610.00682 (arithmetic); unrelated |
| 12:30:39 | reconnection | 1 | 2612.03812 (graph colouring); unrelated |
| 12:30:41 | cat's eye | 0 | — |

## 7. Source 4: GitHub (`gh search`)

| Time | Query | Repos | Code | Outcome |
|---|---|---|---|---|
| 12:30:57 / 12:31:00 | "Kelvin-Stuart" | 2 | 5 | One repository is this programme's own Kelvin–Stuart vortex-row repository; the other is an unrelated data repository. The code hits are data dumps and dictionaries. |
| 12:31:03 / 12:31:05 | "magnetic island coalescence" | 0 | 30 | Particle-in-cell initialisers, paper-text dumps and simulation instructions. Two AI-generated question pages (OpenRSI "Physics Commons" PC-006653 and PC-001308, read as data at 12:39:13–14) are reconnection questions, not results. |
| 12:31:08 / 12:31:11 | "Kelvin Stuart MHD" | 0 | 0 | — |
| 12:31:13 / 12:31:16 | "Harris sheet stability" | 0 | 0 | — |

## 8. Source 5: OpenAlex

| Time | Request | Outcome |
|---|---|---|
| 12:29:07 | `works?filter=cites:W4362598155` with api_key | HTTP 429. The reply reported an exhausted daily budget, resetting at 22:11 UTC. Per the brief, OpenAlex was stopped entirely; the stop marker is `tools/OPENALEX_STOP`. |

The OpenAlex topic searches were **not run**: "magnetic island" coalescence instability (2020–2026), "Harris sheet" ideal stability, and "tearing mode" rigorous. Partial substitutes were the Semantic Scholar relevance search (§10), Crossref bibliographic queries, and the arXiv queries above.

## 9. Source 6: WebSearch (6 of 6 used)

| Time | Query | Results | Outcome |
|---|---|---|---|
| 12:33:09 | "Kelvin-Stuart" magnetic islands linear instability odd period triple-periodic Remark 7.1 Liao Lin Zhu | 10 | LLZ, a university news item, unrelated island physics; nothing resolving Remark 7.1 |
| 12:33:09 | Kelvin-Stuart magnetic islands instability 2026 ideal MHD multi-periodic perturbations | 10 | LLZ; Choi 2609.14366; Finn–Kaw OSTI 7240003 and 7364034; helical-island physics; nothing on odd periods |
| 12:33:09 | rigorous proof ideal MHD stability Harris current sheet incompressible planar tanh magnetic field | 10 | current-sheet and tearing physics; current–vortex sheet stability papers (1510.02228, 2410.20782); no rigorous ideal-stability proof for the Harris sheet |
| 12:33:55 | rigorous mathematical proof tearing mode instability resistive MHD shear magnetic field Harris sheet arXiv math.AP | 10 | physics tearing papers (2402.12005, 2410.23309, 2503.20740, 1809.06154, 2602.17400); no theorem–proof paper |
| 12:33:55 | "coalescence instability" magnetic islands rigorous proof energy principle index theorem Lin Zeng ideal MHD | 10 | Finn–Kaw, OSTI 7364034, LLZ, East et al. 1503.04793, Baty 2201.01135; no resolution of Remark 7.1 |
| 12:41:42 | coalescence instability three magnetic islands triple period chain odd number of islands linear ideal MHD subharmonic | 10 | Finn–Kaw (OSTI records and the UNT PDF of the 1976 report), OSTI 5723863, and LLZ, whose Remark 7.1 is reported as open; nothing on three-island or odd-period linear instability |

## 10. Additional lookups

| Time | Source | Query | Count | Outcome |
|---|---|---|---|---|
| 12:31:19 | HAL API | `title_t:("magnetic island chains")` | 1 | located hal-05294935 (Tassi 2025) |
| 12:31:31 | HAL download | hal-05294935/document | 649,900 B | one attempt, which succeeded; the earlier session had two timeouts |
| 12:34:31–12:34:46 | Crossref works/DOI | 11 DOIs | 11 | bibliographic checks (§11). Two DOIs supplied from memory resolved to other papers: 10.1063/1.864249 is Gladd 1983 and 10.1088/0029-5515/5/3/007 is Mikhailovskaya–Mikhailovsky 1965. The intended records were then found by bibliographic search (next row). |
| 12:37:59–12:39:08 | Crossref query.bibliographic | Bondeson 1983 (×2), Fadeev et al. 1965, Zhai–Zhang–Zhao, Stern 1963, Hirota–Tatsuno–Yoshida | 2–3 each | exact records in §11 |
| 12:39:50 (logged) | Semantic Scholar paper_citations | DOI:10.1063/1.861709 (Finn–Kaw 1977), limit 200 | about 170 | Titles screened, 1977–2026. Recent items are physics or numerics (e.g. 2610.22510, 2609.07104, 2602.18706, gyrokinetic islands 10.1063/5.0314332), plus the LLZ journal record and Tassi 2025. None treats odd-period island instability rigorously. |
| 12:39:50–12:39:54 | Crossref works/DOI | four flagged Finn–Kaw citers | 4 | Longcope–Strauss, *Phys. Fluids B* 5(8) (1993) 2858–2869, doi 10.1063/1.860673: ideal linear instability of a class of 2D force-free equilibria, similar to coalescence. <br>Lee–Chu–Liu–Drake, *Phys. Fluids* 28(6) (1985) 1585–1588, doi 10.1063/1.864948: half-coalescence of the q = 1 island, cylindrical. <br>Parker–Dewar–Johnson, *Phys. Fluids B* 2(3) (1990) 508–515, doi 10.1063/1.859340: viscoresistive bifurcations, including a static state with alternating large and small islands. <br>Yu–Murtaza, *Phys. Lett. A* 111(3) (1985) 129–132, doi 10.1016/0375-9601(85)90439-6: no abstract. |
| 12:41:42 | Semantic Scholar paper_relevance_search | magnetic islands linear instability odd periodic perturbations Kelvin-Stuart ideal MHD | 4 | LLZ (two records) and two MHD Kelvin–Helmholtz simulation papers |
| 12:41:42 | Semantic Scholar paper_relevance_search | Harris current sheet ideal MHD stability energy principle | — | HTTP 429 (unauthenticated); not retried |
| 12:41:42 | Semantic Scholar paper_relevance_search | rigorous proof tearing mode instability magnetohydrodynamics shear magnetic field | — | HTTP 429; not retried |
| 12:41:59 | UNT digital library | Finn–Kaw PPPL report (March 1976), OSTI 7364034 | 1,286,455 B (sha256 45354c545985a9e5) | OCR text read in full (2317 lines); see §11 |
| 12:45:25 | OSTI API | `title:"Finite-resistivity instabilities of a sheet pinch"` | 3 | FKR record (OSTI 4719403, no full-text link), Wei 1968, Kulsrud MATT-258 |
| 12:45:28 | OSTI API | `title:"coalescence instability" AND author:Bondeson` | 0 | — |
| 12:48:33 | arXiv PDF | 1303.0887 (Yoshida–Morrison) | 224,152 B (sha256 99f066cb863512e7) | read in full (984 lines); see §11 |

## 11. Harris-sheet and classical references (C3 and context)

"Read" records how much of each source was seen in this run. "Rigour" separates theorem–proof mathematics from physics derivations.

| Reference (exact data) | What it gives | Rigour | Read |
|---|---|---|---|
| E. G. Harris, "On a plasma sheath separating regions of oppositely directed magnetic field", *Il Nuovo Cimento* 23(1) (1962) 115–121, doi 10.1007/BF02733547 | the equilibrium (Vlasov–Maxwell sheath); not a stability result | — | metadata |
| H. P. Furth, J. Killeen, M. N. Rosenbluth, "Finite-resistivity instabilities of a sheet pinch", *Phys. Fluids* 6(4) (1963) 459–484, doi 10.1063/1.1706761 | Resistive tearing, rippling and gravitational modes of a plane current layer. Growth rates are set by τ_R and τ_H; tearing scales as τ_R^{−3/5} τ_H^{−2/5}. The abstract has no explicit sentence on ideal stability. | physics (asymptotics) | abstract (Crossref) |
| W. A. Newcomb, "Hydromagnetic stability of a diffuse linear pinch", *Ann. Phys.* 10(2) (1960) 232–267, doi 10.1016/0003-4916(60)90023-3 | ideal energy-principle criterion for a cylindrical pinch; the planar sheet is not its subject | physics / variational | metadata |
| M. E. Stern, "Joint instability of hydromagnetic fields which are separately stable", *Phys. Fluids* 6(5) (1963) 636–642, doi 10.1063/1.1706793 | Parallel fields can destabilise Couette flow. Zhai–Zhang–Zhao cite Stern stability \|u\| ≤ \|b\| (l.170, l.2780). Whether it covers the static unbounded tanh field was not checked. | physics | abstract |
| J. M. Finn, P. K. Kaw, "Coalescence instability of magnetic islands", *Phys. Fluids* 20(1) (1977) 72–78, doi 10.1063/1.861709. Report version: PPPL, March 1976, OSTI 7364034. | Ideal incompressible MHD energy principle with trial functions, in slab and helical geometry. <br>• Perturbations make two neighbouring islands approach (report l.981–982). <br>• Instability is found only above a threshold ε_c, which is conjectured (l.1818–1836). <br>• A qualitative argument says the stabilising term dominates as ε → 0 (l.1840–1860). <br>• Conclusions at l.2053–2057. <br>• The OCR text contains no statement about odd numbers of islands. | physics | report in full (OCR); journal abstract |
| P. L. Pritchett, C. C. Wu, "Coalescence of magnetic islands", *Phys. Fluids* 22(11) (1979) 2140–2146, doi 10.1063/1.862507 | ideal-limit coalescence confirmed numerically; no threshold in island width | numerics | abstract |
| A. Bondeson, "Linear analysis of the coalescence instability", *Phys. Fluids* 26(5) (1983) 1275–1278, doi 10.1063/1.864287 | pairwise-coalescing islands, incompressible ideal MHD, energy principle; growth rate ∝ w^{3/2} for small island width w | physics | abstract |
| A. Bondeson, "Three-dimensional instability of magnetic islands", *PRL* 51(18) (1983) 1668–1671, doi 10.1103/PhysRevLett.51.1668 | — | physics | metadata |
| D. Biskamp, H. Welter, "Coalescence of magnetic islands", *PRL* 44(16) (1980) 1069–1072, doi 10.1103/PhysRevLett.44.1069 | — | numerics | metadata |
| V. M. Fadeev, I. F. Kvabtskhava (Crossref spelling; "Kvartskhava" in companion papers), N. N. Komarov, "Self-focusing of local plasma currents", *Nucl. Fusion* 5(3) (1965) 202–209, doi 10.1088/0029-5515/5/3/003 | equilibrium source | — | metadata |
| R. Pellat, "Coalescence of magnetic islands", IAEA Spring College on Fusion Energy (Trieste, 1981), p. 387 (1982). Known only as cited by Tassi, ref. [44] (l.2252). | Per Tassi l.1672–1675: a finite domain, with flux perturbations vanishing on its boundary, is stabilising. | unknown | not located |
| C. Zhai, Z. Zhang, W. Zhao, *ARMA* 242(3) (2021) 1317–1394, doi 10.1007/s00205-021-01706-8, arXiv 1809.08544 | Linearised **ideal** MHD around (u(y), 0), (b(y), 0) in the channel T × [−1, 1] with impermeable walls (l.16, l.28, l.58). <br>• Hypotheses (l.169–172): (R) u, b ∈ C⁵; (I) b(0) = u(0) = 0; (M) b′ − \|u′\| ≥ c₀ > 0. <br>• Theorem 1.1 (l.176–200) gives the t → ∞ limit of each Fourier mode α ≠ 0. <br>• Item 1 (l.178–185) says the magnetic-potential coefficient on y = 0 is constant in time. <br>• No mention of tanh or the Harris sheet. <br>• **This search's check of the hypotheses only:** u ≡ 0, b = tanh y on [−1, 1] meets (R), (I) and (M) with c₀ = sech²1. The wavenumbers covered by "x ∈ T" and the proofs were not checked. | **rigorous** (channel) | full text (hypotheses and statement) |
| S. Ren, D. Wei, Z. Zhang, *SIAM J. Math. Anal.* 53(5) (2021) 5548–5579, doi 10.1137/20M1347061 | spectral stability of the linearised MHD equations (in the Hirota–Tatsuno–Yoshida setting) around linear profiles (k_f y, 0), (k_m y, 0), with island destruction when 0 < \|k_m\| < \|k_f\| | **rigorous** (linear profiles) | abstract |
| M. Hirota, T. Tatsuno, Z. Yoshida, *Phys. Plasmas* 12(1) 012107 (2005), doi 10.1063/1.1834591 | Alfvén continua with flow (the conjecture settled by Ren–Wei–Zhang) | physics | abstract |
| Z. Yoshida, P. J. Morrison, "Unfreezing Casimir invariants: singular perturbations giving rise to forbidden instabilities", arXiv 1303.0887 (journal data not verified) | <br>• l.57–64: tearing changes field-line topology and is forbidden in ideal dynamics, citing FKR. <br>• l.700–716: in linearised incompressible ideal MHD with a resonant surface, a "helical-flux Casimir" ⟨B̃, b⟩ is invariant. <br>• No "Harris" or "tanh" in the text. | mathematical physics (Hamiltonian) | full text |
| W. E. East, J. Zrake, Y. Yuan, R. D. Blandford, "Spontaneous decay of periodic magnetostatic equilibria", *PRL* 115, 095002 (2015), doi 10.1103/PhysRevLett.115.095002 | periodic force-free equilibria decay through ideal merging modes, shown numerically and by energy arguments (abstract) | physics / numerics | abstract |
| N. Masmoudi, W. Zhao, arXiv 2612.10426 (Dec 2026) | viscous–resistive MHD near a sheared magnetic field | rigorous, dissipative | abstract |

## 12. Findings on C1–C4 (status at 12:50 UTC, 24 December 2026)

**C1. Remark 7.1: no resolution located.**
- No work located treats Kelvin–Stuart (Fadeev) magnetic islands in ideal MHD under 2mπ-periodic perturbations with odd m > 1, or under modulational (Bloch) perturbations. This holds for rigorous and non-rigorous work alike.
- None of the 12 citing works read in full mentions LLZ's Remark 7.1, odd periods or triple periods in an MHD setting.
- The classical coalescence literature treats coalescence of neighbouring pairs (double period): Finn–Kaw, Pritchett–Wu, Biskamp–Welter and Bondeson.
- The nearest adjacent items are:
  - East et al. (2015): ideal merging of periodic force-free equilibria;
  - Longcope–Strauss (1993): ideal linear instability of a class of 2D force-free equilibria similar to coalescence;
  - Parker–Dewar–Johnson (1990): viscoresistive states with alternating large and small islands.
- The December 2026 listings (math.AP, math-ph, physics.plasm-ph) and Hexagon add nothing.
- In the sources searched, Remark 7.1 is still open.

**C2. Theorem 1.5(1): no comment, alternative proof or follow-up located; no source discusses ε = 0.**
- Crossref shows no update or relation records for the journal version.
- Two citers restate the result:
  - Choi (2609.14366, l.62–66): instability for perturbations of twice the period.
  - Tassi (2025, l.87–88, l.1669–1672): two-island equilibria on T × R are linearly unstable "for any a > 1". In Tassi's parametrisation (l.61–65), a > 1 is the island range and a = 1 is the Harris sheet. With a = 1/√(1−ε²), the restatement therefore covers 0 < ε < 1.
- No citer discusses ε = 0. LLZ's statement includes ε = 0 (l.329).
- Sources bearing on ε = 0:
  - **Island chains with ε > 0.** The classical coalescence results all concern island chains with ε > 0: Finn–Kaw's heuristic that stabilisation dominates as ε → 0 (report l.1840–1860), Pritchett–Wu's small-ε growth rates (as summarised by LLZ l.239–241), and Bondeson's growth rate ∝ w^{3/2} as w → 0. None of them states an ideal instability of the Harris sheet itself.
  - **Tearing literature.** It treats sheet-pinch instability as a finite-resistivity effect (FKR abstract). Yoshida–Morrison (l.57–64) describe tearing as forbidden in ideal dynamics.
  - **Null-line flux.** For a sheared field with b(0) = 0, Zhai–Zhang–Zhao Theorem 1.1, item 1 (rigorous, channel) says the linearised ideal dynamics keep the magnetic-potential coefficient on y = 0 constant in time. Yoshida–Morrison (l.700–716) describe the corresponding quantity as a Casimir invariant.
- At ε = 0, D_{0,2} = −{φ₀, ·} is transport along B = (tanh y, 0), which vanishes on y = 0. This search does not settle whether LLZ's admissible class (the closure of R(D_{0,2}) in their energy space) carries a constraint on y = 0. That question is left to the analysis.

**C3. No rigorous ideal-stability theorem for the Harris sheet on R² or T × R was located.**
- The closest rigorous result is Zhai–Zhang–Zhao (ARMA 2021). It treats a channel with walls, and its hypotheses are met by u ≡ 0, b = tanh y on [−1, 1]. Only the hypotheses were checked by this search, not the wavenumber range or the proofs.
- Ren–Wei–Zhang (SIMA 2021) is rigorous but treats linear profiles only. Masmoudi–Zhao (arXiv 2612.10426) is dissipative.
- Classical sources, none rigorous for this question:
  - FKR 1963: resistive instabilities of the sheet pinch;
  - Newcomb 1960: ideal energy principle, cylindrical;
  - Stern 1963: the |u| ≤ |b| criterion;
  - Harris 1962: the equilibrium;
  - Yoshida–Morrison: a Hamiltonian account of why ideal dynamics block tearing.
- Textbooks were not consulted; Tassi cites Biskamp, *Magnetic Reconnection in Plasmas* (CUP 2000) as ref. [6].

**C4. Method prior art.**
- **(a) Bloch-twisted translation mode** used as an admissible test function in the closure of R(−{φ, ·}): no prior use was located. LLZ §7 uses a test function inherited from the Euler case, odd about x = π along field lines, and Remark 7.1 records that it fails for m = 3. Chen–Dai–Lin–Wang (l.105–111) describe LLZ's Euler multi-periodic and modulational argument and reuse it for β-plane flows (not MHD).
- **(b) Index or energy proofs of coalescence.** The only rigorous coalescence proof located is LLZ §7, which uses the Lin–Zeng separable-Hamiltonian index framework (Lin–Zeng, arXiv 2005.00973, surfaced by the author query). Related index computations in MHD:
  - Choi 2609.14366: negative index for inertial MHD on T² (l.116, l.1241–1245);
  - Lin–Wang–Wu 2310.10075: Hamiltonian methods for the MRI.
  Energy-principle coalescence arguments in physics: Finn–Kaw 1977 and Bondeson 1983.
- **(c) Rigorous linear instability of islands or X-point equilibria in ideal MHD, 2015–2026:** none besides LLZ §7 was located. The arXiv query `"X-point" AND "ideal MHD" AND instability` returned 0 records; Hexagon had nothing.

## 13. Limits

- **OpenAlex** was unavailable (HTTP 429 at 12:29:07). The citer list rests on the OpenAlex response of 08:08 today and on Semantic Scholar (12:29:31). The OpenAlex topic searches were not run.
- **Semantic Scholar** relevance search was rate-limited for 2 of 3 queries. The WebSearch cap of 6 was reached.
- **Read by abstract or metadata only:** FKR, Newcomb, Stern, Harris, Pritchett–Wu, both Bondeson papers, Biskamp–Welter, Fadeev et al., Hirota et al., Ren–Wei–Zhang, Throumoulopoulos et al., Granier–Tassi, East et al., Longcope–Strauss, Lee et al., Parker et al., and the 1977 journal version of Finn–Kaw.
- **Not located or not read:** Pellat 1982 was not located. The John Trevor Stuart memoir was not read in full.
- **Finn–Kaw report** text is OCR with gaps, so word searches may miss damaged passages.
- **arXiv keyword queries** search titles and abstracts, not full text. A paper that settles Remark 7.1 without these words in its abstract would be found only through the citation route (§4), which is complete up to the OpenAlex list of 08:08 and Semantic Scholar's list of 12:29.
- **Listings** run to 23 December 2026, the newest entry returned.
- **Final key scan** of the folder for the OpenAlex key string, at 12:54:16 after this record was written: 0 files contain it. The same check found none of the excluded words and no owner details in this record.

## 14. Files

- `QUERY_LOG.tsv`: every query, with time, source, exact query, count and outcome.
- `tools/`: `q.py`, `tgrep.py`, `excerpt.py`, `scan_arxiv.py`, and `OPENALEX_STOP` (the 429 marker).
- `grep-out/`:
  - one term-grep per citing work: `cite-*.txt` and `hal-tassi-pdf.txt`;
  - `arxiv-run.txt` and `arxiv-run2.txt` (screening);
  - `crossref-run.txt`.
- `dl/` (one folder per download):
  - `cite-*`, `hal-tassi-search`, `hal-tassi-pdf`;
  - `arxiv-q01-tassi`, `arxiv-q02…q34`, `arxiv-ids-01`;
  - `hex-q00…q10`;
  - `gh-search`, `gh-openrsi`;
  - `oa-cites-01` (the 429 reply);
  - `crossref-01…17`, `crossref-20…23`;
  - `osti-q01`, `osti-q02`;
  - `finn-kaw-report-unt`, `zhai-zhang-zhao-1809.08544`, `yoshida-morrison-1303.0887`.
