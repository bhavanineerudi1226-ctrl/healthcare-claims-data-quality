
import pandas as pd

from quality import find_issues, profile


def test_claims_data_quality():
    df = pd.read_csv("claims.csv")

    metrics = profile(df)
    issues = find_issues(df)

    assert metrics["total_rows"] == 7
    assert metrics["rows_with_issues"] == 5
    assert metrics["clean_rows"] == 2
    assert metrics["duplicate_claim_ids"] == 1
    assert len(issues) == 5


def test_clean_claim_has_no_issues():
    df = pd.DataFrame([{
        "claim_id": "C100",
        "patient_id": "P100",
        "provider_id": "V100",
        "service_date": "2026-02-10",
        "amount": 100.00,
        "status": "approved"
    }])

    assert find_issues(df) == []
