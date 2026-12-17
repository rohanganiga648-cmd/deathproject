# Birth Rate and Death Rate Analysis Dashboard
## Part-by-Part Execution Plan

Build the project in **4 parts**. Complete and test each part before moving to the next. The final dashboard should follow the supplied reference images while displaying real values from the supplied dataset.

## Technology
- Python
- Streamlit — dashboard and navigation
- Pandas and NumPy — data loading and calculations
- Plotly — interactive charts

Install dependencies:

```bash
pip install -r requirements.txt
```

## Dataset notes
Input file: `birth_rate_project_under_10000.csv.xls`

The uploaded file has a `.xls` extension but contains CSV-formatted text. Load it using `pd.read_csv()`, not `pd.read_excel()`.

Inspected dataset profile: approximately 8,058 records, 14 columns, 237 countries/areas, and years 1990–2023.

Useful fields include `location`, `iso3`, `year`, `population`, `births`, `deaths`, `fertility_rate`, `life_expectancy`, `median_age`, and `birth_rate_per_1000`.

The dataset has no separate death-rate column. Calculate:

```python
death_rate_per_1000 = deaths / population * 1000
natural_change = births - deaths
natural_growth_rate_per_1000 = birth_rate_per_1000 - death_rate_per_1000
```

Only calculate rates when population is greater than zero. Natural change excludes migration.

---

# Part 1 — Project Setup and Data Preparation

### Goal
Set up the project, load the dataset and prepare clean data for every dashboard page.

### Tasks
1. Create the project folders and starter files.
2. Place the dataset in the `data/` folder.
3. Load the CSV-formatted file with Pandas `read_csv()`.
4. Inspect columns and convert numeric fields to numeric types.
5. Validate population values before calculating rates.
6. Calculate death rate, natural change and natural growth rate.
7. Check duplicate country/year records and invalid values.
8. Add Streamlit caching for the processed dataset.

### Files
```text
app.py
utils/data_loader.py
utils/calculations.py
data/birth_rate_project_under_10000.csv
```

### Completion test
- The app starts without errors.
- The dataset loads and displays its row count, columns, countries and year range.
- Derived calculations are available and validated.
- Invalid or unavailable data is handled with clear messages.

**Finish and test Part 1 before creating dashboard charts.**

---

# Part 2 — Overview Dashboard and Country Analysis

### Goal
Build the main dashboard layout and country comparison page to match the reference design.

### Tasks

**A. Shared layout**
1. Create a dark navy sidebar and navigation.
2. Add Overview, Country Analysis, Trends & Statistics, Demographics and About sections.
3. Create a light background, KPI cards and reusable chart containers.
4. Add country and year filters where appropriate.
5. Use blue for birth rate, pink for death rate, purple accents and green for positive natural growth.

**B. Overview page**

Create KPI cards for:
- Total population
- Total births
- Total deaths
- Birth rate per 1,000
- Calculated death rate per 1,000
- Natural growth rate per 1,000

Create charts for:
- Birth rate vs. death rate over time
- Population trend
- Country comparison
- Key insights based on selected data

**C. Country Analysis page**

Create:
- Country and year selectors
- Birth rate vs. death rate comparison chart
- Country statistics table
- Population and natural growth indicators
- Optional country map using ISO3 codes, if map rendering is reliable

### Files
```text
app.py
pages/1_Overview.py
pages/2_Country_Analysis.py
utils/charts.py
assets/style.css
```

### Completion test
- Sidebar navigation works.
- KPI cards use actual dataset values.
- Country/year selections update charts and tables.
- Units are consistent and clearly labelled.
- Layout is visually close to the reference images.

---

# Part 3 — Trends, Statistics and Demographics

### Goal
Complete the remaining analysis pages using only indicators available in the dataset.

### Tasks

**A. Trends & Statistics**
- Historical birth-rate line chart
- Historical calculated death-rate line chart
- Population trend chart
- Birth/death rate distribution chart
- Statistical summary: mean, median, standard deviation, minimum and maximum
- Key statistical insights for the selected country or year range

**B. Demographics**
- Fertility rate KPI and country comparison
- Life expectancy KPI and country comparison
- Median age KPI and country comparison
- Population trend chart

### Files
```text
pages/3_Trends_Statistics.py
pages/4_Demographics.py
utils/charts.py
```

### Data limitations
The supplied dataset does not contain age-band population counts, male/female population counts or dependency ratio. Therefore, do not create a population pyramid, male/female age distribution or dependency-ratio chart from this dataset alone. Add these only if an appropriate additional dataset is supplied.

Do not invent regional categories if no reliable region field or documented mapping is available.

### Completion test
- Trend charts cover the available years.
- Statistical summaries identify which records they describe.
- Demographic visuals use only available fields.
- Filters update all relevant charts correctly.

---

# Part 4 — Integration, Styling, Testing and Delivery

### Goal
Connect all pages, polish the design and prepare the project for demonstration.

### Tasks
1. Confirm all pages use the same processed dataset and calculations.
2. Make filters consistent across pages where appropriate.
3. Refine colors, spacing, typography, icons, cards and chart layouts.
4. Add chart titles, axis labels, units, legends and hover details.
5. Check the layout on smaller screens.
6. Test empty selections and missing country/year combinations.
7. Verify death rate using `deaths / population * 1000`.
8. Verify aggregate rates using summed counts and population, not an unweighted average of country rates.
9. Add an About page explaining the project, dataset and calculations.
10. Write a README with setup and run instructions.

### Files
```text
pages/5_About.py
README.md
app.py
assets/style.css
```

### Final testing checklist
- [ ] App starts with `streamlit run app.py`.
- [ ] Dataset loads from the `data/` folder.
- [ ] All navigation sections work.
- [ ] KPI cards and charts show real dataset values.
- [ ] Country and year filters work.
- [ ] Death-rate calculation is correct.
- [ ] Unsupported demographic indicators are not displayed.
- [ ] Charts have readable labels and units.
- [ ] Valid filter selections do not crash the app.
- [ ] README explains setup and execution.

---

## Final Project Structure

```text
birth-death-dashboard/
├── app.py
├── requirements.txt
├── plan.md
├── README.md
├── data/
│   └── birth_rate_project_under_10000.csv
├── pages/
│   ├── 1_Overview.py
│   ├── 2_Country_Analysis.py
│   ├── 3_Trends_Statistics.py
│   ├── 4_Demographics.py
│   └── 5_About.py
├── utils/
│   ├── data_loader.py
│   ├── calculations.py
│   └── charts.py
└── assets/
    └── style.css
```

## Execution Order

1. **Part 1:** Prepare the data and confirm calculations.
2. **Part 2:** Build Overview and Country Analysis.
3. **Part 3:** Build Trends, Statistics and Demographics.
4. **Part 4:** Integrate, style, test and document the project.

At the end of each part, run the application and fix errors before starting the next part. This makes the project easier to build, test and debug.
