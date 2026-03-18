"""
Lecture 01 – Descriptive Statistics
=====================================
Covers measures of central tendency and spread using NumPy and SciPy.
"""

import numpy as np
from scipy import stats


def describe_data(data):
    """Print a summary of descriptive statistics for a dataset."""
    data = np.array(data)
    print("=== Descriptive Statistics ===")
    print(f"N          : {len(data)}")
    print(f"Mean       : {np.mean(data):.4f}")
    print(f"Median     : {np.median(data):.4f}")
    mode_result = stats.mode(data, keepdims=True)
    print(f"Mode       : {mode_result.mode[0]} (count: {mode_result.count[0]})")
    print(f"Variance   : {np.var(data, ddof=1):.4f}")
    print(f"Std Dev    : {np.std(data, ddof=1):.4f}")
    print(f"Min        : {np.min(data):.4f}")
    print(f"Max        : {np.max(data):.4f}")
    q1, q3 = np.percentile(data, [25, 75])
    print(f"Q1         : {q1:.4f}")
    print(f"Q3         : {q3:.4f}")
    print(f"IQR        : {q3 - q1:.4f}")
    print(f"Skewness   : {stats.skew(data):.4f}")
    print(f"Kurtosis   : {stats.kurtosis(data):.4f}")


if __name__ == "__main__":
    # Example dataset
    sample = [12, 15, 14, 10, 18, 20, 14, 16, 13, 17, 14, 11, 19, 15, 16]
    describe_data(sample)
