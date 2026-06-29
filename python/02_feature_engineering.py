import pandas as pd
import os

# -------------------------
# LOAD CLEAN DATA
# -------------------------
INPUT_PATH = "data/processed/clean_telco_churn.csv"
OUTPUT_PATH = "data/processed/engineered_telco_churn.csv"

df = pd.read_csv(INPUT_PATH)

# -------------------------
# 1. TENURE RISK BAND
# -------------------------
def tenure_band(x):
    if x <= 6:
        return "Critical Early"
    elif x <= 12:
        return "High Risk"
    elif x <= 24:
        return "Moderate"
    elif x <= 48:
        return "Stable"
    else:
        return "Loyal"

df["tenure_risk_band"] = df["tenure"].apply(tenure_band)

# -------------------------
# 2. CUSTOMER VALUE TIER
# -------------------------
def value_tier(x):
    if x < 30:
        return "Low"
    elif x < 70:
        return "Medium"
    elif x < 100:
        return "High"
    else:
        return "Premium"

df["customer_value_tier"] = df["monthlycharges"].apply(value_tier)

# -------------------------
# 3. REVENUE AT RISK
# Remaining revenue exposure
# -------------------------
df["revenue_at_risk"] = (
    df["monthlycharges"] * (24 - (df["tenure"] % 24))
)

# -------------------------
# 4. CHURN PRESSURE SCORE
# -------------------------
df["churn_pressure_score"] = (
    (df["monthlycharges"] * 0.35)
    + ((72 - df["tenure"]) * 0.45)
)

# -------------------------
# 5. SERVICE DEPENDENCY SCORE
# -------------------------
service_cols = [
    "phoneservice",
    "multiplelines",
    "internetservice",
    "onlinesecurity",
    "onlinebackup",
    "deviceprotection",
    "techsupport",
    "streamingtv",
    "streamingmovies"
]

df["service_dependency_score"] = 0

for col in service_cols:
    df["service_dependency_score"] += df[col].apply(
        lambda x: 1 if x not in ["No", "No internet service"] else 0
    )

# -------------------------
# 6. SERVICE STICKINESS SCORE
# -------------------------
df["service_stickiness_score"] = (
    df["service_dependency_score"] * 10
) + df["tenure"]

# -------------------------
# 7. CUSTOMER STABILITY SCORE
# -------------------------
df["customer_stability_score"] = (
    (df["tenure"] * 1.5)
    + (df["service_dependency_score"] * 5)
)

# -------------------------
# 8. RETENTION PRIORITY INDEX
# -------------------------
df["retention_priority_index"] = (
    df["revenue_at_risk"] * 0.5
    + df["churn_pressure_score"] * 0.3
    - df["customer_stability_score"] * 0.2
)

# -------------------------
# 9. HIGH-RISK HIGH-VALUE SEGMENT
# -------------------------
df["high_risk_high_value_segment"] = (
    (df["customer_value_tier"].isin(["High", "Premium"])) &
    (df["churn_pressure_score"] > df["churn_pressure_score"].median())
)

# -------------------------
# 10. CONTRACT VOLATILITY
# -------------------------
contract_map = {
    "Month-to-month": 100,
    "One year": 50,
    "Two year": 20
}

df["contract_volatility_score"] = df["contract"].map(contract_map)

# -------------------------
# EXPORT
# -------------------------
os.makedirs("data/processed", exist_ok=True)
df.to_csv(OUTPUT_PATH, index=False)

print("Engineered file saved:", OUTPUT_PATH)
print("Final Shape:", df.shape)
print(df.head())