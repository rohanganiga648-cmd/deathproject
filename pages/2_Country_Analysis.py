import streamlit as st
import plotly.express as px
from utils.common import get_data, sidebar_filters, page_header, metric_row, fmt_number, chart_layout, BLUE, PINK
from utils.calculations import aggregate_snapshot

df = get_data()
filtered, selected_country, year_range = sidebar_filters(df, "country")
page_header("Country Analysis", "Compare birth and death indicators for an individual country or across all countries.")

countries = sorted(df["location"].dropna().unique())
default_country = selected_country if selected_country != "All countries" else countries[0]
country = st.selectbox("Choose a country for detailed analysis", countries,
                       index=countries.index(default_country))
country_df = df[(df["location"] == country) & df["year"].between(*year_range)].copy()
if country_df.empty:
    st.warning("No data is available for this country in the selected year range.")
    st.stop()

latest = country_df.sort_values("year").iloc[-1]
metric_row([
    ("Population", fmt_number(latest["population"]), f"Year: {int(latest['year'])}"),
    ("Births", fmt_number(latest["births"]), None),
    ("Deaths", fmt_number(latest["deaths"]), None),
    ("Birth Rate", f'{latest["birth_rate_per_1000"]:.2f}', "per 1,000"),
    ("Death Rate", f'{latest["death_rate_per_1000"]:.2f}', "per 1,000"),
])
left, right = st.columns(2)
with left:
    fig = px.line(country_df, x="year", y="birth_rate_per_1000", markers=True,
                  color_discrete_sequence=[BLUE], labels={"birth_rate_per_1000":"Birth rate per 1,000"})
    st.plotly_chart(chart_layout(fig), use_container_width=True)
with right:
    fig = px.line(country_df, x="year", y="death_rate_per_1000", markers=True,
                  color_discrete_sequence=[PINK], labels={"death_rate_per_1000":"Death rate per 1,000"})
    st.plotly_chart(chart_layout(fig), use_container_width=True)

st.subheader("Country Statistics")
display_cols = ["year", "population", "births", "deaths", "birth_rate_per_1000",
                "death_rate_per_1000", "natural_change", "natural_growth_rate_per_1000",
                "fertility_rate", "life_expectancy", "median_age"]
st.dataframe(country_df[display_cols].sort_values("year", ascending=False),
             use_container_width=True, hide_index=True)
st.download_button("Download country data (CSV)", country_df.to_csv(index=False).encode("utf-8"),
                   file_name=f"{country.lower().replace(' ','_')}_birth_death_data.csv", mime="text/csv")
