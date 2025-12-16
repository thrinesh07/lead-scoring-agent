import streamlit as st
import pandas as pd

from enrichment import enrich_leads
from scoring import calculate_score


st.set_page_config(
    page_title="3D In-Vitro Lead Scoring Agent",
    layout="wide"
)

st.title(" 3D In-Vitro Lead Qualification Dashboard")
st.markdown(
    "This dashboard identifies, enriches, and ranks life-science professionals "
    "based on their probability of working with 3D in-vitro models."
)


# Load & Process Data

@st.cache_data
def load_data():
    df = pd.read_csv("data/leads.csv")
    df = enrich_leads(df)
    df["probability_score"] = df.apply(calculate_score, axis=1)
    df = df.sort_values(by="probability_score", ascending=False)
    df["rank"] = range(1, len(df) + 1)
    return df


df = load_data()

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("🔍 Filters")

search_query = st.sidebar.text_input(
    "Search (Name, Title, Company, Location)"
)

min_score = st.sidebar.slider(
    "Minimum Probability Score",
    min_value=0,
    max_value=100,
    value=0
)

# -------------------------------
# Apply Filters
# -------------------------------
filtered_df = df.copy()

if search_query:
    filtered_df = filtered_df[
        filtered_df.apply(
            lambda row: search_query.lower() in row.to_string().lower(),
            axis=1
        )
    ]

filtered_df = filtered_df[
    filtered_df["probability_score"] >= min_score
]

# -------------------------------
# Display Table
# -------------------------------
display_columns = [
    "rank",
    "probability_score",
    "name",
    "title",
    "company",
    "person_location",
    "company_hq",
    "work_mode",
    "email"
]

st.dataframe(
    filtered_df[display_columns],
    use_container_width=True
)

# -------------------------------
# Download Button
# -------------------------------
st.download_button(
    label="📥 Download Qualified Leads (CSV)",
    data=filtered_df.to_csv(index=False),
    file_name="qualified_leads.csv",
    mime="text/csv"
)

# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.caption(
    "Demo Web Agent • Identification → Enrichment → Ranking • Built with Streamlit"
)
