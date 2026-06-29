import pandas as pd
from sqlalchemy import create_engine
import os

# -------------------------
# PostgreSQL Connection
# -------------------------
USERNAME = "postgres"
PASSWORD = "722004"
HOST = "localhost"
PORT = "5432"
DATABASE = "telecom_churn_intelligence"

engine = create_engine(
    f"postgresql://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"
)

# -------------------------
# Output folder
# -------------------------
OUTPUT_FOLDER = "data/tableau"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# -------------------------
# Export View 1
# Executive Dashboard
# -------------------------
query1 = "SELECT * FROM vw_executive_retention_command"
df1 = pd.read_sql(query1, engine)
df1.to_csv(
    f"{OUTPUT_FOLDER}/executive_retention_command.csv",
    index=False
)

# -------------------------
# Export View 2
# Diagnostic Dashboard
# -------------------------
query2 = "SELECT * FROM vw_churn_risk_intelligence"
df2 = pd.read_sql(query2, engine)
df2.to_csv(
    f"{OUTPUT_FOLDER}/churn_risk_intelligence.csv",
    index=False
)

# -------------------------
# Export View 3
# Action Dashboard
# -------------------------
query3 = "SELECT * FROM vw_retention_action_board"
df3 = pd.read_sql(query3, engine)
df3.to_csv(
    f"{OUTPUT_FOLDER}/retention_action_board.csv",
    index=False
)

print("Export complete.")
print(df1.shape)
print(df2.shape)
print(df3.shape)