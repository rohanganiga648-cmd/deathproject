import streamlit as st
from utils.common import get_data, page_header

df = get_data()
page_header("About the Project", "Birth Rate and Death Rate Analysis Dashboard")
st.markdown("""
### Project purpose
This dashboard explores birth rates, calculated death rates, population change and demographic indicators across countries and years.

### Dataset
The application uses the supplied country-year dataset. It includes population, births, deaths, fertility rate, life expectancy, median age and birth rate per 1,000 people.

### Calculations
- **Death rate per 1,000** = deaths / population × 1,000
- **Natural change** = births − deaths
- **Natural growth rate per 1,000** = birth rate − death rate

Natural change excludes migration. Population change may also be affected by net migration.

### Data limitations
The dataset does not include age-band population counts, sex-disaggregated population or dependency ratio. The dashboard does not fabricate these measures or infer regional groupings without a documented mapping.

### Technology
Python · Streamlit · Pandas · NumPy · Plotly
""")
st.divider()
c1,c2,c3 = st.columns(3)
c1.metric("Records", f"{len(df):,}")
c2.metric("Countries / Areas", f"{df['location'].nunique():,}")
c3.metric("Year coverage", f"{df['year'].min()}–{df['year'].max()}")
