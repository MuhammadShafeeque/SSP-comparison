"""
Statistical testing utilities for SSP forcing comparisons.
"""
import numpy as np
import xarray as xr
from scipy import stats


# ── Point-wise significance tests ──────────────────────────────────────────

def ttest_spatial(da_a: xr.DataArray, da_b: xr.DataArray,
                  dim: str = "time") -> tuple[xr.DataArray, xr.DataArray]:
    """
    Welch's t-test at every grid cell along *dim*.

    Returns (t_stat, p_value) as DataArrays on the remaining dimensions.
    """
    result = xr.apply_ufunc(
        lambda a, b: stats.ttest_ind(a, b, axis=-1, equal_var=False),
        da_a, da_b,
        input_core_dims=[[dim], [dim]],
        output_core_dims=[[], []],
        vectorize=True,
        dask="parallelized",
        output_dtypes=[float, float],
    )
    t_stat = result[0]
    p_value = result[1]
    t_stat.name = "t_stat"
    p_value.name = "p_value"
    return t_stat, p_value


def wilcoxon_spatial(da_a: xr.DataArray, da_b: xr.DataArray,
                     dim: str = "time") -> tuple[xr.DataArray, xr.DataArray]:
    """
    Wilcoxon signed-rank test at every grid cell along *dim*.
    Requires paired samples of equal length.

    Returns (statistic, p_value) as DataArrays.
    """
    def _wilcoxon_safe(a, b):
        try:
            res = stats.wilcoxon(a, b)
            return res.statistic, res.pvalue
        except ValueError:
            return np.nan, np.nan

    result = xr.apply_ufunc(
        _wilcoxon_safe,
        da_a, da_b,
        input_core_dims=[[dim], [dim]],
        output_core_dims=[[], []],
        vectorize=True,
        output_dtypes=[float, float],
    )
    return result[0], result[1]


# ── Multiple-testing correction ────────────────────────────────────────────

def fdr_correction(p_values: xr.DataArray, alpha: float = 0.05) -> xr.DataArray:
    """
    Benjamini-Hochberg FDR correction.

    Returns a boolean DataArray (True where significant after correction).
    """
    flat = p_values.values.ravel()
    valid = ~np.isnan(flat)
    n = valid.sum()
    if n == 0:
        return xr.DataArray(np.full_like(p_values.values, False, dtype=bool),
                            coords=p_values.coords, dims=p_values.dims)
    # Rank p-values
    order = np.argsort(flat[valid])
    ranks = np.empty_like(order)
    ranks[order] = np.arange(1, n + 1)

    threshold = ranks / n * alpha
    reject_flat = np.full(flat.shape, False)
    reject_flat[valid] = flat[valid] <= threshold

    # Ensure monotonicity (if rank k is rejected, so are all lower ranks)
    sorted_pvals = flat[valid][order]
    sorted_thresh = threshold[order]
    max_reject = 0
    for i in range(n):
        if sorted_pvals[i] <= sorted_thresh[i]:
            max_reject = i
    reject_sorted = np.zeros(n, dtype=bool)
    reject_sorted[: max_reject + 1] = True
    reject_flat[valid] = reject_sorted[np.argsort(order)]

    return xr.DataArray(reject_flat.reshape(p_values.shape),
                        coords=p_values.coords, dims=p_values.dims,
                        name="fdr_significant")


# ── Effect sizes ───────────────────────────────────────────────────────────

def cohens_d(a: np.ndarray, b: np.ndarray) -> float:
    """Compute Cohen's d for two independent samples."""
    na, nb = len(a), len(b)
    pooled_std = np.sqrt(((na - 1) * np.var(a, ddof=1) +
                          (nb - 1) * np.var(b, ddof=1)) / (na + nb - 2))
    if pooled_std == 0:
        return 0.0
    return (np.mean(b) - np.mean(a)) / pooled_std


def cohens_d_spatial(da_a: xr.DataArray, da_b: xr.DataArray,
                     dim: str = "time") -> xr.DataArray:
    """Cohen's d at every grid cell along *dim*."""
    return xr.apply_ufunc(
        lambda a, b: cohens_d(a, b),
        da_a, da_b,
        input_core_dims=[[dim], [dim]],
        vectorize=True,
        output_dtypes=[float],
    )


# ── Confidence intervals ──────────────────────────────────────────────────

def mean_ci(x: np.ndarray, confidence: float = 0.95) -> tuple[float, float, float]:
    """
    Return (mean, lower_bound, upper_bound) for a 1-D array.
    """
    n = len(x)
    m = np.nanmean(x)
    se = stats.sem(x, nan_policy="omit")
    h = se * stats.t.ppf((1 + confidence) / 2, n - 1)
    return m, m - h, m + h


def diff_ci(a: np.ndarray, b: np.ndarray,
            confidence: float = 0.95) -> tuple[float, float, float]:
    """
    Confidence interval for the mean difference (b − a) using Welch's t.
    Returns (mean_diff, lower, upper).
    """
    diff = np.mean(b) - np.mean(a)
    va, vb = np.var(a, ddof=1) / len(a), np.var(b, ddof=1) / len(b)
    se = np.sqrt(va + vb)
    if se == 0:
        return diff, diff, diff
    # Welch-Satterthwaite degrees of freedom
    denom = va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1)
    if denom == 0:
        df = len(a) + len(b) - 2
    else:
        df = (va + vb) ** 2 / denom
    h = se * stats.t.ppf((1 + confidence) / 2, df)
    return diff, diff - h, diff + h


# ── Summary helper ─────────────────────────────────────────────────────────

def comparison_table(values_a: np.ndarray, values_b: np.ndarray,
                     label_a: str = "A", label_b: str = "B") -> dict:
    """
    One-row summary comparing two 1-D samples: means, difference, CI,
    t-test, Wilcoxon, Cohen's d.
    """
    a, b = np.asarray(values_a).ravel(), np.asarray(values_b).ravel()
    t_stat, t_pval = stats.ttest_ind(a, b, equal_var=False)
    try:
        w_stat, w_pval = stats.mannwhitneyu(a, b, alternative="two-sided")
    except ValueError:
        w_stat, w_pval = np.nan, np.nan
    d_val = cohens_d(a, b)
    m_diff, ci_lo, ci_hi = diff_ci(a, b)
    return {
        f"Mean {label_a}": np.mean(a),
        f"Mean {label_b}": np.mean(b),
        "Diff (B−A)": m_diff,
        "95% CI low": ci_lo,
        "95% CI high": ci_hi,
        "Welch t": t_stat,
        "p (t-test)": t_pval,
        "Mann-Whitney U": w_stat,
        "p (MW)": w_pval,
        "Cohen d": d_val,
    }
