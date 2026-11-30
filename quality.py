import pandas as pd
FIELDS=["claim_id","patient_id","provider_id","service_date","amount","status"]
def find_issues(df):
    issues=[]
    for i,row in df.iterrows():
        problems=[]
        for col in FIELDS:
            if col not in df or pd.isna(row.get(col)) or str(row.get(col)).strip()=="":
                problems.append("missing_"+col)
        try:
            if float(row.get("amount"))<0: problems.append("negative_amount")
        except (TypeError,ValueError): problems.append("invalid_amount")
        if pd.isna(pd.to_datetime(row.get("service_date"),errors="coerce")): problems.append("invalid_service_date")
        if problems: issues.append({"row_number":int(i)+2,"claim_id":row.get("claim_id",""),"issues":";".join(problems)})
    return issues
def profile(df):
    n=len(df); bad=find_issues(df)
    return {"total_rows":n,"rows_with_issues":len(bad),"clean_rows":n-len(bad),
            "completeness_percent":round(100*(n-len(bad))/n,2) if n else 100,
            "duplicate_claim_ids":int(df["claim_id"].duplicated().sum()) if "claim_id" in df else 0}
