
from pathlib import Path

import pandas as pd
from quality import profile, find_issues

ROOT = Path(__file__).parent
OUTPUT = ROOT / "output"
OUTPUT.mkdir(exist_ok=True)

# Read the claims CSV from the project root
df = pd.read_csv(ROOT / "claims.csv")

# Analyze data quality
metrics = profile(df)
issues = find_issues(df)

# Save row-level issues
pd.DataFrame(
    issues,
    columns=["row_number", "claim_id", "issues"]
).to_csv(OUTPUT / "row_issues.csv", index=False)

# Generate HTML report
rows = "".join(
    f"<tr><td>{key}</td><td>{value}</td></tr>"
    for key, value in metrics.items()
)

html = (
    "<h1>Healthcare Claims Data Quality Report</h1>"
    "<p>Independent portfolio demo using synthetic data only.</p>"
    "<table border='1'>"
    "<tr><th>Metric</th><th>Value</th></tr>"
    + rows +
    "</table>"
)

(OUTPUT / "quality_report.html").write_text(
    html,
    encoding="utf-8"
)

print("Healthcare Claims Data Quality Monitor completed!")
print(metrics)
print(f"Total issues found: {len(issues)}")
print(f"Reports saved in: {OUTPUT}")

