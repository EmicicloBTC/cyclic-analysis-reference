# TradingView Publishing Guide (Open-Source Educational Scripts)

> **Status:** Local draft — ready for final review before pasting into TradingView Pine Editor.  
> **Visibility:** **Open Source** (MIT License, public readable Pine Script v6).  
> **Moderation compliance:** Neutral educational tone, zero hype, zero commercial calls-to-action, zero referral links. Only canonical bibliography links to public Cyclepedia entries and standard disclaimers.

---

## General Pre-Publish Checklist (All 3 Indicators)

1. Open TradingView → **Pine Editor** → paste the `.pine` file → click **Add to chart** to run TradingView's live Pine v6 compiler.
2. Confirm **zero errors and zero warnings** in the Pine Editor console.
3. Verify on a clean daily chart (e.g., `SPX`, `BTCUSD`, or `AAPL` — avoid cluttered multi-indicator screenshots).
4. Set publication visibility to **Open** (Open Source) and category to **Indicators & Strategies → Oscillators / Trend Analysis / Cycle Analysis** (pick the closest TradingView category).
5. Include the standard TradingView educational disclaimer at the bottom of each description:
   > *Educational implementation of public historical definitions. Not financial advice. Publisher: Emiciclo / Cyclepedia.*
6. Do **not** add links to pricing pages, Discord invites, or promotional slogans in the title or body (prevents TradingView moderator takedowns).

---

## 1. `emiciclo-hurst-fld.pine`

- **Exact Title:** `Emiciclo — Hurst FLD (Median / High / Low)`
- **Suggested Tags:** `hurst`, `fld`, `cycles`, `cyclic-analysis`, `future-line-of-demarcation`, `non-repainting`, `education`
- **Screenshot Recommendation:** Daily chart showing price with Primary Median-FLD (`P = 20`, blue, thick line) visibly extending `+11` bars beyond the latest closed candle, plus High-FLD and Low-FLD enabled in green/red on a second optional capture so readers immediately see the 1-bar offset difference (`+11` vs. `+10`). Keep the top-right Formula Info Box visible.
- **Ready-to-Copy Description (EN):**

```markdown
Open-source educational implementation of the three public Future Line of Demarcation (FLD) conventions documented in post-1970 J. M. Hurst cycle literature (Hickson / Sentient Trader; initials cited by Hurst in *Reason*, May 1974):

- **Median-FLD**: `(High + Low) / 2` plotted forward by `floor(P / 2) + 1` bars — evaluated for trough/peak confirmation on completed bars (`barstate.isconfirmed`).
- **High-FLD**: `High` plotted forward by `floor(P / 2)` bars — immediate buy-side action level.
- **Low-FLD**: `Low` plotted forward by `floor(P / 2)` bars — immediate sell-side action level.

**Zero look-ahead boundary:** Every point extending past the last observed bar comes strictly from already-closed historical bars (`FLD(t) = x(t - offset)`). No future price data are accessed or extrapolated. Using `round(P / 2)` indiscriminately is a common error; this script uses exact floor truncation (`P = 20` and `P = 21` both produce `+11` for Median-FLD and `+10` for High/Low-FLD).

**Optional features:**
- Secondary cycle FLD (`P2`, disabled by default).
- High/Low-FLD immediate breakout markers (note: intrabar until close).
- Optional latest geometric symmetry note (`2C - L` / `2C - H`), explicitly labeled as geometry only—not a guaranteed target.

**Limitations:** FLD readings depend entirely on the user-selected period `P` and coherent phasing. Crossings do not guarantee turning points or future price targets.

Historical source boundary, worked examples, and primary references:
https://www.emiciclo.com/cyclepedia/en/glossario/fld/

Educational implementation of public historical definitions. Not financial advice. Publisher: Emiciclo / Cyclepedia. License: MIT.
```

---

## 2. `emiciclo-hurst-cma-honest.pine`

- **Exact Title:** `Emiciclo — Hurst Centered Moving Average (Honest Tail)`
- **Suggested Tags:** `hurst`, `centered-moving-average`, `cma`, `non-repainting`, `cycles`, `envelope`, `education`
- **Screenshot Recommendation:** Daily chart with `N = 21` (odd span), zoomed so the last 40–60 bars occupy the right half of the frame. The dashed vertical boundary line at bar `T - 10`, the red label `"Last computable CMA"`, and the subtle shaded blank zone over the final 10 bars must be unmistakably visible. This screenshot is the visual hook showing *why* centered moving averages are retrospective tools.
- **Ready-to-Copy Description (EN):**

```markdown
Historical teaching indicator illustrating J. M. Hurst's Centered Moving Average (CMA) from *The Profit Magic of Stock Transaction Timing* (1970, Chapter 3 & Appendix IV).

**Why the right-edge tail stays blank:**
A centered moving average of odd span `N = 2k + 1` places the arithmetic mean of bars `[t - k, ..., t + k]` at midpoint `t`. At the latest observed bar `T`, the last truly computable value sits at bar `T - floor(N / 2)`. The remaining `floor(N / 2)` bars mathematically require future prices that do not yet exist.

Many chart tools quietly extrapolate or bend the trailing tail—which creates the illusion of real-time precision and causes severe repainting. This script does the opposite: it leaves the trailing `floor(N / 2)` bars strictly blank, marks `T - floor(N / 2)` with a dashed boundary line, and lightly shades the uncomputable region.

**Even-length spans:**
When `N` is even, the midpoint falls between two observations. Following the standard NIST convention, this script applies a `2 x N` centered moving average (`SMA(SMA(src, N), 2)`) so the plotted midpoint aligns cleanly on integer bar index `T - N / 2` with half-weighted endpoints.

**Optional feature:**
- Toggleable constant-percentage historical envelope around the centered line, stopping at the exact same honest boundary.

**Limitations:** A centered moving average is a retrospective diagnostic and scale-separation filter, not a real-time indicator or trading signal.

Methodology, frequency response, and NIST references:
https://www.emiciclo.com/cyclepedia/en/metodologie/hurst/cyclic-moving-averages-hurst/

Educational implementation of public historical definitions. Not financial advice. Publisher: Emiciclo / Cyclepedia. License: MIT.
```

---

## 3. `emiciclo-hurst-vtl-nominal.pine`

- **Exact Title:** `Emiciclo — Hurst VTL & Nominal Cycle Reference`
- **Suggested Tags:** `hurst`, `vtl`, `valid-trend-line`, `nominal-model`, `cycles`, `trendline`, `education`
- **Screenshot Recommendation:** Weekly or daily chart showing at least one downward candidate VTL (red, connecting two confirmed pivot highs without cutting intermediate bars) and one upward candidate VTL (green), with a clean close breakout triangle (`VTL+` or `VTL-`), and the compact Hurst 1970 Table II-1 reference panel in the top-right corner clear of recent candles.
- **Ready-to-Copy Description (EN):**

```markdown
Open-source educational helper combining pivot-based candidate Valid Trend Lines (VTL) with a toggleable on-chart reference table of J. M. Hurst's classical 1970 Nominal Model (Table II-1, *The Profit Magic of Stock Transaction Timing*, p. 33).

**Historical distinction (1970 book vs. post-1970 conventions):**
- **1970 book (Ch. 4, pp. 78–79):** Defines a graphical VTL as the steepest downtrend line leading into an expected-lows window.
- **Post-1970 algorithmic rules (Hickson / Sentient Trader):** (1) Connect two consecutive cycle extremes of the target degree; (2) do not cut through intermediate price bars (shift parallel if penetrated); (3) for downward VTLs, no intervening trough of a longer cycle; (4) strict directionality (downward VTL slopes down, upward VTL slopes up).

**What this script automates—and what remains manual:**
Because standard swing pivots (`ta.pivothigh` / `ta.pivotlow`) cannot perform full multi-scale phasing, this script uses consecutive confirmed pivots as proxies, enforces strict directionality (Rule 4), optionally shifts lines parallel to avoid cutting intermediate bars (Rule 2), and marks only the first confirmed close breakout per active line. **Rule 3 (no intervening higher-degree trough) and expected turning-window selection must be verified manually.**

**Zero repaint after pivot confirmation:** Pivots appear strictly `pivotRight` bars after the extreme forms. That confirmation lag is intentional and disclosed.

**Table II-1 reference:** Displays Hurst's 12 nominal durations (18 years down to 1.625 weeks) with the original footnote that 26- and 13-week components often appear combined near 18 weeks. Later intraday extensions are intentionally excluded so the 1970 table stays historically accurate.

Primary sources and boundaries:
- Valid Trend Line (VTL): https://www.emiciclo.com/cyclepedia/en/glossario/valid-trend-line/
- Nominal Model (Table II-1): https://www.emiciclo.com/cyclepedia/en/fondamenti/hurst-nominal-cycles/

Educational implementation of public historical definitions. Not financial advice. Publisher: Emiciclo / Cyclepedia. License: MIT.
```

---

## Optional Future Follow-Up

Note: As noted in the internal planning document, once a dedicated public Cyclepedia EN entry for Bartels (1935) and DFT is published, a fourth TradingView indicator (*DFT & Bartels Explorer*) can be added after independent review—kept strictly exploratory and in-sample.
