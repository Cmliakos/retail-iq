# Dataset Source

## Dataset Overview

RetailIQ utilizes the Superstore Sales dataset provided by Tableau through its Tableau Public Sample Data platform.

The dataset represents a fictitious retail company and contains information related to customer orders, products, sales, profits, discounts, shipping, geographic regions, and order returns.

The dataset consists of three worksheets:

- **Orders:** Transaction-level sales and order line item data.
- **People:** Regional manager assignments.
- **Returns:** Order IDs associated with returned orders.

## Original Source

- **Dataset Name:** Superstore Sales
- **Publisher:** Tableau
- **Distribution Platform:** Tableau Public
- **Source Page:** [Tableau Public Sample Data](https://public.tableau.com/app/learn/sample-data)
- **Direct Download:** [Superstore Sales Dataset (.xls)](https://public.tableau.com/app/sample-data/sample_-_superstore.xls)

## Acquisition Details

- **Acquisition Date:** December 1, 2026
- **Acquisition Method:** Direct download from Tableau Public
- **Original Filename:** `sample_-_superstore.xls`
- **Local Filename:** `sample_superstore.xls`
- **File Format:** Microsoft Excel (.xls)
- **Order Date Range:** January 3, 2023 – December 30, 2026
- **Total Worksheets:** 3
- **Total Order Line Items:** 10,194
- **Total Unique Orders:** 5,111

## Dataset Purpose

The Superstore Sales dataset was selected for RetailIQ because it provides a realistic retail business scenario suitable for analyzing sales performance, profitability, customer behavior, product performance, regional performance, and order returns.

The dataset will support the development of a relational PostgreSQL database, Python ETL pipeline, SQL analytical queries, interactive Power BI dashboards, and a full-stack business intelligence application.

A primary analytical objective is to investigate the relationship between revenue growth and profitability, identify potential causes of financial underperformance, and provide actionable business recommendations based on the findings.

## Licensing and Usage Rights

The Superstore Sales dataset is publicly available for download through Tableau Public. However, research conducted during dataset acquisition did not identify an explicit dataset-specific license governing its use and redistribution.

RetailIQ uses the dataset for local development, educational analysis, and software testing. The original dataset will not be redistributed through the project's GitHub repository.

Commercial usage and redistribution permissions remain unverified. Developers must obtain the dataset directly from its original source.

The following official resources were identified during licensing research:

- [Tableau Software Site Usage Agreement](https://www.tableau.com/tos)
- [Tableau Legal Center](https://www.tableau.com/legal)
- [Tableau End-User License Agreement](https://www.tableau.com/legal/eula)

## Attribution

The Superstore Sales dataset is provided by Tableau through its Tableau Public Sample Data platform.

RetailIQ acknowledges Tableau as the original dataset provider and does not claim ownership of the source dataset.

Dataset: Superstore Sales

Provider: Tableau

Source: Tableau Public Sample Data

RetailIQ is an independent project and is not affiliated with or endorsed by Tableau.

## Data Storage

The original dataset is stored locally within the project directory at:

`data/raw/sample_superstore.xls`

The raw dataset is excluded from version control through the project's `.gitignore` configuration to prevent unauthorized redistribution.

The original workbook will remain unchanged to preserve source data integrity and ensure reproducibility. Cleaned and transformed datasets will be stored separately in the `data/processed/` directory when applicable.

## Reproduction Instructions

To obtain the dataset and reproduce the initial data exploration:

1. Clone the RetailIQ GitHub repository.
2. Download the Superstore Sales dataset directly from Tableau Public.
3. Rename the downloaded file to `sample_superstore.xls`.
4. Place the file in the data/raw/ directory.
5. Create and activate a Python virtual environment.
6. Install the required Python dependencies.
7. Execute the data exploration script.

For macOS and Linux, run the following commands from the project root directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/explore_data.py
```

The exploration script performs workbook inspection, data quality assessment, descriptive statistical analysis, business KPI calculations, and worksheet relationship validation.

Dataset contents may change if Tableau updates the source workbook. The results documented in RetailIQ reflect the version acquired during initial project development.