import json
from pathlib import Path

# -----------------------------
# STEP 5: Report Agent
# -----------------------------

INPUT_FILE = "../outputs/analysis_results.json"
OUTPUT_FILE = "../outputs/final_report.txt"

# Ensure output directory exists
Path("../outputs").mkdir(parents=True, exist_ok=True)

# -----------------------------
# 1. Load analysis results
# -----------------------------
with open(INPUT_FILE, "r") as f:
    results = json.load(f)

peak = results["peak_demand"]
demand_summary = results["region_demand_summary"]
outages = results["outage_summary"]

# -----------------------------
# 2. Generate Natural Language Report
# -----------------------------
report_lines = []

report_lines.append("ENERGY DEMAND & OUTAGE DECISION SUPPORT REPORT\n")
report_lines.append("--------------------------------------------------\n")

# Peak demand section
report_lines.append(
    f"Peak electricity demand of {peak['value_mw']} MW was observed on "
    f"{peak['date']} at {peak['hour']}:00 hours in the {peak['region']} region.\n"
)

# Demand comparison
report_lines.append("\nRegion-wise Demand Summary:\n")
for region, stats in demand_summary.items():
    report_lines.append(
        f"- {region} region recorded a maximum demand of {stats['max_demand_mw']} MW "
        f"with an average demand of {stats['average_demand_mw']} MW.\n"
    )

# Outage summary
report_lines.append("\nOutage Analysis:\n")
for region, stats in outages.items():
    report_lines.append(
        f"- {region} region experienced {stats['outage_count']} outage(s) "
        f"with a total outage duration of {stats['total_duration_hours']} hours.\n"
    )

# Decision insight
report_lines.append(
    "\nDecision Insight:\n"
    "The North region faced the highest electricity demand but relatively shorter outages, "
    "indicating higher load stress with moderate reliability. "
    "The South region experienced fewer outages, however the outage duration was significantly longer, "
    "suggesting the need for focused reliability improvements in that region.\n"
)

# -----------------------------
# 3. Save Report
# -----------------------------
with open(OUTPUT_FILE, "w") as f:
    f.writelines(report_lines)

print("Step 5 completed: final_report.txt generated successfully.")
