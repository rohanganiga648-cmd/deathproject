# Birth Rate and Death Rate Analysis Dashboard

An interactive Streamlit dashboard for country-level birth, death and demographic analysis. It follows the supplied four-part project plan and uses the provided dataset.

## Features

- Overview KPIs and trend charts
- Country-level analysis and downloadable country data
- Trends, distributions and statistical summaries
- Fertility rate, life expectancy and median-age analysis
- Country and year-range filters
- Calculated death rate and natural growth indicators

## Dataset setup

The supplied source file has an `.xls` extension but is CSV text. It has been copied into `data/` as:

`data/birth_rate_project_under_10000.csv`

The application reads it using `pandas.read_csv()`.

## Calculations

- Death rate per 1,000 = deaths / population × 1,000
- Natural change = births − deaths
- Natural growth rate per 1,000 = birth rate − death rate

Aggregate rates are calculated from summed counts divided by summed population, rather than averaging country rates.

## Installation

Python 3.10 or newer is recommended.

```bash
python -m venv .venv

# Windows
.venv\\Scripts\\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Run

From the project root:

```bash
streamlit run app.py
```

Streamlit will print a local URL (normally http://localhost:8501).

## Project structure

```text
birth-death-dashboard/
├── app.py
├── requirements.txt
├── plan.md
├── README.md
├── data/
├── pages/
├── utils/
└── assets/
```

## Notes and limitations

The supplied dataset does not contain age-band population counts, male/female population splits or dependency ratio. Accordingly, the app does not display a population pyramid or dependency ratio. Regional comparisons are not fabricated where no reliable region field or documented mapping is present.
