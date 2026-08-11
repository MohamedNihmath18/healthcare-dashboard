import streamlit as st
import pandas as pd
import plotly.express as px

# ── Page config ───────────────────────────────────────────────
st.set_page_config(
    page_title="MAHSA Hospital | Patient Analytics",
    page_icon="🏥",
    layout="wide"
)

# ── Data loading + cleaning (cached so it only runs once) ─────
@st.cache_data
def load_data():
    df = pd.read_csv("data/healthcare_dataset.csv")
    df = df.drop_duplicates()
    df["Date of Admission"] = pd.to_datetime(df["Date of Admission"])
    df["Discharge Date"] = pd.to_datetime(df["Discharge Date"])
    df["Length of Stay"] = (df["Discharge Date"] - df["Date of Admission"]).dt.days
    df["Billing Amount"] = df["Billing Amount"].abs()
    return df

# ── Brand palette (matches MAHSA chatbot theme) ─────────────────
BRAND_COLORS = ["#1f5a48", "#2f7e63", "#8fc4ac", "#c96a4e", "#e0a487", "#4a7a6a"]
px.defaults.color_discrete_sequence = BRAND_COLORS

df = load_data()

# ── Sidebar filters ─────────────────────────────────────────────
st.sidebar.header("Filters")

min_date = df["Date of Admission"].min().date()
max_date = df["Date of Admission"].max().date()

date_range = st.sidebar.date_input(
    "Admission date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

gender_options = ["All"] + sorted(df["Gender"].unique().tolist())
gender_filter = st.sidebar.selectbox("Gender", gender_options)

admission_options = ["All"] + sorted(df["Admission Type"].unique().tolist())
admission_filter = st.sidebar.selectbox("Admission Type", admission_options)

condition_options = ["All"] + sorted(df["Medical Condition"].unique().tolist())
condition_filter = st.sidebar.selectbox("Medical Condition", condition_options)

# ── Apply filters ────────────────────────────────────────────
filtered = df.copy()

if len(date_range) == 2:
    start, end = date_range
    filtered = filtered[
        (filtered["Date of Admission"].dt.date >= start) &
        (filtered["Date of Admission"].dt.date <= end)
    ]

if gender_filter != "All":
    filtered = filtered[filtered["Gender"] == gender_filter]

if admission_filter != "All":
    filtered = filtered[filtered["Admission Type"] == admission_filter]

if condition_filter != "All":
    filtered = filtered[filtered["Medical Condition"] == condition_filter]

# ── Header ───────────────────────────────────────────────────
st.title("🏥 MAHSA Hospital — Patient Analytics Dashboard")
st.caption("Operational overview of patient admissions, billing, and demographics.")

if filtered.empty:
    st.warning("No records match the selected filters. Try widening your filter selection.")
    st.stop()

# ── KPI cards ────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Patients", f"{len(filtered):,}")
col2.metric("Total Billing", f"${filtered['Billing Amount'].sum():,.0f}")
col3.metric("Avg Length of Stay", f"{filtered['Length of Stay'].mean():.1f} days")
col4.metric("Avg Billing / Patient", f"${filtered['Billing Amount'].mean():,.0f}")

st.markdown("---")

# ── Row 1: Admissions trend + Gender split ─────────────────────
c1, c2 = st.columns([2, 1])

with c1:
    st.subheader("Admissions Over Time")
    monthly = (
        filtered.set_index("Date of Admission")
        .resample("ME")
        .size()
        .reset_index(name="Admissions")
    )
    fig = px.line(monthly, x="Date of Admission", y="Admissions", markers=True)
    fig.update_traces(line_color="#1f5a48", marker_color="#1f5a48")
    fig.update_layout(margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)

with c2:
    st.subheader("Gender Split")
    gender_counts = filtered["Gender"].value_counts().reset_index()
    gender_counts.columns = ["Gender", "Count"]
    fig = px.pie(gender_counts, names="Gender", values="Count", hole=0.5)
    fig.update_layout(margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)

# ── Row 2: Condition breakdown + Age distribution ──────────────
c3, c4 = st.columns(2)

with c3:
    st.subheader("Patients by Medical Condition")
    cond_counts = filtered["Medical Condition"].value_counts().reset_index()
    cond_counts.columns = ["Medical Condition", "Count"]
    fig = px.bar(cond_counts, x="Medical Condition", y="Count", color="Medical Condition")
    fig.update_layout(showlegend=False, margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)

with c4:
    st.subheader("Age Distribution")
    fig = px.histogram(filtered, x="Age", nbins=25)
    fig.update_traces(marker_color="#2f7e63")
    fig.update_layout(margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)

# ── Row 3: Insurance provider + Length of stay by admission type ─
c5, c6 = st.columns(2)

with c5:
    st.subheader("Patients by Insurance Provider")
    ins_counts = filtered["Insurance Provider"].value_counts().reset_index()
    ins_counts.columns = ["Insurance Provider", "Count"]
    fig = px.bar(ins_counts, x="Insurance Provider", y="Count", color="Insurance Provider")
    fig.update_layout(showlegend=False, margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)

with c6:
    st.subheader("Length of Stay by Admission Type")
    fig = px.box(filtered, x="Admission Type", y="Length of Stay", color="Admission Type")
    fig.update_layout(showlegend=False, margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)

# ── Data table (expandable) ─────────────────────────────────
with st.expander("View raw filtered data"):
    st.dataframe(filtered, use_container_width=True)

st.caption("Built with Streamlit · Data: synthetic healthcare dataset (Kaggle)")