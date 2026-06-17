import plotly.express as px
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# DB connection
DATABASE_URL = "postgresql+psycopg2://postgres:postgres@localhost:5432/geodata"
engine = create_engine(DATABASE_URL)

st.title("🌍 Earthquake Data Dashboard")

@st.cache_data
def load_data():
    query = "SELECT * FROM earthquakes"
    df = pd.read_sql(query, engine)
    return df

df = load_data()

# KPI Section
st.subheader("📊 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Earthquakes",
    len(df)
)

col2.metric(
    "Average Magnitude",
    round(df["magnitude"].mean(), 2)
)

col3.metric(
    "Maximum Magnitude",
    round(df["magnitude"].max(), 2)
)

col4.metric(
    "Minimum Magnitude",
    round(df["magnitude"].min(), 2)
)

st.subheader("🎛️ Filters")

min_mag = st.slider(
    "Select Minimum Magnitude",
    float(df["magnitude"].min()),
    float(df["magnitude"].max()),
    float(df["magnitude"].min())
)

filtered_df = df[
    df["magnitude"] >= min_mag
]

filtered_df["time"] = pd.to_datetime(
    filtered_df["time"]
)

st.subheader("Raw Data")
st.dataframe(filtered_df)

st.subheader("Top Earthquakes by Magnitude")
top = filtered_df.sort_values("magnitude", ascending=False).head(10)
st.bar_chart(top.set_index("place")["magnitude"])

st.subheader("📈 Magnitude Distribution")

fig = px.histogram(
    filtered_df,
    x="magnitude",
    nbins=30,
    title="Distribution of Earthquake Magnitudes"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.subheader("🌍 Earthquake Locations")

map_df = filtered_df[
    ["latitude", "longitude"]
].dropna()

st.map(map_df)

trend_df = (
    filtered_df
    .set_index("time")
    .resample("D")
    .size()
    .reset_index(name="earthquake_count")
)

st.subheader("📈 Earthquake Activity Over Time")

trend_fig = px.line(
    trend_df,
    x="time",
    y="earthquake_count",
    title="Daily Earthquake Activity"
)

st.plotly_chart(
    trend_fig,
    use_container_width=True
)