import pandas as pd
import os

# -------------------------
# PATHS
# -------------------------
RAW_PATH = "data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv"
OUTPUT_PATH = "data/processed/clean_telco_churn.csv"

# -------------------------
# LOAD DATA
# -------------------------
df = pd.read_csv(RAW_PATH)

print("Initial Shape:", df.shape)

# -------------------------
# STANDARDIZE COLUMN NAMES
# -------------------------
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# -------------------------
# CLEAN TOTAL CHARGES
# (Contains blank spaces)
# -------------------------
df["totalcharges"] = df["totalcharges"].replace(" ", None)
df["totalcharges"] = pd.to_numeric(df["totalcharges"])

# -------------------------
# HANDLE NULLS
# -------------------------
df["totalcharges"] = df["totalcharges"].fillna(df["totalcharges"].median())

# -------------------------
# CLEAN TEXT VALUES
# -------------------------
object_cols = df.select_dtypes(include="object").columns

for col in object_cols:
    df[col] = df[col].str.strip()

# -------------------------
# FIX SENIOR CITIZEN
# -------------------------
df["seniorcitizen"] = df["seniorcitizen"].replace({
    0: "No",
    1: "Yes"
})

# -------------------------
# REMOVE DUPLICATES
# -------------------------
df = df.drop_duplicates()

# -------------------------
# VALIDATION CHECKS
# -------------------------
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicates:", df.duplicated().sum())

print("\nFinal Shape:", df.shape)

# -------------------------
# EXPORT CLEAN DATA
# -------------------------
os.makedirs("data/processed", exist_ok=True)
df.to_csv(OUTPUT_PATH, index=False)

print("\nClean data saved:", OUTPUT_PATH)