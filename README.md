# Healthcare Claims Data Quality Monitor

An independent Data Engineering portfolio project that analyzes synthetic healthcare claims data, identifies data quality issues, and generates quality reports.

## Project Overview

This project uses Python and Pandas to evaluate healthcare claims data and identify common data quality problems, including missing fields, duplicate claim IDs, invalid service dates, and invalid claim amounts.

## Key Features

- Data quality validation
- Missing value detection
- Duplicate claim identification
- Invalid date detection
- Invalid and negative amount detection
- Data profiling and completeness metrics
- Automated testing with Pytest
- HTML quality report generation
- CSV issue report generation

## Technologies

- Python
- Pandas
- SQL concepts
- CSV
- HTML
- Pytest
- GitHub Actions

## Project Structure

```text
healthcare-claims-data-quality/
├── claims.csv
├── monitor.py
├── quality.py
├── test_quality.py
├── requirements.txt
├── README.md
├── .gitignore
└── output/
    ├── quality_report.html
    └── row_issues.csv
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the monitor:

```bash
python monitor.py
```

Run automated tests:

```bash
python -m pytest -v
```

## Sample Results

- Total claims: 7
- Clean claims: 2
- Claims with issues: 5
- Data completeness: 28.57%
- Duplicate claim IDs: 1

## Generated Reports

- `quality_report.html` – Data quality summary.
- `row_issues.csv` – Row-level data quality issues.

## Testing

Automated tests verify data quality validation and clean claim processing.

Current local test result: 2 passed.

## Disclaimer

This project uses synthetic sample data only. It is an independent portfolio demonstration and does not contain real patient or healthcare information.
