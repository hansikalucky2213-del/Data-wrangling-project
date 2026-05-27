"""
=============================================================
  DATA CLEANING SCRIPT — Delivery Dataset
  Task 1: Data Immersion & Wrangling
=============================================================
  Input  : raw_data.csv
  Output : cleaned_data.csv

  Steps:
    1. Load & Inspect
    2. Remove Duplicates
    3. Standardize Date Format
    4. Fix City Casing
    5. Handle Missing Values
    6. Handle Outliers
    7. Feature Engineering (new column: is_late)
    8. Save Cleaned Data
=============================================================
"""

import pandas as pd
import numpy as np

# ── 1. LOAD DATA ──────────────────────────────────────────
print("=" * 55)
print("  DELIVERY DATASET — DATA CLEANING")
print("=" * 55)

df = pd.read_csv("raw_data.csv")

print(f"\n✅ Data Loaded Successfully")
print(f"   Shape: {df.shape[0]} rows × {df.shape[1]} columns")

# ── 2. INITIAL PROFILING ──────────────────────────────────
print("\n📊 INITIAL DATA PROFILE")
print("-" * 40)
print(f"Total Records     : {len(df)}")
print(f"Total Columns     : {df.shape[1]}")
print(f"\nMissing Values per Column:")
print(df.isnull().sum())
print(f"\nDuplicate Rows    : {df.duplicated().sum()}")
print(f"Duplicate Order IDs: {df.duplicated(subset='order_id').sum()}")

# ── 3. REMOVE DUPLICATES ─────────────────────────────────
print("\n🔧 STEP 1: Removing Duplicates")
before = len(df)
df = df.drop_duplicates(subset="order_id", keep="first")
after = len(df)
print(f"   Removed {before - after} duplicate row(s). Records now: {after}")

# ── 4. STANDARDIZE DATE FORMAT ───────────────────────────
print("\n🔧 STEP 2: Standardizing order_date to YYYY-MM-DD")

def parse_date(date_str):
    """Parse dates in multiple formats."""
    for fmt in ("%Y-%m-%d", "%d-%m-%Y"):
        try:
            return pd.to_datetime(date_str, format=fmt)
        except (ValueError, TypeError):
            continue
    return pd.NaT

df["order_date"] = df["order_date"].apply(parse_date)
df["order_date"] = df["order_date"].dt.strftime("%Y-%m-%d")
print(f"   ✅ All dates standardized.")

# ── 5. FIX CITY CASING ───────────────────────────────────
print("\n🔧 STEP 3: Fixing city column casing")
before_unique = df["city"].nunique()
df["city"] = df["city"].str.strip().str.title()
after_unique = df["city"].nunique()
print(f"   Unique city values before: {before_unique} → after: {after_unique}")
print(f"   Cities: {sorted(df['city'].unique().tolist())}")

# ── 6. HANDLE MISSING VALUES ─────────────────────────────
print("\n🔧 STEP 4: Handling Missing Values")

# delivery_time_mins — impute with MEDIAN
median_time = df["delivery_time_mins"].median()
missing_time = df["delivery_time_mins"].isnull().sum()
df["delivery_time_mins"] = df["delivery_time_mins"].fillna(median_time)
print(f"   delivery_time_mins: {missing_time} nulls filled with median ({median_time:.0f} mins)")

# rating — impute with MEAN
mean_rating = round(df["rating"].mean(), 2)
missing_rating = df["rating"].isnull().sum()
df["rating"] = df["rating"].fillna(mean_rating)
print(f"   rating: {missing_rating} nulls filled with mean ({mean_rating})")

# ── 7. HANDLE OUTLIERS ───────────────────────────────────
print("\n🔧 STEP 5: Handling Outliers in delivery_time_mins")
cap = 180
outlier_mask = df["delivery_time_mins"] > cap
outlier_count = outlier_mask.sum()
df.loc[outlier_mask, "delivery_time_mins"] = cap
print(f"   {outlier_count} outlier(s) capped at {cap} mins")
print(f"   Max delivery time now: {df['delivery_time_mins'].max()} mins")

# ── 8. FEATURE ENGINEERING ───────────────────────────────
print("\n🔧 STEP 6: Feature Engineering — Adding 'is_late' column")
df["is_late"] = df["delivery_time_mins"] > 60
late_count = df["is_late"].sum()
print(f"   'is_late' = True if delivery_time_mins > 60 mins")
print(f"   Late deliveries: {late_count} out of {len(df)} ({100*late_count/len(df):.1f}%)")

# ── 9. RESET INDEX ───────────────────────────────────────
df = df.reset_index(drop=True)

# ── 10. FINAL SUMMARY ────────────────────────────────────
print("\n📋 FINAL CLEANED DATASET SUMMARY")
print("-" * 40)
print(f"Total Records     : {len(df)}")
print(f"Total Columns     : {df.shape[1]}")
print(f"Remaining Nulls   : {df.isnull().sum().sum()}")
print(f"Remaining Dupes   : {df.duplicated(subset='order_id').sum()}")
print(f"\nData Types:\n{df.dtypes}")

# ── 11. SAVE CLEANED DATA ────────────────────────────────
output_file = "cleaned_data.csv"
df.to_csv(output_file, index=False)

print(f"\n✅ Cleaned data saved to → {output_file}")
print("=" * 55)
