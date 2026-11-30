from pathlib import Path
import pandas as pd
from src.quality import profile, find_issues
ROOT=Path(__file__).parent
out=ROOT/"output"; out.mkdir(exist_ok=True)
df=pd.read_csv(ROOT/"data"/"claims.csv")
metrics=profile(df); issues=find_issues(df)
pd.DataFrame(issues).to_csv(out/"row_issues.csv",index=False)
rows="".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k,v in metrics.items())
(out/"quality_report.html").write_text("<h1>Claims Data Quality Report</h1><p>Synthetic demo data</p><table border='1'><tr><th>Metric</th><th>Value</th></tr>"+rows+"</table>",encoding="utf-8")
print(metrics)
