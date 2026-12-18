#!/usr/bin/env python3
"""Educational benchmark: standard DFT periodogram and classical Bartels (1935) test.

Generates a reproducible synthetic time series consisting of three known sinusoids
(default periods: 20, 40, and 80 bars), an optional linear drift, and fixed-seed
Gaussian white noise. Applies ordinary least-squares (OLS) linear detrending,
computes a standard Discrete Fourier Transform (DFT) amplitude spectrum, and
evaluates each candidate period with the classical Bartels (1935) harmonic-dial
test of periodic persistence.

Dependencies: Python 3.8+ standard library only (zero external packages).

References:
    - Bartels, J. (1935). "Random fluctuations, persistence, and quasi-persistence
      in geophysical and cosmical periodicities." Terrestrial Magnetism and
      Atmospheric Electricity, 40(1), 1-60.
    - Hurst, J. M. (1970). The Profit Magic of Stock Transaction Timing. Ch. 11.
    - Public theory notes: https://www.emiciclo.com/cyclepedia/en/fondamenti/spectral-analysis-hurst/

Educational notice:
    All measurements are strictly in-sample on synthetic data. On real market
    series, trend, non-stationarity, autocorrelation, spectral leakage, fat tails,
    and multiple testing violate idealized Bartels null assumptions. Always
    validate hypotheses out-of-sample. This script is not financial advice.
"""

from __future__ import annotations

import argparse
import math
import random
import statistics
from typing import Dict, List, Tuple


DEFAULT_COMPONENTS: Tuple[Tuple[float, float, float], ...] = (
    # (period_in_bars, amplitude, phase_radians)
    (20.0, 1.40, 0.35),
    (40.0, 1.80, -0.70),
    (80.0, 2.20, 1.10),
)


def generate_synthetic_series(
    n_bars: int,
    noise_std: float,
    slope: float,
    intercept: float,
    seed: int,
    components: Tuple[Tuple[float, float, float], ...] = DEFAULT_COMPONENTS,
) -> List[float]:
    """Return a deterministic synthetic series: linear trend + sinusoids + N(0, sigma^2)."""
    rng = random.Random(seed)
    series: List[float] = []
    for t in range(n_bars):
        value = intercept + slope * t
        for period, amp, phase in components:
            value += amp * math.sin((2.0 * math.pi * t / period) + phase)
        value += rng.gauss(0.0, noise_std)
        series.append(value)
    return series


def detrend_linear(values: List[float]) -> Tuple[List[float], float, float]:
    """Remove the OLS straight-line trend from equally spaced samples."""
    n = len(values)
    if n < 2:
        raise ValueError("Series must contain at least 2 observations.")
    mean_t = (n - 1) / 2.0
    mean_y = statistics.fmean(values)
    num = sum((t - mean_t) * (y - mean_y) for t, y in enumerate(values))
    den = sum((t - mean_t) ** 2 for t in range(n))
    slope = num / den if den > 0.0 else 0.0
    intercept = mean_y - slope * mean_t
    residuals = [y - (intercept + slope * t) for t, y in enumerate(values)]
    return residuals, intercept, slope


def dft_single_sided(values: List[float]) -> List[Dict[str, float]]:
    """Compute the single-sided DFT amplitude and power spectrum (k = 1 .. floor(N/2))."""
    n = len(values)
    max_k = n // 2
    bins: List[Dict[str, float]] = []
    for k in range(1, max_k + 1):
        omega = 2.0 * math.pi * k / n
        re = 0.0
        im = 0.0
        for t, x in enumerate(values):
            angle = omega * t
            re += x * math.cos(angle)
            im -= x * math.sin(angle)
        # Single-sided amplitude scaling: 2/N for interior bins, 1/N at Nyquist if N is even.
        is_nyquist = (n % 2 == 0) and (k == max_k)
        scale = (1.0 / n) if is_nyquist else (2.0 / n)
        amplitude = scale * math.hypot(re, im)
        power = amplitude * amplitude
        period = n / k
        bins.append(
            {
                "k": float(k),
                "freq_cycles_per_bar": k / n,
                "period": period,
                "amplitude": amplitude,
                "power": power,
            }
        )
    return bins


def bartels_harmonic_dial_test(
    values: List[float],
    period: int,
) -> Dict[str, float]:
    """Run the classical Bartels (1935) harmonic-dial test for an integer period P.

    The most recent K * P observations (K = floor(N / P)) are partitioned into K
    non-overlapping segments of length P. Each segment yields a Fourier vector
    (a_j, b_j) at period P.

    Under H0 (zero-mean isotropic bivariate Gaussian segment vectors):
        m^2 = (1 / K) * sum(a_j^2 + b_j^2)      # mean squared segment amplitude
        M   = sqrt(m^2 / K)                      # zero-centered vector expectancy
        R   = hypot(mean(a_j), mean(b_j))        # resultant mean vector length
        z   = R / M                              # Bartels ratio
        p_bartels = exp(-z^2)                    # classical Rayleigh/Bartels approx.
        p_exact_f = (1 - R^2 / m^2)^(K - 1)      # finite-sample exact isotropic F form
        genuineness = (1 - p_bartels) * 100%

    Note:
        Because R^2 <= m^2, p_bartels = exp(-K * R^2 / m^2) is bounded below by
        exp(-K). For finite K, p_exact_f reflects the exact Uniform(0,1) null
        calibration under i.i.d. isotropic Gaussian noise.
    """
    if period < 3:
        raise ValueError("Period must be at least 3 bars for harmonic-dial projection.")
    n = len(values)
    k_segments = n // period
    if k_segments < 3:
        raise ValueError(f"Period {period} yields fewer than 3 complete segments (N={n}).")

    start = n - k_segments * period
    a_vals: List[float] = []
    b_vals: List[float] = []
    two_pi_over_p = 2.0 * math.pi / period

    for seg in range(k_segments):
        offset = start + seg * period
        seg_a = 0.0
        seg_b = 0.0
        for idx in range(period):
            x = values[offset + idx]
            angle = two_pi_over_p * idx
            seg_a += x * math.cos(angle)
            seg_b += x * math.sin(angle)
        a_vals.append((2.0 / period) * seg_a)
        b_vals.append((2.0 / period) * seg_b)

    mean_a = statistics.fmean(a_vals)
    mean_b = statistics.fmean(b_vals)
    mean_r = math.hypot(mean_a, mean_b)
    m_sq = statistics.fmean(a * a + b * b for a, b in zip(a_vals, b_vals))

    if m_sq <= 1e-18:
        return {
            "period": float(period),
            "segments": float(k_segments),
            "mean_amp": 0.0,
            "rms_seg_amp": 0.0,
            "z_ratio": 0.0,
            "p_bartels": 1.0,
            "p_exact_f": 1.0,
            "genuineness_pct": 0.0,
        }

    expectancy_m = math.sqrt(m_sq / k_segments)
    z_ratio = mean_r / expectancy_m
    r_sq_ratio = min(1.0, (mean_r * mean_r) / m_sq)
    p_bartels = math.exp(-(z_ratio * z_ratio))
    p_exact_f = math.pow(max(0.0, 1.0 - r_sq_ratio), k_segments - 1)
    return {
        "period": float(period),
        "segments": float(k_segments),
        "mean_amp": mean_r,
        "rms_seg_amp": math.sqrt(m_sq),
        "z_ratio": z_ratio,
        "p_bartels": p_bartels,
        "p_exact_f": p_exact_f,
        "genuineness_pct": (1.0 - p_bartels) * 100.0,
    }


def find_dft_local_peaks(
    bins: List[Dict[str, float]],
    min_period: float,
    max_period: float,
) -> List[Dict[str, float]]:
    """Return local amplitude maxima in the DFT spectrum within [min_period, max_period]."""
    peaks: List[Dict[str, float]] = []
    for i in range(1, len(bins) - 1):
        curr = bins[i]
        if not (min_period <= curr["period"] <= max_period):
            continue
        if curr["amplitude"] > bins[i - 1]["amplitude"] and curr["amplitude"] >= bins[i + 1]["amplitude"]:
            peaks.append(curr)
    peaks.sort(key=lambda item: item["amplitude"], reverse=True)
    return peaks


def format_p(value: float) -> str:
    """Format p-values cleanly across many orders of magnitude."""
    if value < 1e-4:
        return f"{value:.2e}"
    return f"{value:.4f}"


def is_true_period(period: float, tolerance: float = 0.0) -> bool:
    """Check whether a period matches one of the planted synthetic components."""
    return any(abs(period - true_p) <= tolerance for true_p, _, _ in DEFAULT_COMPONENTS)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="DFT periodogram + classical Bartels (1935) test on synthetic data."
    )
    parser.add_argument("--bars", type=int, default=480, help="Number of synthetic bars (default: 480).")
    parser.add_argument("--noise-std", type=float, default=2.0, help="Gaussian noise std dev (default: 2.0).")
    parser.add_argument("--slope", type=float, default=0.03, help="Linear trend slope per bar (default: 0.03).")
    parser.add_argument("--intercept", type=float, default=100.0, help="Linear trend intercept (default: 100.0).")
    parser.add_argument("--seed", type=int, default=42, help="Random seed for reproducibility (default: 42).")
    parser.add_argument("--min-period", type=int, default=8, help="Minimum integer candidate period (default: 8).")
    parser.add_argument("--max-period", type=int, default=120, help="Maximum integer candidate period (default: 120).")
    parser.add_argument("--top", type=int, default=10, help="Number of top DFT peaks to display (default: 10).")
    args = parser.parse_args()

    if args.bars < args.max_period * 3:
        raise ValueError("For meaningful Bartels segments (K >= 3), use --bars >= 3 * --max-period.")

    raw = generate_synthetic_series(
        n_bars=args.bars,
        noise_std=args.noise_std,
        slope=args.slope,
        intercept=args.intercept,
        seed=args.seed,
    )
    detrended, fit_intercept, fit_slope = detrend_linear(raw)
    noise_sigma = statistics.stdev(detrended)

    bins = dft_single_sided(detrended)
    dft_peaks = find_dft_local_peaks(bins, float(args.min_period), float(args.max_period))

    # Full integer-period Bartels scan for Bonferroni reference and summary checks.
    scan_results: List[Dict[str, float]] = [
        bartels_harmonic_dial_test(detrended, p)
        for p in range(args.min_period, args.max_period + 1)
    ]
    n_tests = len(scan_results)
    bonferroni_alpha = 0.05 / n_tests
    by_period: Dict[int, Dict[str, float]] = {int(r["period"]): r for r in scan_results}

    print("=== Cyclic Analysis Educational Benchmark: DFT + Bartels (1935) ===")
    print(f"Synthetic series : N = {args.bars} bars | seed = {args.seed} | noise_std = {args.noise_std:.2f}")
    print(
        "Planted waves    : "
        + ", ".join(f"P={int(p)} (A={a:.2f}, phi={ph:+.2f})" for p, a, ph in DEFAULT_COMPONENTS)
    )
    print(f"Injected trend   : intercept = {args.intercept:.2f}, slope = {args.slope:.4f}/bar")
    print(f"OLS detrend fit  : intercept = {fit_intercept:.2f}, slope = {fit_slope:.4f}/bar | residual SD = {noise_sigma:.3f}")
    print(f"Bartels scan     : P in [{args.min_period}, {args.max_period}] ({n_tests} periods) | Bonferroni alpha = {bonferroni_alpha:.5f}")
    print()

    print(f"--- Top {args.top} DFT Local Peaks (evaluated at nearest integer period) ---")
    header = (
        f"{'Rank':>4}  {'DFT P':>7}  {'DFT Amp':>8}  {'Int P':>5}  {'K':>3}  "
        f"{'Mean R':>7}  {'z=R/M':>6}  {'p_Bartels':>10}  {'p_exactF':>10}  {'Score%':>7}  {'Status'}"
    )
    print(header)
    print("-" * len(header))

    shown_peaks = dft_peaks[: args.top]
    for rank, peak in enumerate(shown_peaks, start=1):
        int_p = int(round(peak["period"]))
        if int_p < args.min_period or int_p > args.max_period:
            continue
        res = by_period[int_p]
        tag = "TRUE (planted)" if is_true_period(float(int_p)) else "noise / leakage"
        print(
            f"{rank:>4}  {peak['period']:>7.2f}  {peak['amplitude']:>8.3f}  {int_p:>5}  "
            f"{int(res['segments']):>3}  {res['mean_amp']:>7.3f}  {res['z_ratio']:>6.2f}  "
            f"{format_p(res['p_bartels']):>10}  {format_p(res['p_exact_f']):>10}  "
            f"{res['genuineness_pct']:>6.2f}%  {tag}"
        )

    print()
    print("--- Control Comparison: Planted Periods vs. Representative Noise Periods ---")
    control_periods = [20, 40, 80, 17, 29, 53, 97]
    print(f"{'Period':>6}  {'K':>3}  {'Mean R':>7}  {'z=R/M':>6}  {'p_Bartels':>10}  {'p_exactF':>10}  {'Score%':>7}  {'Bonf<0.05':>9}  {'Type'}")
    print("-" * 86)
    for p in control_periods:
        if p not in by_period:
            continue
        res = by_period[p]
        sig_bonf = "YES" if res["p_exact_f"] < bonferroni_alpha else "no"
        kind = "planted sine" if is_true_period(float(p)) else "noise control"
        print(
            f"{p:>6}  {int(res['segments']):>3}  {res['mean_amp']:>7.3f}  {res['z_ratio']:>6.2f}  "
            f"{format_p(res['p_bartels']):>10}  {format_p(res['p_exact_f']):>10}  "
            f"{res['genuineness_pct']:>6.2f}%  {sig_bonf:>9}  {kind}"
        )

    # Verify all planted periods are present in top 3 DFT peaks and pass Bonferroni exact-F.
    top3_int_periods = {int(round(p["period"])) for p in dft_peaks[:3]}
    planted_set = {int(p) for p, _, _ in DEFAULT_COMPONENTS}
    recovered = top3_int_periods == planted_set
    planted_pass = all(by_period[p]["p_exact_f"] < bonferroni_alpha for p in planted_set)

    print()
    print("--- Benchmark Verification ---")
    print(f"Top 3 DFT peaks match planted periods {{20, 40, 80}}: {'PASS' if recovered else 'CHECK'} ({sorted(top3_int_periods)})")
    print(f"All planted periods pass Bonferroni p_exactF < {bonferroni_alpha:.5f}: {'PASS' if planted_pass else 'CHECK'}")
    print()
    print("Note: In-sample synthetic demo only. Real financial series violate i.i.d. Gaussian")
    print("assumptions (trends, leakage, regime shifts, fat tails). Always test out-of-sample.")
    return 0 if (recovered and planted_pass) else 1


if __name__ == "__main__":
    raise SystemExit(main())
