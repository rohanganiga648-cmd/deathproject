import streamlit as st
import plotly.express as px
from utils.common import get_data, sidebar_filters, page_header, chart_layout, BLUE, PINK, PURPLE
from utils.calculations import aggregate_by_year

df = get_data()
filtered, selected_country, year_range = sidebar_filters(df, "trends")
page_header("Trends & Statistics", "Long-term patterns, distributions and statistical summaries.")
if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

annual = aggregate_by_year(filtered)
fig = px.line(annual, x="year", y=["birth_rate_per_1000","death_rate_per_1000"],
              markers=True, color_discrete_sequence=[BLUE,PINK],
              labels={"value":"Rate per 1,000 people","variable":"Indicator","year":"Year"})
fig.for_each_trace(lambda t: t.update(name="Birth Rate" if "birth_rate" in t.name else "Death Rate"))
st.plotly_chart(chart_layout(fig, 390), use_container_width=True)

fig = px.bar(annual, x="year", y="population", color_discrete_sequence=[PURPLE],
             labels={"population":"Population","year":"Year"})
st.plotly_chart(chart_layout(fig, 320), use_container_width=True)

st.subheader("Rate Distribution")
dist = filtered.melt(id_vars=["location","year"],
                     value_vars=["birth_rate_per_1000","death_rate_per_1000"],
                     var_name="Indicator", value_name="Rate per 1,000")
dist["Indicator"] = dist["Indicator"].map({
    "birth_rate_per_1000":"Birth Rate", "death_rate_per_1000":"Death Rate"
})
fig = px.box(dist, x="Indicator", y="Rate per 1,000",
             color="Indicator", color_discrete_sequence=[BLUE,PINK], points="outliers")
st.plotly_chart(chart_layout(fig, 330), use_container_width=True)

st.subheader("Statistical Summary")
summary_cols = ["birth_rate_per_1000","death_rate_per_1000","population","fertility_rate",
                "life_expectancy","median_age"]
summary = filtered[summary_cols].describe().T.reset_index().rename(columns={"index":"Indicator"})
summary["Indicator"] = summary["Indicator"].replace({
    "birth_rate_per_1000":"Birth rate per 1,000",
    "death_rate_per_1000":"Death rate per 1,000",
    "fertility_rate":"Fertility rate",
    "life_expectancy":"Life expectancy",
    "median_age":"Median age"
})
st.dataframe(summary, use_container_width=True, hide_index=True)
st.caption(f"Summary covers {len(filtered):,} country-year records from {year_range[0]} to {year_range[1]}.")
