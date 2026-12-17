import streamlit as st
import plotly.express as px
from utils.common import get_data, sidebar_filters, page_header, metric_row, fmt_number, chart_layout, BLUE, PINK, PURPLE, GREEN
from utils.calculations import aggregate_by_year, aggregate_snapshot

df = get_data()
filtered, selected_country, year_range = sidebar_filters(df, "overview")
page_header("Birth & Death Rate Analysis", "Explore population indicators and demographic trends across countries and years.")

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

latest_year = int(filtered["year"].max())
snapshot_df = filtered[filtered["year"] == latest_year]
stats = aggregate_snapshot(snapshot_df)
metric_row([
    ("Total Population", fmt_number(stats["population"]), f"Selected year: {latest_year}"),
    ("Total Births", fmt_number(stats["births"]), "Recorded births"),
    ("Total Deaths", fmt_number(stats["deaths"]), "Recorded deaths"),
    ("Birth Rate", f'{stats["birth_rate"]:.2f}', "per 1,000 people"),
    ("Death Rate", f'{stats["death_rate"]:.2f}', "per 1,000 people"),
    ("Natural Growth", f'{stats["natural_growth"]:.2f}', "per 1,000 people"),
])

st.markdown("### Birth & Death Rate Trends")
annual = aggregate_by_year(filtered)
left, right = st.columns([1.45, 1])
with left:
    fig = px.line(annual, x="year", y=["birth_rate_per_1000", "death_rate_per_1000"],
                  markers=True, color_discrete_sequence=[BLUE, PINK],
                  labels={"value":"Rate per 1,000 people","year":"Year","variable":"Indicator"})
    fig.for_each_trace(lambda t: t.update(name="Birth Rate" if "birth_rate" in t.name else "Death Rate"))
    st.plotly_chart(chart_layout(fig, 360), use_container_width=True)
with right:
    fig = px.area(annual, x="year", y="population", color_discrete_sequence=[PURPLE],
                  labels={"population":"Population","year":"Year"})
    st.plotly_chart(chart_layout(fig, 360), use_container_width=True)

st.markdown("### Country Comparison")
compare = snapshot_df.sort_values("birth_rate_per_1000", ascending=False).head(12).copy()
if not compare.empty:
    compare["death_rate_per_1000"] = compare["deaths"] / compare["population"] * 1000
    fig = px.bar(compare.sort_values("birth_rate_per_1000"), x="location",
                 y=["birth_rate_per_1000", "death_rate_per_1000"], barmode="group",
                 color_discrete_sequence=[BLUE, PINK],
                 labels={"value":"Rate per 1,000","location":"Country","variable":"Indicator"})
    fig.for_each_trace(lambda t: t.update(name="Birth Rate" if "birth_rate" in t.name else "Death Rate"))
    st.plotly_chart(chart_layout(fig, 360), use_container_width=True)

st.markdown("### Key Insights")
birth = annual["birth_rate_per_1000"]
death = annual["death_rate_per_1000"]
c1, c2, c3 = st.columns(3)
with c1:
    st.info(f"Birth rate in the latest selected year ({latest_year}) is **{stats['birth_rate']:.2f} per 1,000**.")
with c2:
    st.info(f"Death rate in the latest selected year ({latest_year}) is **{stats['death_rate']:.2f} per 1,000**.")
with c3:
    direction = "increased" if len(birth) > 1 and birth.iloc[-1] > birth.iloc[0] else "decreased or remained stable"
    st.info(f"Across the selected period, the aggregate birth rate has **{direction}**.")
st.caption("Aggregate rates are calculated from summed births/deaths divided by summed population, not by averaging country rates.")
