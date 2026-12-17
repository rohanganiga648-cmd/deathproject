import streamlit as st
import plotly.express as px
from utils.common import get_data, sidebar_filters, page_header, metric_row, chart_layout, BLUE, PURPLE, GREEN

df = get_data()
filtered, selected_country, year_range = sidebar_filters(df, "demographics")
page_header("Demographics", "Explore fertility, life expectancy and median age using indicators available in the dataset.")
if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

latest_year = int(filtered["year"].max())
latest = filtered[filtered["year"] == latest_year]
metric_row([
    ("Average Fertility Rate", f'{latest["fertility_rate"].mean():.2f}', f"Year: {latest_year}"),
    ("Average Life Expectancy", f'{latest["life_expectancy"].mean():.1f} yrs', None),
    ("Average Median Age", f'{latest["median_age"].mean():.1f} yrs', None),
    ("Countries / Areas", f'{latest["location"].nunique():,}', "In selected year"),
])

choices = {
    "Fertility Rate": "fertility_rate",
    "Life Expectancy (years)": "life_expectancy",
    "Median Age (years)": "median_age",
}
metric_label = st.selectbox("Choose demographic indicator", list(choices))
metric = choices[metric_label]
year_data = latest.sort_values(metric, ascending=False).head(15)
fig = px.bar(year_data.sort_values(metric), x=metric, y="location", orientation="h",
             color=metric, color_continuous_scale="Purples",
             labels={metric:metric_label,"location":"Country / Area"})
st.plotly_chart(chart_layout(fig, 480), use_container_width=True)

annual = filtered.groupby("year", as_index=False).agg(
    fertility_rate=("fertility_rate","mean"),
    life_expectancy=("life_expectancy","mean"),
    median_age=("median_age","mean"),
)
trend_metric = st.selectbox("Demographic trend", list(choices), key="demo_trend")
fig = px.line(annual, x="year", y=choices[trend_metric], markers=True,
              color_discrete_sequence=[PURPLE],
              labels={choices[trend_metric]:trend_metric,"year":"Year"})
st.plotly_chart(chart_layout(fig, 330), use_container_width=True)

st.info("Age-band population counts, male/female population splits and dependency ratio are not present in the supplied dataset. A population pyramid and dependency-ratio chart are therefore intentionally not shown.")
