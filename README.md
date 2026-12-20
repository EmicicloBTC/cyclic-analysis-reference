# Cyclic Analysis & J. M. Hurst Reference — Open Educational Formulas, Scripts & Benchmarks

An open, vendor-neutral technical reference documenting classical public formulations of **J. M. Hurst cyclic analysis (1970, 1974)**, post-1970 public conventions for **Future Lines of Demarcation (FLD)** and **Valid Trend Lines (VTL)**, **honest-tail Centered Moving Averages (CMA)**, the **standard Discrete Fourier Transform (DFT)**, and the **classical Bartels (1935) test** for periodic persistence.

> **Scope, Provenance & Disclaimer**
> - Contains **exclusively** public historical definitions and standard textbook mathematics. No proprietary trading-engine algorithms, private weights, or vendor-internal formulas are included.
> - Historical attribution distinguishes explicitly between J. M. Hurst's primary publications (*The Profit Magic of Stock Transaction Timing*, 1970; *Cyclic Analysis*, *Reason*, May 1974) and post-1970 public formalisations (notably David Hickson / Sentient Trader), since the complete 1973 *CycliTec Services Training Course* is not verified here first-hand.
> - Educational and research reference only. **Not financial advice.** No formula described below predicts future prices or guarantees statistical persistence out of sample.

---

## Contents

1. [Repository Map](#1-repository-map)
2. [Eight Principles of Price Motion](#2-eight-principles-of-price-motion)
3. [Classical Nominal Model — Hurst 1970 (Table II-1)](#3-classical-nominal-model--hurst-1970-table-ii-1)
4. [Future Line of Demarcation (FLD) Formulas](#4-future-line-of-demarcation-fld-formulas)
5. [Valid Trend Line (VTL) — 1970 Book vs. Four Post-1970 Rules](#5-valid-trend-line-vtl--1970-book-vs-four-post-1970-rules)
6. [Centered Moving Average (CMA) & the Honest-Tail Rule](#6-centered-moving-average-cma--the-honest-tail-rule)
7. [Spectral Analysis (DFT) & Classical Bartels Test (1935)](#7-spectral-analysis-dft--classical-bartels-test-1935)
8. [Canonical Public References (Cyclepedia EN)](#8-canonical-public-references-cyclepedia-en)
9. [Citation & License](#9-citation--license)

---

## 1. Repository Map

| Path | Language / Format | Purpose |
|---|---|---|
| [`README.md`](README.md) | Markdown | Technical reference guide, exact formulas, provenance boundaries, and benchmark output. |
| [`llms.txt`](llms.txt) | Plain text / Markdown | Concise machine-readable index of repository files and canonical Cyclepedia links. |
| [`CITATION.cff`](CITATION.cff) | CFF 1.2.0 YAML | Structured citation metadata and primary bibliographic entries. |
| [`LICENSE`](LICENSE) | MIT | Open-source license (MIT, © 2026 Emiciclo). |
| [`tradingview/emiciclo-hurst-fld.pine`](tradingview/emiciclo-hurst-fld.pine) | Pine Script v6 | Educational Median-, High-, and Low-FLD indicator with zero look-ahead and confirmed-bar Median crossings. ([TradingView](https://www.tradingview.com/script/8iNA2Hst-Emiciclo-Hurst-FLD-Median-High-Low/)) |
| [`tradingview/emiciclo-hurst-cma-honest.pine`](tradingview/emiciclo-hurst-cma-honest.pine) | Pine Script v6 | Retrospective Centered Moving Average leaving the uncomputable right-edge tail strictly blank. ([TradingView](https://www.tradingview.com/script/B4GBdA6l-Emiciclo-Hurst-Centered-Moving-Average-Honest-Tail/)) |
| [`tradingview/emiciclo-hurst-vtl-nominal.pine`](tradingview/emiciclo-hurst-vtl-nominal.pine) | Pine Script v6 | Confirmed-pivot VTL helper (with optional Rule 2 parallel no-cut shift) plus toggleable Table II-1 reference. ([TradingView](https://www.tradingview.com/script/BYbnriuY-Emiciclo-Hurst-VTL-Nominal-Cycle-Reference/)) |
| [`tradingview/TRADINGVIEW-PUBLISH-GUIDE.md`](tradingview/TRADINGVIEW-PUBLISH-GUIDE.md) | Markdown | Titles, tags, neutral English descriptions, screenshot guides, and moderation compliance notes. |
| [`python/spectral_bartels_demo.py`](python/spectral_bartels_demo.py) | Python 3.8+ (stdlib only) | Reproducible synthetic benchmark: OLS detrending, single-sided DFT, and classical Bartels (1935) test. |
| [`python/requirements.txt`](python/requirements.txt) | Text | Confirms zero third-party Python dependencies. |

---

## 2. Eight Principles of Price Motion

In *Cyclic Analysis* (*Reason*, May 1974), J. M. Hurst states that his training course describes **eight Basic Principles** and names **six** relationships explicitly: **nominality, harmonicity, proportionality, synchronicity, summation, and variation**. The complete teaching list of eight below follows David Hickson's later public arrangement ([Cyclepedia EN entry](https://www.emiciclo.com/cyclepedia/en/fondamenti/eight-principles-cyclic-model-hurst/)):

| # | Principle | Operational Meaning | Named in Hurst (1974)? |
|---:|---|---|---|
| 1 | **Cyclicality** | Price oscillations behave as though recurring cyclic components continue to act even when obscured by trend or other waves. | Post-1974 teaching list (treat unseen waves as hypotheses, not unfalsifiable facts). |
| 2 | **Commonality** | Related markets and instruments within an asset class tend to exhibit broadly shared cyclic structures. | Discussed in *Profit Magic* (1970, App. II); placed in Hickson's list of eight. |
| 3 | **Summation** | Observed price is modeled as the combination (sum) of multiple cyclic waves plus non-cyclic trend/random terms. | Yes (1974). |
| 4 | **Harmonicity** | Adjacent cyclic wavelengths tend toward simple integer ratios (often near 2:1 or 3:1), though observed ratios vary. | Yes (1974). |
| 5 | **Synchronicity** | Component **troughs** tend to align ("nest") wherever their wavelength ratios permit; peaks are not required to align. | Yes (1974). |
| 6 | **Proportionality** | Longer-wavelength components tend to exhibit larger nominal amplitudes than shorter components. | Yes (1974). |
| 7 | **Nominality** | Reference durations ("labels") organize the family of cycles across scales; observed lengths fluctuate around those labels. | Yes (1974). |
| 8 | **Variation** | Individual periods and amplitudes depart continuously from nominal averages due to local market conditions and noise. | Yes (1974). |

**Analytical caution:** These principles are *modeling assumptions* used to constrain a revisable phasing hypothesis, not laws of physics. They require strict out-of-sample testing before any operational use.

---

## 3. Classical Nominal Model — Hurst 1970 (Table II-1)

Transcription of **Table II-1** from J. M. Hurst, *The Profit Magic of Stock Transaction Timing* (Prentice-Hall, 1970, p. 33). Columns report equivalent units only where supplied by the original source.

| Years | Months | Weeks |
|---:|---:|---:|
| 18 | — | — |
| 9 | — | — |
| 4.5 | — | — |
| 3 | — | — |
| 1.5 | 18 | — |
| 1 | 12 | — |
| 0.75 | 9 | — |
| 0.5\* | 6 | 26 |
| 0.25\* | 3 | 13 |
| — | 1.5 | 6.5 |
| — | 0.75 | 3.25 |
| — | 0.375 | 1.625 |

\* Original Table II-1 note: the **26-week** and **13-week** components often appear in price data as a combined effect near **18 weeks**.

### Label vs. Empirical Measurement ("26 Weeks" = 21.4 ± 3.5)

A nominal duration is a *category name*, not a countdown timer. In Chapter 2 (1970, pp. 37–41), Hurst examined weekly DJIA closes (1965–1969), retained seven intervals between consecutive envelope lows (23, 21, 22, 24, 17, 20, and 23 weeks, excluding 14, 9, and 12 as variants), and reported:

- Mean duration: $(23 + 21 + 22 + 24 + 17 + 20 + 23) / 7 = 150 / 7 \approx 21.43\text{ weeks}$.
- Reported spread `±3.5`: average of extreme deviations $(|24 - 21.428| + |17 - 21.428|) / 2 = (2.572 + 4.428) / 2 = 3.5\text{ weeks}$ (a descriptive range summary, *not* a standard deviation or confidence interval).

### Historical Boundary: Intraday Extension

Table II-1 ends at **1.625 weeks**. Extensions down to **5 days** (attributed by Hickson to Hurst's later work) and down to **3 minutes** (claimed by Hickson as his own implementation) are **post-1970 additions** and are kept distinct from Table II-1. Full discussion: [`hurst-nominal-cycles`](https://www.emiciclo.com/cyclepedia/en/fondamenti/hurst-nominal-cycles/).

---

## 4. Future Line of Demarcation (FLD) Formulas

> **Source boundary:** Hurst's *Reason* (May 1974) article names `FLD` and `VTL` as action signals and refers to the 1973 course, without publishing the three variants or offsets below. Those operational conventions come from David Hickson / Sentient Trader's public post-1970 documentation ([Cyclepedia EN: FLD](https://www.emiciclo.com/cyclepedia/en/glossario/fld/)).

For a cycle wavelength $P$ (in chart bars) and a displaced series $x(t)$:

$$\mathrm{FLD}(t) = x(t - d)$$

Equivalently, the value observed at completed bar $k$ is plotted forward at bar index $k + d$.

| Variant | Source Series $x(t)$ | Forward Offset $d$ (bars) | Documented Role |
|---|---|---:|---|
| **Median-FLD** | $(\mathrm{High}_t + \mathrm{Low}_t) / 2$ | $\lfloor P / 2 \rfloor + 1$ | Trough/peak confirmation evaluated on **completed** bars |
| **High-FLD** | $\mathrm{High}_t$ | $\lfloor P / 2 \rfloor$ | Immediate buy-side action level |
| **Low-FLD** | $\mathrm{Low}_t$ | $\lfloor P / 2 \rfloor$ | Immediate sell-side action level |

*Note:* "Median" here means the bar midpoint $(\mathrm{High} + \mathrm{Low})/2$ (`hl2` in Pine Script), *not* a rolling sample median.

### Truncation vs. Rounding (Worked Example)

Using `round(P / 2)` indiscriminately is a frequent implementation mistake. The documented convention uses **floor truncation**:

- For $P = 20$: $\lfloor 20 / 2 \rfloor = 10$ ⇒ Median-FLD offset **11**, High/Low-FLD offset **10**.
- For $P = 21$: $\lfloor 21 / 2 \rfloor = 10$ ⇒ Median-FLD offset **11**, High/Low-FLD offset **10**.

With complete data through bar `100` and $P = 20$:

| Series | Value Plotted at Bar `100` | Furthest Computable Future Point (from Bar `100`) |
|---|---|---|
| Median-FLD | `hl2` of bar `89` | Bar `111` (uses bar `100` midpoint) |
| High-FLD / Low-FLD | `High` / `Low` of bar `90` | Bar `110` (uses bar `100` high/low) |

Because future plotted points depend **only** on past completed bars, FLD projection introduces **zero look-ahead bias** as long as $P$ and historical bars remain fixed.

### Geometric Symmetry Projection

Given a crossing price $C$ and an already-observed turning point ($L$ for trough on upward cross; $H$ for peak on downward cross):

$$\text{Upward symmetry projection} = C + (C - L) = 2C - L$$

$$\text{Downward symmetry projection} = C - (H - C) = 2C - H$$

*Example:* Trough $L = 90$, upward cross $C = 96$ ⇒ $2(96) - 90 = 102$. This reflects the six-point move already travelled across the crossing; it assigns no empirical probability of reaching `102` and excludes trend, volatility, and transaction costs.

---

## 5. Valid Trend Line (VTL) — 1970 Book vs. Four Post-1970 Rules

Two related but historically distinct definitions circulate in public Hurst literature ([Cyclepedia EN: VTL](https://www.emiciclo.com/cyclepedia/en/glossario/valid-trend-line/)):

### A. Graphical VTL (Hurst, 1970, Chapter 4, pp. 78–79)

> *"The valid downtrend line is the steepest one formed that leads into the period in which a multiplicity of cyclic lows is expected."*

Lines are drawn solely across clear cyclic highs (downtrend) or clear cyclic lows (uptrend). Steepening carries analytical meaning *only* inside the expected turning window; outside that window, a steep trend line has no special VTL status.

### B. Four Canonical Post-1970 Algorithmic Rules (Hickson / Sentient Trader)

| Rule | Description | Automated in `emiciclo-hurst-vtl-nominal.pine`? |
|---:|---|---|
| **1. Consecutive Extremes** | Connect two **consecutive** cycle peaks (downward VTL) or two **consecutive** cycle troughs (upward VTL) of the target degree—do not skip adjacent waves. | Approximated via consecutive confirmed swing pivots (`ta.pivothigh` / `ta.pivotlow`). |
| **2. No Price Cutting** | The line must not cut through intermediate price action between anchor points. If penetrated, **shift it parallel** outward until no intermediate bar crosses it. | **Yes** (`adjustNoCut = true`, optional toggle). |
| **3. No Intervening Longer-Cycle Trough** | Applies to **downward VTLs**: the two connected peaks may not enclose a trough belonging to a cycle **longer** than the VTL's degree. | **Manual verification required** (requires full multi-scale phasing). |
| **4. Directionality** | A downward VTL must slope strictly **downward** ($y_2 < y_1$); an upward VTL must slope strictly **upward** ($y_2 > y_1$). | **Yes** (enforced strictly). |

Within the post-1970 tradition, breaking above a downward VTL confirms a trough of the next-longer cycle degree, while breaking below an upward VTL confirms a peak of the next-longer degree. Neither rule eliminates false breaks, dating errors, or market risk.

---

## 6. Centered Moving Average (CMA) & the Honest-Tail Rule

In *Profit Magic* (1970, Ch. 3, pp. 62–66; Appendix IV), J. M. Hurst uses moving averages as low-pass filters to attenuate shorter oscillations while preserving longer ones, then **centers** each mean at its true time midpoint ([Cyclepedia EN: Moving Averages](https://www.emiciclo.com/cyclepedia/en/metodologie/hurst/cyclic-moving-averages-hurst/)).

### Odd Span ($N = 2k + 1$)

$$\mathrm{CMA}_t = \frac{1}{2k + 1} \sum_{j = -k}^{k} P_{t + j}, \qquad k = \left\lfloor \frac{N}{2} \right\rfloor$$

### Even Span ($N = 2k$, Standard $2 \times N$ NIST Convention)

For even $N$, the raw midpoint falls half a bar between timestamps ($t - 0.5$). Averaging two consecutive $N$-bar simple moving averages yields an integer-centered filter spanning $N + 1$ observations with half-weighted endpoints:

$$\mathrm{CMA}^{(2\times N)}_t = \frac{1}{2}\left(\mathrm{SMA}_N(t + k - 1) + \mathrm{SMA}_N(t + k)\right)$$

### Why the Trailing $\lfloor N / 2 \rfloor$ Bars Cannot Be Computed in Real Time

If the latest observed bar is $T$, computing $\mathrm{CMA}_t$ for any $t > T - k$ requires future prices $P_{T+1}, \dots, P_{T+k}$ that do not exist yet.

- **Exact half-cycle lag:** For $N = 21$ ($k = 10$), the last truly computable point sits at bar $T - 10$.
- **Frequency response caveat:** A simple average of span $N \ge 2$ has exact zero gain at period $N$ (and harmonics $N/2, N/3, \dots$), *not* a brick-wall cutoff—side lobes let attenuated energy pass through.
- **Anti-repainting discipline:** Any curve drawn across the trailing $k$ bars is an **extrapolation or forecast**, not a centered moving average. The included Pine Script (`emiciclo-hurst-cma-honest.pine`) leaves the trailing zone strictly blank, places a dashed vertical boundary at $T - \lfloor N/2 \rfloor$, and shades the uncomputable region.

---

## 7. Spectral Analysis (DFT) & Classical Bartels Test (1935)

### Standard Single-Sided DFT

For an equally spaced, detrended real series $x_0, \dots, x_{N-1}$ and harmonic bin $k \in \{1, \dots, \lfloor N/2 \rfloor\}$ with frequency $f_k = k / N$ cycles/bar (period $P_k = N / k$ bars):

$$X_k = \sum_{t=0}^{N-1} x_t \, e^{-i 2\pi k t / N}, \qquad A_k = \begin{cases} \frac{2}{N} |X_k| & 1 \le k < N/2 \\ \frac{1}{N} |X_k| & k = N/2 \text{ (even } N\text{)} \end{cases}$$

*Key spectral caveats* ([Cyclepedia EN: Spectral Analysis](https://www.emiciclo.com/cyclepedia/en/fondamenti/spectral-analysis-hurst/), [Fourier Analysis](https://www.emiciclo.com/cyclepedia/en/fondamenti/fourier-analysis-hurst/)):
- **Nyquist limit & aliasing:** Oscillations faster than one cycle per $2$ bars ($P < 2$) cannot be resolved uniquely.
- **Spectral leakage:** Non-integer cycle counts inside the finite window spread energy into neighboring bins. Even integer harmonics/subharmonics can leak slightly inside finite fixed-length Bartels segments (see benchmark note below).
- **Historical Lanczos form:** Chapter 11 of Hurst (1970) computes sine/cosine pairs manually using a centred Lanczos folding scheme over odd $m$ observations; modern DFT/FFT produces the same family of components with standardized scaling.

### Classical Bartels (1935) Harmonic-Dial Test

Julius Bartels (*Terrestrial Magnetism and Atmospheric Electricity*, 1935, 40(1), 1–60) introduced a vector-consistency test—distinct from the later Bartels rank test for randomness—to evaluate whether a candidate period $P$ maintains coherent amplitude and phase across $K = \lfloor N / P \rfloor$ non-overlapping segments:

1. For each segment $j = 1, \dots, K$, compute the cosine/sine Fourier vector:
   $$a_j = \frac{2}{P}\sum_{t=0}^{P-1} x_{jP + t}\cos\!\left(\frac{2\pi t}{P}\right), \qquad b_j = \frac{2}{P}\sum_{t=0}^{P-1} x_{jP + t}\sin\!\left(\frac{2\pi t}{P}\right)$$
2. Compute the resultant mean vector $\bar{R} = \sqrt{\bar{a}^2 + \bar{b}^2}$ (where $\bar{a} = \frac{1}{K}\sum a_j$, $\bar{b} = \frac{1}{K}\sum b_j$) and mean squared segment amplitude $m^2 = \frac{1}{K}\sum (a_j^2 + b_j^2)$.
3. Under $H_0$ (zero-mean isotropic bivariate Gaussian segment vectors):
   $$M = \sqrt{\frac{m^2}{K}}, \qquad z = \frac{\bar{R}}{M}, \qquad p_{\text{Bartels}} = \exp\!\left(-z^2\right), \qquad \text{Score} = \left(1 - p_{\text{Bartels}}\right)\times 100\%$$
4. **Finite-sample exact isotropic calibration:** Because $\bar{R}^2 \le m^2$, $p_{\text{Bartels}} = \exp(-K \bar{R}^2 / m^2)$ is bounded below by $\exp(-K)$ (e.g., $\approx 0.00248$ at $K = 6$). The companion exact isotropic-$F$ tail probability,
   $$p_{\text{exact}F} = \left(1 - \frac{\bar{R}^2}{m^2}\right)^{K - 1},$$
   is exact Uniform$(0,1)$ under i.i.d. isotropic Gaussian noise and converges to $\exp(-z^2)$ as $K \to \infty$.

**Assumptions & limits:** Real financial prices exhibit trends, autocorrelation, volatility clustering, regime shifts, and fat tails—all of which violate $H_0$. Scanning $M$ candidate periods also inflates false positives (multiple testing; see the Bonferroni reference $\alpha / M$ printed by the benchmark script). Any detected cycle remains an **in-sample hypothesis** until tested out-of-sample.

### Reproducible Python Benchmark (Zero External Dependencies)

Run with any Python 3.8+ interpreter:

```bash
python python/spectral_bartels_demo.py
```

Default synthetic series: $N = 480$ bars, seed `42`, Gaussian noise $\sigma = 2.0$, linear trend $100 + 0.03t$, and three planted sinusoids ($P = 20, A = 1.40$; $P = 40, A = 1.80$; $P = 80, A = 2.20$). Verified output on Python 3.14.7 (exit code `0`):

```text
--- Top 10 DFT Local Peaks (evaluated at nearest integer period) ---
Rank    DFT P   DFT Amp  Int P    K   Mean R   z=R/M   p_Bartels    p_exactF   Score%  Status
---------------------------------------------------------------------------------------------
   1    80.00     2.263     80    6    2.263    2.44      0.0026    1.59e-10   99.74%  TRUE (planted)
   2    40.00     1.975     40   12    1.975    2.49      0.0020      0.0003   99.80%  TRUE (planted)
   3    20.00     1.245     20   24    1.245    2.91      0.0002    4.64e-05   99.98%  TRUE (planted)
   4    10.00     0.366     10   48    0.366    1.48      0.1119      0.1113   88.81%  noise / leakage
   5     8.73     0.340      9   53    0.182    0.81      0.5160      0.5203   48.40%  noise / leakage
   6    22.86     0.314     23   20    0.390    0.72      0.5914      0.6031   40.86%  noise / leakage
   7     9.60     0.312     10   48    0.366    1.48      0.1119      0.1113   88.81%  noise / leakage
   8    14.55     0.302     15   32    0.068    0.20      0.9598      0.9610    4.02%  noise / leakage
   9     8.28     0.266      8   60    0.191    0.81      0.5192      0.5231   48.08%  noise / leakage
  10    30.00     0.265     30   16    0.265    0.44      0.8215      0.8307   17.85%  noise / leakage
```

*Control comparison (Bonferroni $\alpha = 0.05 / 113 = 0.00044$):* All three planted periods pass (`p_exactF`: $4.64\times 10^{-5}$, $0.0003$, $1.59\times 10^{-10}$). Representative noise controls (`17`, `29`, `53`, `97`) return `p_exactF` between `0.6253` and `0.9149` and fail significance cleanly. Note also why `P = 40` has slightly higher `p_exactF` (`0.0003`) than `P = 80` (`1.59e-10`): over a single 40-bar segment, the longer 80-bar sine is non-orthogonal to the 40-bar basis and adds deterministic alternating-sign leakage between consecutive segments.

*Verification note on TradingView scripts:* The three Pine Script v6 files under `tradingview/` are published as open-source educational indicators on [Emiciclo's TradingView profile](https://www.tradingview.com/u/Emiciclo/#published-scripts): [Hurst FLD (Median / High / Low)](https://www.tradingview.com/script/8iNA2Hst-Emiciclo-Hurst-FLD-Median-High-Low/), [Hurst Centered Moving Average (Honest Tail)](https://www.tradingview.com/script/B4GBdA6l-Emiciclo-Hurst-Centered-Moving-Average-Honest-Tail/), and [Hurst VTL & Nominal Cycle Reference](https://www.tradingview.com/script/BYbnriuY-Emiciclo-Hurst-VTL-Nominal-Cycle-Reference/).

---

## 8. Canonical Public References (Cyclepedia EN)

All URLs below point to free, public documentation on [Cyclepedia](https://www.emiciclo.com/cyclepedia/en/) (published by [Emiciclo](https://www.emiciclo.com/)):

### Foundations & Historical Corpus
- [Cyclic Analysis — Hub](https://www.emiciclo.com/cyclepedia/en/hub/discipline-cyclic-analysis/)
- [Hurst Tradition — Hub](https://www.emiciclo.com/cyclepedia/en/hub/tradizione-hurst/)
- [Cyclic Analysis (Definition & Limits)](https://www.emiciclo.com/cyclepedia/en/fondamenti/cyclic-analysis/)
- [Five Principles in the 1970 Book](https://www.emiciclo.com/cyclepedia/en/fondamenti/five-principles-cyclic-model/)
- [Eight Principles of Hurst's Cyclic Model](https://www.emiciclo.com/cyclepedia/en/fondamenti/eight-principles-cyclic-model-hurst/)
- [Hurst Nominal Cycles (Table II-1)](https://www.emiciclo.com/cyclepedia/en/fondamenti/hurst-nominal-cycles/)
- [Price Motion Model](https://www.emiciclo.com/cyclepedia/en/fondamenti/price-motion-model/)
- [After *Profit Magic* — Sources & Limits](https://www.emiciclo.com/cyclepedia/en/tradizione-hurst/after-the-book-hurst/)
- [*Cyclic Analysis* (1974) — Source Record](https://www.emiciclo.com/cyclepedia/en/tradizione-hurst/cyclic-analysis-1974/)
- [J. M. Hurst — Profile](https://www.emiciclo.com/cyclepedia/en/trader/j-m-hurst/)

### Tools, Filtering & Spectral Analysis
- [FLD — Future Line of Demarcation](https://www.emiciclo.com/cyclepedia/en/glossario/fld/)
- [Valid Trend Line (VTL)](https://www.emiciclo.com/cyclepedia/en/glossario/valid-trend-line/)
- [Curvilinear Envelope](https://www.emiciclo.com/cyclepedia/en/glossario/curvilinear-envelope/)
- [Nesting Envelope](https://www.emiciclo.com/cyclepedia/en/glossario/nesting-envelope/)
- [Action Signal](https://www.emiciclo.com/cyclepedia/en/glossario/action-signal/)
- [Moving Averages as Filters in Hurst's Method](https://www.emiciclo.com/cyclepedia/en/metodologie/hurst/cyclic-moving-averages-hurst/)
- [Phasing Analysis (Hurst)](https://www.emiciclo.com/cyclepedia/en/metodologie/hurst/phasing-analysis-hurst/)
- [Spectral Analysis According to Hurst](https://www.emiciclo.com/cyclepedia/en/fondamenti/spectral-analysis-hurst/)
- [Fourier Analysis According to Hurst](https://www.emiciclo.com/cyclepedia/en/fondamenti/fourier-analysis-hurst/)
- [Ormsby Numeric Filters](https://www.emiciclo.com/cyclepedia/en/fondamenti/ormsby-numeric-filters-hurst/)
- [Data Leakage and Look-Ahead Bias](https://www.emiciclo.com/cyclepedia/en/concetti/data-leakage-and-look-ahead-bias/)

### Primary External Literature
- Hurst, J. M. (1970). [*The Profit Magic of Stock Transaction Timing*](https://archive.org/details/profitmagicofsto0000hurs). Prentice-Hall.
- Hurst, J. M. (1974). [“Cyclic Analysis”](https://reason.com/1974/05/01/cyclic-analysis/). *Reason*, May 1974.
- Bartels, J. (1935). “Random fluctuations, persistence, and quasi-persistence in geophysical and cosmical periodicities.” *Terrestrial Magnetism and Atmospheric Electricity*, 40(1), 1–60.
- Hickson, D. / Sentient Trader. [*FLD's — Future Lines of Demarcation*](https://sentienttrader.com/downloads/SentientTraderHelp/FLD.htm) and [*The 10 Core Concepts of Hurst Cycles*](https://sentienttrader.com/downloads/10_Core_Concepts.pdf).
- NIST/SEMATECH. [*Centered Moving Average*](https://www.itl.nist.gov/div898/handbook/pmc/section4/pmc422.htm) and [*Spectral Plot*](https://www.itl.nist.gov/div898/handbook/eda/section3/eda33r.htm), *e-Handbook of Statistical Methods*.

### Publisher Ecosystem & Editorial Standards
- [Emiciclo](https://www.emiciclo.com/) — publisher of Cyclepedia and CycleSic.
- [CycleSic Documentation](https://www.emiciclo.com/cyclepedia/en/emiciclo/cyclesic/) — technical overview and disclosed limitations (publisher is vendor).
- [Cyclepedia Editorial Policy](https://www.emiciclo.com/cyclepedia/en/hub/editorial-policy/) — editorial states, evidence levels, and review disclosures.
- **Verified official channels:** [TradingView (`Emiciclo`)](https://www.tradingview.com/u/Emiciclo/#published-scripts) · [Trustpilot (`emiciclo.com`)](https://it.trustpilot.com/review/emiciclo.com) · [Cyclepedia EN](https://www.emiciclo.com/cyclepedia/en/)

---

## 9. Citation & License

Machine-readable metadata is provided in [`CITATION.cff`](CITATION.cff).

- **Code & package license:** [MIT License](LICENSE) © 2026 Emiciclo.
- **Note on external sources:** Primary books, articles, and third-party documentation cited above retain their respective copyrights.
