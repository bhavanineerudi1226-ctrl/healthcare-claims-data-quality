
import pandas as pd

FIELDS = [
    "claim_id",
    "patient_id",
    "provider_id",
    "service_date",
    "amount",
    "status"
]


def find_issues(df):
    issues = []

    duplicate_ids = set(
        df.loc[
            df["claim_id"].notna()
            & df["claim_id"].duplicated(keep=False),
            "claim_id"
        ].astype(str)
    ) if "claim_id" in df.columns else set()

    for i, row in df.iterrows():
        problems = []

        for col in FIELDS:
            if (
                col not in df.columns
                or pd.isna(row.get(col))
                or str(row.get(col)).strip() == ""
            ):
                problems.append("missing_" + col)

        claim_id = row.get("claim_id")

        if pd.notna(claim_id) and str(claim_id) in duplicate_ids:
            problems.append("duplicate_claim_id")

        amount = pd.to_numeric(
            row.get("amount"), errors="coerce"
        )

        if pd.isna(amount):
            problems.append("invalid_amount")
        elif amount < 0:
            problems.append("negative_amount")

        service_date = pd.to_datetime(
            row.get("service_date"), errors="coerce"
        )

        if pd.isna(service_date):
            problems.append("invalid_service_date")

        if problems:
            issues.append({
                "row_number": int(i) + 2,
                "claim_id": claim_id if pd.notna(claim_id) else "",
                "issues": ";".join(problems)
            })

    return issues


def profile(df):
    total_rows = len(df)
    bad_rows = find_issues(df)

    duplicate_count = (
        int(df["claim_id"].duplicated().sum())
        if "claim_id" in df.columns else 0
    )

    return {
        "total_rows": total_rows,
        "rows_with_issues": len(bad_rows),
        "clean_rows": total_rows - len(bad_rows),
        "completeness_percent": round(
            100 * (total_rows - len(bad_rows)) / total_rows, 2
        ) if total_rows else 100,
        "duplicate_claim_ids": duplicate_count
    }
