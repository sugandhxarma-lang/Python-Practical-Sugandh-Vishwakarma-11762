# Name: Sugandh Vishwakarma
# Roll Number: 11762
# Unit: Unit 4
# Question Number: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np


def main():
    np.random.seed(42)

    # 1. Create a 1D array of 120 random sales values and reshape
    raw_data = np.random.uniform(100, 1000, size=120).round(2)
    matrix_30x4 = raw_data.reshape(30, 4)
    weekly_3x10x4 = raw_data.reshape(3, 10, 4)

    stores = ["Store_A", "Store_B", "Store_C", "Store_D"]

    print("=== 30-Day x 4-Store Sales Matrix ===")
    print(f"Shape (30, 4): {matrix_30x4.shape}")
    print(f"Shape (3, 10, 4) [3 ten-day periods]: {weekly_3x10x4.shape}")

    # 2. Row-wise (daily) and column-wise (store) statistics
    store_sum = np.sum(matrix_30x4, axis=0)
    store_mean = np.mean(matrix_30x4, axis=0)
    store_std = np.std(matrix_30x4, axis=0)
    best_day_per_store = np.argmax(matrix_30x4, axis=0) + 1

    print("\n--- Store-Wise Statistics ---")
    for i, name in enumerate(stores):
        print(
            f"{name}: Total={store_sum[i]:,.2f} | Mean={store_mean[i]:.2f} | "
            f"Std={store_std[i]:.2f} | Best Day=Day {best_day_per_store[i]}"
        )

    # 3. Specific slice: First 10-day period for Store_A and Store_B
    slice_p1 = weekly_3x10x4[0, :, :2]
    print("\n--- Period 1 Slice (Days 1-10, Store_A & Store_B) ---")
    print(slice_p1)

    # 4. Boolean indexing: Outliers above 90th percentile
    p90 = np.percentile(matrix_30x4, 90)
    outliers = matrix_30x4[matrix_30x4 > p90]
    print(f"\n90th Percentile Threshold: {p90:.2f}")
    print(f"Outliers (> 90th percentile, count={len(outliers)}): {outliers}")

    # 5. Broadcasting: Percentage share of each store per day
    daily_totals = np.sum(matrix_30x4, axis=1, keepdims=True)
    pct_share = (matrix_30x4 / daily_totals) * 100
    print("\n--- First 3 Days Percentage Share (Broadcasting) ---")
    print(np.round(pct_share[:3], 2))

    # 6. Inject invalid values (NaN) and replace with column medians
    cleaned = matrix_30x4.copy()
    cleaned[2, 1] = np.nan
    cleaned[10, 3] = np.nan
    col_medians = np.nanmedian(cleaned, axis=0)
    nan_indices = np.where(np.isnan(cleaned))
    cleaned[nan_indices] = np.take(col_medians, nan_indices[1])

    print("\n--- Invalid Value Imputation (Masked Medians) ---")
    print(f"Remaining NaN values after cleaning: {np.isnan(cleaned).sum()}")
    print(f"Replaced (2,1) with Store_B median: {cleaned[2, 1]:.2f}")
    print(f"Replaced (10,3) with Store_D median: {cleaned[10, 3]:.2f}")


if __name__ == "__main__":
    main()
