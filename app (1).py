import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Student Spending Behavior Dashboard", layout="wide")

# Load Cleaned Data
@st.cache_data
def load_data():
    return pd.read_csv('cleaned_university_survey.csv')

df = load_data()

st.title("Ħ University Student Spending Behavior Dashboard Bangladesh Ħ")
st.write("Interactive overview of spending profiles, habits, and budgets.")

# Sidebar Filters
st.sidebar.header("Filter Options")
selected_uni_type = st.sidebar.multiselect("University Type", options=df['university_type'].dropna().unique(), default=df['university_type'].dropna().unique())
selected_gender = st.sidebar.multiselect("Gender", options=df['gender'].dropna().unique(), default=df['gender'].dropna().unique())

# Filter Data
filtered_df = df[
    df['university_type'].isin(selected_uni_type) &
    df['gender'].isin(selected_gender)
]

# KPI Metric cards
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Respondents", len(filtered_df))
with col2:
    st.metric("Average Budget (BDT)", f"{filtered_df['monthly_spending'].mean():.2f}")
with col3:
    st.metric("Track Expenses Count", len(filtered_df[filtered_df['track_expenses'] == 'Yes']))

# Dynamic Visualizations
st.subheader("Monthly Budget Distribution by University Type")
fig1 = px.box(filtered_df, x="university_type", y="monthly_spending", color="gender", points="all", title="Monthly Spending by Uni Type & Gender")
st.plotly_chart(fig1, use_container_width=True)

st.subheader("Total Expenses breakdown by Categories")
spend_cols = [c for c in filtered_df.columns if c.startswith('spend_')]
if spend_cols:
    category_totals = filtered_df[spend_cols].mean().reset_index()
    category_totals.columns = ['Category', 'Average Spend']
    fig2 = px.bar(category_totals, x='Category', y='Average Spend', text_auto='.2s', title="Mean Spending across Categories")
    st.plotly_chart(fig2, use_container_width=True)
