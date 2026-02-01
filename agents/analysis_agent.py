import pandas as pd
import json
from pathlib import Path

# -----------------------------
# STEP 4: Analysis Agent
# -----------------------------

# File paths
ENERGY_FILE = "../data/processed/energy_clean.csv"
OUTAGE_FILE = "../data/processed/outage_clean.csv"
OUTPUT_FILE = "../outputs/analysis_results.json"

# Ensure output directory exists
Path("../outputs").mkdir(parents=True, exist_ok=True)

# -----------------------------
# 1. Load processed data
# -----------------------------
energy_df = pd.read_csv(ENERGY_FILE)
outage_df = pd.read_csv(OUTAGE_FILE)

# -----------------------------
# 2. Peak Demand Analysis
# -----------------------------
peak_row = energy_df.loc[energy_df["demand_mw"].idxmax()]

peak_demand_result = {
    "value_mw": float(peak_row["demand_mw"]),
    "date": peak_row["date"],
    "hour": int(peak_row["hour"]),
    "region": peak_row["region"]
}

# -----------------------------
# 3. Region-wise Demand Summary
# -----------------------------
region_summary = {}

for region, group in energy_df.groupby("region"):
    region_summary[region] = {
        "max_demand_mw": float(group["demand_mw"].max()),
        "average_demand_mw": round(group["demand_mw"].mean(), 2)
    }

# -----------------------------
# 4. Outage Summary
# -----------------------------
outage_summary = {}

for region, group in outage_df.groupby("region"):
    outage_summary[region] = {
        "outage_count": int(group["outage_count"].sum()),
        "total_duration_hours": float(group["outage_duration_hours"].sum())
    }

# -----------------------------
# 5. Combine Results
# -----------------------------
analysis_results = {
    "peak_demand": peak_demand_result,
    "region_demand_summary": region_summary,
    "outage_summary": outage_summary
}

# -----------------------------
# 6. Save Output
# -----------------------------
with open(OUTPUT_FILE, "w") as f:
    json.dump(analysis_results, f, indent=4)

print("Step 4 completed: analysis_results.json generated successfully.")
